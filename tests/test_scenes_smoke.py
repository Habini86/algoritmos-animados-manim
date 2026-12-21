"""Layer 3 tests: dry-run regression oracle for all 32 scenes + PNG frame smoke renders."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from manim import tempconfig
from PIL import Image
from scene_registry import (
    EXPECTED_SCENES,
    REPRESENTATIVE_RENDER_SCENES,
    get_scene_class,
    run_scene_dry_run,
    scene_key,
)

BASELINE_PATH = Path(__file__).resolve().parent / "snapshots" / "scenes_baseline.json"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _load_baseline() -> dict[str, dict[str, int]]:
    assert BASELINE_PATH.is_file(), (
        f"Missing baseline snapshot {BASELINE_PATH}. Run `python tests/generate_baseline.py`."
    )
    return json.loads(BASELINE_PATH.read_text(encoding="utf-8"))


@pytest.mark.parametrize(
    ("category", "filename", "scene_name"),
    EXPECTED_SCENES,
    ids=[scene_key(c, f, s) for c, f, s in EXPECTED_SCENES],
)
def test_scene_dry_run_matches_oracle(
    category: str,
    filename: str,
    scene_name: str,
    tmp_path: Path,
) -> None:
    baseline = _load_baseline()
    key = scene_key(category, filename, scene_name)
    assert key in baseline, f"Scene missing from baseline snapshot: {key}"

    scene_cls = get_scene_class(category, filename, scene_name)
    metrics = run_scene_dry_run(scene_cls, tmp_path)
    expected = baseline[key]

    assert metrics["play_count"] >= 1
    assert metrics["play_count"] == expected["play_count"]
    assert metrics["wait_count"] == expected["wait_count"]
    assert metrics["mobjects_at_end"] == expected["mobjects_at_end"]


@pytest.mark.render
@pytest.mark.parametrize(
    ("category", "filename", "scene_name"),
    REPRESENTATIVE_RENDER_SCENES,
    ids=[scene_key(c, f, s) for c, f, s in REPRESENTATIVE_RENDER_SCENES],
)
def test_representative_scene_renders_png_frame(
    category: str,
    filename: str,
    scene_name: str,
    tmp_path: Path,
) -> None:
    scene_cls = get_scene_class(category, filename, scene_name)
    config_overrides = {
        "dry_run": False,
        "write_to_movie": False,
        "save_last_frame": True,
        "pixel_width": 426,
        "pixel_height": 240,
        "frame_rate": 5,
        "progress_bar": "none",
        "disable_caching": True,
        "verbosity": "ERROR",
        "media_dir": str(tmp_path),
    }

    with tempconfig(config_overrides):
        scene = scene_cls()
        scene.render()

    png_files = list(tmp_path.rglob("*.png"))
    assert png_files, f"No PNG frame rendered for {scene_key(category, filename, scene_name)}"
    png_path = png_files[0]
    assert png_path.stat().st_size > 0
    assert png_path.read_bytes()[:8] == PNG_SIGNATURE
    with Image.open(png_path) as img:
        assert img.size == (426, 240)
