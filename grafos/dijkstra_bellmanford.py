from manim import *
from dsa_manim.theme import FONT_MONO
import heapq

# Grafo ponderado usado nos dois algoritmos (5 vertices para simplificar)
VERTICES = ["A", "B", "C", "D", "E"]
EDGES_W = [
    ("A", "B", 4),
    ("A", "C", 3),
    ("B", "C", 5),
    ("B", "D", 2),
    ("C", "D", 1),
    ("C", "E", 3),
    ("D", "E", 4),
]
ADJ = {v: [] for v in VERTICES}
for u, v, w in EDGES_W:
    ADJ[u].append((v, w))
    ADJ[v].append((u, w))  # grafo nao direcionado aqui

LAYOUT = {
    "A": LEFT * 3.5 + UP * 1.5,
    "B": LEFT * 1.5 + UP * 2.2,
    "C": LEFT * 1.5 + DOWN * 0.6,
    "D": RIGHT * 1.8 + UP * 0.6,
    "E": RIGHT * 3.2 + DOWN * 0.8,
}


def dijkstra(adj, start):
    dist = {v: float("inf") for v in adj}
    dist[start] = 0
    pred = {v: None for v in adj}
    visited = set()
    heap = [(0, start)]
    steps = [{
        "msg": f"Inicia em {start} com dist=0",
        "dist": dist.copy(),
        "pred": pred.copy(),
        "visited": visited.copy(),
        "edge": None,
        "improved": False,
        "heap": list(heap),
        "relax": None,
        "highlight": set(),
    }]
    while heap:
        du, u = heapq.heappop(heap)
        if du != dist[u]:
            continue
        visited.add(u)
        steps.append({
            "msg": f"Retira {u} da fila (dist={du})",
            "dist": dist.copy(),
            "pred": pred.copy(),
            "visited": visited.copy(),
            "edge": None,
            "improved": False,
            "heap": list(heap),
            "relax": None,
            "highlight": set(),
        })
        for v, w in adj[u]:
            old = dist[v]
            new_d = du + w
            improved = new_d < old
            if improved:
                dist[v] = new_d
                pred[v] = u
                heapq.heappush(heap, (new_d, v))
            steps.append({
                "msg": f"Tenta relaxar {u}-{v} (w={w})" + (" melhora" if improved else " nao melhora"),
                "dist": dist.copy(),
                "pred": pred.copy(),
                "visited": visited.copy(),
                "edge": (u, v),
                "improved": improved,
                "heap": list(heap),
                "relax": {"v": v, "old": old, "new": new_d, "improved": improved},
                "highlight": {v} if improved else set(),
            })
    return steps


def bellman_ford(adj, edges, start):
    dist = {v: float("inf") for v in adj}
    dist[start] = 0
    pred = {v: None for v in adj}
    steps = [{
        "msg": f"Inicia em {start} com dist=0",
        "dist": dist.copy(),
        "pred": pred.copy(),
        "visited": set(),
        "edge": None,
        "improved": False,
        "relax": None,
        "highlight": set(),
    }]
    n = len(adj)
    for i in range(n - 1):
        changed = False
        for u, v, w in edges:
            old_v = dist[v]
            old_u = dist[u]
            improved = False
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                pred[v] = u
                changed = True
                improved = True
                steps.append({
                    "msg": f"Iter {i+1}: relaxa {u}-{v} (w={w}) melhora",
                    "dist": dist.copy(),
                    "pred": pred.copy(),
                    "visited": set(),
                    "edge": (u, v),
                    "improved": True,
                    "relax": {"v": v, "old": old_v, "new": dist[v], "improved": True},
                    "highlight": {v},
                })
            elif dist[v] + w < dist[u]:
                dist[u] = dist[v] + w
                pred[u] = v
                changed = True
                improved = True
                steps.append({
                    "msg": f"Iter {i+1}: relaxa {v}-{u} (w={w}) melhora",
                    "dist": dist.copy(),
                    "pred": pred.copy(),
                    "visited": set(),
                    "edge": (v, u),
                    "improved": True,
                    "relax": {"v": u, "old": old_u, "new": dist[u], "improved": True},
                    "highlight": {u},
                })
            if not improved:
                steps.append({
                    "msg": f"Iter {i+1}: verifica {u}-{v} (w={w}) sem melhora",
                    "dist": dist.copy(),
                    "pred": pred.copy(),
                    "visited": set(),
                    "edge": (u, v),
                    "improved": False,
                    "relax": {"v": v, "old": old_v, "new": old_v, "improved": False},
                    "highlight": set(),
                })
        if not changed:
            steps.append({
                "msg": f"Iter {i+1}: nenhuma melhora, encerra cedo",
                "dist": dist.copy(),
                "pred": pred.copy(),
                "visited": set(),
                "edge": None,
                "improved": False,
                "relax": None,
                "highlight": set(),
            })
            break
    return steps


