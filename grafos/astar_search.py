from __future__ import annotations

import heapq

from manim import *

from dsa_manim.base import BaseAlgorithmScene
from dsa_manim.components.state_panel import build_state_panel
from dsa_manim.i18n import t
from dsa_manim.theme import FONT_MONO

VERTICES = ["A", "B", "C", "D", "E", "F"]
EDGES_W = [
    ("A", "B", 2),
    ("A", "C", 4),
    ("B", "D", 3),
    ("C", "D", 1),
    ("B", "E", 5),
    ("D", "F", 4),
    ("E", "F", 1),
]
ADJ: dict[str, list[tuple[str, int]]] = {v: [] for v in VERTICES}
for _u, _v, _w in EDGES_W:
    ADJ[_u].append((_v, _w))
    ADJ[_v].append((_u, _w))

HEURISTIC: dict[str, int] = {
    "A": 6,
    "B": 4,
    "C": 4,
    "D": 3,
    "E": 1,
    "F": 0,
}

LAYOUT = {
    "A": LEFT * 3.6 + UP * 0.4,
    "B": LEFT * 1.4 + UP * 1.8,
    "C": LEFT * 1.4 + DOWN * 1.0,
    "D": RIGHT * 1.0 + DOWN * 0.2,
    "E": RIGHT * 1.2 + UP * 1.8,
    "F": RIGHT * 3.4 + UP * 0.4,
}


def astar_search(
    adj: dict[str, list[tuple[str, int]]],
    heuristic: dict[str, int],
    start: str,
    goal: str,
) -> tuple[list[str], int, list[dict]]:
    """Run A* informed search and return path, total cost, and step trace."""
    g_score = {v: float("inf") for v in adj}
    g_score[start] = 0
    came_from: dict[str, str | None] = {v: None for v in adj}
    closed: set[str] = set()
    heap: list[tuple[float, float, str]] = [(heuristic[start], 0, start)]

    steps: list[dict] = [
        {
            "current": start,
            "edge": None,
            "g": 0,
            "h": heuristic[start],
            "f": heuristic[start],
            "open_set": [f"{n}:f={int(f)}" for f, _, n in sorted(heap)],
            "closed": set(),
            "msg": t("graph.astar.start", start=start, goal=goal),
        }
    ]

    while heap:
        f_cur, g_cur, current = heapq.heappop(heap)
        if current in closed:
            continue
        closed.add(current)

        steps.append(
            {
                "current": current,
                "edge": None,
                "g": int(g_cur),
                "h": heuristic[current],
                "f": int(f_cur),
                "open_set": [f"{n}:f={int(f)}" for f, _, n in sorted(heap) if n not in closed][:5],
                "closed": set(closed),
                "msg": t("graph.astar.expand_node", node=current, g=int(g_cur), h=heuristic[current], f=int(f_cur)),
            }
        )

        if current == goal:
            break

        for neighbor, weight in adj[current]:
            if neighbor in closed:
                continue
            tentative_g = g_cur + weight
            if tentative_g < g_score[neighbor]:
                g_score[neighbor] = tentative_g
                came_from[neighbor] = current
                f_next = tentative_g + heuristic[neighbor]
                heapq.heappush(heap, (f_next, tentative_g, neighbor))
                steps.append(
                    {
                        "current": neighbor,
                        "edge": (current, neighbor),
                        "g": int(tentative_g),
                        "h": heuristic[neighbor],
                        "f": int(f_next),
                        "open_set": [f"{n}:f={int(f)}" for f, _, n in sorted(heap) if n not in closed][:5],
                        "closed": set(closed),
                        "msg": t(
                            "graph.astar.relax_neighbor",
                            neighbor=neighbor,
                            node=current,
                            g=int(tentative_g),
                            f=int(f_next),
                        ),
                    }
                )

    path: list[str] = []
    node: str | None = goal
    while node is not None:
        path.append(node)
        node = came_from.get(node)
    path.reverse()
    return path, int(g_score[goal]), steps


