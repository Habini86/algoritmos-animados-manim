"""Reusable array, linked list, circular list, and pointer mobject builders."""

from __future__ import annotations

from typing import Any, Sequence

import numpy as np
from manim import (
    DOWN,
    GRAY,
    LEFT,
    ORIGIN,
    PI,
    RIGHT,
    TAU,
    UP,
    WHITE,
    YELLOW,
    Arrow,
    Circle,
    Rectangle,
    Square,
    Text,
    VGroup,
)

from dsa_manim.theme import FONT_MONO


def build_box_array(
    values: Sequence[Any],
    side_length: float = 1.0,
    spacing: float = 1.0,
    fill_color: Any = None,
    fill_opacity: float = 0.0,
    stroke_color: Any = WHITE,
    text_scale: float | None = None,
    text_font_size: float | None = None,
    index_format: str = "{i}",
    index_scale: float | None = None,
    index_font_size: float | None = None,
    index_color: Any = WHITE,
    index_buff: float = 0.2,
    font: str = FONT_MONO,
    centered: bool = True,
) -> tuple[VGroup, VGroup, VGroup]:
    """Build square boxes, centered value labels, and fixed index labels below each cell."""
    boxes = VGroup()
    labels = VGroup()

    for idx, value in enumerate(values):
        square = Square(side_length=side_length)
        if stroke_color is not None:
            square.set_stroke(stroke_color)
        if fill_color is not None:
            square.set_fill(fill_color, opacity=fill_opacity)
        square.move_to(RIGHT * idx * spacing)
        boxes.add(square)

        text_kwargs: dict[str, Any] = {}
        if font is not None:
            text_kwargs["font"] = font
        if text_font_size is not None:
            text_kwargs["font_size"] = text_font_size
        label = Text(str(value), **text_kwargs)
        if text_scale is not None:
            label.scale(text_scale)
        label.move_to(square.get_center())
        labels.add(label)

    if centered and len(values) > 0:
        VGroup(boxes, labels).move_to(ORIGIN)

    indices = VGroup()
    for idx in range(len(values)):
        idx_kwargs: dict[str, Any] = {"color": index_color}
        if font is not None:
            idx_kwargs["font"] = font
        if index_font_size is not None:
            idx_kwargs["font_size"] = index_font_size
        idx_label = Text(index_format.format(i=idx), **idx_kwargs)
        if index_scale is not None:
            idx_label.scale(index_scale)
        idx_label.next_to(boxes[idx], DOWN, buff=index_buff)
        indices.add(idx_label)

    return boxes, labels, indices


def build_circular_nodes(
    values: Sequence[Any],
    radius: float = 2.1,
    node_radius: float = 0.35,
    start_angle: float = PI / 2,
    text_scale: float = 0.5,
    stroke_width: float = 2.0,
    font: str = FONT_MONO,
) -> tuple[list[float], list[np.ndarray], VGroup, VGroup]:
    """Arrange circular list nodes and labels clockwise around a circle."""
    count = len(values)
    angles = [start_angle - i * TAU / count for i in range(count)]
    centers = [np.array([radius * np.cos(angle), radius * np.sin(angle), 0.0]) for angle in angles]
    nodes = VGroup(
        *[
            Circle(radius=node_radius).set_stroke(WHITE, width=stroke_width).move_to(centers[i])
            for i in range(count)
        ]
    )
    texts = VGroup(
        *[
            Text(str(value), font=font).scale(text_scale).move_to(centers[i])
            for i, value in enumerate(values)
        ]
    )
    return angles, centers, nodes, texts


def circle_node_arrow(
    nodes: VGroup,
    i: int,
    j: int,
    node_radius: float = 0.35,
    color: Any = GRAY,
    stroke_width: float = 2.5,
) -> Arrow:
    """Create a directed arrow between circular list nodes at positions i and j."""
    return Arrow(
        nodes[i].get_center(),
        nodes[j].get_center(),
        buff=node_radius,
        stroke_width=stroke_width,
        color=color,
    )


def build_linear_nodes(
    values: Sequence[Any],
    node_w: float = 1.1,
    node_h: float = 0.7,
    dx: float = 1.6,
    text_scale: float = 0.5,
    index_scale: float = 0.35,
    stroke_width: float = 2.0,
    font: str = FONT_MONO,
) -> tuple[list[np.ndarray], VGroup, VGroup, VGroup]:
    """Arrange rectangular singly linked list nodes, values, and index labels horizontally."""
    count = len(values)
    start_x = -((count - 1) * dx) / 2
    centers = [np.array([start_x + i * dx, 0.0, 0.0]) for i in range(count)]
    nodes = VGroup(
        *[
            Rectangle(width=node_w, height=node_h).set_stroke(WHITE, width=stroke_width).move_to(centers[i])
            for i in range(count)
        ]
    )
    texts = VGroup(
        *[
            Text(str(value), font=font).scale(text_scale).move_to(centers[i])
            for i, value in enumerate(values)
        ]
    )
    indices = VGroup(
        *[
            Text(str(i), font=font).scale(index_scale).next_to(nodes[i], DOWN, buff=0.2)
            for i in range(count)
        ]
    )
    return centers, nodes, texts, indices


def linear_node_arrow(
    nodes: VGroup,
    i: int,
    j: int,
    color: Any = GRAY,
    buff: float = 0.08,
    stroke_width: float = 2.5,
) -> Arrow:
    """Create a directed arrow from the right edge of node i to the left edge of node j."""
    return Arrow(
        nodes[i].get_edge_center(RIGHT),
        nodes[j].get_edge_center(LEFT),
        buff=buff,
        stroke_width=stroke_width,
        color=color,
    )


def build_pointer_indicator(
    target: Any,
    label_text: str = "head",
    arrow_length: float = 0.5,
    color: Any = YELLOW,
    stroke_width: float = 3.0,
    font_size: float = 16,
    arrow_buff: float = 0.05,
    label_buff: float = 0.12,
    font: str = FONT_MONO,
) -> tuple[Arrow, Text]:
    """Create a downward pointer arrow and matching text label positioned above target."""
    arrow = Arrow(ORIGIN, DOWN * arrow_length, buff=0, color=color, stroke_width=stroke_width).next_to(
        target, UP, buff=arrow_buff
    )
    label = Text(label_text, font=font, font_size=font_size, color=color).next_to(
        arrow, UP, buff=label_buff
    )
    return arrow, label
