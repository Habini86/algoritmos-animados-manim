from manim import *
from dsa_manim.theme import FONT_MONO
from collections import deque


def bfs(adj, start):
    """
    Retorna (ordem_visitada, passos)
    passos: lista de dicts com action (enqueue/dequeue), node, from (opcional) e foto da fila
    """
    visitados = []
    fila = deque([start])
    visto = {start}
    passos = [
        {"action": "enqueue", "node": start, "from": None, "queue": list(fila), "msg": f"Começa em {start}, enfileira."}
    ]
    while fila:
        u = fila.popleft()
        visitados.append(u)
        passos.append({"action": "dequeue", "node": u, "from": None, "queue": list(fila), "msg": f"Remove {u} da fila e visita."})
        for v in adj[u]:
            if v not in visto:
                visto.add(v)
                fila.append(v)
                passos.append(
                    {
                        "action": "enqueue",
                        "node": v,
                        "from": u,
                        "queue": list(fila),
                        "msg": f"Descobre {v} a partir de {u} e enfileira.",
                    }
                )
    return visitados, passos


def dfs(adj, start):
    """
    DFS iterativa (pilha) no estilo do passo-a-passo explicado:
    - visita quando desempilha (pop)
    - se já foi visitado, ignora
    - empilha vizinhos em ordem reversa para manter ordem de visita previsível
    Retorna (ordem_visitada, passos)
    """
    visitados = []
    pilha = [start]
    vistos = set()          # marca SOMENTE quando visitar (no pop)
    descobertos = {start}   # evita empilhar duplicados

    passos = [
        {"action": "push", "node": start, "from": None, "stack": list(pilha), "msg": f"Começa em {start}, empilha."}
    ]

    while pilha:
        u = pilha.pop()
        passos.append({
            "action": "pop",
            "node": u,
            "from": None,
            "stack": list(pilha),
            "msg": f"Desempilha {u}."
        })

        # Se já visitou esse nó (pode ter sido empilhado mais de uma vez), ignora
        if u in vistos:
            passos.append({
                "action": "skip",
                "node": u,
                "from": None,
                "stack": list(pilha),
                "msg": f"{u} já foi visitado, ignora."
            })
            continue

        # Visita agora
        vistos.add(u)
        visitados.append(u)
        passos.append({
            "action": "visit",
            "node": u,
            "from": None,
            "stack": list(pilha),
            "msg": f"Visita {u}."
        })

        # Empilha vizinhos em ordem reversa para manter a ordem de visita desejada
        for v in reversed(adj[u]):
            if v in vistos or v in descobertos:
                continue
            descobertos.add(v)
            pilha.append(v)
            passos.append({
                "action": "push",
                "node": v,
                "from": u,
                "stack": list(pilha),
                "msg": f"Descobre {v} a partir de {u} e empilha."
            })

    return visitados, passos


VERTICES = ["A", "B", "C", "D", "E", "F", "G", "H"]
ADJ = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F", "G"],
    "D": ["B"],
    "E": ["B", "H"],
    "F": ["C"],
    "G": ["C", "H"],
    "H": ["E", "G"],
}
EDGES = [
    ("A", "B"),
    ("A", "C"),
    ("B", "D"),
    ("B", "E"),
    ("C", "F"),
    ("C", "G"),
    ("E", "H"),
    ("G", "H"),
]
LAYOUT = {
    "A": LEFT * 3 + UP * 1.5,
    "B": LEFT * 4 + UP * 0,
    "C": LEFT * 2 + DOWN * 0.5,
    "D": LEFT * 5 + DOWN * 1.5,
    "E": LEFT * 3 + DOWN * 1.8,
    "F": LEFT * 1 + DOWN * 1.8,
    "G": RIGHT * 0 + UP * 0.4,
    "H": RIGHT * 1.6 + DOWN * 1.0,
}


class _BaseGrafo(Scene):
    SPEED = 1.8  # animação mais lenta para acompanhar
    TITULO = "Grafo"
    COR_NO = BLUE_E
    COR_ARESTA = BLUE_B

    def setup_graph(self):
        label_dict = {v: Text(v, font=FONT_MONO, font_size=26, color=WHITE).set_stroke(BLACK, 6, background=True) for v in VERTICES}

        g = Graph(
            VERTICES,
            EDGES,
            layout=LAYOUT,
            layout_scale=1.8,
            vertex_config={
                "radius": 0.30,
                "fill_color": GRAY,
                "fill_opacity": 1.0,  # opaco para nao aparecer aresta por baixo
                "stroke_color": WHITE,
                "stroke_width": 2,
            },
            edge_config={"stroke_color": GRAY_A, "stroke_width": 3},
            labels=label_dict,
        )
        return g

    def edge_key(self, g, u, v):
        return (u, v) if (u, v) in g.edges else (v, u)

    def reset_colors(self, g):
        for v in VERTICES:
            g[v].set_fill(GRAY, opacity=1.0)
        for e in EDGES:
            g.edges[self.edge_key(g, *e)].set_stroke(GRAY_A, width=3)

    def rt(self, t):
        return t * self.SPEED


