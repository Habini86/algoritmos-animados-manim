"""Reusable caption creation and replacement helpers for Manim scenes."""

from __future__ import annotations

from typing import Any

from manim import WHITE, Paragraph, Scene, Text

from dsa_manim.theme import FONT_MONO


def build_caption(
    content: str,
    font_size: float = 24,
    color: Any = WHITE,
    font: str = FONT_MONO,
    max_width: float | None = None,
) -> Text:
    """Build a single-line caption using the configured cross-platform font."""
    caption = Text(content, font=font, font_size=font_size, color=color)
    if max_width is not None:
        caption.set(max_width=max_width)
    return caption


def build_paragraph_caption(
    content: str,
    font_size: float = 24,
    alignment: str = "center",
    line_spacing: float = 0.9,
    color: Any = WHITE,
    font: str = FONT_MONO,
    max_width: float | None = None,
) -> Paragraph:
    """Build a multi-line paragraph caption using the configured cross-platform font."""
    caption = Paragraph(
        content,
        alignment=alignment,
        font_size=font_size,
        line_spacing=line_spacing,
        color=color,
        font=font,
    )
    if max_width is not None:
        caption.set(max_width=max_width)
    return caption


def replace_caption(scene: Scene, old_caption: Any, new_caption: Any) -> Any:
    """Swap out an existing caption mobject instantly and add the replacement to scene."""
    if old_caption is not None:
        scene.remove(old_caption)
    scene.add(new_caption)
    return new_caption
