from manim import *
from dsa_manim.theme import FONT_MONO


class ListaInsercao(Scene):
    def construct(self):
        # Lista base e dados de inserção (0-based)
        valores = [1, 3, 5, 7, 9]
        novo = 6
        pos = 3

        # Caixas e números
        caixas = VGroup(
            *[Square(side_length=1).set_stroke(WHITE).shift(RIGHT * i) for i in range(len(valores))]
        )
        textos = VGroup(
            *[Text(str(n), font=FONT_MONO).scale(0.6).move_to(caixas[i].get_center()) for i, n in enumerate(valores)]
        )
        grupo = VGroup(caixas, textos).move_to(ORIGIN)

        # Índices
        indices = VGroup(
            *[Text(str(i), font=FONT_MONO).scale(0.4).next_to(caixas[i], DOWN, buff=0.2) for i in range(len(valores))]
        )

        # Legenda inferior
        legenda = Text(f"Inserindo {novo} na posição {pos}", font=FONT_MONO, font_size=28)
        legenda.next_to(grupo, DOWN * 2.5)

        self.play(Create(caixas), Write(textos))
        self.play(Write(indices))
        self.play(Write(legenda))
        intro = Text(
            f"Inserção: inserir {novo} na posição {pos}",
            font=FONT_MONO, font_size=24
        )
        intro.next_to(grupo, DOWN * 2.5)
        self.play(Transform(legenda, intro))
        self.wait(0.6)

        # Distância horizontal entre caixas (fallback para listas com 1 item)
        if len(valores) > 1:
            dx = caixas[1].get_center()[0] - caixas[0].get_center()[0]
        else:
            dx = 1.2

        # Define ponto/caixa de referência da inserção
        alvo_anchor = caixas[min(pos, len(valores) - 1)]

        # Seta e rótulo da posição de inserção (seta menor)
        seta = Arrow(ORIGIN, DOWN * 0.6, buff=0, color=YELLOW, stroke_width=4).next_to(
            alvo_anchor, UP, buff=0.05
        )
        rot_seta = Text("Posição de inserção", font=FONT_MONO, font_size=20, color=YELLOW).next_to(
            seta, UP, buff=0.12
        )
        self.play(FadeIn(seta), Write(rot_seta))
        passo1 = Text("Abrir espaço deslocando elementos à direita", font=FONT_MONO, font_size=22)
        passo1.next_to(grupo, DOWN * 2.5)
        self.play(Transform(legenda, passo1))
        self.wait(0.5)

        # Destaca os elementos que serão deslocados à direita
        if pos < len(valores):
            realces = [caixas[j].copy().set_fill(BLUE, opacity=0.2) for j in range(pos, len(valores))]
            self.play(*[FadeIn(r) for r in realces], run_time=0.4)

        # Deslocamento dos elementos à direita para abrir espaço
        if pos < len(valores):
            grupos_shift = [
                AnimationGroup(caixas[j].animate.shift(RIGHT * dx), textos[j].animate.shift(RIGHT * dx))
                for j in range(len(valores) - 1, pos - 1, -1)
            ]
            self.play(LaggedStart(*grupos_shift, lag_ratio=0.15, run_time=1.2))

        # Cria nova caixa e texto na posição de inserção
        if pos < len(valores):
            alvo_pos = caixas[pos].get_center() - RIGHT * dx
        else:
            alvo_pos = caixas[-1].get_center() + RIGHT * dx

        nova_caixa = Square(side_length=1).set_stroke(WHITE).move_to(alvo_pos)
        novo_texto = Text(str(novo), font=FONT_MONO).scale(0.6).move_to(alvo_pos)

        self.play(FadeIn(nova_caixa), Write(novo_texto))
        passo2 = Text(f"Inserido {novo} na posição {pos}", font=FONT_MONO, font_size=24, color=GREEN)
        passo2.next_to(grupo, DOWN * 2.5)
        self.play(Transform(legenda, passo2))
        self.wait(0.6)

        # Atualiza a legenda
        leg2 = Text("Lista após inserção", font=FONT_MONO, font_size=28)
        leg2.next_to(grupo, DOWN * 2.5)
        self.play(Transform(legenda, leg2))

        # Atualiza índices (cria um novo grupo baseado nas posições X atuais)
        caixas_atuais = list(caixas.submobjects) + [nova_caixa]
        caixas_atuais.sort(key=lambda m: m.get_center()[0])
        novos_indices = VGroup(
            *[
                Text(str(i), font=FONT_MONO).scale(0.4).next_to(m, DOWN, buff=0.2)
                for i, m in enumerate(caixas_atuais)
            ]
        )
        self.play(Transform(indices, novos_indices))

        # Some elementos auxiliares
        if pos < len(valores):
            self.play(*[FadeOut(r) for r in realces], FadeOut(seta), FadeOut(rot_seta))
        else:
            self.play(FadeOut(seta), FadeOut(rot_seta))

        self.wait(1)

        # Fade final
        self.play(
            FadeOut(VGroup(caixas, textos)),
            FadeOut(nova_caixa),
            FadeOut(novo_texto),
            FadeOut(indices),
            FadeOut(legenda),
        )
