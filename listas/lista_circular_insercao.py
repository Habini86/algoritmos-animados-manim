from manim import *
from dsa_manim.theme import FONT_MONO
import numpy as np


class ListaCircularInsercao(Scene):
    def construct(self):
        # Lista circular: inserir novo após alvo
        valores = [1, 3, 5, 7]
        novo = 6
        alvo = 5

        # Layout circular compacto
        R = 2.1
        node_r = 0.35
        angle0 = PI / 2

        n = len(valores)
        angles = [angle0 - i * TAU / n for i in range(n)]
        centers = [np.array([R * np.cos(a), R * np.sin(a), 0.0]) for a in angles]

        # Nos e textos ao redor do circulo
        nos = VGroup(
            *[Circle(radius=node_r).set_stroke(WHITE, width=2).move_to(centers[i]) for i in range(n)]
        )
        textos = VGroup(
            *[Text(str(v), font=FONT_MONO).scale(0.5).move_to(centers[i]) for i, v in enumerate(valores)]
        )

        # Arestas formando um ciclo (i -> i+1, ultimo -> primeiro)
        def seta_entre(i, j, color=GRAY):
            a = nos[i].get_center()
            b = nos[j].get_center()
            return Arrow(a, b, buff=node_r, stroke_width=2.5, color=color)

        arestas = VGroup(*[seta_entre(i, (i + 1) % n) for i in range(n)])

        # Indicador de head
        head_arrow = Arrow(ORIGIN, DOWN * 0.5, buff=0, color=YELLOW, stroke_width=3).next_to(
            nos[0], UP, buff=0.05
        )
        head_label = Text("head", font=FONT_MONO, font_size=16, color=YELLOW).next_to(
            head_arrow, UP, buff=0.12
        )

        # Legenda
        legenda = Text(f"Inserir {novo} após {alvo}", font=FONT_MONO, font_size=24)
        base_group = VGroup(nos, textos, arestas)
        legenda.next_to(base_group, DOWN, buff=0.6)

        # Apresentacao
        self.play(GrowFromCenter(nos), Write(textos))
        self.play(Create(arestas))
        self.play(FadeIn(head_arrow), Write(head_label))
        self.play(Write(legenda))
        self.wait(0.5)

        # Busca do predecessor (traversal)
        pred_idx = None
        for i, v in enumerate(valores):
            destaque = nos[i].copy().set_fill(YELLOW, opacity=0.35)
            self.play(FadeIn(destaque), run_time=0.22)
            leg2 = Text(f"Visitando {v}", font=FONT_MONO, font_size=22)
            leg2.next_to(base_group, DOWN, buff=0.6)
            self.play(Transform(legenda, leg2))
            self.wait(0.12)
            if v == alvo:
                pred_idx = i
                self.play(destaque.animate.set_fill(GREEN, opacity=0.4), run_time=0.22)
                self.wait(0.15)
                self.play(FadeOut(destaque))
                break
            self.play(FadeOut(destaque), run_time=0.18)

        if pred_idx is None:
            leg_nf = Text(f"{alvo} nao encontrado — inserindo após head", font=FONT_MONO, font_size=22, color=YELLOW)
            leg_nf.next_to(base_group, DOWN, buff=0.6)
            self.play(Transform(legenda, leg_nf))
            self.wait(0.5)
            pred_idx = 0

        succ_idx = (pred_idx + 1) % n

        # Ponto intermediario no circulo para o novo no
        step = TAU / n
        mid_angle = angles[pred_idx] - step / 2
        target_pos = np.array([R * np.cos(mid_angle), R * np.sin(mid_angle), 0.0])

        # Novo no
        novo_no = Circle(radius=node_r).set_stroke(WHITE, width=2).move_to(UP * (R + 1.0))
        novo_tx = Text(str(novo), font=FONT_MONO).scale(0.5).move_to(novo_no.get_center())
        novo_mark = VGroup(novo_no, novo_tx)

        # Indicador de insercao
        ins_arrow = Arrow(ORIGIN, DOWN * 0.5, buff=0, color=GREEN, stroke_width=3).next_to(
            nos[pred_idx], UP, buff=0.05
        )
        ins_label = Text("Inserir aqui", font=FONT_MONO, font_size=16, color=GREEN).next_to(
            ins_arrow, UP, buff=0.12
        )
        self.play(FadeIn(ins_arrow), Write(ins_label))

        leg3 = Text(f"Quebra {valores[pred_idx]} -> {valores[succ_idx]}", font=FONT_MONO, font_size=22)
        leg3.next_to(base_group, DOWN, buff=0.6)
        self.play(Transform(legenda, leg3))

        # Remove aresta antiga pred->succ e evita reaparecer
        aresta_antiga = arestas[pred_idx]
        self.play(FadeOut(aresta_antiga), run_time=0.35)
        self.remove(aresta_antiga)
        try:
            arestas.remove(aresta_antiga)
        except Exception:
            pass

        # Cria novas arestas: pred->novo e novo->succ
        nova_pred_novo = Arrow(
            nos[pred_idx].get_center(), target_pos, buff=node_r, stroke_width=2.5, color=GREEN
        )
        nova_novo_succ = Arrow(
            target_pos, nos[succ_idx].get_center(), buff=node_r, stroke_width=2.5, color=GREEN
        )
        self.play(Create(nova_pred_novo), Create(nova_novo_succ), run_time=0.6)

        # Apresenta o novo no no lugar
        self.play(GrowFromCenter(novo_no), Write(novo_tx), run_time=0.5)
        self.play(novo_mark.animate.move_to(target_pos), run_time=0.45)

        # Incorpora novo no e arestas
        nos.add(novo_no)
        textos.add(novo_tx)
        arestas.add(nova_pred_novo)
        arestas.add(nova_novo_succ)

        # Limpa indicadores
        self.play(FadeOut(ins_arrow), FadeOut(ins_label))

        # Mensagem final
        leg4 = Text("Lista circular após insercao", font=FONT_MONO, font_size=24)
        leg4.next_to(base_group, DOWN, buff=0.6)
        self.play(Transform(legenda, leg4))
        self.wait(1)

        # Fade final
        self.play(
            FadeOut(VGroup(nos, textos, arestas)),
            FadeOut(head_arrow), FadeOut(head_label),
            FadeOut(legenda),
        )

