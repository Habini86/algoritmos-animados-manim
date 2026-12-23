"""Shared binary tree node, insertion, layout, and arrow helpers."""

from __future__ import annotations

from typing import Any, Callable

import numpy as np
from manim import WHITE, YELLOW, Arrow, Circle, Text, VGroup

from dsa_manim.theme import FONT_MONO


class BSTNode:
    """Visual and logical node used by Binary Search Tree scenes."""

    def __init__(self, value: Any, radius: float = 0.35) -> None:
        """Initialize a circular node containing value and empty child pointers."""
        self.value = value
        self.left: BSTNode | None = None
        self.right: BSTNode | None = None
        self.radius = radius
        circle = Circle(radius=radius).set_stroke(WHITE, 2)
        text = Text(str(value), font=FONT_MONO).scale(0.55).move_to(circle.get_center())
        self.mobj = VGroup(circle, text)
        self.arrow_left: Arrow | None = None
        self.arrow_right: Arrow | None = None


def insert_bst(root: Any, value: Any, node_cls: Callable[[Any], Any] = BSTNode) -> Any:
    """Insert value iteratively into a binary search tree and return the root."""
    if root is None:
        return node_cls(value)
    cur = root
    while True:
        if value < cur.value:
            if cur.left is None:
                cur.left = node_cls(value)
                return root
            cur = cur.left
        else:
            if cur.right is None:
                cur.right = node_cls(value)
                return root
            cur = cur.right


def inorder_positions(root: Any) -> dict[Any, int]:
    """Map each binary tree node to its zero-based inorder traversal index."""
    order: list[Any] = []

    def dfs(node: Any) -> None:
        if not node:
            return
        dfs(node.left)
        order.append(node)
        dfs(node.right)

    dfs(root)
    return {node: index for index, node in enumerate(order)}


def depth_map(root: Any) -> dict[Any, int]:
    """Map each binary tree node to its depth starting from zero at the root."""
    depths, _ = depth_map_with_max(root)
    return depths


def depth_map_with_max(root: Any) -> tuple[dict[Any, int], int]:
    """Return a depth mapping alongside the maximum tree depth."""
    depths: dict[Any, int] = {}
    max_depth = 0

    def dfs(node: Any, depth: int) -> None:
        nonlocal max_depth
        if not node:
            return
        depths[node] = depth
        max_depth = max(max_depth, depth)
        dfs(node.left, depth + 1)
        dfs(node.right, depth + 1)

    dfs(root, 0)
    return depths, max_depth


def layout_positions(
    root: Any,
    x_spacing: float = 1.3,
    y_spacing: float = 1.2,
    top_y: float = 3.2,
) -> dict[Any, np.ndarray]:
    """Compute centered 2D screen coordinates for every node in a binary tree."""
    if not root:
        return {}

    x_idx = inorder_positions(root)
    depths = depth_map(root)
    xs = [x_idx[node] for node in x_idx]
    center = sum(xs) / len(xs)

    return {
        node: np.array([(x_idx[node] - center) * x_spacing, top_y - depths[node] * y_spacing, 0.0])
        for node in x_idx
    }


def tree_arrow(
    parent: Any,
    child: Any,
    color: Any = YELLOW,
    stroke_width: float = 2.5,
    buff_extra: float = 0.05,
) -> Arrow:
    """Create a directed arrow connecting a parent node to a child node."""
    return Arrow(
        start=parent.mobj.get_center(),
        end=child.mobj.get_center(),
        buff=parent.radius + buff_extra,
        stroke_width=stroke_width,
        color=color,
    )
