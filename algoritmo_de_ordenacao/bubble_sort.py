from manim import *
from dsa_manim.components.array_view import build_box_array
from dsa_manim.components.caption import build_paragraph_caption, replace_caption
from dsa_manim.params import get_int_list
from dsa_manim.theme import FONT_MONO

class BubbleSortScene(Scene):
    def construct(self):
        # Lista a ser ordenada
        array = get_int_list([8, 7, 3, 9, 4])
        n = len(array)

        squares, numbers, indices = build_box_array(
            array,
            side_length=1.0,
            spacing=1.2,
            fill_color=BLUE,
            fill_opacity=0.5,
            stroke_color=None,
            index_format="[{i}]",
            index_font_size=18,
            index_color=GRAY,
            index_buff=0.2,
        )
        movable_group = VGroup(squares, numbers)

        self.play(FadeIn(movable_group), FadeIn(indices))
        self.wait(1.5)

        explanation = None

        # Algoritmo Bubble Sort
        for i in range(n):
            for j in range(n - i - 1):
                idx_a, idx_b = j, j+1
                num_a, num_b = array[idx_a], array[idx_b]
                
                # Texto explicativo com quebra de linha após :
                exp_text = (
                    f"Comparando índice \n{num_a}[{idx_a}] com {num_b}[{idx_b}]\n"
                )
                
                swap_needed = num_a > num_b
                
                if swap_needed:
                    exp_text += f"{num_a} > {num_b} Trocar!"
                else:
                    exp_text += f"{num_a} <= {num_b} Manter."

                # Atualiza explicação
                new_exp = build_paragraph_caption(
                    exp_text,
                    font_size=24,
                    line_spacing=0.9,
                ).next_to(movable_group, UP, buff=1.0)
                explanation = replace_caption(self, explanation, new_exp)

                # Destaca (mais lento)
                self.play(
                    squares[j].animate.set_fill(YELLOW, opacity=0.8),
                    squares[j+1].animate.set_fill(YELLOW, opacity=0.8),
                    run_time=0.8
                )
                
                self.wait(2.5) # Tempo de leitura aumentado

                if swap_needed:
                    # Troca lógica
                    array[j], array[j+1] = array[j+1], array[j]
                    
                    # Troca Visual (APENAS Quadrados e Números, Índices ficam)
                    self.play(
                        squares[j].animate.move_to(squares[j+1].get_center()),
                        squares[j+1].animate.move_to(squares[j].get_center()),
                        numbers[j].animate.move_to(numbers[j+1].get_center()),
                        numbers[j+1].animate.move_to(numbers[j].get_center()),
                        run_time=1.2
                    )
                    
                    # Atualiza as referências das listas do Manim
                    squares.submobjects[j], squares.submobjects[j+1] = squares[j+1], squares[j]
                    numbers.submobjects[j], numbers.submobjects[j+1] = numbers[j+1], numbers[j]
                
                # Reseta cor (mais lento)
                self.play(
                    squares[j].animate.set_fill(BLUE, opacity=0.5),
                    squares[j+1].animate.set_fill(BLUE, opacity=0.5),
                    run_time=0.5
                )
                
                self.wait(0.8)
        
        if explanation:
            self.play(FadeOut(explanation), run_time=0.7)

        # Texto Final
        final_text = Text(
            "Array Ordenado!",
            font=FONT_MONO, 
            font_size=32,
            color=GREEN
        ).next_to(movable_group, UP, buff=1)
        
        self.play(Write(final_text), run_time=1)
        self.wait(2)
        self.play(FadeOut(final_text), run_time=0.7)
        
        # Explicação final do algoritmo
        final_explanation_text = (
            "Bubble Sort:\n\n"
            "Compara elementos adjacentes repetidamente.\n"
            "A cada passagem, o maior elemento 'flutua' para o final.\n"
            "Continua até que nenhuma troca seja necessária.\n"
            "Complexidade: O(n²) no pior caso."
        )
        final_explanation = build_paragraph_caption(
            final_explanation_text,
            font_size=22,
            line_spacing=0.9,
            max_width=11,
        )
        final_explanation.move_to(ORIGIN + UP * 0.5)
        
        # Remove array antes da explicação
        self.play(
            FadeOut(movable_group),
            FadeOut(indices),
            run_time=0.8
        )
        
        self.play(FadeIn(final_explanation), run_time=1.2)
        self.wait(10)
        self.play(FadeOut(final_explanation), run_time=0.7)
        self.wait(2)