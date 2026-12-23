from manim import *
from dsa_manim.components.array_view import build_circular_nodes, build_pointer_indicator, circle_node_arrow
from dsa_manim.theme import FONT_MONO


class ListaCircularRemocao(Scene):
    def construct(self):
        # Lista circular remover alvo
        valores = [1, 3, 5, 7]
        alvo = 5

        # Layout circular compacto no mesmo estilo da inserção
        R = 2.1
        node_r = 0.35
        n = len(valores)
        _, _, nos, textos = build_circular_nodes(valores, radius=R, node_radius=node_r)
        arestas = VGroup(*[circle_node_arrow(nos, i, (i + 1) % n, node_radius=node_r) for i in range(n)])
        head_arrow, head_label = build_pointer_indicator(nos[0], label_text="head")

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
        rm_arrow, rm_label = build_pointer_indicator(target_node, label_text="Remover", color=RED)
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

