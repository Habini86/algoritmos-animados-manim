from manim import *
from dsa_manim.theme import FONT_MONO
import numpy as np


class ListaSimplesPercurso(Scene):
    def construct(self):
        valores = [1, 3, 5, 7]

        node_w, node_h = 1.1, 0.7
        dx = 1.6

        n = len(valores)
        start_x = -((n - 1) * dx) / 2
        centers = [np.array([start_x + i * dx, 0.0, 0.0]) for i in range(n)]

        nos = VGroup(
            *[Rectangle(width=node_w, height=node_h).set_stroke(WHITE, width=2).move_to(centers[i]) for i in range(n)]
        )
        textos = VGroup(
            *[Text(str(v), font=FONT_MONO).scale(0.5).move_to(centers[i]) for i, v in enumerate(valores)]
        )

        def seta_linear(i, j, color=GRAY):
            a = nos[i].get_edge_center(RIGHT)
            b = nos[j].get_edge_center(LEFT)
            return Arrow(a, b, buff=0.08, stroke_width=2.5, color=color)

        arestas = VGroup(*[seta_linear(i, i + 1) for i in range(n - 1)])

        # Índices
        indices = VGroup(
            *[Text(str(i), font=FONT_MONO).scale(0.35).next_to(nos[i], DOWN, buff=0.2) for i in range(n)]
        )

        base_group = VGroup(nos, textos, indices, arestas)

        # Head
        head_arrow = Arrow(ORIGIN, DOWN * 0.5, buff=0, color=YELLOW, stroke_width=3).next_to(nos[0], UP, buff=0.05)
        head_label = Text("head", font=FONT_MONO, font_size=16, color=YELLOW).next_to(head_arrow, UP, buff=0.12)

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
