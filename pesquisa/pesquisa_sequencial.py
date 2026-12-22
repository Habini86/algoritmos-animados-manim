from manim import *
from dsa_manim.params import get_int_list, get_int_param

class PesquisaSequencial(Scene):
    def construct(self):
        numeros = get_int_list([1, 3, 5, 7, 9, 11, 13, 15])
        alvo = get_int_param(9)

        # Criação dos quadrados e números
        caixas = VGroup(*[
            Square(side_length=1).set_stroke(WHITE).shift(RIGHT * i)
            for i in range(len(numeros))
        ])
        textos = VGroup(*[
            Text(str(n)).scale(0.6).move_to(caixas[i].get_center())
            for i, n in enumerate(numeros)
        ])
        grupo = VGroup(caixas, textos).move_to(ORIGIN)

        # Índices (posições do vetor)
        indices = VGroup(*[
            Text(str(i)).scale(0.4).next_to(caixas[i], DOWN, buff=0.2)
            for i in range(len(numeros))
        ])

        # Legenda (texto inferior)
        legenda = Text(f"Procurando o número {alvo}...", font_size=28)
        legenda.next_to(grupo, DOWN * 2.5)

        # Exibe todos os elementos iniciais
        self.play(Create(caixas), Write(textos))
        self.play(Write(indices))
        self.play(Write(legenda))
        # Torna a legenda mais descritiva
        intro = Text(
            f"Busca sequencial: procurar {alvo} da esquerda para a direita",
            font_size=26
        )
        intro.next_to(grupo, DOWN * 2.5)
        self.play(Transform(legenda, intro))
        self.wait(1)

        # Passos totais até encontrar (ou total se não encontrar)
        idx_alvo = None
        for _i, _n in enumerate(numeros):
            if _n == alvo:
                idx_alvo = _i
                break
        total_passos = (idx_alvo + 1) if idx_alvo is not None else len(numeros)

        # Loop da pesquisa
        for i, n in enumerate(numeros):
            destaque = caixas[i].copy().set_fill(YELLOW, opacity=0.5)
            self.play(FadeIn(destaque), run_time=0.4)
            passo = Text(
                f"Passo {i+1}/{total_passos}: verificar indice {i} -> {n}",
                font_size=24
            )
            passo.next_to(grupo, DOWN * 2.5)
            self.play(Transform(legenda, passo))
            self.wait(0.5)

            if n == alvo:
                self.play(destaque.animate.set_fill(GREEN, opacity=0.7))
                achou = Text(f"Encontrado na posição {i}!", font_size=28, color=GREEN)
                achou.next_to(grupo, DOWN * 2.5)
                self.play(Transform(legenda, achou))
                self.wait(1.0)
                self.play(FadeOut(destaque), run_time=0.3)
                break
            else:
                self.play(destaque.animate.set_fill(RED, opacity=0.6))
                nao_achou = Text("Não é o número...", font_size=26, color=RED)
                nao_achou.next_to(grupo, DOWN * 2.5)
                self.play(Transform(legenda, nao_achou))
                self.wait(0.4)
                self.play(FadeOut(destaque), run_time=0.3)

        # Encerramento
        self.wait(1)
        self.play(FadeOut(grupo), FadeOut(indices), FadeOut(legenda))