class _BaseWeighted(Scene):
    SPEED = 1.6
    TITULO = "Grafo ponderado"
    COR_IMPROVE = GREEN
    COR_EDGE_DEFAULT = GRAY_A
    COR_NODE = "#2c82f8"

    def rt(self, t):
        return t * self.SPEED

    def setup_graph(self):
        edge_list = [(u, v) for u, v, _ in EDGES_W]
        g = Graph(
            VERTICES,
            edge_list,
            layout=LAYOUT,
            layout_scale=1.8,
            vertex_config={
                "radius": 0.32,
                "fill_color": GRAY,
                "fill_opacity": 1.0,
                "stroke_color": WHITE,
                "stroke_width": 2,
            },
            edge_config={"stroke_color": self.COR_EDGE_DEFAULT, "stroke_width": 3},
            labels={v: Text(v, font=FONT_MONO, font_size=26, color=WHITE).set_stroke(BLACK, 6, background=True) for v in VERTICES},
        )
        weight_labels = VGroup()
        for u, v, w in EDGES_W:
            ek = self.edge_key(g, u, v)
            pos = g.edges[ek].get_center()
            lbl = Text(str(w), font=FONT_MONO, font_size=22, color=YELLOW).set_stroke(BLACK, 3, background=True)
            lbl.move_to(pos)
            weight_labels.add(lbl)
        return g, weight_labels

    def edge_key(self, g, u, v):
        return (u, v) if (u, v) in g.edges else (v, u)

    def table_panel(self, dist, pred, visited, highlight=None):
        highlight = highlight or set()
        row_vertices = [Text("Vertice", font=FONT_MONO, font_size=22, color=WHITE).set_stroke(BLACK, 2, background=True)]
        row_dist = [Text("Distancia", font=FONT_MONO, font_size=22, color=WHITE).set_stroke(BLACK, 2, background=True)]
        row_pred = [Text("Predecessor", font=FONT_MONO, font_size=22, color=WHITE).set_stroke(BLACK, 2, background=True)]

        for v in VERTICES:
            visited_txt = "*" if v in visited else ""
            color_v = RED if v in visited else WHITE
            row_vertices.append(Text(f"{v}{visited_txt}", font=FONT_MONO, font_size=22, color=color_v).set_stroke(BLACK, 2, background=True))

            val = dist[v]
            txt_val = "inf" if val == float("inf") else str(val)
            row_dist.append(Text(txt_val, font=FONT_MONO, font_size=22, color=WHITE).set_stroke(BLACK, 2, background=True))

            pv = pred.get(v)
            txt_p = "-" if pv is None else pv
            row_pred.append(Text(txt_p, font=FONT_MONO, font_size=22, color=WHITE).set_stroke(BLACK, 2, background=True))

        data = [row_vertices, row_dist, row_pred]
        table = MobjectTable(
            data,
            include_outer_lines=True,
            h_buff=0.6,
            v_buff=0.35,
            line_config={"stroke_color": WHITE, "stroke_width": 2},
        ).scale(0.9)
        table.to_corner(DR).shift(UP * 0.6 + LEFT * 0.3)

        highlights = VGroup()
        for node in highlight:
            if node in VERTICES:
                idx = VERTICES.index(node) + 2  # +1 for table index starting at 1, +1 for label col
                cell_dist = table.get_cell((2, idx))
                cell_pred = table.get_cell((3, idx))
                highlights.add(SurroundingRectangle(cell_dist, color=YELLOW, buff=0.05, stroke_width=4))
                highlights.add(SurroundingRectangle(cell_pred, color=YELLOW, buff=0.05, stroke_width=4))
        return table, highlights


