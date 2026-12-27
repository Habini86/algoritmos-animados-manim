"""Reusable state panel and weighted-graph distance table components."""

from __future__ import annotations

from typing import Any, Mapping, Sequence, Set

from manim import (
    BLACK,
    DOWN,
    DR,
    LEFT,
    RED,
    UL,
    UP,
    WHITE,
    YELLOW,
    MobjectTable,
    SurroundingRectangle,
    Text,
    VGroup,
)

from dsa_manim.i18n import t
from dsa_manim.theme import FONT_MONO


def build_state_panel(
    title: str,
    items: Sequence[Any],
    corner: Any = UL,
    font_size: float = 20,
    title_size: float = 22,
    item_color: Any = YELLOW,
    font: str = FONT_MONO,
    empty_text: str | None = None,
) -> VGroup:
    """Build a corner panel showing a title above a vertical list of live items."""
    resolved_empty = t("panel.empty") if empty_text is None else empty_text
    header = Text(title, font=font, font_size=title_size, color=WHITE).set_stroke(BLACK, 3, background=True)
    if not items:
        body = VGroup(
            Text(resolved_empty, font=font, font_size=font_size, color=item_color).set_stroke(BLACK, 2, background=True)
        )
    else:
        body = VGroup(
            *[
                Text(str(item), font=font, font_size=font_size, color=item_color).set_stroke(
                    BLACK, 2, background=True
                )
                for item in items
            ]
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    panel = VGroup(header, body).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
    panel.to_corner(corner)
    return panel


def build_distance_table(
    vertices: Sequence[Any],
    dist: Mapping[Any, float],
    pred: Mapping[Any, Any],
    visited: Set[Any],
    highlight: Set[Any] | None = None,
    font: str = FONT_MONO,
) -> tuple[MobjectTable, VGroup]:
    """Build a distance and predecessor table with optional yellow cell highlights."""
    highlight_nodes = highlight or set()
    row_vertices = [Text(t("panel.vertex"), font=font, font_size=22, color=WHITE).set_stroke(BLACK, 2, background=True)]
    row_dist = [Text(t("panel.distance"), font=font, font_size=22, color=WHITE).set_stroke(BLACK, 2, background=True)]
    row_pred = [Text(t("panel.predecessor"), font=font, font_size=22, color=WHITE).set_stroke(BLACK, 2, background=True)]

    for vertex in vertices:
        visited_txt = "*" if vertex in visited else ""
        color_v = RED if vertex in visited else WHITE
        row_vertices.append(
            Text(f"{vertex}{visited_txt}", font=font, font_size=22, color=color_v).set_stroke(
                BLACK, 2, background=True
            )
        )

        val = dist[vertex]
        txt_val = "inf" if val == float("inf") else str(val)
        row_dist.append(Text(txt_val, font=font, font_size=22, color=WHITE).set_stroke(BLACK, 2, background=True))

        pv = pred.get(vertex)
        txt_p = "-" if pv is None else str(pv)
        row_pred.append(Text(txt_p, font=font, font_size=22, color=WHITE).set_stroke(BLACK, 2, background=True))

    table = MobjectTable(
        [row_vertices, row_dist, row_pred],
        include_outer_lines=True,
        h_buff=0.6,
        v_buff=0.35,
        line_config={"stroke_color": WHITE, "stroke_width": 2},
    ).scale(0.9)
    table.to_corner(DR).shift(UP * 0.6 + LEFT * 0.3)

    highlights = VGroup()
    vertex_list = list(vertices)
    for node in highlight_nodes:
        if node in vertex_list:
            # Table indices are 1-based and column 1 holds row labels
            col_idx = vertex_list.index(node) + 2
            highlights.add(SurroundingRectangle(table.get_cell((2, col_idx)), color=YELLOW, buff=0.05, stroke_width=4))
            highlights.add(SurroundingRectangle(table.get_cell((3, col_idx)), color=YELLOW, buff=0.05, stroke_width=4))
    return table, highlights
