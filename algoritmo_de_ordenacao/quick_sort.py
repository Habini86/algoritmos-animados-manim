from manim import *
from dsa_manim.params import get_int_list
from dsa_manim.theme import FONT_MONO

class QuickSortScene(Scene):
    def construct(self):
        # Lista a ser ordenada
        array = get_int_list([8, 3, 7, 4, 2, 6, 5, 1])
        n = len(array)

        # Cria os quadrados com os números (espaçamento ajustado)
        squares = VGroup(*[
            Square(side_length=0.8).set_fill(BLUE, opacity=0.5).move_to(RIGHT * i * 1.0)
            for i in range(n)
        ])
        numbers = VGroup(*[
            Text(str(num), font=FONT_MONO, font_size=24).move_to(squares[i].get_center())
            for i, num in enumerate(array)
        ])
        
        # Adiciona índices embaixo dos quadrados (FIXOS)
        indices = VGroup(*[
            Text(f"[{i}]", font_size=16, color=GRAY, font=FONT_MONO)
            .next_to(squares[i], DOWN, buff=0.15)
            for i in range(n)
        ])

        # Agrupa para facilitar movimentação (sem incluir índices no movimento)
        main_group = VGroup(squares, numbers).move_to(ORIGIN)
        # Posiciona índices após centralização
        for i in range(n):
            indices[i].next_to(squares[i], DOWN, buff=0.15)
        
        title = Text("Quick Sort - Partição Lomuto", font_size=36, color=BLUE).to_edge(UP)
        self.play(FadeIn(main_group), FadeIn(indices), Write(title))
        self.wait(1)

        # Texto de explicação (variável da instância para acesso fácil)
        self.explanation = Paragraph(
            "Iniciando Quick Sort...",
            alignment="center",
            font_size=22,
            line_spacing=0.9,
            font=FONT_MONO
        ).to_edge(DOWN, buff=0.8)
        self.add(self.explanation)

        # --- FUNÇÃO AUXILIAR ---
        def update_msg(new_text):
            """Atualiza a mensagem explicativa"""
            new_exp = Paragraph(
                new_text,
                alignment="center",
                font_size=22,
                line_spacing=0.9,
                font=FONT_MONO
            ).to_edge(DOWN, buff=0.8)
            self.play(Transform(self.explanation, new_exp), run_time=0.5)

        # Função para particionar
        def partition(low, high):
            # Escolhe o último elemento como pivô
            pivot = array[high]
            pivot_idx = high
            
            # Adiciona chave (brace) para delimitar área de trabalho
            brace = Brace(VGroup(squares[low], squares[high]), UP, buff=0.2, color=YELLOW)
            brace_label = Text(f"[{low}..{high}]", font_size=18, color=YELLOW).next_to(brace, UP, buff=0.1)
            brace_group = VGroup(brace, brace_label)
            
            update_msg(f"Particionando intervalo [{low} - {high}]\nEscolhendo pivô: {pivot} (índice {pivot_idx})")
            self.play(Create(brace_group), run_time=0.8)
            
            # Destaca o pivô em vermelho
            self.play(
                squares[pivot_idx].animate.set_fill(RED, opacity=0.8),
                run_time=0.7
            )
            self.wait(2)
            
            i = low - 1  # índice do menor elemento
            
            for j in range(low, high):
                # Destaca o elemento sendo comparado (Amarelo)
                self.play(
                    squares[j].animate.set_fill(YELLOW, opacity=0.8),
                    run_time=0.4
                )
                
                exp_text = f"Comparando {array[j]} (índice {j}) com o pivô {pivot}"
                if array[j] < pivot:
                    exp_text += f"\n{array[j]} < {pivot}: será movido para a esquerda"
                else:
                    exp_text += f"\n{array[j]} ≥ {pivot}: permanece à direita"
                
                update_msg(exp_text)
                self.wait(2.5)
                
                if array[j] < pivot:
                    i += 1
                    if i != j:
                        # Troca arr[i] com arr[j]
                        update_msg(f"Trocando {array[i]} (índice {i}) ↔ {array[j]} (índice {j})")
                        
                        # Destaca ambos em verde antes da troca
                        self.play(
                            squares[i].animate.set_fill(GREEN, opacity=0.8),
                            squares[j].animate.set_fill(GREEN, opacity=0.8),
                            run_time=0.5
                        )
                        self.wait(1)
                        
                        # Realiza a troca visual (SEM mover os índices)
                        distance = (j - i) * 1.0
                        self.play(
                            squares[i].animate.shift(RIGHT * distance),
                            squares[j].animate.shift(LEFT * distance),
                            numbers[i].animate.shift(RIGHT * distance),
                            numbers[j].animate.shift(LEFT * distance),
                            # ÍNDICES PERMANECEM FIXOS
                            run_time=1.2
                        )
                        
                        # Atualiza as referências
                        squares.submobjects[i], squares.submobjects[j] = squares.submobjects[j], squares.submobjects[i]
                        numbers.submobjects[i], numbers.submobjects[j] = numbers.submobjects[j], numbers.submobjects[i]
                        array[i], array[j] = array[j], array[i]
                        
                        self.wait(0.5)
                        # Restaura cor do i
                        self.play(squares[i].animate.set_fill(BLUE, opacity=0.5), run_time=0.2)
                
                # Volta j para azul (exceto se for o pivô)
                if j != pivot_idx:
                    self.play(
                        squares[j].animate.set_fill(BLUE, opacity=0.5),
                        run_time=0.2
                    )
            
            # Coloca o pivô na posição correta
            final_pivot_pos = i + 1
            update_msg(f"Colocando o pivô {pivot} na posição final {final_pivot_pos}")
            self.wait(1.5)
            
            if final_pivot_pos != high:
                self.play(
                    squares[final_pivot_pos].animate.set_fill(GREEN, opacity=0.8),
                    run_time=0.5
                )
                self.wait(0.8)
                
                distance = (high - final_pivot_pos) * 1.0
                self.play(
                    squares[final_pivot_pos].animate.shift(RIGHT * distance),
                    squares[high].animate.shift(LEFT * distance),
                    numbers[final_pivot_pos].animate.shift(RIGHT * distance),
                    numbers[high].animate.shift(LEFT * distance),
                    # ÍNDICES PERMANECEM FIXOS
                    run_time=1.2
                )
                
                squares.submobjects[final_pivot_pos], squares.submobjects[high] = squares.submobjects[high], squares.submobjects[final_pivot_pos]
                numbers.submobjects[final_pivot_pos], numbers.submobjects[high] = numbers.submobjects[high], numbers.submobjects[final_pivot_pos]
                array[final_pivot_pos], array[high] = array[high], array[final_pivot_pos]
            
            # Marca o pivô como ordenado (TEAL)
            self.play(
                squares[final_pivot_pos].animate.set_fill(TEAL, opacity=0.8),
                FadeOut(brace_group),
                run_time=0.6
            )
            self.wait(1)
            
            return final_pivot_pos
        
        # Função recursiva do Quick Sort
        def quick_sort(low, high, depth=0):
            if low < high:
                # Explicação da partição
                update_msg(f"Processando sublista do índice {low} ao {high}")
                self.wait(1.5)
                
                # Particiona e obtém o índice do pivô
                pi = partition(low, high)
                
                # Recursão para a esquerda do pivô
                if low < pi - 1:
                    update_msg("→ Ordenando sublista à ESQUERDA do pivô")
                    self.wait(2.5)  # AUMENTADO de 1.2 para 2.5 segundos
                    quick_sort(low, pi - 1, depth + 1)
                
                # Recursão para a direita do pivô
                if pi + 1 < high:
                    update_msg("→ Ordenando sublista à DIREITA do pivô")
                    self.wait(2.5)  # AUMENTADO de 1.2 para 2.5 segundos
                    quick_sort(pi + 1, high, depth + 1)
            
            elif low == high:
                # CASO BASE: Sublista de 1 elemento já está ordenada
                update_msg(f"Elemento único no índice {low}: já está ordenado")
                self.play(squares[low].animate.set_fill(TEAL, opacity=0.8), run_time=0.4)
                self.wait(0.8)
        
        # Chama o Quick Sort
        quick_sort(0, n - 1)
        
        # Finalização: converte todos para verde
        update_msg("Quick Sort Concluído! Array totalmente ordenado.")
        self.play(
            *[squares[k].animate.set_fill(GREEN, opacity=0.8) for k in range(n)],
            run_time=1.5
        )
        self.wait(2)
        
        # Remove elementos visuais para mostrar explicação final
        self.play(
            FadeOut(main_group),
            FadeOut(indices),
            FadeOut(title),
            FadeOut(self.explanation),
            run_time=0.8
        )
        self.wait(0.5)
        
        # Explicação final do algoritmo
        final_title = Text("Resumo: Quick Sort", font_size=36, color=GOLD).to_edge(UP)
        
        final_text = (
            "• Estratégia: Dividir para Conquistar\n\n"
            "• Escolhe um pivô e particiona a lista:\n"
            "  - Menores que o pivô → Esquerda\n"
            "  - Maiores que o pivô → Direita\n\n"
            "• Aplica recursivamente às sublistas até ordenar\n\n"
            "• Complexidade:\n"
            "  - Melhor/Médio caso: O(n log n)\n"
            "  - Pior caso: O(n²) — quando pivô sempre é extremo\n\n"
            "• Um dos algoritmos mais rápidos na prática!"
        )
        final_explanation = Paragraph(
            final_text,
            alignment="left",
            font_size=20,
            line_spacing=0.8,
            font=FONT_MONO
        ).move_to(ORIGIN)
        
        self.play(Write(final_title), run_time=1)
        self.play(FadeIn(final_explanation), run_time=1.5)
        self.wait(10)
        
        self.play(FadeOut(final_explanation), FadeOut(final_title), run_time=1)
        self.wait(2)