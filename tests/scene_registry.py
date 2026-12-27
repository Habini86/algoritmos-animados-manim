"""Registry of all 32 concrete Manim scenes across the 27 repository scripts."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

from manim import (
    AnimationGroup,
    FadeIn,
    FadeOut,
    MoveAlongPath,
    MoveToTarget,
    ReplacementTransform,
    Scene,
    Transform,
    Uncreate,
    tempconfig,
)
from manim.animation.animation import prepare_animation

from dsa_manim.catalog import (
    EXPECTED_SCENES,
    REPO_ROOT,
    REPRESENTATIVE_RENDER_SCENES,
    SCRIPT_CATEGORIES,
    TCC_PRERENDERED_SCENES,
)

__all__ = [
    "EXPECTED_SCENES",
    "REPO_ROOT",
    "REPRESENTATIVE_RENDER_SCENES",
    "SCRIPT_CATEGORIES",
    "TCC_PRERENDERED_SCENES",
    "get_scene_class",
    "load_script_module",
    "run_scene_dry_run",
    "scene_key",
]

_MODULE_CACHE: dict[tuple[str, str], ModuleType] = {}


def scene_key(category: str, filename: str, scene_name: str) -> str:
    """Return the canonical baseline key for a scene."""
    return f"{category}/{filename}::{scene_name}"


def load_script_module(category: str, filename: str) -> ModuleType:
    """Dynamically load and cache a standalone animation script as a Python module."""
    cache_key = (category, filename)
    if cache_key in _MODULE_CACHE:
        return _MODULE_CACHE[cache_key]

    script_path = REPO_ROOT / category / filename
    if not script_path.is_file():
        raise FileNotFoundError(f"Animation script not found: {script_path}")

    module_name = f"dsa_script_{category}_{script_path.stem}"
    spec = importlib.util.spec_from_file_location(module_name, script_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not create module spec for {script_path}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    _MODULE_CACHE[cache_key] = module
    return module


def get_scene_class(category: str, filename: str, scene_name: str) -> type[Scene]:
    """Load the script module and return the requested Scene subclass."""
    module = load_script_module(category, filename)
    scene_cls = getattr(module, scene_name)
    if not (isinstance(scene_cls, type) and issubclass(scene_cls, Scene)):
        raise TypeError(f"{scene_key(category, filename, scene_name)} is not a Manim Scene subclass")
    return scene_cls


def _apply_fast_animation(scene: Scene, anim: Any) -> None:
    """Apply an animation's structural effect without exponential Bezier align_data deepcopy."""
    if isinstance(anim, AnimationGroup):
        for sub in anim.animations:
            _apply_fast_animation(scene, sub)
        return
    if isinstance(anim, (FadeOut, Uncreate)):
        scene.remove(anim.mobject)
        return
    if isinstance(anim, FadeIn):
        scene.add(anim.mobject)
        return
    if isinstance(anim, MoveAlongPath):
        anim.mobject.move_to(anim.path.get_end())
        scene.add(anim.mobject)
        return
    if isinstance(anim, ReplacementTransform):
        scene.remove(anim.mobject)
        scene.add(anim.target_mobject)
        return
    if isinstance(anim, MoveToTarget):
        if getattr(anim.mobject, "target", None) is not None:
            anim.mobject.move_to(anim.mobject.target.get_center())
        return
    if anim.__class__.__name__ == "_MethodAnimation":
        target = getattr(anim, "target_mobject", None)
        if target is None and hasattr(anim, "create_target"):
            target = anim.create_target()
        if target is not None:
            anim.mobject.move_to(target.get_center())
        return
    if type(anim) is Transform:
        # Validate target construction without triggering expensive Bezier alignment.
        assert anim.target_mobject is not None
        return
    if anim.mobject is not None:
        scene.add(anim.mobject)


def run_scene_dry_run(scene_cls: type[Scene], media_dir: Path) -> dict[str, int]:
    """Execute a scene's full construct method with compiled animations and record behavior counters."""
    config_overrides: dict[str, Any] = {
        "dry_run": True,
        "write_to_movie": False,
        "save_last_frame": False,
        "progress_bar": "none",
        "disable_caching": True,
        "verbosity": "ERROR",
        "media_dir": str(media_dir),
    }

    with tempconfig(config_overrides):
        scene = scene_cls()
        play_count = 0
        wait_count = 0

        def fast_play(*args: Any, **kwargs: Any) -> None:
            nonlocal play_count
            play_count += 1
            for arg in args:
                anim = prepare_animation(arg)
                _apply_fast_animation(scene, anim)

        def fast_wait(*args: Any, **kwargs: Any) -> None:
            nonlocal wait_count
            wait_count += 1

        scene.play = fast_play  # type: ignore[method-assign]
        scene.wait = fast_wait  # type: ignore[method-assign]
        scene.construct()

        return {
            "play_count": play_count,
            "wait_count": wait_count,
            "mobjects_at_end": len(scene.mobjects),
        }
