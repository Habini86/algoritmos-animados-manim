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

REPO_ROOT = Path(__file__).resolve().parent.parent

# Each entry stores category_dir, script_filename, and scene_class_name
EXPECTED_SCENES: tuple[tuple[str, str, str], ...] = (
    # algoritmo_de_ordenacao: 5 scripts and 5 scenes
    ("algoritmo_de_ordenacao", "bubble_sort.py", "BubbleSortScene"),
    ("algoritmo_de_ordenacao", "insertion_sort.py", "InsertionSortScene"),
    ("algoritmo_de_ordenacao", "merge_sort.py", "MergeSortScene"),
    ("algoritmo_de_ordenacao", "quick_sort.py", "QuickSortScene"),
    ("algoritmo_de_ordenacao", "selection_sort.py", "SelectionSortScene"),
    # arvores_binarias: 6 scripts and 9 scenes
    ("arvores_binarias", "avl_rotacoes.py", "AVLRotacaoLL"),
    ("arvores_binarias", "avl_rotacoes.py", "AVLRotacaoRR"),
    ("arvores_binarias", "avl_rotacoes.py", "AVLRotacaoLR"),
    ("arvores_binarias", "avl_rotacoes.py", "AVLRotacaoRL"),
    ("arvores_binarias", "binary_tree_traversals.py", "BinaryTreeTraversalsScene"),
    ("arvores_binarias", "bst_busca.py", "BSTBusca"),
    ("arvores_binarias", "bst_insercao_animada.py", "BSTInsercaoAnimada"),
    ("arvores_binarias", "bst_remocao.py", "BSTRemocao"),
    ("arvores_binarias", "rubro_negra.py", "ArvoreRubroNegra"),
    # estruturas_de_dados: 3 scripts and 3 scenes
    ("estruturas_de_dados", "heap_operations.py", "HeapDidaticaScene"),
    ("estruturas_de_dados", "queue_operations.py", "QueueOperationsScene"),
    ("estruturas_de_dados", "stack_operations.py", "StackOperationsScene"),
    # grafos: 2 scripts and 4 scenes
    ("grafos", "dijkstra_bellmanford.py", "GrafoDijkstra"),
    ("grafos", "dijkstra_bellmanford.py", "GrafoBellmanFord"),
    ("grafos", "grafos.py", "GrafoBFS"),
    ("grafos", "grafos.py", "GrafoDFS"),
    # listas: 9 scripts and 9 scenes
    ("listas", "lista_atualizacao.py", "ListaAtualizacao"),
    ("listas", "lista_circular_insercao.py", "ListaCircularInsercao"),
    ("listas", "lista_circular_percurso.py", "ListaCircularPercurso"),
    ("listas", "lista_circular_remocao.py", "ListaCircularRemocao"),
    ("listas", "lista_circular_rotacao.py", "ListaCircularRotacao"),
    ("listas", "lista_insercao.py", "ListaInsercao"),
    ("listas", "lista_remocao.py", "ListaRemocao"),
    ("listas", "lista_simples_percurso.py", "ListaSimplesPercurso"),
    ("listas", "lista_simples_rotacao.py", "ListaSimplesRotacao"),
    # pesquisa: 2 scripts and 2 scenes
    ("pesquisa", "pesquisa_binaria.py", "PesquisaBinaria"),
    ("pesquisa", "pesquisa_sequencial.py", "PesquisaSequencial"),
)

# One fast representative scene per module for Cairo/Pango PNG frame smoke tests.
REPRESENTATIVE_RENDER_SCENES: tuple[tuple[str, str, str], ...] = (
    ("pesquisa", "pesquisa_sequencial.py", "PesquisaSequencial"),
    ("listas", "lista_atualizacao.py", "ListaAtualizacao"),
    ("estruturas_de_dados", "stack_operations.py", "StackOperationsScene"),
    ("algoritmo_de_ordenacao", "bubble_sort.py", "BubbleSortScene"),
    ("arvores_binarias", "bst_busca.py", "BSTBusca"),
    ("grafos", "dijkstra_bellmanford.py", "GrafoDijkstra"),
)

SCRIPT_CATEGORIES: tuple[str, ...] = tuple(sorted({category for category, _, _ in EXPECTED_SCENES}))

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
