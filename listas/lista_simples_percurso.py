from manim import *
from dsa_manim.components.array_view import build_linear_nodes, build_pointer_indicator, linear_node_arrow
from dsa_manim.theme import FONT_MONO


class ListaSimplesPercurso(Scene):
    def construct(self):
        valores = [1, 3, 5, 7]
        node_w, node_h = 1.1, 0.7
        dx = 1.6
        n = len(valores)

        _, nos, textos, indices = build_linear_nodes(valores, node_w=node_w, node_h=node_h, dx=dx)
        arestas = VGroup(*[linear_node_arrow(nos, i, i + 1) for i in range(n - 1)])
        base_group = VGroup(nos, textos, indices, arestas)
        head_arrow, head_label = build_pointer_indicator(nos[0], label_text="head")

        # Legenda
        legenda = Text("Percurso (lista simples)", font=FONT_MONO, font_size=24)
        legenda.next_to(base_group, DOWN, buff=0.6)

        # Apresentação
        self.play(Create(nos), Write(textos))
        self.play(Create(arestas))
        self.play(Write(indices))
        self.play(FadeIn(head_arrow), Write(head_label))
        # Cursor de percurso (mantém head fixo no início)
        cursor = Dot(color=ORANGE, radius=0.06).move_to(nos[0].get_top() + UP * 0.15)
        self.play(FadeIn(cursor), run_time=0.2)
        self.play(Write(legenda))
        self.wait(0.3)

        # Percurso head -> tail
        for i, v in enumerate(valores):
            leg = Text(f"Visitando valor {v} (indice {i})", font=FONT_MONO, font_size=22)
            leg.next_to(base_group, DOWN, buff=0.6)
            self.play(Transform(legenda, leg))
            destaque = nos[i].copy().set_fill(YELLOW, opacity=0.35)
            self.play(FadeIn(destaque), run_time=0.18)
            self.play(cursor.animate.move_to(nos[i].get_top() + UP * 0.15), run_time=0.28)
            self.play(FadeOut(destaque), run_time=0.18)

        fim = Text("Fim da lista", font=FONT_MONO, font_size=22, color=YELLOW)
        fim.next_to(base_group, DOWN, buff=0.6)
        self.play(Transform(legenda, fim))
        self.wait(0.6)

        self.play(FadeOut(base_group), FadeOut(head_arrow), FadeOut(head_label), FadeOut(cursor), FadeOut(legenda))
