from __future__ import annotations

import heapq

from manim import *

from dsa_manim.base import BaseAlgorithmScene
from dsa_manim.components.state_panel import build_state_panel
from dsa_manim.i18n import t
from dsa_manim.theme import FONT_MONO

VERTICES = ["A", "B", "C", "D", "E"]
EDGES_W = [
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "C", 1),
    ("B", "D", 5),
    ("C", "D", 8),
    ("C", "E", 10),
    ("D", "E", 2),
]
ADJ: dict[str, list[tuple[str, int]]] = {v: [] for v in VERTICES}
for _u, _v, _w in EDGES_W:
    ADJ[_u].append((_v, _w))
    ADJ[_v].append((_u, _w))

LAYOUT = {
    "A": LEFT * 3.4 + UP * 1.4,
    "B": LEFT * 1.2 + UP * 2.0,
    "C": LEFT * 1.2 + DOWN * 0.6,
    "D": RIGHT * 1.6 + UP * 1.2,
    "E": RIGHT * 3.0 + DOWN * 0.6,
}


def _uf_groups(vertices: list[str], parent: dict[str, str]) -> list[str]:
    def find(node: str) -> str:
        cur = node
        while parent[cur] != cur:
            cur = parent[cur]
        return cur

    groups: dict[str, list[str]] = {}
    for v in vertices:
        root = find(v)
        groups.setdefault(root, []).append(v)
    return ["{" + ",".join(sorted(members)) + "}" for members in groups.values()]