class GrafoBFS(_BaseGrafo):
    TITULO = "Grafo: BFS (Busca em Largura)"
    COR_NO = "#2c82f8"  # azul mais claro para melhor contraste com letras
    COR_ARESTA = BLUE_B

    def construct(self):
        legenda = Text(self.TITULO, font=FONT_MONO, font_size=28).to_edge(DOWN)
        self.play(Write(legenda), run_time=self.rt(0.8))

        g = self.setup_graph()
        self.play(Create(g), run_time=self.rt(1.6))
        self.wait(self.rt(0.25))

        ordem, passos = bfs(ADJ, "A")
        self.reset_colors(g)

        queue_panel = VGroup()
        visited_panel = VGroup()

        def build_queue_panel(state):
            title = Text("Fila", font=FONT_MONO, font_size=24, color=WHITE).set_stroke(BLACK, 3, background=True)
            boxes = VGroup()
            for val in state:
                rect = RoundedRectangle(corner_radius=0.08, width=0.55, height=0.55, fill_opacity=0.9, fill_color=GRAY, stroke_color=WHITE, stroke_width=2)
                txt = Text(val, font=FONT_MONO, font_size=22, color=BLACK).set_stroke(WHITE, 2, background=True)
                txt.move_to(rect.get_center())
                box = VGroup(rect, txt)
                boxes.add(box)
            if len(boxes) > 0:
                boxes.arrange(RIGHT, buff=0.12)
            panel = VGroup(title, boxes).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            panel.to_corner(DL).shift(UP * 0.6 + RIGHT * 0.4)
            return panel

        def update_queue_panel(state):
            nonlocal queue_panel
            new_panel = build_queue_panel(state)
            if len(queue_panel) == 0:
                queue_panel = new_panel
                self.play(FadeIn(queue_panel), run_time=self.rt(0.4))
            else:
                self.play(Transform(queue_panel, new_panel), run_time=self.rt(0.4))

        def build_visited_panel(order):
            title = Text("Visitados", font=FONT_MONO, font_size=24, color=WHITE).set_stroke(BLACK, 3, background=True)
            items = VGroup()
            for val in order:
                dot = Circle(radius=0.12, fill_opacity=1, fill_color=GREEN, stroke_width=0)
                txt = Text(val, font=FONT_MONO, font_size=22, color=WHITE).set_stroke(BLACK, 2, background=True)
                item = VGroup(dot, txt).arrange(RIGHT, buff=0.12)
                items.add(item)
            if len(items) > 0:
                items.arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            panel = VGroup(title, items).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            panel.to_corner(DR).shift(UP * 0.6 + LEFT * 0.4)
            return panel

        visited_order = []

        def update_visited_panel():
            nonlocal visited_panel
            new_panel = build_visited_panel(visited_order)
            if len(visited_panel) == 0:
                visited_panel = new_panel
                self.play(FadeIn(visited_panel), run_time=self.rt(0.4))
            else:
                self.play(Transform(visited_panel, new_panel), run_time=self.rt(0.4))

        for step in passos:
            msg = step["msg"]
            self.play(
                Transform(legenda, Text(msg, font=FONT_MONO, font_size=24, color=YELLOW).to_edge(DOWN)),
                run_time=self.rt(0.6),
            )
            update_queue_panel(step["queue"])

            if step["action"] == "dequeue":
                u = step["node"]
                visited_order.append(u)
                self.play(g[u].animate.set_fill(self.COR_NO, opacity=1), run_time=self.rt(0.6))
                update_visited_panel()
            elif step["action"] == "enqueue" and step["from"]:
                u = step["from"]
                v = step["node"]
                ek = self.edge_key(g, u, v)
                if ek in g.edges:
                    self.play(g.edges[ek].animate.set_stroke(YELLOW, width=5), run_time=self.rt(0.5))
                # pequeno flash no nó descoberto
                self.play(g[v].animate.set_fill(self.COR_NO, opacity=0.6), run_time=self.rt(0.4))
            self.wait(self.rt(0.1))

        fim = Text("BFS concluida", font=FONT_MONO, font_size=26, color=GREEN).to_edge(DOWN)
        self.play(Transform(legenda, fim), run_time=self.rt(0.6))
        self.wait(self.rt(1.0))
        self.play(FadeOut(g), FadeOut(legenda), FadeOut(queue_panel), FadeOut(visited_panel), run_time=self.rt(0.8))


