"""Tests for bilingual i18n catalogs, CLI --lang flag, and English scene rendering."""

from __future__ import annotations

import string
from pathlib import Path

import pytest
from scene_registry import (
    get_scene_class,
    load_script_module,
    run_scene_dry_run,
    scene_key,
)
from test_scenes_smoke import _load_baseline

from dsa_manim import cli, i18n

MIGRATED_SCENES: tuple[tuple[str, str, str], ...] = (
    ("algoritmo_de_ordenacao", "bubble_sort.py", "BubbleSortScene"),
    ("algoritmo_de_ordenacao", "insertion_sort.py", "InsertionSortScene"),
    ("algoritmo_de_ordenacao", "merge_sort.py", "MergeSortScene"),
    ("algoritmo_de_ordenacao", "quick_sort.py", "QuickSortScene"),
    ("algoritmo_de_ordenacao", "selection_sort.py", "SelectionSortScene"),
    ("grafos", "grafos.py", "GrafoBFS"),
    ("grafos", "grafos.py", "GrafoDFS"),
    ("grafos", "dijkstra_bellmanford.py", "GrafoDijkstra"),
    ("grafos", "dijkstra_bellmanford.py", "GrafoBellmanFord"),
    ("pesquisa", "pesquisa_binaria.py", "PesquisaBinaria"),
    ("pesquisa", "pesquisa_sequencial.py", "PesquisaSequencial"),
)


def _placeholders(template: str) -> set[str]:
    formatter = string.Formatter()
    return {field_name for _, field_name, _, _ in formatter.parse(template) if field_name is not None}


def test_locale_catalogs_have_identical_keys_and_placeholders() -> None:
    pt_catalog = i18n.load_catalog("pt-BR")
    en_catalog = i18n.load_catalog("en-US")

    assert len(pt_catalog) >= 60
    assert set(pt_catalog.keys()) == set(en_catalog.keys())

    for key in pt_catalog:
        assert pt_catalog[key].strip(), f"Empty pt-BR value for {key}"
        assert en_catalog[key].strip(), f"Empty en-US value for {key}"
        assert _placeholders(pt_catalog[key]) == _placeholders(en_catalog[key]), (
            f"Placeholder mismatch for key {key}"
        )


def test_language_normalization_and_lookup(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DSA_LANG", raising=False)
    assert i18n.get_lang() == "pt-BR"
    assert i18n.normalize_lang(None) == "pt-BR"
    assert i18n.normalize_lang("   ") == "pt-BR"
    assert i18n.normalize_lang("pt") == "pt-BR"
    assert i18n.normalize_lang("pt_br") == "pt-BR"
    assert i18n.normalize_lang("en") == "en-US"
    assert i18n.normalize_lang("en-us") == "en-US"
    assert i18n.normalize_lang("EN_US") == "en-US"

    with pytest.raises(ValueError):
        i18n.normalize_lang("fr-FR")

    with pytest.raises(KeyError):
        i18n.t("missing.key.example")

    monkeypatch.setenv("DSA_LANG", "en")
    assert i18n.get_lang() == "en-US"
    assert i18n.t("panel.queue") == "Queue"
    assert i18n.t("panel.queue", lang="pt-BR") == "Fila"


def test_cli_lang_flag(capsys: pytest.CaptureFixture[str]) -> None:
    env = cli.build_env(lang="en")
    assert env["DSA_LANG"] == "en-US"

    assert cli.main(["render", "BubbleSortScene", "--lang", "en-US", "--print-cmd"]) == 0
    out = capsys.readouterr().out
    assert "bubble_sort.py BubbleSortScene" in out

    assert cli.main(["render", "BubbleSortScene", "--lang", "fr", "--print-cmd"]) == 2
    err = capsys.readouterr().err
    assert "Error:" in err


def test_graph_step_messages_translate_dynamically(monkeypatch: pytest.MonkeyPatch) -> None:
    graphs_mod = load_script_module("grafos", "grafos.py")
    weighted_mod = load_script_module("grafos", "dijkstra_bellmanford.py")

    monkeypatch.setenv("DSA_LANG", "pt-BR")
    _, bfs_pt = graphs_mod.bfs(graphs_mod.ADJ, "A")
    _, dfs_pt = graphs_mod.dfs(graphs_mod.ADJ, "A")
    dijk_pt = weighted_mod.dijkstra(weighted_mod.ADJ, "A")
    bf_pt = weighted_mod.bellman_ford(weighted_mod.ADJ, weighted_mod.EDGES_W, "A")

    monkeypatch.setenv("DSA_LANG", "en-US")
    _, bfs_en = graphs_mod.bfs(graphs_mod.ADJ, "A")
    _, dfs_en = graphs_mod.dfs(graphs_mod.ADJ, "A")
    dijk_en = weighted_mod.dijkstra(weighted_mod.ADJ, "A")
    bf_en = weighted_mod.bellman_ford(weighted_mod.ADJ, weighted_mod.EDGES_W, "A")

    assert bfs_pt[0]["msg"] != bfs_en[0]["msg"]
    assert "Starts at" in bfs_en[0]["msg"]

    assert dfs_pt[0]["msg"] != dfs_en[0]["msg"]
    assert any("Visits" in step["msg"] for step in dfs_en)

    assert dijk_pt[0]["msg"] != dijk_en[0]["msg"]
    assert "Starts at" in dijk_en[0]["msg"]

    assert bf_pt[0]["msg"] != bf_en[0]["msg"]
    assert any("relaxes" in step["msg"] for step in bf_en)


@pytest.mark.parametrize(
    ("category", "filename", "scene_name"),
    MIGRATED_SCENES,
    ids=[scene_key(c, f, s) for c, f, s in MIGRATED_SCENES],
)
def test_migrated_scenes_dry_run_in_english(
    category: str,
    filename: str,
    scene_name: str,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    baseline = _load_baseline()
    key = scene_key(category, filename, scene_name)
    monkeypatch.setenv("DSA_LANG", "en-US")

    scene_cls = get_scene_class(category, filename, scene_name)
    metrics = run_scene_dry_run(scene_cls, tmp_path)
    expected = baseline[key]

    assert metrics["play_count"] == expected["play_count"]
    assert metrics["wait_count"] == expected["wait_count"]
    assert metrics["mobjects_at_end"] == expected["mobjects_at_end"]
