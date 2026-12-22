from manim import *
from dsa_manim.theme import FONT_MONO
import numpy as np


class ListaCircularPercurso(Scene):
    def construct(self):
        # Lista circular (grafo) e percurso
        valores = [1, 3, 5, 7]

        # Layout circular compacto (consistente com outras cenas)
        R = 2.1
        node_r = 0.35
        angle0 = PI / 2

        n = len(valores)
        angles = [angle0 - i * TAU / n for i in range(n)]
        centers = [np.array([R * np.cos(a), R * np.sin(a), 0.0]) for a in angles]

        # Nós e rótulos
        nos = VGroup(
            *[Circle(radius=node_r).set_stroke(WHITE, width=2).move_to(centers[i]) for i in range(n)]
        )
        textos = VGroup(
            *[Text(str(v), font=FONT_MONO).scale(0.5).move_to(centers[i]) for i, v in enumerate(valores)]
        )

        # Arestas direcionadas formando o ciclo
        def seta_entre(i, j, color=GRAY):
            a = nos[i].get_center()
            b = nos[j].get_center()
            return Arrow(a, b, buff=node_r, stroke_width=2.5, color=color)

        arestas = VGroup(*[seta_entre(i, (i + 1) % n) for i in range(n)])

        # Ponteiro de início (head)
        head_arrow = Arrow(ORIGIN, DOWN * 0.5, buff=0, color=YELLOW, stroke_width=3).next_to(
            nos[0], UP, buff=0.05
        )
        head_label = Text("head", font=FONT_MONO, font_size=16, color=YELLOW).next_to(
            head_arrow, UP, buff=0.12
        )

        # Legenda
        base_group = VGroup(nos, textos, arestas)
        legenda = Text("Percurso circular na lista", font=FONT_MONO, font_size=24)
        legenda.next_to(base_group, DOWN, buff=0.6)

        # Apresentação
        self.play(GrowFromCenter(nos), Write(textos))
        self.play(Create(arestas))
        self.play(FadeIn(head_arrow), Write(head_label))
        self.play(Write(legenda))
        self.wait(0.4)

        # Cursor do percurso
        cursor = Dot(color=ORANGE, radius=0.06).move_to(nos[0].get_center())
        self.play(FadeIn(cursor), run_time=0.3)

        # Percorra a lista e mostre a volta ao início
        total_passos = n + 1  # inclui a volta ao head
        for k in range(total_passos):
            i = k % n
            # Atualiza legenda
            if k == n:
                leg = Text("Voltando ao início (wrap)", font=FONT_MONO, font_size=22, color=YELLOW)
            else:
                leg = Text(f"Visitando {valores[i]} (passo {k+1})", font=FONT_MONO, font_size=22)
            leg.next_to(base_group, DOWN, buff=0.6)
            self.play(Transform(legenda, leg))

            # Destaca nó e move cursor
            if k > 0:
                self.play(cursor.animate.move_to(nos[i].get_center()), run_time=0.35)
            destaque = nos[i].copy().set_fill(YELLOW, opacity=0.35)
            self.play(FadeIn(destaque), run_time=0.18)
            self.play(FadeOut(destaque), run_time=0.18)

        # Conclusão
        fim = Text("Percurso concluído", font=FONT_MONO, font_size=24, color=GREEN)
        fim.next_to(base_group, DOWN, buff=0.6)
        self.play(Transform(legenda, fim))
        self.wait(0.6)

        # Fade final
        self.play(
            FadeOut(VGroup(nos, textos, arestas, cursor)),
            FadeOut(head_arrow), FadeOut(head_label),
            FadeOut(legenda),
        )

