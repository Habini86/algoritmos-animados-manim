from manim import *
from dsa_manim.theme import FONT_MONO

class QueueOperationsScene(Scene):
    def construct(self):
        # --- CONFIGURAÇÕES INICIAIS ---
        self.box_width = 1.2
        self.box_height = 0.8
        self.spacing = 0.1
        self.max_size = 5
        self.queue_data = [] # Lista lógica
        self.queue_visuals = VGroup() # Lista visual (Mobjects)
        
        # Título
        title = Text("Estrutura de Dados: Fila (Queue)", font_size=36, color=BLUE).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Base da Fila (Slots vazios)
        self.queue_base = VGroup()
        self.labels = VGroup()
        
        # Criação dos slots fixos e índices
        start_x = - (self.max_size * (self.box_width + self.spacing)) / 2 + (self.box_width/2)
        
        for i in range(self.max_size):
            pos = RIGHT * (start_x + i * (self.box_width + self.spacing))
            
            # Slot
            slot = Rectangle(
                width=self.box_width, height=self.box_height,
                color=GRAY, fill_opacity=0.2, stroke_width=2
            ).move_to(pos)
            self.queue_base.add(slot)
            
            # Índice
            idx = Text(f"[{i}]", font_size=18, color=GRAY).next_to(slot, DOWN, buff=0.2)
            self.labels.add(idx)

        # Indicadores
        self.front_arrow = Arrow(start=UP, end=DOWN, color=GREEN).scale(0.5)
        self.front_label = Text("FRONT", font_size=20, color=GREEN).next_to(self.front_arrow, UP, buff=0.1)
        self.front_group = VGroup(self.front_arrow, self.front_label)
        
        self.rear_arrow = Arrow(start=UP, end=DOWN, color=YELLOW).scale(0.5)
        self.rear_label = Text("REAR", font_size=20, color=YELLOW).next_to(self.rear_arrow, UP, buff=0.1)
        self.rear_group = VGroup(self.rear_arrow, self.rear_label)

        # Posicionamento inicial dos indicadores (acima do slot 0 e -1)
        self.front_group.next_to(self.queue_base[0], UP, buff=0.2)
        self.rear_group.next_to(self.queue_base[0], UP, buff=0.2).shift(LEFT * 1.5).set_opacity(0) # Escondido

        self.play(
            Create(self.queue_base),
            FadeIn(self.labels),
            FadeIn(self.front_group)
        )
        
        # Texto de explicação (Legenda)
        self.caption = Paragraph(
            "Fila: Estrutura FIFO (First In, First Out).\nInserções no fim, remoções no início.",
            alignment="center", font=FONT_MONO, font_size=22
        ).to_edge(DOWN, buff=0.5)
        self.play(Write(self.caption))
        self.wait(3)

        # --- OPERAÇÕES ---
        
        # 1. ENQUEUE
        values = [10, 20, 30, 40]
        for val in values:
            self.animate_enqueue(val)
            
        # 2. PEEK
        self.animate_peek()
        
        # 3. DEQUEUE
        self.animate_dequeue()
        self.animate_dequeue()
        
        # 4. ENQUEUE FINAL
        self.animate_enqueue(50)
        
        # --- RESUMO ---
        self.show_summary(title)

    def update_caption(self, text):
        new_caption = Paragraph(
            text, alignment="center", font=FONT_MONO, font_size=22
        ).to_edge(DOWN, buff=0.5)
        self.play(Transform(self.caption, new_caption), run_time=0.5)

    def create_element(self, value):
        rect = Rectangle(
            width=self.box_width - 0.1, height=self.box_height - 0.1,
            color=BLUE, fill_opacity=0.8, stroke_color=WHITE
        )
        text = Text(str(value), font=FONT_MONO, font_size=24, color=WHITE)
        return VGroup(rect, text)

    def animate_enqueue(self, value):
        if len(self.queue_data) >= self.max_size:
            self.update_caption("Erro: Fila cheia (Overflow)!")
            self.wait(1)
            return

        idx = len(self.queue_data)
        target_slot = self.queue_base[idx]
        
        self.update_caption(f"ENQUEUE({value}): Entra no final (índice {idx}).")
        
        # Cria elemento fora à direita
        element = self.create_element(value)
        element.move_to(target_slot.get_center() + RIGHT * 4)
        
        # Move para o slot
        self.play(FadeIn(element, shift=LEFT), run_time=0.5)
        self.play(element.animate.move_to(target_slot.get_center()), run_time=0.8)
        
        # Atualiza ponteiro REAR
        if idx == 0:
            self.rear_group.move_to(self.front_group.get_center())
            self.play(FadeIn(self.rear_group))
        else:
            self.play(self.rear_group.animate.next_to(target_slot, UP, buff=0.2))
            
        self.queue_data.append(value)
        self.queue_visuals.add(element)
        self.wait(1)

    def animate_peek(self):
        if not self.queue_data:
            return
            
        val = self.queue_data[0]
        elem = self.queue_visuals[0]
        
        self.update_caption(f"PEEK: O primeiro da fila é {val}. Ninguém sai.")
        
        # Destaque (levita e fica amarelo)
        original_pos = elem.get_center()
        self.play(
            elem.animate.shift(UP * 0.5).set_color(YELLOW),
            run_time=0.6
        )
        self.wait(1)
        self.play(
            elem.animate.move_to(original_pos).set_color(BLUE),
            run_time=0.6
        )
        self.wait(1)

    def animate_dequeue(self):
        if not self.queue_data:
            self.update_caption("Erro: Fila vazia (Underflow)!")
            return

        val = self.queue_data[0]
        elem = self.queue_visuals[0]
        
        self.update_caption(f"DEQUEUE: Removendo {val} do início (FRONT).")
        
        # Destaque de remoção (Vermelho)
        self.play(elem.animate.set_color(RED), run_time=0.4)
        
        # Sai da tela
        self.play(
            elem.animate.shift(LEFT * 2).set_opacity(0),
            run_time=0.8
        )
        self.remove(elem)
        
        # Atualiza estruturas de dados
        self.queue_data.pop(0)
        self.queue_visuals.remove(elem)
        
        # Deslocamento dos restantes (Shift Left)
        if self.queue_data:
            self.update_caption("Todos avançam uma posição na fila.")
            anims = []
            # Move elementos visuais
            for i, item in enumerate(self.queue_visuals):
                target = self.queue_base[i].get_center()
                anims.append(item.animate.move_to(target))
            
            # Move REAR para esquerda
            target_rear_slot = self.queue_base[len(self.queue_data)-1]
            anims.append(self.rear_group.animate.next_to(target_rear_slot, UP, buff=0.2))
            
            self.play(*anims, run_time=1.0)
        else:
            # Fila ficou vazia
            self.play(FadeOut(self.rear_group))
            
        self.wait(1)

    def show_summary(self, title_obj):
        self.play(
            FadeOut(self.queue_visuals),
            FadeOut(self.queue_base),
            FadeOut(self.labels),
            FadeOut(self.front_group),
            FadeOut(self.rear_group),
            FadeOut(self.caption)
        )
        
        summary_text = (
            "Resumo - Fila (Queue):\n\n"
            "• FIFO: First In, First Out\n"
            "• ENQUEUE: Insere no fim (O(1))\n"
            "• DEQUEUE: Remove do início (O(1) ou O(n)*)\n"
            "• PEEK: Consulta o início (O(1))\n\n"
            "*Em arrays simples, mover todos custa O(n).\n"
            "Filas reais usam índices circulares ou listas ligadas."
        )
        
        summary = Paragraph(
            summary_text, alignment="left", font=FONT_MONO, font_size=20
        ).move_to(ORIGIN)
        
        self.play(FadeIn(summary))
        self.wait(5)
        self.play(FadeOut(summary), FadeOut(title_obj))