class GrafoAStar(BaseAlgorithmScene):
    """Animated A* search scene showing edge weights, heuristics, and open queue."""

    SPEED = 1.0

    def construct(self) -> None:
        legenda = Text(t("graph.astar.title", start="A", goal="F"), font=FONT_MONO, font_size=26).to_edge(DOWN)
        self.play(Write(legenda), run_time=self.rt(0.6))

        edge_list = [(u, v) for u, v, _ in EDGES_W]
        graph = Graph(
            VERTICES,
            edge_list,
            layout=LAYOUT,
            layout_scale=1.2,
            vertex_config={
                "radius": 0.32,
                "fill_color": GRAY,
                "fill_opacity": 1.0,
                "stroke_color": WHITE,
                "stroke_width": 2,
            },
            edge_config={"stroke_color": GRAY_A, "stroke_width": 3},
            labels={
                v: Text(v, font=FONT_MONO, font_size=24, color=WHITE).set_stroke(BLACK, 5, background=True)
                for v in VERTICES
            },
        )
        weights = VGroup()
        for u, v, w in EDGES_W:
            ek = self.edge_key(graph, u, v)
            lbl = Text(str(w), font=FONT_MONO, font_size=18, color=YELLOW).set_stroke(BLACK, 3, background=True)
            lbl.move_to(graph.edges[ek].get_center())
            weights.add(lbl)

        h_badges = VGroup()
        for v in VERTICES:
            badge = Text(f"h={HEURISTIC[v]}", font=FONT_MONO, font_size=16, color=BLUE_B)
            badge.next_to(graph[v], UP, buff=0.12)
            h_badges.add(badge)

        self.play(Create(graph), FadeIn(weights), FadeIn(h_badges), run_time=self.rt(1.0))

        path, total_cost, steps = astar_search(ADJ, HEURISTIC, "A", "F")
        open_panel = VGroup()

        for st in steps:
            new_msg = Text(st["msg"], font=FONT_MONO, font_size=22, color=YELLOW).to_edge(DOWN)
            self.play(Transform(legenda, new_msg), run_time=self.rt(0.35))

            new_panel = build_state_panel(t("graph.astar.panel_open"), st["open_set"], corner=UL, font_size=18)
            if len(open_panel) == 0:
                open_panel = new_panel
                self.play(FadeIn(open_panel), run_time=self.rt(0.25))
            else:
                self.play(Transform(open_panel, new_panel), run_time=self.rt(0.25))

            edge = st["edge"]
            if edge is None:
                self.play(graph[st["current"]].animate.set_fill(BLUE_D, opacity=1.0), run_time=self.rt(0.3))
            else:
                ek = self.edge_key(graph, *edge)
                self.play(graph.edges[ek].animate.set_stroke(YELLOW, width=5), run_time=self.rt(0.3))
            self.wait(self.wt(0.1))

        path_anims = []
        for idx in range(len(path) - 1):
            ek = self.edge_key(graph, path[idx], path[idx + 1])
            path_anims.append(graph.edges[ek].animate.set_stroke(GREEN, width=7))
        for vertex in path:
            path_anims.append(graph[vertex].animate.set_fill(GREEN_E, opacity=1.0))
        if path_anims:
            self.play(*path_anims, run_time=self.rt(0.7))

        done = Text(
            t("graph.astar.goal_reached", goal="F", cost=total_cost),
            font=FONT_MONO,
            font_size=24,
            color=GREEN,
        ).to_edge(DOWN)
        self.play(Transform(legenda, done), run_time=self.rt(0.5))
        self.wait(self.wt(0.8))
        self.play(
            FadeOut(graph),
            FadeOut(weights),
            FadeOut(h_badges),
            FadeOut(open_panel),
            FadeOut(legenda),
            run_time=self.rt(0.6),
        )
