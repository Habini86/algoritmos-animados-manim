"""Unit tests for shared dsa_manim base, layout, and component modules."""

from __future__ import annotations

from pathlib import Path

from manim import Graph, Scene, VGroup, tempconfig
from scene_registry import EXPECTED_SCENES, REPO_ROOT

from dsa_manim.base import BaseAlgorithmScene
from dsa_manim.components.array_view import (
    build_box_array,
    build_circular_nodes,
    build_linear_nodes,
    build_pointer_indicator,
    circle_node_arrow,
    linear_node_arrow,
)
from dsa_manim.components.caption import (
    build_caption,
    build_paragraph_caption,
    replace_caption,
)
from dsa_manim.components.state_panel import build_distance_table, build_state_panel
from dsa_manim.layouts.tree import (
    BSTNode,
    depth_map,
    depth_map_with_max,
    inorder_positions,
    insert_bst,
    layout_positions,
    tree_arrow,
)


def _unique_script_paths() -> list[Path]:
    seen = sorted({(category, filename) for category, filename, _ in EXPECTED_SCENES})
    return [REPO_ROOT / category / filename for category, filename in seen]


def test_base_algorithm_scene_helpers() -> None:
    scene = BaseAlgorithmScene()
    scene.SPEED = 1.5
    assert scene.rt(2.0) == 3.0
    assert scene.wt(4.0) == 6.0

    graph = Graph(["A", "B"], [("A", "B")])
    assert scene.edge_key(graph, "A", "B") == ("A", "B")
    assert scene.edge_key(graph, "B", "A") == ("A", "B")


def test_tree_layout_and_arrows() -> None:
    root = None
    for value in [10, 5, 15, 2, 7]:
        root = insert_bst(root, value, node_cls=BSTNode)

    order = inorder_positions(root)
    assert len(order) == 5

    depths, max_depth = depth_map_with_max(root)
    assert max_depth == 2
    assert depths == depth_map(root)

    positions = layout_positions(root)
    assert len(positions) == 5
    assert positions[root.left][0] < positions[root][0] < positions[root.right][0]
    assert positions[root.left][1] < positions[root][1]

    arrow = tree_arrow(root, root.left)
    assert arrow is not None


def test_array_list_and_pointer_builders() -> None:
    boxes, labels, indices = build_box_array([4, 2, 9], index_format="[{i}]")
    assert len(boxes) == 3
    assert len(labels) == 3
    assert len(indices) == 3

    angles, centers, c_nodes, c_texts = build_circular_nodes([1, 2, 3, 4])
    assert len(angles) == 4
    assert len(centers) == 4
    assert len(c_nodes) == 4
    assert len(c_texts) == 4
    assert circle_node_arrow(c_nodes, 0, 1) is not None

    l_centers, l_nodes, l_texts, l_indices = build_linear_nodes([10, 20, 30])
    assert len(l_centers) == 3
    assert len(l_nodes) == 3
    assert len(l_texts) == 3
    assert len(l_indices) == 3
    assert linear_node_arrow(l_nodes, 0, 1) is not None

    ptr_arrow, ptr_label = build_pointer_indicator(boxes[0], label_text="head")
    assert ptr_arrow is not None
    assert ptr_label.text == "head"


def test_caption_and_replace_helpers(tmp_path: Path) -> None:
    with tempconfig({"dry_run": True, "verbosity": "ERROR", "media_dir": str(tmp_path)}):
        scene = Scene()
        first = build_caption("Passo 1", max_width=8)
        second = build_paragraph_caption("Linha 1\nLinha 2", max_width=8)
        current = replace_caption(scene, None, first)
        assert current is first
        assert first in scene.mobjects

        current = replace_caption(scene, current, second)
        assert current is second
        assert first not in scene.mobjects
        assert second in scene.mobjects


def test_state_panel_and_distance_table() -> None:
    empty_panel = build_state_panel("Fila", [])
    populated_panel = build_state_panel("Fila", ["A", "B"])
    assert isinstance(empty_panel, VGroup)
    assert isinstance(populated_panel, VGroup)

    table, highlights = build_distance_table(
        vertices=["A", "B", "C"],
        dist={"A": 0, "B": 4, "C": float("inf")},
        pred={"A": None, "B": "A", "C": None},
        visited={"A"},
        highlight={"B"},
    )
    assert table is not None
    assert len(highlights) == 2


def test_no_duplicated_layout_or_list_arrow_definitions() -> None:
    forbidden_defs = (
        "def inorder_positions(",
        "def layout_positions(",
        "def seta_entre(",
        "def seta_linear(",
    )
    for script_path in _unique_script_paths():
        content = script_path.read_text(encoding="utf-8")
        for snippet in forbidden_defs:
            assert snippet not in content, f"Duplicated helper {snippet!r} found in {script_path}"
