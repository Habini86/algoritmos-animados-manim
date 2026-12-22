from manim import *
from dsa_manim.theme import FONT_MONO
import numpy as np


class ListaCircularRemocao(Scene):
    def construct(self):
        # Lista circular remover 'alvo'
        valores = [1, 3, 5, 7]
        alvo = 5

        # Layout circular compacto (mesmo estilo da inserção)
        R = 2.1
        node_r = 0.35
        angle0 = PI / 2

        n = len(valores)
        angles = [angle0 - i * TAU / n for i in range(n)]
        centers = [np.array([R * np.cos(a), R * np.sin(a), 0.0]) for a in angles]

        # Nós e textos distribuídos no círculo
        nos = VGroup(
            *[Circle(radius=node_r).set_stroke(WHITE, width=2).move_to(centers[i]) for i in range(n)]
        )
        textos = VGroup(
            *[Text(str(v), font=FONT_MONO).scale(0.5).move_to(centers[i]) for i, v in enumerate(valores)]
        )

        # Arestas formando um ciclo completo (i -> i+1, último -> primeiro)
        def seta_entre(i, j, color=GRAY):
            a = nos[i].get_center()
            b = nos[j].get_center()
            return Arrow(a, b, buff=node_r, stroke_width=2.5, color=color)

        arestas = VGroup(*[seta_entre(i, (i + 1) % n) for i in range(n)])

        # Ponteiro head
        head_arrow = Arrow(ORIGIN, DOWN * 0.5, buff=0, color=YELLOW, stroke_width=3).next_to(
            nos[0], UP, buff=0.05
        )
        head_label = Text("head", font=FONT_MONO, font_size=16, color=YELLOW).next_to(
            head_arrow, UP, buff=0.12
        )

        # Legenda
        base_group = VGroup(nos, textos, arestas)
        legenda = Text(f"Remover {alvo}", font=FONT_MONO, font_size=24)
        legenda.next_to(base_group, DOWN, buff=0.6)

        # Apresentação
        self.play(GrowFromCenter(nos), Write(textos))
        self.play(Create(arestas))
        self.play(FadeIn(head_arrow), Write(head_label))
        self.play(Write(legenda))
        self.wait(0.5)

        # Travessia para encontrar o alvo
        target_idx = None
        for i, v in enumerate(valores):
            destaque = nos[i].copy().set_fill(YELLOW, opacity=0.35)
            self.play(FadeIn(destaque), run_time=0.22)

            leg2 = Text(f"Visitando {v}", font=FONT_MONO, font_size=22)
            leg2.next_to(base_group, DOWN, buff=0.6)
            self.play(Transform(legenda, leg2))
            self.wait(0.12)

            if v == alvo:
                target_idx = i
                self.play(destaque.animate.set_fill(RED, opacity=0.4), run_time=0.22)
                self.wait(0.15)
                self.play(FadeOut(destaque))
                break

            self.play(FadeOut(destaque), run_time=0.18)

        # Alvo não encontrado: informa e encerra
        if target_idx is None:
            nf = Text(f"{alvo} não encontrado", font=FONT_MONO, font_size=24, color=YELLOW)
            nf.next_to(base_group, DOWN, buff=0.6)
            self.play(Transform(legenda, nf))
            self.wait(0.8)
            self.play(FadeOut(VGroup(nos, textos, arestas)), FadeOut(head_arrow), FadeOut(head_label), FadeOut(legenda))
            return

        # Determina predecessor e sucessor no ciclo
        pred_idx = (target_idx - 1) % n
        succ_idx = (target_idx + 1) % n

        pred_node = nos[pred_idx]
        succ_node = nos[succ_idx]
        target_node = nos[target_idx]
        target_text = textos[target_idx]

        # Indicador de remoção
        rm_arrow = Arrow(ORIGIN, DOWN * 0.5, buff=0, color=RED, stroke_width=3).next_to(
            target_node, UP, buff=0.05
        )
        rm_label = Text("Remover", font=FONT_MONO, font_size=16, color=RED).next_to(
            rm_arrow, UP, buff=0.12
        )
        self.play(FadeIn(rm_arrow), Write(rm_label))

        leg3 = Text(f"Removendo {alvo}", font=FONT_MONO, font_size=22)
        leg3.next_to(base_group, DOWN, buff=0.6)
        self.play(Transform(legenda, leg3))

        # Remove arestas pred->target e target->succ
        ar_pred_target = arestas[pred_idx]
        ar_target_succ = arestas[target_idx]
        self.play(FadeOut(ar_pred_target), FadeOut(ar_target_succ), run_time=0.4)
        self.remove(ar_pred_target, ar_target_succ)
        try:
            arestas.remove(ar_pred_target)
            arestas.remove(ar_target_succ)
        except Exception:
            pass

        # Cria nova aresta pred->succ fechando o ciclo
        nova_pred_succ = Arrow(
            pred_node.get_center(), succ_node.get_center(), buff=node_r, stroke_width=2.5, color=GREEN
        )
        self.play(Create(nova_pred_succ), run_time=0.5)
        arestas.add(nova_pred_succ)

        # Remove o nó alvo e seu texto; limpa indicador
        self.play(FadeOut(target_text), FadeOut(target_node), FadeOut(rm_arrow), FadeOut(rm_label), run_time=0.5)
        self.remove(target_text, target_node)
        try:
            textos.remove(target_text)
            nos.remove(target_node)
        except Exception:
            pass

        # Se removeu o head, mova o ponteiro para o sucessor
        if target_idx == 0:
            self.play(
                head_arrow.animate.next_to(succ_node, UP, buff=0.05),
                head_label.animate.next_to(head_arrow, UP, buff=0.12),
                run_time=0.4,
            )

        # Mensagem final
        leg4 = Text("Lista circular após remoção", font=FONT_MONO, font_size=24)
        leg4.next_to(VGroup(nos, textos, arestas), DOWN, buff=0.6)
        self.play(Transform(legenda, leg4))
        self.wait(1)

        # Fade final
        self.play(
            FadeOut(VGroup(nos, textos, arestas)),
            FadeOut(head_arrow), FadeOut(head_label),
            FadeOut(legenda),
        )

