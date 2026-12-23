from manim import *
from dsa_manim.components.caption import build_paragraph_caption
from dsa_manim.params import get_int_list
from dsa_manim.theme import FONT_MONO

class MergeSortScene(Scene):
    def construct(self):
        # 1. Configuração Inicial
        array = get_int_list([6, 3, 8, 5, 2, 7, 4, 1]) 
        n = len(array)
        
        spacing = 0.9
        start_x = - (n * spacing) / 2 + spacing/2
        
        blocks = []
        for i, num in enumerate(array):
            square = Square(side_length=0.7).set_fill(BLUE, opacity=0.5)
            number = Text(str(num), font=FONT_MONO, font_size=28).move_to(square.get_center())
            group = VGroup(square, number).move_to(RIGHT * (start_x + i * spacing) + UP * 2.5)
            blocks.append(group)
        
        explanation = Paragraph(
            "Iniciando Merge Sort: Dividir para Conquistar",
            alignment="center", font=FONT_MONO, font_size=24
        ).to_edge(DOWN, buff=0.5)
        
        title = Text("Merge Sort", font_size=36, color=BLUE).to_edge(UP)

        self.play(
            *[FadeIn(b) for b in blocks],
            Write(explanation),
            Write(title)
        )
        self.wait(2)

        # Chamada da função recursiva
        self.merge_sort_visual(blocks, 0, n - 1, 1, spacing, explanation)
        
        # Finalização da ordenação
        self.play(FadeOut(explanation))
        final_label = Text("Ordenação Concluída!", color=GREEN, font_size=32).to_edge(DOWN, buff=1)
        self.play(
            *[b[0].animate.set_fill(GREEN, opacity=0.8) for b in blocks],
            Write(final_label)
        )
        self.wait(2)
        
        # Transição para explicação teórica
        self.play(
            FadeOut(VGroup(*blocks)),
            FadeOut(final_label),
            FadeOut(title),
            run_time=1
        )
        self.show_final_explanation()

    def update_text(self, text_obj, new_content):
        new_text = build_paragraph_caption(
            new_content, font_size=22
        ).move_to(text_obj.get_center())
        self.play(Transform(text_obj, new_text), run_time=0.6)

    def show_final_explanation(self):
        title = Text("Resumo: Merge Sort", font_size=36, color=BLUE).to_edge(UP)
        
        text_content = (
            "• Estratégia: Dividir para Conquistar (Divide & Conquer)\n\n"
            "• Passo 1 (Divisão): Divide a lista recursivamente ao meio\n"
            "  até ter sublistas de 1 elemento (já ordenadas).\n\n"
            "• Passo 2 (Conquista/Merge): Reconstrói a lista mesclando\n"
            "  as sublistas de forma ordenada.\n\n"
            "• Complexidade: O(n log n) em todos os casos.\n"
            "  (Muito eficiente para grandes volumes de dados)"
        )
        
        body = Paragraph(
            text_content, alignment="left", font=FONT_MONO, font_size=22, line_spacing=0.8
        ).move_to(ORIGIN)
        
        self.play(Write(title), run_time=1)
        self.play(FadeIn(body), run_time=2)
        self.wait(10)

    def merge_sort_visual(self, blocks, start_index, end_index, depth, spacing, exp_obj):
        if start_index >= end_index:
            return

        split = (start_index + end_index) // 2
        
        # --- ETAPA 1: DIVISÃO ---
        sub_left = blocks[start_index : split + 1]
        sub_right = blocks[split + 1 : end_index + 1]
        
        self.update_text(exp_obj, f"Dividindo: Esquerda [{start_index}-{split}] | Direita [{split+1}-{end_index}]")
        self.wait(1.5)
        
        shift_x = 0.5
        
        self.play(
            *[b.animate.shift(DOWN * 1.5 + LEFT * shift_x) for b in sub_left],
            *[b.animate.shift(DOWN * 1.5 + RIGHT * shift_x) for b in sub_right],
            run_time=1.0
        )
        self.wait(1.5)

        # Recursão
        self.merge_sort_visual(blocks, start_index, split, depth + 1, spacing, exp_obj)
        self.merge_sort_visual(blocks, split + 1, end_index, depth + 1, spacing, exp_obj)

        # --- ETAPA 2: MESCLAGEM (Merge) ---
        self.update_text(exp_obj, f"Mesclando sublistas ordenadas...")
        self.wait(1.5)
        
        n1 = split - start_index + 1
        n2 = end_index - split
        
        left_side = []
        right_side = []
        
        for idx in range(n1):
            left_side.append(blocks[start_index + idx])
        for idx in range(n2):
            right_side.append(blocks[split + idx + 1])
        
        parent_y = 2.5 - (depth - 1) * 1.5
        start_x_global = - (len(blocks) * spacing) / 2 + spacing/2
        
        i = 0
        j = 0
        
        for k in range(start_index, end_index + 1):
            target_pos = RIGHT * (start_x_global + k * spacing) + UP * parent_y
            
            chosen = None
            
            # Lógica de escolha
            if i >= len(left_side):
                chosen = right_side[j]
                self.update_text(exp_obj, f"Copiando restante da direita: {chosen[1].text}")
                j += 1
            elif j >= len(right_side):
                chosen = left_side[i]
                self.update_text(exp_obj, f"Copiando restante da esquerda: {chosen[1].text}")
                i += 1
            else:
                val_l = int(left_side[i][1].text)
                val_r = int(right_side[j][1].text)
                
                self.update_text(exp_obj, f"Comparando: {val_l} vs {val_r}")
                
                self.play(
                    left_side[i][0].animate.set_fill(YELLOW, opacity=0.8),
                    right_side[j][0].animate.set_fill(YELLOW, opacity=0.8),
                    run_time=0.4
                )
                self.wait(1.5)
                
                if val_l <= val_r:
                    chosen = left_side[i]
                    self.update_text(exp_obj, f"{val_l} ≤ {val_r} → Escolhendo {val_l}")
                    i += 1
                else:
                    chosen = right_side[j]
                    self.update_text(exp_obj, f"{val_r} < {val_l} → Escolhendo {val_r}")
                    j += 1
                
                # Reseta cor dos comparados (o escolhido ficará verde na próxima animação)
                if i < len(left_side):
                     self.play(left_side[i-1 if val_l <= val_r else i][0].animate.set_fill(BLUE, opacity=0.5), run_time=0.1)
                if j < len(right_side):
                     self.play(right_side[j if val_l <= val_r else j-1][0].animate.set_fill(BLUE, opacity=0.5), run_time=0.1)

            # Usando generate_target para mover o grupo E mudar a cor do quadrado simultaneamente
            chosen.generate_target()
            chosen.target.move_to(target_pos)
            chosen.target.set_z_index(10)
            chosen.target[0].set_fill(GREEN, opacity=0.7) # Altera a cor do quadrado no alvo
            
            self.play(MoveToTarget(chosen), run_time=0.8)
            
            blocks[k] = chosen
        
        # Restaura cor azul para indicar que o segmento está mesclado mas aguardando próximos passos
        self.wait(0.3)
        self.play(
            *[b[0].animate.set_fill(BLUE, opacity=0.5) for b in blocks[start_index:end_index+1]],
            run_time=0.4
        )
        self.wait(1.5)