class GrafoDijkstra(_BaseWeighted):
    TITULO = "Dijkstra"

    def construct(self):
        legenda = Text(f"Dijkstra (origem A)", font=FONT_MONO, font_size=28).to_edge(DOWN)
        self.play(Write(legenda), run_time=self.rt(0.8))

        g, weights = self.setup_graph()
        self.play(Create(g), run_time=self.rt(1.6))
        self.play(FadeIn(weights), run_time=self.rt(0.4))
        self.wait(self.rt(0.2))

        steps = dijkstra(ADJ, "A")
        panel, panel_hl = self.table_panel({v: float("inf") for v in VERTICES}, {v: None for v in VERTICES}, set())
        self.play(FadeIn(panel), run_time=self.rt(0.4))

        queue_panel = VGroup()

        def build_queue_panel(heap_state):
            title = Text("Fila (min-heap)", font=FONT_MONO, font_size=22, color=WHITE).set_stroke(BLACK, 3, background=True)
            boxes = VGroup()
            for dist_v, node in sorted(heap_state):
                rect = RoundedRectangle(corner_radius=0.08, width=0.9, height=0.55, fill_opacity=0.9, fill_color=GRAY, stroke_color=WHITE, stroke_width=2)
                txt = Text(f"{node}:{dist_v}", font=FONT_MONO, font_size=20, color=BLACK).set_stroke(WHITE, 2, background=True)
                txt.move_to(rect.get_center())
                boxes.add(VGroup(rect, txt))
            if len(boxes) > 0:
                boxes.arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            panel_q = VGroup(title, boxes).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            panel_q.to_corner(DL).shift(UP * 0.6 + RIGHT * 0.5)
            return panel_q

        def update_queue_panel(heap_state):
            nonlocal queue_panel
            new_panel = build_queue_panel(heap_state)
            if len(queue_panel) == 0:
                queue_panel = new_panel
                self.play(FadeIn(queue_panel), run_time=self.rt(0.4))
            else:
                self.play(Transform(queue_panel, new_panel), run_time=self.rt(0.4))

        highlights = VGroup()

        for st in steps:
            msg = Text(st["msg"], font=FONT_MONO, font_size=22, color=YELLOW).to_edge(DOWN)
            self.play(Transform(legenda, msg), run_time=self.rt(0.5))
            new_panel, new_hl = self.table_panel(st["dist"], st["pred"], st["visited"], st.get("highlight"))
            self.play(Transform(panel, new_panel), run_time=self.rt(0.5))
            self.play(FadeOut(highlights), run_time=self.rt(0.2))
            highlights = new_hl
            if len(highlights) > 0:
                self.play(FadeIn(highlights), run_time=self.rt(0.3))
            update_queue_panel(st.get("heap", []))

            edge = st["edge"]
            if edge:
                ek = self.edge_key(g, *edge)
                # destaque de tentativa de relaxamento
                self.play(g.edges[ek].animate.set_stroke(YELLOW, width=5), run_time=self.rt(0.35))
                relax = st.get("relax")
                if relax and relax["improved"]:
                    self.play(g.edges[ek].animate.set_stroke(self.COR_IMPROVE, width=6), run_time=self.rt(0.35))
                    info = Text(f"{relax['old']} -> {relax['new']}", font=FONT_MONO, font_size=20, color=GREEN).set_stroke(BLACK, 2, background=True)
                    info.next_to(g[relax["v"]], UP, buff=0.18)
                    self.play(FadeIn(info), run_time=self.rt(0.25))
                    self.play(g[relax["v"]].animate.set_fill(self.COR_NODE, opacity=1), run_time=self.rt(0.35))
                    self.play(FadeOut(info), run_time=self.rt(0.25))
                else:
                    self.play(g.edges[ek].animate.set_stroke(self.COR_EDGE_DEFAULT, width=3), run_time=self.rt(0.3))
            self.wait(self.rt(0.05))

        fim = Text("Dijkstra concluído", font=FONT_MONO, font_size=26, color=GREEN).to_edge(DOWN)
        self.play(Transform(legenda, fim), run_time=self.rt(0.6))
        self.wait(self.rt(0.8))
        self.play(FadeOut(g), FadeOut(weights), FadeOut(panel), FadeOut(highlights), FadeOut(queue_panel), FadeOut(legenda), run_time=self.rt(0.8))


