"""Layer 1 tests: scene inventory contract and pre-rendered video asset parity."""

from __future__ import annotations

import inspect

import pytest
from manim import Scene
from scene_registry import (
    EXPECTED_SCENES,
    REPO_ROOT,
    SCRIPT_CATEGORIES,
    TCC_PRERENDERED_SCENES,
    load_script_module,
    scene_key,
)


def test_expected_scene_counts() -> None:
    expected_scripts = {(category, filename) for category, filename, _ in EXPECTED_SCENES}
    assert len(expected_scripts) == 32
    assert len(EXPECTED_SCENES) == 40
    assert len(TCC_PRERENDERED_SCENES) == 32


def test_no_unregistered_scripts_or_scenes() -> None:
    discovered_scripts: set[tuple[str, str]] = set()
    discovered_scenes: set[tuple[str, str, str]] = set()

    for category in SCRIPT_CATEGORIES:
        category_dir = REPO_ROOT / category
        assert category_dir.is_dir(), f"Missing category directory: {category_dir}"
        for script_path in sorted(category_dir.glob("*.py")):
            filename = script_path.name
            discovered_scripts.add((category, filename))
            module = load_script_module(category, filename)
            for name, obj in inspect.getmembers(module, inspect.isclass):
                if (
                    obj.__module__ == module.__name__
                    and issubclass(obj, Scene)
                    and not name.startswith("_")
                ):
                    discovered_scenes.add((category, filename, name))

    expected_scripts = {(category, filename) for category, filename, _ in EXPECTED_SCENES}
    expected_scene_set = set(EXPECTED_SCENES)

    assert discovered_scripts == expected_scripts
    assert discovered_scenes == expected_scene_set


@pytest.mark.parametrize(
    ("category", "filename", "scene_name"),
    EXPECTED_SCENES,
    ids=[scene_key(c, f, s) for c, f, s in EXPECTED_SCENES],
)
def test_scene_class_exists(
    category: str,
    filename: str,
    scene_name: str,
) -> None:
    module = load_script_module(category, filename)
    assert hasattr(module, scene_name), f"Missing scene class {scene_name} in {category}/{filename}"

    scene_cls = getattr(module, scene_name)
    assert isinstance(scene_cls, type)
    assert issubclass(scene_cls, Scene)
    assert callable(getattr(scene_cls, "construct", None))


@pytest.mark.parametrize(
    ("category", "filename", "scene_name"),
    TCC_PRERENDERED_SCENES,
    ids=[scene_key(c, f, s) for c, f, s in TCC_PRERENDERED_SCENES],
)
def test_tcc_prerendered_video_exists(
    category: str,
    filename: str,
    scene_name: str,
) -> None:
    video_path = REPO_ROOT / "Videos" / category / f"{scene_name}.mp4"
    assert video_path.is_file(), f"Missing pre-rendered video: {video_path}"
    assert video_path.stat().st_size > 0, f"Empty pre-rendered video: {video_path}"