class GrafoDFS(_BaseGrafo):
    TITULO = "Grafo: DFS (Busca em Profundidade)"
    COR_NO = ORANGE
    COR_ARESTA = YELLOW  # manter arestas percorridas em amarelo

    def construct(self):
        legenda = Text(self.TITULO, font=FONT_MONO, font_size=28).to_edge(DOWN)
        self.play(Write(legenda), run_time=self.rt(0.8))

        g = self.setup_graph()
        self.play(Create(g), run_time=self.rt(1.6))
        self.wait(self.rt(0.25))

        ordem, passos = dfs(ADJ, "A")
        self.reset_colors(g)

        stack_panel = VGroup()
        visited_panel = VGroup()

        def build_stack_panel(state):
            title = Text("Pilha", font=FONT_MONO, font_size=24, color=WHITE).set_stroke(BLACK, 3, background=True)
            boxes = VGroup()
            # topo da pilha é o fim da lista; desenhamos de baixo para cima
            for val in state:
                rect = RoundedRectangle(corner_radius=0.08, width=0.55, height=0.55, fill_opacity=0.9, fill_color=GRAY, stroke_color=WHITE, stroke_width=2)
                txt = Text(val, font=FONT_MONO, font_size=22, color=BLACK).set_stroke(WHITE, 2, background=True)
                txt.move_to(rect.get_center())
                box = VGroup(rect, txt)
                boxes.add(box)
            if len(boxes) > 0:
                boxes.arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            panel = VGroup(title, boxes).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            panel.to_corner(DL).shift(UP * 0.6 + RIGHT * 0.4)
            return panel

        def update_stack_panel(state):
            nonlocal stack_panel
            new_panel = build_stack_panel(state)
            if len(stack_panel) == 0:
                stack_panel = new_panel
                self.play(FadeIn(stack_panel), run_time=self.rt(0.4))
            else:
                self.play(Transform(stack_panel, new_panel), run_time=self.rt(0.4))

        def build_visited_panel(order):
            title = Text("Visitados", font=FONT_MONO, font_size=24, color=WHITE).set_stroke(BLACK, 3, background=True)
            items = VGroup()
            for val in order:
                dot = Circle(radius=0.12, fill_opacity=1, fill_color=GREEN, stroke_width=0)
                txt = Text(val, font=FONT_MONO, font_size=22, color=WHITE).set_stroke(BLACK, 2, background=True)
                item = VGroup(dot, txt).arrange(RIGHT, buff=0.12)
                items.add(item)
            if len(items) > 0:
                items.arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            panel = VGroup(title, items).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            panel.to_corner(DR).shift(UP * 0.6 + LEFT * 0.4)
            return panel

        visited_order = []

        def update_visited_panel():
            nonlocal visited_panel
            new_panel = build_visited_panel(visited_order)
            if len(visited_panel) == 0:
                visited_panel = new_panel
                self.play(FadeIn(visited_panel), run_time=self.rt(0.4))
            else:
                self.play(Transform(visited_panel, new_panel), run_time=self.rt(0.4))

        for step in passos:
            msg = step["msg"]
            self.play(
                Transform(legenda, Text(msg, font=FONT_MONO, font_size=24, color=YELLOW).to_edge(DOWN)),
                run_time=self.rt(0.6),
            )
            update_stack_panel(step["stack"])

            if step["action"] == "visit":
                u = step["node"]
                visited_order.append(u)
                self.play(g[u].animate.set_fill(self.COR_NO, opacity=1), run_time=self.rt(0.6))

                if len(visited_order) > 1:
                    prev = visited_order[-2]
                    ek = self.edge_key(g, prev, u)
                    if ek in g.edges:
                        self.play(g.edges[ek].animate.set_stroke(self.COR_ARESTA, width=5), run_time=self.rt(0.5))

                update_visited_panel()

            elif step["action"] == "push" and step["from"]:
                u = step["from"]
                v = step["node"]
                ek = self.edge_key(g, u, v)
                if ek in g.edges:
                    self.play(g.edges[ek].animate.set_stroke(YELLOW, width=5), run_time=self.rt(0.5))
                self.play(g[v].animate.set_fill(self.COR_NO, opacity=0.6), run_time=self.rt(0.4))


        fim = Text("DFS concluida", font=FONT_MONO, font_size=26, color=GREEN).to_edge(DOWN)
        self.play(Transform(legenda, fim), run_time=self.rt(0.6))
        self.wait(self.rt(1.0))
        self.play(FadeOut(g), FadeOut(legenda), FadeOut(stack_panel), FadeOut(visited_panel), run_time=self.rt(0.8))
