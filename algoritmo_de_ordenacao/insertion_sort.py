from manim import *
from dsa_manim.params import get_int_list
from dsa_manim.theme import FONT_MONO

class InsertionSortScene(Scene):
    def construct(self):
        # 1. Configuração Inicial
        # Usamos uma lista menor para caber bem na tela com explicações
        array = get_int_list([5, 2, 4, 6, 1, 3]) 
        n = len(array)
        
        # Posições de referência (slots fixos na tela onde os blocos ficarão)
        # Vamos centralizar os slots
        start_x = - (n * 1.2) / 2 + 0.6
        slot_positions = [RIGHT * (start_x + i * 1.2) for i in range(n)]

        # Criação dos Objetos Visuais (Blocos = Quadrado + Número)
        blocks = []
        for i, num in enumerate(array):
            square = Square(side_length=1).set_fill(BLUE, opacity=0.5)
            number = Text(str(num), font=FONT_MONO).move_to(square.get_center())
            block = VGroup(square, number).move_to(slot_positions[i])
            blocks.append(block)
        
        # Índices Fixos (Chão)
        indices = VGroup(*[
            Text(f"[{i}]", font_size=18, color=GRAY, font=FONT_MONO)
            .next_to(slot_positions[i], DOWN, buff=0.7) # Buff maior para dar espaço
            for i in range(n)
        ])

        # Texto de status
        status_text = Paragraph(
            "Iniciando Insertion Sort...",
            alignment="center", font=FONT_MONO, font_size=24
        ).to_edge(UP, buff=1)

        # Renderiza cena inicial
        self.play(
            *[FadeIn(b) for b in blocks],
            FadeIn(indices),
            Write(status_text)
        )
        self.wait(2)

        # 2. Algoritmo Insertion Sort
        # Loop principal (começa do segundo elemento)
        for i in range(1, n):
            key_val = array[i]
            key_block = blocks[i] # O objeto visual que vamos mover
            
            # --- Passo A: Selecionar o Pivô (Levantar) ---
            new_text = f"Iteração {i}: Selecionamos o valor {key_val} (índice {i}).\nVamos encontrar a posição correta dele à esquerda."
            self.update_text(status_text, new_text)
            
            self.play(
                key_block.animate.set_color(YELLOW).shift(UP * 1.5), # Levanta o bloco
                run_time=1.5
            )
            self.wait(1)

            j = i - 1
            
            # --- Passo B: Comparações e Deslocamentos (Arrastar) ---
            while j >= 0 and array[j] > key_val:
                compare_val = array[j]
                compare_block = blocks[j]
                
                # Texto de comparação
                new_text = f"Comparando {key_val} com {compare_val}.\nComo {compare_val} > {key_val}, deslocamos {compare_val} para a direita."
                self.update_text(status_text, new_text)
                
                # Destaca quem está sendo comparado
                self.play(compare_block.animate.set_color(ORANGE), run_time=0.5)
                self.wait(1)
                
                # Move visualmente o bloco j para a posição j+1
                self.play(
                    compare_block.animate.move_to(slot_positions[j+1]),
                    run_time=1.2
                )
                
                # Atualiza a lista lógica de blocos e valores
                blocks[j+1] = blocks[j]
                array[j+1] = array[j]
                
                # Restaura cor
                self.play(compare_block.animate.set_color(BLUE), run_time=0.3)
                
                j -= 1
                self.wait(0.5)
            
            # Caso pare o loop
            if j >= 0:
                new_text = f"Comparando {key_val} com {array[j]}.\n{key_val} >= {array[j]}, então paramos aqui."
                self.update_text(status_text, new_text)
                # Destaque rápido para mostrar que comparou e validou
                self.play(blocks[j].animate.set_color(GREEN), run_time=0.5)
                self.play(blocks[j].animate.set_color(BLUE), run_time=0.3)
                self.wait(1)
            else:
                new_text = f"Chegamos ao início da lista."
                self.update_text(status_text, new_text)
                self.wait(1)

            # --- Passo C: Inserção (Descer) ---
            new_text = f"Inserimos {key_val} na posição {j+1} (o 'buraco' disponível)."
            self.update_text(status_text, new_text)
            
            # Coloca o pivô na posição correta
            blocks[j+1] = key_block
            array[j+1] = key_val
            
            self.play(
                key_block.animate.move_to(slot_positions[j+1]).set_color(BLUE),
                run_time=1.5
            )
            self.wait(1)
            
            # Marca visualmente a parte ordenada até agora (0 até i)
            # Opcional: piscar verde levemente
            sorted_subset = VGroup(*blocks[:i+1])
            self.play(sorted_subset.animate.set_color(GREEN), run_time=0.5)
            self.wait(0.5)
            self.play(sorted_subset.animate.set_color(BLUE), run_time=0.5)
            self.wait(1)

        # 3. Explicação Final
        final_text_str = (
            "Insertion Sort Concluído!\n\n"
            "Imagine organizar cartas na mão: pegamos uma carta,\n"
            "e a inserimos na posição correta entre as anteriores.\n"
            "Complexidade: O(n²) no pior caso."
        )
        self.play(FadeOut(status_text))
        
        final_explanation = Paragraph(
            final_text_str, alignment="center", font=FONT_MONO, font_size=24
        ).to_edge(UP, buff=1.5)
        
        # Remove os objetos para focar no texto, ou deixa-os embaixo
        self.play(
            FadeIn(final_explanation),
            *[b.animate.set_color(GREEN) for b in blocks], # Tudo verde para indicar sucesso
            run_time=2
        )
        self.wait(5)
        
        # Trigger para diagrama estático se o aluno quiser pausar e ver o conceito
        # 

    def update_text(self, text_obj, new_content):
        """Função auxiliar para trocar texto suavemente"""
        # Criamos um novo objeto temporário para pegar o layout correto, 
        # mas aplicamos a transformação no objeto original
        new_text = Paragraph(
            new_content, alignment="center", font=FONT_MONO, font_size=20
        ).move_to(text_obj.get_center())
        
        self.play(Transform(text_obj, new_text), run_time=0.8)