def kruskal_mst(
    vertices: list[str],
    edges: list[tuple[str, str, int]],
) -> tuple[list[tuple[str, str, int]], int, list[dict]]:
    """Compute a Minimum Spanning Tree with Kruskal using Union-Find."""
    parent = {v: v for v in vertices}
    rank = {v: 0 for v in vertices}

    def find(node: str) -> str:
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    def union(a: str, b: str) -> bool:
        ra, rb = find(a), find(b)
        if ra == rb:
            return False
        if rank[ra] < rank[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        if rank[ra] == rank[rb]:
            rank[ra] += 1
        return True

    sorted_edges = sorted(edges, key=lambda item: (item[2], item[0], item[1]))
    mst_edges: list[tuple[str, str, int]] = []
    total_weight = 0
    steps: list[dict] = [
        {
            "edge": None,
            "weight": None,
            "accepted": None,
            "sets": _uf_groups(vertices, parent),
            "mst_edges": [],
            "total_weight": 0,
            "msg": t("mst.kruskal.sorted_edges"),
        }
    ]

    for u, v, w in sorted_edges:
        steps.append(
            {
                "edge": (u, v),
                "weight": w,
                "accepted": None,
                "sets": _uf_groups(vertices, parent),
                "mst_edges": list(mst_edges),
                "total_weight": total_weight,
                "msg": t("mst.kruskal.check_edge", u=u, v=v, w=w),
            }
        )
        accepted = union(u, v)
        if accepted:
            mst_edges.append((u, v, w))
            total_weight += w
            msg = t("mst.kruskal.accept_edge", u=u, v=v, w=w)
        else:
            msg = t("mst.kruskal.reject_cycle", u=u, v=v)

        steps.append(
            {
                "edge": (u, v),
                "weight": w,
                "accepted": accepted,
                "sets": _uf_groups(vertices, parent),
                "mst_edges": list(mst_edges),
                "total_weight": total_weight,
                "msg": msg,
            }
        )
        if len(mst_edges) == len(vertices) - 1:
            break

    return mst_edges, total_weight, steps


def prim_mst(
    adj: dict[str, list[tuple[str, int]]],
    start: str,
) -> tuple[list[tuple[str, str, int]], int, list[dict]]:
    """Compute a Minimum Spanning Tree with Prim using a min-heap frontier."""
    visited: set[str] = {start}
    mst_edges: list[tuple[str, str, int]] = []
    total_weight = 0
    heap: list[tuple[int, str, str]] = [(w, start, nxt) for nxt, w in adj[start]]
    heapq.heapify(heap)

    steps: list[dict] = [
        {
            "node": start,
            "edge": None,
            "weight": 0,
            "visited": set(visited),
            "frontier": [f"{u}-{v}:{w}" for w, u, v in sorted(heap)[:5]],
            "mst_edges": [],
            "total_weight": 0,
            "msg": t("mst.prim.start_node", start=start),
        }
    ]

    while heap and len(visited) < len(adj):
        w, u, v = heapq.heappop(heap)
        if v in visited:
            continue
        visited.add(v)
        mst_edges.append((u, v, w))
        total_weight += w
        for nxt, nw in adj[v]:
            if nxt not in visited:
                heapq.heappush(heap, (nw, v, nxt))
        frontier_preview = [f"{a}-{b}:{c}" for c, a, b in sorted(heap) if b not in visited][:5]
        steps.append(
            {
                "node": v,
                "edge": (u, v),
                "weight": w,
                "visited": set(visited),
                "frontier": frontier_preview,
                "mst_edges": list(mst_edges),
                "total_weight": total_weight,
                "msg": t("mst.prim.pick_edge", u=u, v=v, w=w),
            }
        )

    return mst_edges, total_weight, steps


class _BaseMST(BaseAlgorithmScene):
    SPEED = 1.0

    def setup_graph(self):
        edge_list = [(u, v) for u, v, _ in EDGES_W]
        graph = Graph(
            VERTICES,
            edge_list,
            layout=LAYOUT,
            layout_scale=1.6,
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
            lbl = Text(str(w), font=FONT_MONO, font_size=20, color=YELLOW).set_stroke(BLACK, 3, background=True)
            lbl.move_to(graph.edges[ek].get_center())
            weights.add(lbl)
        return graph, weights


class GrafoKruskal(_BaseMST):
    """Animated Kruskal Minimum Spanning Tree scene with Union-Find panel."""

    def construct(self) -> None:
        legenda = Text(t("mst.kruskal.title"), font=FONT_MONO, font_size=28).to_edge(DOWN)
        self.play(Write(legenda), run_time=self.rt(0.6))

        graph, weights = self.setup_graph()
        self.play(Create(graph), FadeIn(weights), run_time=self.rt(1.0))

        _, total_weight, steps = kruskal_mst(VERTICES, EDGES_W)
        sets_panel = VGroup()

        for st in steps:
            new_msg = Text(st["msg"], font=FONT_MONO, font_size=22, color=YELLOW).to_edge(DOWN)
            self.play(Transform(legenda, new_msg), run_time=self.rt(0.35))

            new_panel = build_state_panel(t("mst.kruskal.panel_sets"), st["sets"], corner=UL, font_size=18)
            if len(sets_panel) == 0:
                sets_panel = new_panel
                self.play(FadeIn(sets_panel), run_time=self.rt(0.3))
            else:
                self.play(Transform(sets_panel, new_panel), run_time=self.rt(0.3))

            edge = st["edge"]
            if edge is not None:
                ek = self.edge_key(graph, *edge)
                if st["accepted"] is None:
                    self.play(graph.edges[ek].animate.set_stroke(YELLOW, width=5), run_time=self.rt(0.3))
                elif st["accepted"]:
                    self.play(
                        graph.edges[ek].animate.set_stroke(GREEN, width=6),
                        graph[edge[0]].animate.set_fill(GREEN_E, opacity=1.0),
                        graph[edge[1]].animate.set_fill(GREEN_E, opacity=1.0),
                        run_time=self.rt(0.4),
                    )
                else:
                    self.play(graph.edges[ek].animate.set_stroke(RED, width=4), run_time=self.rt(0.3))
                    self.play(graph.edges[ek].animate.set_stroke(GRAY_D, width=2), run_time=self.rt(0.2))
            self.wait(self.wt(0.15))

        done = Text(t("mst.kruskal.completed", total=total_weight), font=FONT_MONO, font_size=24, color=GREEN).to_edge(DOWN)
        self.play(Transform(legenda, done), run_time=self.rt(0.5))
        self.wait(self.wt(0.8))
        self.play(FadeOut(graph), FadeOut(weights), FadeOut(sets_panel), FadeOut(legenda), run_time=self.rt(0.6))


class GrafoPrim(_BaseMST):
    """Animated Prim Minimum Spanning Tree scene with live frontier panel."""

    def construct(self) -> None:
        legenda = Text(t("mst.prim.title"), font=FONT_MONO, font_size=28).to_edge(DOWN)
        self.play(Write(legenda), run_time=self.rt(0.6))

        graph, weights = self.setup_graph()
        self.play(Create(graph), FadeIn(weights), run_time=self.rt(1.0))

        _, total_weight, steps = prim_mst(ADJ, "A")
        frontier_panel = VGroup()

        for st in steps:
            new_msg = Text(st["msg"], font=FONT_MONO, font_size=22, color=YELLOW).to_edge(DOWN)
            self.play(Transform(legenda, new_msg), run_time=self.rt(0.35))

            new_panel = build_state_panel(t("mst.prim.panel_frontier"), st["frontier"], corner=UL, font_size=18)
            if len(frontier_panel) == 0:
                frontier_panel = new_panel
                self.play(FadeIn(frontier_panel), run_time=self.rt(0.3))
            else:
                self.play(Transform(frontier_panel, new_panel), run_time=self.rt(0.3))

            edge = st["edge"]
            if edge is None:
                self.play(graph[st["node"]].animate.set_fill(GREEN_E, opacity=1.0), run_time=self.rt(0.35))
            else:
                ek = self.edge_key(graph, *edge)
                self.play(
                    graph.edges[ek].animate.set_stroke(GREEN, width=6),
                    graph[st["node"]].animate.set_fill(GREEN_E, opacity=1.0),
                    run_time=self.rt(0.45),
                )
            self.wait(self.wt(0.15))

        done = Text(t("mst.prim.completed", total=total_weight), font=FONT_MONO, font_size=24, color=GREEN).to_edge(DOWN)
        self.play(Transform(legenda, done), run_time=self.rt(0.5))
        self.wait(self.wt(0.8))
        self.play(FadeOut(graph), FadeOut(weights), FadeOut(frontier_panel), FadeOut(legenda), run_time=self.rt(0.6))
