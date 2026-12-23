"""Shared base scene providing timing helpers and graph edge lookup."""

from __future__ import annotations

from typing import Any

from manim import Graph, Scene


class BaseAlgorithmScene(Scene):
    """Base Manim scene for algorithm visualizations using consistent pacing helpers."""

    SPEED: float = 1.0

    def rt(self, seconds: float) -> float:
        """Return animation run time scaled by the scene speed multiplier."""
        return seconds * self.SPEED

    def wt(self, seconds: float) -> float:
        """Return pause wait duration scaled by the scene speed multiplier."""
        return seconds * self.SPEED

    def edge_key(self, graph: Graph, u: Any, v: Any) -> tuple[Any, Any]:
        """Return the canonical undirected edge key present in graph.edges."""
        return (u, v) if (u, v) in graph.edges else (v, u)
