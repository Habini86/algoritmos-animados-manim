from __future__ import annotations

from collections import deque

from manim import *

from dsa_manim.base import BaseAlgorithmScene
from dsa_manim.components.state_panel import build_state_panel
from dsa_manim.i18n import t
from dsa_manim.theme import FONT_MONO

VERTICES = ["A", "B", "C", "D", "E", "F"]
DIRECTED_EDGES = [
    ("A", "C"),
    ("B", "C"),
    ("B", "D"),
    ("C", "E"),
    ("D", "F"),
    ("E", "F"),
]
LAYOUT = {
    "A": LEFT * 3.0 + UP * 1.4,
    "B": LEFT * 3.0 + DOWN * 1.0,
    "C": LEFT * 0.8 + UP * 0.4,
    "D": LEFT * 0.4 + DOWN * 1.2,
    "E": RIGHT * 1.6 + UP * 0.6,
    "F": RIGHT * 3.2 + DOWN * 0.4,
}


def kahn_topological_sort(
    vertices: list[str],
    directed_edges: list[tuple[str, str]],
) -> tuple[list[str], list[dict]]:
    """Compute a topological ordering with Kahn algorithm using a FIFO queue."""
    adj: dict[str, list[str]] = {v: [] for v in vertices}
    indegree: dict[str, int] = {v: 0 for v in vertices}
    for u, v in directed_edges:
        adj[u].append(v)
        indegree[v] += 1

    queue: deque[str] = deque(v for v in vertices if indegree[v] == 0)
    order: list[str] = []
    steps: list[dict] = [
        {
            "action": "init",
            "node": None,
            "edge": None,
            "indegree": dict(indegree),
            "queue": list(queue),
            "order": [],
            "msg": t("graph.topo.init_queue", nodes=", ".join(queue)),
        }
    ]

    while queue:
        node = queue.popleft()
        order.append(node)
        steps.append(
            {
                "action": "dequeue",
                "node": node,
                "edge": None,
                "indegree": dict(indegree),
                "queue": list(queue),
                "order": list(order),
                "msg": t("graph.topo.dequeue_add", node=node),
            }
        )
        for neighbor in adj[node]:
            indegree[neighbor] -= 1
            steps.append(
                {
                    "action": "decrement",
                    "node": neighbor,
                    "edge": (node, neighbor),
                    "indegree": dict(indegree),
                    "queue": list(queue),
                    "order": list(order),
                    "msg": t("graph.topo.decrement_indeg", u=node, v=neighbor, deg=indegree[neighbor]),
                }
            )
            if indegree[neighbor] == 0:
                queue.append(neighbor)
                steps.append(
                    {
                        "action": "enqueue",
                        "node": neighbor,
                        "edge": None,
                        "indegree": dict(indegree),
                        "queue": list(queue),
                        "order": list(order),
                        "msg": t("graph.topo.enqueue_zero", node=neighbor),
                    }
                )

    if len(order) != len(vertices):
        raise ValueError("Graph contains a cycle and has no topological ordering")

    return order, steps


class GrafoOrdenacaoTopologica(BaseAlgorithmScene):
    """Animated Kahn topological sort scene over a directed acyclic graph."""

    SPEED = 1.0

    def construct(self) -> None:
        legenda = Text(t("graph.topo.title"), font=FONT_MONO, font_size=26).to_edge(DOWN)
        self.play(Write(legenda), run_time=self.rt(0.6))

        graph = DiGraph(
            VERTICES,
            DIRECTED_EDGES,
            layout=LAYOUT,
            layout_scale=1.1,
            vertex_config={
                "radius": 0.30,
                "fill_color": GRAY,
                "fill_opacity": 1.0,
                "stroke_color": WHITE,
                "stroke_width": 2,
            },
            edge_config={"stroke_color": GRAY_A, "stroke_width": 3},
            labels={
                v: Text(v, font=FONT_MONO, font_size=22, color=WHITE).set_stroke(BLACK, 5, background=True)
                for v in VERTICES
            },
        )
        self.play(Create(graph), run_time=self.rt(1.0))

        order, steps = kahn_topological_sort(VERTICES, DIRECTED_EDGES)
        queue_panel = VGroup()
        order_panel = VGroup()

        for st in steps:
            msg = Text(st["msg"], font=FONT_MONO, font_size=21, color=YELLOW).to_edge(DOWN)
            self.play(Transform(legenda, msg), run_time=self.rt(0.3))

            new_q = build_state_panel(t("graph.topo.panel_queue"), st["queue"], corner=UL, font_size=18)
            new_o = build_state_panel(t("graph.topo.panel_order"), st["order"], corner=UR, font_size=18, item_color=GREEN)
            if len(queue_panel) == 0:
                queue_panel = new_q
                order_panel = new_o
                self.play(FadeIn(queue_panel), FadeIn(order_panel), run_time=self.rt(0.25))
            else:
                self.play(Transform(queue_panel, new_q), Transform(order_panel, new_o), run_time=self.rt(0.25))

            if st["action"] == "dequeue":
                self.play(graph[st["node"]].animate.set_fill(GREEN_E, opacity=1.0), run_time=self.rt(0.3))
            elif st["action"] == "decrement" and st["edge"] is not None:
                u, v = st["edge"]
                if (u, v) in graph.edges:
                    self.play(graph.edges[(u, v)].animate.set_stroke(YELLOW, width=4), run_time=self.rt(0.25))
            elif st["action"] == "enqueue":
                self.play(graph[st["node"]].animate.set_fill(BLUE_D, opacity=1.0), run_time=self.rt(0.25))

        done = Text(
            t("graph.topo.completed", order=" -> ".join(order)),
            font=FONT_MONO,
            font_size=24,
            color=GREEN,
        ).to_edge(DOWN)
        self.play(Transform(legenda, done), run_time=self.rt(0.5))
        self.wait(self.wt(0.8))
        self.play(FadeOut(graph), FadeOut(queue_panel), FadeOut(order_panel), FadeOut(legenda), run_time=self.rt(0.6))
