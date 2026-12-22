from manim import *
from dsa_manim.theme import FONT_MONO


class ListaAtualizacao(Scene):
    def construct(self):
        # Lista base, posição (0-based) e novo valor
        valores = [1, 3, 5, 7, 9]
        pos = 3
        novo = 8

        # Caixas e números
        caixas = VGroup(
            *[Square(side_length=1).set_stroke(WHITE).shift(RIGHT * i) for i in range(len(valores))]
        )
        textos = VGroup(
            *[
                Text(str(n), font=FONT_MONO).scale(0.6).move_to(caixas[i].get_center())
                for i, n in enumerate(valores)
            ]
        )
        grupo = VGroup(caixas, textos).move_to(ORIGIN)

        # Índices
        indices = VGroup(
            *[Text(str(i), font=FONT_MONO).scale(0.4).next_to(caixas[i], DOWN, buff=0.2) for i in range(len(valores))]
        )

        # Legenda inferior inicial
        legenda = Text(f"Atualizando posição {pos}", font=FONT_MONO, font_size=28)
        legenda.next_to(grupo, DOWN * 2.5)

        self.play(Create(caixas), Write(textos))
        self.play(Write(indices))
        self.play(Write(legenda))
        self.wait(0.5)

        # Validação de posição
        if pos < 0 or pos >= len(valores):
            invalida = Text(
                f"Posição {pos} inválida para atualização",
                font=FONT_MONO, font_size=28, color=RED,
            )
            invalida.next_to(grupo, DOWN * 2.5)
            self.play(Transform(legenda, invalida))
            self.wait(1.2)
            self.play(FadeOut(grupo), FadeOut(indices), FadeOut(legenda))
            return

        # Indicador de atualização (seta menor)
        alvo_caixa = caixas[pos]
        seta = Arrow(ORIGIN, DOWN * 0.6, buff=0, color=YELLOW, stroke_width=4).next_to(
            alvo_caixa, UP, buff=0.05
        )
        rot_seta = Text("Atualizar", font=FONT_MONO, font_size=20, color=YELLOW).next_to(
            seta, UP, buff=0.12
        )
        self.play(FadeIn(seta), Write(rot_seta))
        self.wait(0.3)

        # Destaque do item
        destaque = alvo_caixa.copy().set_fill(YELLOW, opacity=0.35)
        self.play(FadeIn(destaque), run_time=0.3)

        # Texto antigo e novo
        antigo_texto = textos[pos]
        novo_texto = Text(str(novo), font=FONT_MONO).scale(0.6).move_to(alvo_caixa.get_center())

        leg2 = Text(
            f"Posição {pos}: {antigo_texto.text} → {novo}",
            font=FONT_MONO, font_size=28
        )
        leg2.next_to(grupo, DOWN * 2.5)
        self.play(Transform(legenda, leg2))
        self.wait(0.2)

        # Troca suave do valor (substitui no grupo para manter consistência)
        self.play(ReplacementTransform(antigo_texto, novo_texto), run_time=0.6)
        try:
            textos.remove(antigo_texto)
        except Exception:
            pass
        textos.add(novo_texto)

        # Limpa indicadores
        self.play(FadeOut(seta), FadeOut(rot_seta), FadeOut(destaque))

        leg3 = Text("Lista após atualização", font=FONT_MONO, font_size=28)
        leg3.next_to(grupo, DOWN * 2.5)
        self.play(Transform(legenda, leg3))

        self.wait(1)

        # Fade final
        self.play(
            FadeOut(VGroup(caixas, textos)),
            FadeOut(indices),
            FadeOut(legenda),
        )

