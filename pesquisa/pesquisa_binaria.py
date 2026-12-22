from manim import *
from dsa_manim.params import get_int_list, get_int_param
from dsa_manim.theme import FONT_MONO

class PesquisaBinaria(Scene):
    def construct(self):
        numeros = sorted(get_int_list([1, 3, 5, 7, 9, 11, 13, 15]))
        alvo = get_int_param(9)

        # Quadrados e números
        caixas = VGroup(*[
            Square(side_length=1).set_stroke(WHITE).shift(RIGHT * i)
            for i in range(len(numeros))
        ])
        textos = VGroup(*[
            Text(str(n), font=FONT_MONO).scale(0.6).move_to(caixas[i].get_center())
            for i, n in enumerate(numeros)
        ])
        grupo = VGroup(caixas, textos).move_to(ORIGIN)

        # Índices
        indices = VGroup(*[
            Text(str(i), font=FONT_MONO).scale(0.4).next_to(caixas[i], DOWN, buff=0.2)
            for i in range(len(numeros))
        ])

        # Legenda inferior
        legenda = Text(f"Procurando o número {alvo}...", font=FONT_MONO, font_size=28)
        legenda.next_to(grupo, DOWN * 2.5)

        self.play(Create(caixas), Write(textos))
        self.play(Write(indices))
        self.play(Write(legenda))
        intro = Text(
            f"Busca binária: array ordenado, alvo = {alvo}",
            font=FONT_MONO, font_size=24
        )
        intro.next_to(grupo, DOWN * 2.5)
        self.play(Transform(legenda, intro))
        self.wait(1)

        esquerda, direita = 0, len(numeros) - 1
        encontrado = False
        passo = 1
        # Calcula passos totais (simulacao) para exibir k/total
        sim_esq, sim_dir = 0, len(numeros) - 1
        total_passos = 0
        while sim_esq <= sim_dir:
            total_passos += 1
            sim_meio = (sim_esq + sim_dir) // 2
            if numeros[sim_meio] == alvo:
                break
            elif numeros[sim_meio] < alvo:
                sim_esq = sim_meio + 1
            else:
                sim_dir = sim_meio - 1

        while esquerda <= direita:
            meio = (esquerda + direita) // 2

            # Setas (menores) e ajustes finos
            arrow_len = 0.6
            arrow_buff = 0.05
            seta_esq = (
                Arrow(ORIGIN, DOWN * arrow_len, buff=0, color=BLUE, stroke_width=4)
                .next_to(caixas[esquerda], UP, buff=arrow_buff)
            )
            seta_dir = (
                Arrow(ORIGIN, DOWN * arrow_len, buff=0, color=RED, stroke_width=4)
                .next_to(caixas[direita], UP, buff=arrow_buff)
            )
            seta_meio = (
                Arrow(ORIGIN, DOWN * arrow_len, buff=0, color=YELLOW, stroke_width=4)
                .next_to(caixas[meio], UP, buff=arrow_buff)
            )

            # Quando muito próximas, separam um pouco as setas lateralmente
            if abs(direita - esquerda) <= 2:
                seta_esq.shift(LEFT * 0.12)
                seta_dir.shift(RIGHT * 0.12)

            # Legendas com posicionamento anti-sobreposição
            txt_esq = Text("Esquerda", font=FONT_MONO, font_size=20, color=BLUE)
            txt_dir = Text("Direita", font=FONT_MONO, font_size=20, color=RED)
            txt_meio = Text("Meio", font=FONT_MONO, font_size=20, color=YELLOW)

            # Posições base das legendas (acima das setas)
            txt_esq.next_to(seta_esq, UP, buff=0.12)
            txt_dir.next_to(seta_dir, UP, buff=0.12)
            txt_meio.next_to(seta_meio, UP, buff=0.12)

            # Ajustes extras quando índices coincidem ou estão muito próximos
            if esquerda == direita:
                txt_esq.shift(LEFT * 0.25)
                txt_dir.shift(RIGHT * 0.25)
            if meio == esquerda:
                txt_meio.shift(UP * 0.3)
                txt_esq.shift(LEFT * 0.25)
            if meio == direita:
                txt_meio.shift(UP * 0.3)
                txt_dir.shift(RIGHT * 0.25)

            # Se continuam próximos, sobe um pouco o "Meio" para dar respiro
            if abs(direita - esquerda) <= 2:
                txt_meio.shift(UP * 0.2)

            # Mostra setas e textos
            self.play(
                FadeIn(seta_esq), FadeIn(seta_dir), FadeIn(seta_meio),
                Write(txt_esq), Write(txt_dir), Write(txt_meio)
            )
            self.wait(0.6)
            status = Text(
                f"Passo {passo}/{total_passos}: intervalo [{esquerda}..{direita}], meio = {meio}",
                font=FONT_MONO, font_size=24
            )
            status.next_to(grupo, DOWN * 2.5)
            self.play(Transform(legenda, status))

            # Destaque no meio
            destaque = caixas[meio].copy().set_fill(YELLOW, opacity=0.5)
            self.play(FadeIn(destaque), run_time=0.4)

            nova_legenda = Text(
                f"Verificando posição {meio} → {numeros[meio]}",
                font=FONT_MONO, font_size=26
            )
            nova_legenda.next_to(grupo, DOWN * 2.5)
            self.play(Transform(legenda, nova_legenda))
            self.wait(0.8)

            if numeros[meio] == alvo:
                self.play(destaque.animate.set_fill(GREEN, opacity=0.7))
                achou = Text(f"Encontrado na posição {meio}!",
                             font=FONT_MONO, font_size=28, color=GREEN)
                achou.next_to(grupo, DOWN * 2.5)
                self.play(Transform(legenda, achou))
                self.wait(1.0)

                # Some todas as setas e legendas juntas
                self.play(
                    FadeOut(seta_esq), FadeOut(txt_esq),
                    FadeOut(seta_dir), FadeOut(txt_dir),
                    FadeOut(seta_meio), FadeOut(txt_meio)
                )
                self.play(FadeOut(destaque), run_time=0.3)
                encontrado = True
                break

            elif numeros[meio] < alvo:
                self.play(destaque.animate.set_fill(RED, opacity=0.5))
                direita_legenda = Text(
                    "Número maior → procura na metade direita",
                    font=FONT_MONO, font_size=26, color=YELLOW
                )
                direita_legenda.next_to(grupo, DOWN * 2.5)
                self.play(Transform(legenda, direita_legenda))
                self.wait(1)

                # Efeito fosco à esquerda
                for j in range(esquerda, meio + 1):
                    self.play(
                        caixas[j].animate.set_fill(GRAY, opacity=0.15),
                        textos[j].animate.set_opacity(0.3),
                        run_time=0.2
                    )
                esquerda = meio + 1

            else:
                self.play(destaque.animate.set_fill(RED, opacity=0.5))
                esquerda_legenda = Text(
                    "Número menor → procura na metade esquerda",
                    font=FONT_MONO, font_size=26, color=YELLOW
                )
                esquerda_legenda.next_to(grupo, DOWN * 2.5)
                self.play(Transform(legenda, esquerda_legenda))
                self.wait(1)

                # Efeito fosco à direita
                for j in range(meio, direita + 1):
                    self.play(
                        caixas[j].animate.set_fill(GRAY, opacity=0.15),
                        textos[j].animate.set_opacity(0.3),
                        run_time=0.2
                    )
                direita = meio - 1

            # Remove tudo antes do próximo passo
            self.play(
                FadeOut(seta_esq), FadeOut(seta_dir), FadeOut(seta_meio),
                FadeOut(txt_esq), FadeOut(txt_dir), FadeOut(txt_meio),
                FadeOut(destaque)
            )
            passo += 1

        # Se não encontrou, informa ao usuário
        if not encontrado:
            nao_encontrado = Text(
                f"Número {alvo} não encontrado",
                font=FONT_MONO, font_size=28, color=RED
            )
            nao_encontrado.next_to(grupo, DOWN * 2.5)
            self.play(Transform(legenda, nao_encontrado))
            self.wait(1.2)

        self.wait(1)
        self.play(FadeOut(grupo), FadeOut(indices), FadeOut(legenda))


