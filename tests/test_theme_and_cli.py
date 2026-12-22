"""Tests for cross-platform font theme, runtime parameters, and dsa-manim CLI."""

from __future__ import annotations

from pathlib import Path

import pytest
from scene_registry import (
    EXPECTED_SCENES,
    REPO_ROOT,
    get_scene_class,
    run_scene_dry_run,
)

from dsa_manim import cli, params, theme
from dsa_manim.catalog import resolve_scene


def _unique_script_paths() -> list[Path]:
    seen = sorted({(category, filename) for category, filename, _ in EXPECTED_SCENES})
    return [REPO_ROOT / category / filename for category, filename in seen]


def test_theme_exports_non_empty_fonts() -> None:
    assert isinstance(theme.FONT_MONO, str) and theme.FONT_MONO.strip()
    assert isinstance(theme.FONT_SANS, str) and theme.FONT_SANS.strip()


def test_resolve_font_respects_env_override(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DSA_TEST_FONT", "Custom Mono")
    assert theme.resolve_font("DSA_TEST_FONT", theme.MONO_CANDIDATES) == "Custom Mono"


def test_resolve_font_uses_linux_fallback_when_needed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DSA_TEST_FONT", raising=False)
    monkeypatch.setattr(theme.sys, "platform", "linux")
    monkeypatch.setattr(theme, "_installed_fonts", lambda: {"DejaVu Sans Mono", "Arial"})
    assert theme.resolve_font("DSA_TEST_FONT", theme.MONO_CANDIDATES) == "DejaVu Sans Mono"

    monkeypatch.setattr(theme, "_installed_fonts", set)
    assert theme.resolve_font("DSA_TEST_FONT", theme.MONO_CANDIDATES) == "monospace"


def test_no_hardcoded_windows_fonts_or_deprecated_max_width() -> None:
    for script_path in _unique_script_paths():
        content = script_path.read_text(encoding="utf-8")
        assert 'font="Consolas"' not in content, f"Hardcoded Consolas found in {script_path}"
        assert 'font="Arial"' not in content, f"Hardcoded Arial found in {script_path}"
        assert ".set_max_width(" not in content, f"Deprecated set_max_width found in {script_path}"


def test_no_color_emojis_in_animation_scripts() -> None:
    forbidden = ("✅", "➡️", "⬅️", "❌")
    for script_path in _unique_script_paths():
        content = script_path.read_text(encoding="utf-8")
        for symbol in forbidden:
            assert symbol not in content, f"Color emoji {symbol} found in {script_path}"


def test_params_defaults_and_overrides(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DSA_DATA", raising=False)
    monkeypatch.delenv("DSA_TARGET", raising=False)
    monkeypatch.delenv("DSA_SPEED", raising=False)

    assert params.get_int_list([1, 2, 3]) == [1, 2, 3]
    assert params.get_int_param(9) == 9
    assert params.get_speed(1.5) == 1.5

    monkeypatch.setenv("DSA_DATA", "10, 4, -2, 7")
    monkeypatch.setenv("DSA_TARGET", "4")
    monkeypatch.setenv("DSA_SPEED", "0.8")
    assert params.get_int_list([1, 2, 3]) == [10, 4, -2, 7]
    assert params.get_int_param(9) == 4
    assert params.get_speed(1.5) == 0.8


@pytest.mark.parametrize(
    ("env_name", "bad_value", "fn", "default"),
    [
        ("DSA_DATA", "1,abc,3", params.get_int_list, [1, 2]),
        ("DSA_DATA", "1,,3", params.get_int_list, [1, 2]),
        ("DSA_TARGET", "nope", params.get_int_param, 5),
        ("DSA_SPEED", "0", params.get_speed, 1.0),
        ("DSA_SPEED", "-2", params.get_speed, 1.0),
        ("DSA_SPEED", "fast", params.get_speed, 1.0),
    ],
)
def test_params_reject_invalid_values(
    monkeypatch: pytest.MonkeyPatch,
    env_name: str,
    bad_value: str,
    fn,
    default,
) -> None:
    monkeypatch.setenv(env_name, bad_value)
    with pytest.raises(ValueError):
        fn(default, env_var=env_name)


def test_resolve_scene_variants_and_errors() -> None:
    assert resolve_scene("BubbleSortScene").relative_script_path == "algoritmo_de_ordenacao/bubble_sort.py"
    assert resolve_scene("bubble_sort").scene_name == "BubbleSortScene"
    assert resolve_scene("grafos/GrafoDijkstra").scene_name == "GrafoDijkstra"

    with pytest.raises(ValueError):
        resolve_scene("avl_rotacoes")
    with pytest.raises(ValueError):
        resolve_scene("DoesNotExist")


def test_cli_list_and_render_print_cmd(capsys: pytest.CaptureFixture[str]) -> None:
    assert cli.main(["list"]) == 0
    full_out = capsys.readouterr().out
    assert "Total: 32 scenes" in full_out

    assert cli.main(["list", "--module", "grafos"]) == 0
    graphs_out = capsys.readouterr().out
    assert "GrafoDijkstra" in graphs_out
    assert "Total: 4 scenes" in graphs_out

    assert cli.main(["render", "BubbleSortScene", "--print-cmd"]) == 0
    cmd_default = capsys.readouterr().out
    assert "-qh" in cmd_default
    assert "algoritmo_de_ordenacao/bubble_sort.py BubbleSortScene" in cmd_default

    assert (
        cli.main(
            [
                "render",
                "bubble_sort",
                "--quality",
                "low",
                "--data",
                "4,2,1",
                "--dry-run",
                "--print-cmd",
            ]
        )
        == 0
    )
    cmd_low = capsys.readouterr().out
    assert "-ql" in cmd_low
    assert "--dry_run" in cmd_low

    assert cli.main(["render", "UnknownScene"]) == 2
    err_out = capsys.readouterr().err
    assert "Error:" in err_out


def test_cli_build_env() -> None:
    env = cli.build_env(data="3,1,2", target=2, speed=0.5)
    assert env["DSA_DATA"] == "3,1,2"
    assert env["DSA_TARGET"] == "2"
    assert env["DSA_SPEED"] == "0.5"

    with pytest.raises(ValueError):
        cli.build_env(speed=-1.0)


def test_parameterized_scenes_accept_custom_inputs(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    monkeypatch.setenv("DSA_DATA", "3,1,2")
    bubble_cls = get_scene_class("algoritmo_de_ordenacao", "bubble_sort.py", "BubbleSortScene")
    bubble_metrics = run_scene_dry_run(bubble_cls, tmp_path / "bubble")
    assert bubble_metrics["play_count"] >= 1

    monkeypatch.setenv("DSA_DATA", "2,4,6,8")
    monkeypatch.setenv("DSA_TARGET", "6")
    binary_cls = get_scene_class("pesquisa", "pesquisa_binaria.py", "PesquisaBinaria")
    binary_metrics = run_scene_dry_run(binary_cls, tmp_path / "binary")
    assert binary_metrics["play_count"] >= 1