class GrafoBellmanFord(_BaseWeighted):
    TITULO = "Bellman-Ford"

    def construct(self):
        legenda = Text(f"Bellman-Ford (origem A)", font=FONT_MONO, font_size=28).to_edge(DOWN)
        self.play(Write(legenda), run_time=self.rt(0.8))

        g, weights = self.setup_graph()
        self.play(Create(g), run_time=self.rt(1.6))
        self.play(FadeIn(weights), run_time=self.rt(0.4))
        self.wait(self.rt(0.2))

        steps = bellman_ford(ADJ, EDGES_W, "A")
        panel, panel_hl = self.table_panel({v: float("inf") for v in VERTICES}, {v: None for v in VERTICES}, set())
        self.play(FadeIn(panel), run_time=self.rt(0.4))

        highlights = VGroup()

        for st in steps:
            msg = Text(st["msg"], font=FONT_MONO, font_size=22, color=YELLOW).to_edge(DOWN)
            self.play(Transform(legenda, msg), run_time=self.rt(0.5))
            new_panel, new_hl = self.table_panel(st["dist"], st["pred"], st["visited"], st.get("highlight"))
            self.play(Transform(panel, new_panel), run_time=self.rt(0.5))
            self.play(FadeOut(highlights), run_time=self.rt(0.2))
            highlights = new_hl
            if len(highlights) > 0:
                self.play(FadeIn(highlights), run_time=self.rt(0.3))

            edge = st["edge"]
            if edge:
                ek = self.edge_key(g, *edge)
                self.play(g.edges[ek].animate.set_stroke(YELLOW, width=5), run_time=self.rt(0.35))
                relax = st.get("relax")
                if relax and relax["improved"]:
                    self.play(g.edges[ek].animate.set_stroke(self.COR_IMPROVE, width=6), run_time=self.rt(0.35))
                    info = Text(f"{relax['old']} -> {relax['new']}", font=FONT_MONO, font_size=20, color=GREEN).set_stroke(BLACK, 2, background=True)
                    info.next_to(g[relax["v"]], UP, buff=0.18)
                    self.play(FadeIn(info), run_time=self.rt(0.25))
                    self.play(g[relax["v"]].animate.set_fill(self.COR_NODE, opacity=1), run_time=self.rt(0.35))
                    self.play(FadeOut(info), run_time=self.rt(0.25))
                else:
                    self.play(g.edges[ek].animate.set_stroke(self.COR_EDGE_DEFAULT, width=3), run_time=self.rt(0.3))
            self.wait(self.rt(0.05))

        fim = Text("Bellman-Ford concluído", font=FONT_MONO, font_size=26, color=GREEN).to_edge(DOWN)
        self.play(Transform(legenda, fim), run_time=self.rt(0.6))
        self.wait(self.rt(0.8))
        self.play(FadeOut(g), FadeOut(weights), FadeOut(panel), FadeOut(legenda), run_time=self.rt(0.8))
