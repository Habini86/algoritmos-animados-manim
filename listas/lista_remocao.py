from manim import *
from dsa_manim.theme import FONT_MONO


class ListaRemocao(Scene):
    def construct(self):
        # Lista base e posição de remoção (0-based)
        valores = [1, 3, 5, 7, 9, 11]
        pos = 2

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
        legenda = Text(f"Removendo posição {pos}", font=FONT_MONO, font_size=28)
        legenda.next_to(grupo, DOWN * 2.5)

        self.play(Create(caixas), Write(textos))
        self.play(Write(indices))
        self.play(Write(legenda))
        self.wait(0.6)

        # Distância horizontal entre caixas (fallback para listas com 1 item)
        if len(valores) > 1:
            dx = caixas[1].get_center()[0] - caixas[0].get_center()[0]
        else:
            dx = 1.2

        # Alvo de remoção
        alvo_caixa = caixas[pos]
        alvo_texto = textos[pos]
        # Guarde referências dos elementos que serão deslocados ANTES de remover
        shift_indices = list(range(pos + 1, len(valores)))
        caixas_shift = [caixas[i] for i in shift_indices]
        textos_shift = [textos[i] for i in shift_indices]

        # Indicador de remoção (seta menor)
        seta = Arrow(ORIGIN, DOWN * 0.6, buff=0, color=YELLOW, stroke_width=4).next_to(
            alvo_caixa, UP, buff=0.05
        )
        rot_seta = Text("Remover", font=FONT_MONO, font_size=20, color=YELLOW).next_to(
            seta, UP, buff=0.12
        )
        self.play(FadeIn(seta), Write(rot_seta))
        self.wait(0.4)

        # Destaque o item a ser removido
        destaque = alvo_caixa.copy().set_fill(RED, opacity=0.4)
        self.play(FadeIn(destaque), run_time=0.4)

        # Mensagem de confirmação
        leg2 = Text(f"Removendo valor {valores[pos]}", font=FONT_MONO, font_size=28)
        leg2.next_to(grupo, DOWN * 2.5)
        self.play(Transform(legenda, leg2))
        self.wait(0.4)

        # Remove caixa e texto e já some com o indicador "Remover"
        self.play(
            FadeOut(alvo_texto),
            FadeOut(alvo_caixa),
            FadeOut(destaque),
            FadeOut(seta),
            FadeOut(rot_seta),
            run_time=0.6,
        )
        # Remove de cena e dos grupos para evitar reaparecimento
        self.remove(alvo_texto, alvo_caixa)
        try:
            textos.remove(alvo_texto)
            caixas.remove(alvo_caixa)
        except Exception:
            # Se já foram removidos, ignore
            pass

        # Desloca elementos à direita para a esquerda, fechando o espaço
        if caixas_shift:
            grupos_shift = [
                AnimationGroup(c.animate.shift(LEFT * dx), t.animate.shift(LEFT * dx))
                for c, t in zip(caixas_shift, textos_shift)
            ]
            self.play(LaggedStart(*grupos_shift, lag_ratio=0.12, run_time=1.0))

        # Nova legenda
        leg3 = Text("Lista após remoção", font=FONT_MONO, font_size=28)
        leg3.next_to(grupo, DOWN * 2.5)
        self.play(Transform(legenda, leg3))

        # Atualiza índices (agora com um elemento a menos)
        # Baseia-se nas caixas atualmente presentes e ordenadas por X
        restantes = sorted(list(caixas.submobjects), key=lambda m: m.get_center()[0])
        novos_indices = VGroup(
            *[
                Text(str(i), font=FONT_MONO).scale(0.4).next_to(m, DOWN, buff=0.2)
                for i, m in enumerate(restantes)
            ]
        )
        self.play(Transform(indices, novos_indices))

        # Indicadores já foram removidos junto com o item

        self.wait(1)

        # Fade final
        self.play(
            FadeOut(VGroup(caixas, textos)),
            FadeOut(indices),
            FadeOut(legenda),
        )


