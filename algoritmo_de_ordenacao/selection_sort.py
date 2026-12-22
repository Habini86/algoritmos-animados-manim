from manim import *
from dsa_manim.params import get_int_list
from dsa_manim.theme import FONT_MONO

class SelectionSortScene(Scene):
    def construct(self):
        array = get_int_list([8, 7, 3, 9, 4])
        n = len(array)

        # Configuração inicial
        squares = VGroup(*[
            Square(side_length=1).set_fill(BLUE, opacity=0.5).move_to(RIGHT * i * 1.2)
            for i in range(n)
        ])
        numbers = VGroup(*[
            Text(str(num), font=FONT_MONO).move_to(squares[i].get_center())
            for i, num in enumerate(array)
        ])
        indices = VGroup(*[
            Text(f"[{i}]", font_size=18, color=GRAY, font=FONT_MONO).next_to(squares[i], DOWN, buff=0.2)
            for i in range(n)
        ])
        
        group = VGroup(squares, numbers, indices).move_to(ORIGIN)
        self.play(FadeIn(group))
        self.wait(1)

        explanation = None

        for i in range(n-1):
            # AJUSTE DIDÁTICO 1: Manter a parte ordenada VERDE
            # Resetamos apenas a parte não ordenada (de i para frente) para AZUL
            for k in range(i, n):
                self.play(squares[k].animate.set_fill(BLUE, opacity=0.5), run_time=0.1)
            
            min_idx = i

            # Explicação inicial da iteração
            exp_text = f"Iteração {i+1}: Buscando o menor valor a partir do índice {i}."
            explanation = self.update_text(explanation, exp_text, group)
            self.wait(1.5) # Tempo ajustado

            # Marca o candidato a menor atual
            self.play(squares[min_idx].animate.set_fill(GREEN, opacity=0.8), run_time=0.5)

            for j in range(i+1, n):
                # AJUSTE DIDÁTICO 2: Ritmo Dinâmico
                # Se for a primeira iteração geral, vai devagar. Depois, acelera.
                wait_time = 2.0 if i == 0 else 1.0 

                exp_text = f"Comparando: {array[j]} < {array[min_idx]}?"
                if array[j] < array[min_idx]:
                    exp_text += " Sim! Novo menor encontrado."
                else:
                    exp_text += " Não."
                
                explanation = self.update_text(explanation, exp_text, group)
                
                # Destaca comparação (Laranja)
                self.play(squares[j].animate.set_fill(ORANGE, opacity=0.8), run_time=0.4)
                self.wait(wait_time)

                if array[j] < array[min_idx]:
                    # Atualiza visualmente o menor
                    self.play(
                        squares[min_idx].animate.set_fill(BLUE, opacity=0.5), # Antigo menor volta a ser normal
                        squares[j].animate.set_fill(GREEN, opacity=0.8),      # Novo menor fica verde
                        run_time=0.4
                    )
                    min_idx = j
                else:
                    # Se não é menor, volta a cor normal (Azul)
                    self.play(squares[j].animate.set_fill(BLUE, opacity=0.5), run_time=0.3)

            # Troca
            if min_idx != i:
                exp_text = f"Trocando {array[i]} com o menor encontrado {array[min_idx]}."
                explanation = self.update_text(explanation, exp_text, group)
                self.wait(1)

                # Animação da troca
                self.play(
                    squares[i].animate.shift(RIGHT * (min_idx - i) * 1.2),
                    squares[min_idx].animate.shift(LEFT * (min_idx - i) * 1.2),
                    numbers[i].animate.shift(RIGHT * (min_idx - i) * 1.2),
                    numbers[min_idx].animate.shift(LEFT * (min_idx - i) * 1.2),
                    # Nota: Não trocamos a posição visual dos índices, eles são fixos da posição!
                    # Se você mover os índices, o [0] vai para o meio da lista. 
                    # Normalmente em sort visual, o índice [0] fica fixo na esquerda.
                    # Vou manter sua lógica original de mover índices se for sua intenção, 
                    # mas geralmente índices de array são estáticos.
                    run_time=1.0
                )
                # Atualiza referências lógicas
                squares.submobjects[i], squares.submobjects[min_idx] = squares.submobjects[min_idx], squares.submobjects[i]
                numbers.submobjects[i], numbers.submobjects[min_idx] = numbers.submobjects[min_idx], numbers.submobjects[i]
                array[i], array[min_idx] = array[min_idx], array[i]
            
            # Confirma que a posição 'i' agora está ORDENADA (Verde Escuro ou manter Verde)
            self.play(squares[i].animate.set_fill(GREEN, opacity=0.5), run_time=0.5)
            
            # Limpa explicação
            if explanation:
                self.play(FadeOut(explanation), run_time=0.3)
                explanation = None

        # Finalização (Otimização do último elemento)
        self.play(squares[n-1].animate.set_fill(GREEN, opacity=0.5), run_time=0.5)
        
        final_text = (
            "Lista Ordenada!\n"
            "O Selection Sort garante que a parte esquerda (verde)\n"
            "cresce um elemento por vez até cobrir a lista."
        )
        final_explanation = Paragraph(final_text, alignment="center", font=FONT_MONO, font_size=24).next_to(group, UP, buff=1.5)
        self.play(FadeIn(final_explanation))
        self.wait(5)

    # Helper function para evitar repetição de código de texto
    def update_text(self, old_text_obj, new_content, ref_obj):
        if old_text_obj:
            self.remove(old_text_obj) # Remove instantâneo é menos cansativo que FadeOut em loops rápidos
        
        new_text = Paragraph(
            new_content, alignment="center", font_size=22, font=FONT_MONO
        ).set(max_width=11).next_to(ref_obj, UP, buff=1.5) # Buff menor aproxima o texto
        
        self.add(new_text)
        return new_text