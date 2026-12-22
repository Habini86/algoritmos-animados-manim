from manim import *
from dsa_manim.theme import FONT_MONO
import numpy as np


class ListaCircularRotacao(Scene):
    def construct(self):
        # Dados iniciais
        elementos = [1, 3, 5, 7]

        # Layout circular
        R = 2.1
        node_r = 0.35
        angle0 = PI / 2
        n = len(elementos)

        angles = [angle0 - i * TAU / n for i in range(n)]
        centers = [np.array([R * np.cos(a), R * np.sin(a), 0.0]) for a in angles]

        # Nós (círculos) e textos
        nos = VGroup(
            *[Circle(radius=node_r).set_stroke(WHITE, width=2).move_to(centers[i]) for i in range(n)]
        )
        textos = VGroup(
            *[Text(str(v), font=FONT_MONO).scale(0.5).move_to(centers[i]) for i, v in enumerate(elementos)]
        )

        # Arestas formando o ciclo (i -> i+1, último -> primeiro)
        def seta_entre(i, j, color=GRAY):
            a = nos[i].get_center()
            b = nos[j].get_center()
            return Arrow(a, b, buff=node_r, stroke_width=2.5, color=color)

        arestas = VGroup(*[seta_entre(i, (i + 1) % n) for i in range(n)])

        # Head fixo no topo; a lista gira por baixo
        top_to = np.array([0, R + node_r + 0.05, 0])
        top_from = np.array([0, top_to[1] + 0.6, 0])
        head_arrow = Arrow(top_from, top_to, buff=0, color=YELLOW, stroke_width=3)
        head_label = Text("head", font=FONT_MONO, font_size=18, color=YELLOW).next_to(
            head_arrow, UP, buff=0.12
        )

        base_group = VGroup(nos, textos, arestas)

        # Legenda
        legenda = Text("Rotacao da lista circular", font=FONT_MONO, font_size=24)
        legenda.next_to(base_group, DOWN, buff=0.6)

        # Exibe a lista
        self.play(GrowFromCenter(nos), Write(textos))
        self.play(Create(arestas))
        self.play(FadeIn(head_arrow), Write(head_label))
        self.play(Write(legenda))
        self.wait(0.4)

        # Rotacao: gira o grafo 1 passo por iteracao; head permanece fixo
        passo_ang = TAU / n
        for i in range(1, n + 1):
            novo_head = elementos[i % n]
            nova_legenda = Text(
                f"Rotacao: novo head -> {novo_head}", font=FONT_MONO, font_size=22, color=YELLOW
            )
            nova_legenda.next_to(base_group, DOWN, buff=0.6)
            self.play(Transform(legenda, nova_legenda))

            # Gira nós e arestas ao redor da origem (textos permanecem na orientação normal)
            self.play(
                Rotate(nos, angle=passo_ang, about_point=ORIGIN),
                Rotate(arestas, angle=passo_ang, about_point=ORIGIN),
                run_time=0.6,
            )

            # Reposiciona textos para os novos centros dos nós (sem rotacionar)
            self.play(
                *[textos[i].animate.move_to(nos[i].get_center()) for i in range(n)],
                run_time=0.2,
            )

            # Indica o novo head (agora posicionado no topo)
            self.play(Indicate(nos[i % n], color=YELLOW), run_time=0.4)

        # Finalizacao
        fim = Text("Rotacao concluida", font=FONT_MONO, font_size=24, color=GREEN)
        fim.next_to(base_group, DOWN, buff=0.6)
        self.play(Transform(legenda, fim))
        self.wait(0.8)

        self.play(FadeOut(base_group), FadeOut(head_arrow), FadeOut(head_label), FadeOut(legenda))
