from manim import *
from dsa_manim.components.array_view import build_circular_nodes, build_pointer_indicator, circle_node_arrow
from dsa_manim.theme import FONT_MONO


class ListaCircularPercurso(Scene):
    def construct(self):
        # Lista circular e percurso
        valores = [1, 3, 5, 7]

        # Layout circular compacto consistente com outras cenas
        R = 2.1
        node_r = 0.35
        n = len(valores)
        _, _, nos, textos = build_circular_nodes(valores, radius=R, node_radius=node_r)
        arestas = VGroup(*[circle_node_arrow(nos, i, (i + 1) % n, node_radius=node_r) for i in range(n)])
        head_arrow, head_label = build_pointer_indicator(nos[0], label_text="head")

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

