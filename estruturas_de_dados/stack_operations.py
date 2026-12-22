from manim import *
from dsa_manim.theme import FONT_MONO

class StackOperationsScene(Scene):
    def construct(self):
        # --- CONFIGURAÇÃO INICIAL ---
        # Título
        title = Text("Operações em Pilha (Stack)", font_size=36, font=FONT_MONO).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Configurações da pilha
        self.max_size = 5
        self.box_height = 0.8
        self.box_width = 2
        self.spacing = 0.1
        self.stack_data = [] # Lista lógica
        self.stack_mobjects = VGroup() # Lista visual (VGroup para facilitar manipulação)

        # Base da Pilha
        self.stack_base = Rectangle(
            height=self.box_height * self.max_size + self.spacing * (self.max_size - 1),
            width=self.box_width,
            color=WHITE, fill_opacity=0
        ).move_to(ORIGIN) # Centralizado inicialmente

        # Mover a pilha levemente para a esquerda para caber o texto final depois
        self.stack_group = VGroup(self.stack_base).shift(LEFT * 2)

        # Labels ([0], [1]...)
        labels = VGroup()
        for i in range(self.max_size):
            y_pos = -self.box_height * (self.max_size - 1) / 2 + i * (self.box_height + self.spacing)
            label = Text(f"[{i}]", font_size=20, font=FONT_MONO, color=GRAY)
            # Posiciona relativo à base (que já foi movida)
            label.next_to(self.stack_base, LEFT, buff=0.5).shift(UP * y_pos)
            labels.add(label)
        
        self.stack_group.add(labels)

        # Indicador TOP
        self.top_indicator = Text(" ← TOP ", font_size=24, color=YELLOW, font=FONT_MONO)
        # Posição inicial do TOP (fundo da pilha)
        initial_top_y = -self.box_height * (self.max_size - 1) / 2
        self.top_indicator.next_to(self.stack_base, RIGHT, buff=0.5).shift(DOWN * self.box_height/2 + UP * initial_top_y)
        
        # Renderiza estrutura vazia
        self.play(Create(self.stack_base), Write(labels))
        self.wait(1)

        # Variável para controlar o texto de explicação atual
        self.current_explanation = None

        # --- OPERAÇÕES ---
        
        # 1. PUSH
        self.explain("PUSH: Adiciona elemento no TOPO.\nComplexidade: O(1)")
        values = [10, 20, 30, 40, 50]
        for val in values:
            self.animate_push(val)
        
        # 2. PEEK
        self.explain("PEEK: Consulta o TOPO sem remover.\nÚtil para verificar o próximo passo.")
        self.animate_peek()

        # 3. POP
        self.explain("POP: Remove e retorna o elemento do TOPO.\nLIFO: Last In, First Out.")
        for _ in range(3):
            self.animate_pop()

        # --- FINALIZAÇÃO ---
        # Movemos a pilha para a esquerda e mostramos o resumo na direita
        # em vez de apagar tudo.
        self.play(FadeOut(self.current_explanation))
        
        final_text = (
            "RESUMO:\n\n"
            "• Estrutura LIFO\n"
            "• PUSH: O(1)\n"
            "• POP:  O(1)\n"
            "• PEEK: O(1)\n\n"
            "Usos: Ctrl+Z (Undo),\n"
            "Compiladores, Navegadores."
        )
        final_mobj = Paragraph(
            final_text, alignment="left", font=FONT_MONO, font_size=24
        ).next_to(self.stack_base, RIGHT, buff=2)

        self.play(Write(final_mobj))
        self.wait(8)

    # --- MÉTODOS AUXILIARES ---

    def explain(self, text):
        new_exp = Paragraph(
            text, alignment="center", font_size=24, font=FONT_MONO, color=WHITE
        ).to_edge(DOWN, buff=1)
        
        if self.current_explanation:
            self.play(FadeOut(self.current_explanation), run_time=0.3)
        
        self.play(FadeIn(new_exp), run_time=0.8)
        self.current_explanation = new_exp
        self.wait(2.5) # Tempo para ler a regra geral

    def get_y_pos(self, index):
        return -self.box_height * (self.max_size - 1) / 2 + index * (self.box_height + self.spacing)

    def update_top_indicator(self):
        if not self.stack_data:
             self.play(FadeOut(self.top_indicator), run_time=0.5)
             return

        target_y = self.get_y_pos(len(self.stack_data) - 1)
        target_pos = self.stack_base.get_right() + RIGHT * 0.5 + UP * target_y
        
        if len(self.stack_data) == 1 and self.top_indicator.get_fill_opacity() == 0:
             self.top_indicator.move_to(target_pos)
             self.play(FadeIn(self.top_indicator))
        else:
             self.play(self.top_indicator.animate.move_to(target_pos), run_time=0.5)

    def create_element(self, value, index):
        rect = Rectangle(
            height=self.box_height, width=self.box_width - 0.2,
            color=BLUE, fill_opacity=0.6
        )
        text = Text(str(value), font_size=28, font=FONT_MONO)
        text.move_to(rect.get_center())
        return VGroup(rect, text)

    def animate_push(self, value):
        # Texto específico da iteração
        detail_text = Text(f"Push({value})", font_size=20, color=GREEN).next_to(self.current_explanation, UP)
        self.play(FadeIn(detail_text), run_time=0.3)

        idx = len(self.stack_data)
        elem = self.create_element(value, idx)
        
        # Nasce na direita
        elem.move_to(self.stack_base.get_center() + UP * self.get_y_pos(idx) + RIGHT * 4)
        
        # Animação
        self.play(elem.animate.move_to(self.stack_base.get_center() + UP * self.get_y_pos(idx)), run_time=1)
        
        self.stack_data.append(value)
        self.stack_mobjects.add(elem)
        self.update_top_indicator()
        
        # Pisca
        self.play(elem[0].animate.set_fill(GREEN, 0.8), run_time=0.3)
        self.play(elem[0].animate.set_fill(BLUE, 0.6), run_time=0.3)
        self.play(FadeOut(detail_text), run_time=0.2)
        self.wait(0.5)

    def animate_peek(self):
        if not self.stack_data: return
        
        top_elem = self.stack_mobjects[-1]
        
        # Animação de cópia (visualizar sem remover)
        copy_elem = top_elem.copy()
        copy_elem[0].set_color(YELLOW) # Borda amarela
        
        self.play(copy_elem.animate.shift(RIGHT * 3), run_time=1)
        self.wait(1)
        self.play(copy_elem.animate.move_to(top_elem.get_center()), run_time=1)
        self.remove(copy_elem)
        self.wait(0.5)

    def animate_pop(self):
        if not self.stack_data: return
        
        top_elem = self.stack_mobjects[-1]
        val = self.stack_data[-1]

        detail_text = Text(f"Pop() -> {val}", font_size=20, color=RED).next_to(self.current_explanation, UP)
        self.play(FadeIn(detail_text), run_time=0.3)

        # Destaca erro/remoção
        self.play(top_elem[0].animate.set_fill(RED, 0.8), run_time=0.5)
        self.wait(0.5)
        
        # Sai da tela
        self.play(top_elem.animate.shift(RIGHT * 5), run_time=1)
        self.remove(top_elem)
        
        self.stack_data.pop()
        self.stack_mobjects.remove(top_elem)
        self.update_top_indicator()
        
        self.play(FadeOut(detail_text), run_time=0.2)
        self.wait(0.5)