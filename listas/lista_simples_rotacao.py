from manim import *
from dsa_manim.theme import FONT_MONO
import numpy as np


class ListaSimplesRotacao(Scene):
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

        indices = VGroup(
            *[Text(str(i), font=FONT_MONO).scale(0.35).next_to(nos[i], DOWN, buff=0.2) for i in range(n)]
        )

        base_group = VGroup(nos, textos, indices, arestas)

        head_arrow = Arrow(ORIGIN, DOWN * 0.5, buff=0, color=YELLOW, stroke_width=3).next_to(nos[0], UP, buff=0.05)
        head_label = Text("head", font=FONT_MONO, font_size=16, color=YELLOW).next_to(head_arrow, UP, buff=0.12)

        legenda = Text("Rotacao (lista simples)", font=FONT_MONO, font_size=24)
        legenda.next_to(base_group, DOWN, buff=0.6)

        # Apresentação
        self.play(Create(nos), Write(textos))
        self.play(Create(arestas))
        self.play(Write(indices))
        self.play(FadeIn(head_arrow), Write(head_label))
        self.play(Write(legenda))

        # Rotação por 1: move o primeiro nó para o fim
        leg_r1 = Text("Rotacionar 1: primeiro vai ao fim", font=FONT_MONO, font_size=22, color=YELLOW)
        leg_r1.next_to(base_group, DOWN, buff=0.6)
        self.play(Transform(legenda, leg_r1))

        # Guardar referências
        primeiro_no = nos[0]
        primeiro_tx = textos[0]

        # Apagar setas para reconstruir
        self.play(*[FadeOut(a) for a in arestas], run_time=0.3)

        # Deslocar os nós 1..n-1 para a esquerda
        shifts = []
        for i in range(1, n):
            shifts.append(nos[i].animate.shift(LEFT * dx))
            shifts.append(textos[i].animate.shift(LEFT * dx))
        self.play(*shifts, run_time=0.6)

        # Mover o primeiro para o fim
        destino = nos[-1].get_center() + RIGHT * dx
        self.play(
            primeiro_no.animate.move_to(destino),
            primeiro_tx.animate.move_to(destino),
            head_arrow.animate.next_to(primeiro_no, UP, buff=0.05),
            head_label.animate.next_to(head_arrow, UP, buff=0.12),
            run_time=0.6,
        )

        # Reordena grupos
        nova_ordem_nos = list(nos.submobjects[1:]) + [primeiro_no]
        nova_ordem_tx = list(textos.submobjects[1:]) + [primeiro_tx]
        nos = VGroup(*nova_ordem_nos)
        textos = VGroup(*nova_ordem_tx)

        # Recria setas e atualiza índices
        arestas = VGroup(*[seta_linear(i, i + 1) for i in range(n - 1)])
        self.play(*[Create(a) for a in arestas], run_time=0.5)
        indices = VGroup(
            *[Text(str(i), font=FONT_MONO).scale(0.35).next_to(nos[i], DOWN, buff=0.2) for i in range(n)]
        )
        self.play(Write(indices), run_time=0.3)

        # Atualiza head
        self.play(head_arrow.animate.next_to(nos[0], UP, buff=0.05), head_label.animate.next_to(head_arrow, UP, buff=0.12))
        self.play(Indicate(nos[0], color=YELLOW), run_time=0.4)

        fim = Text("Rotacao concluida", font=FONT_MONO, font_size=24, color=GREEN)
        fim.next_to(VGroup(nos, textos, indices, arestas), DOWN, buff=0.6)
        self.play(Transform(legenda, fim))
        self.wait(0.6)

        self.play(FadeOut(VGroup(nos, textos, indices, arestas, head_arrow, head_label, legenda)))
