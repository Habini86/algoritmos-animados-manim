from manim import *
from dsa_manim.theme import FONT_MONO, FONT_SANS
import math

# ==========================================
# CONFIGURAÇÕES E FUNÇÕES AUXILIARES
# ==========================================

def createNode(data, radius=0.4):
    """Cria um nó circular para a árvore"""
    data = str(data)
    node = VGroup()
    # Círculo azulado
    node_circle = Circle(radius=radius, color=WHITE, fill_opacity=0.3, stroke_width=2)
    node_circle.set_fill(BLUE, opacity=0.5)
    # Texto
    node_data = Text(data, font_size=24, font=FONT_MONO, color=WHITE, weight=BOLD)
    # Fundo escuro atrás do texto para melhor leitura sobre linhas
    node_bg = Circle(radius=0.3, color=BLACK, fill_opacity=0.6, stroke_width=0)
    node.add(node_circle, node_bg, node_data)
    return node

def createRectangleNode(data, width=1.0, height=0.6):
    """Cria um nó retangular para o array"""
    data = str(data)
    node = VGroup()
    node_rectangle = Rectangle(width=width, height=height, stroke_color=WHITE, stroke_width=2)
    node_rectangle.set_fill(BLUE, opacity=0.5)
    node_data = Text(data, font_size=20, font=FONT_MONO, color=WHITE, weight=BOLD)
    node.add(node_rectangle, node_data)
    return node

def swap_anim(first, second):
    """Gera a animação de troca visual"""
    first.generate_target()
    second.generate_target()
    first.target.move_to(second.get_center())
    second.target.move_to(first.get_center())

# ==========================================
# CLASSE PRINCIPAL DA CENA
# ==========================================

class HeapDidaticaScene(Scene):
    def construct(self):
        self.wait(1)
        # Configuração de texto explicativo (Legenda)
        self.caption = Text("", font_size=24, font=FONT_SANS, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.add(self.caption)

        # 1. Introdução
        self.intro_sequence()
        
        # 2. Construção (Heapify)
        self.heap_construction_demo()
        
        # 3. Inserção
        self.heap_insert_demo()
        
        # 4. Remoção
        self.heap_remove_demo()
        
        # 5. Heapsort
        self.heapsort_demo()
        
        # 6. Conclusão
        self.final_summary()

    def update_caption(self, text, wait_time=2):
        """Atualiza o texto explicativo na parte inferior"""
        new_caption = Text(text, font_size=24, font=FONT_SANS, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(Transform(self.caption, new_caption), run_time=0.5)
        self.wait(wait_time)

    # --- Funções de Criação de Estruturas ---

    def create_heap_tree(self, heap_array, base_pos=LEFT*3 + UP*0.5):
        tree_nodes = VGroup()
        tree_edges = VGroup()
        
        if not heap_array:
            return tree_nodes, tree_edges
        
        n = len(heap_array)
        positions = {}
        
        for i in range(n):
            level = math.floor(math.log2(i + 1))
            pos_in_level = i - (2**level - 1)
            total_in_level = 2**level
            
            # Espaçamento horizontal ajustado
            level_width = 5.0 / (1.7 ** level) 
            x = (pos_in_level - (total_in_level - 1) / 2) * level_width
            y = 1.5 - level * 1.5
            positions[i] = base_pos + RIGHT * x + UP * y
        
        for i, val in enumerate(heap_array):
            node = createNode(val)
            node.move_to(positions[i])
            tree_nodes.add(node)
            
        for i in range(1, n):
            parent_idx = (i - 1) // 2
            p1 = positions[parent_idx]
            p2 = positions[i]
            direction = p2 - p1
            length = np.linalg.norm(direction)
            if length > 0:
                unit = direction / length
                start = p1 + unit * 0.4
                end = p2 - unit * 0.4
                edge = Line(start, end, color=GRAY, stroke_width=2.5).set_z_index(-1)
                tree_edges.add(edge)
        
        return tree_nodes, tree_edges

    def create_heap_array(self, heap_array):
        """Cria o array vertical à direita (sem label)"""
        start_pos = RIGHT * 4.5 + UP * 2.5
        nodes_group = VGroup()
        
        for i, val in enumerate(heap_array):
            node = createRectangleNode(val)
            node.move_to(start_pos + DOWN * i * 0.7)
            
            # Índice pequeno à esquerda
            idx = Text(str(i), font_size=14, color=GRAY).next_to(node, LEFT, buff=0.1)
            node.add(idx)
            nodes_group.add(node)
        
        return nodes_group

    # --- Sequências da Animação ---

    def intro_sequence(self):
        title = Text("Estrutura de Dados: MAX-HEAP", font_size=40, color=BLUE).to_edge(UP)
        self.play(Write(title))
        
        self.update_caption("Heap é uma árvore binária quase completa.")
        self.update_caption("Na Max-Heap, o Pai é sempre MAIOR que os filhos.")
        self.update_caption("Vamos visualizar como ela organiza os dados.")
        
        self.play(FadeOut(title))

    def heap_construction_demo(self):
        title = Text("1. Construção (Heapify)", font_size=32, color=GREEN).to_edge(UP)
        self.play(FadeIn(title))
        
        heap_arr = [20, 15, 40, 10, 30, 5, 50]
        
        self.update_caption("Temos um array inicial desordenado.")
        
        tree_nodes, tree_edges = self.create_heap_tree(heap_arr)
        array_nodes = self.create_heap_array(heap_arr)
        
        self.play(FadeIn(tree_nodes), FadeIn(tree_edges), FadeIn(array_nodes))
        
        self.update_caption("O algoritmo 'Heapify' ajusta de baixo para cima.")
        
        n = len(heap_arr)
        # Loop reverso começando do último nó que é pai
        for i in range(n // 2 - 1, -1, -1):
            current = i
            
            # Destaque visual do nó atual
            self.play(tree_nodes[current][0].animate.set_stroke(YELLOW, width=4), run_time=0.5)
            
            while True:
                left = 2 * current + 1
                right = 2 * current + 2
                largest = current
                
                # Verifica filhos
                if left < n and heap_arr[left] > heap_arr[largest]:
                    largest = left
                if right < n and heap_arr[right] > heap_arr[largest]:
                    largest = right
                
                if largest == current:
                    self.update_caption(f"O nó {heap_arr[current]} está correto (maior que filhos).", 1.5)
                    self.play(tree_nodes[current][0].animate.set_stroke(WHITE, width=2))
                    break
                
                # Precisa trocar
                self.update_caption(f"{heap_arr[current]} é menor que o filho {heap_arr[largest]}. Trocando!", 2)
                
                # Destaque para troca
                self.play(
                    tree_nodes[current][0].animate.set_fill(YELLOW, opacity=0.8),
                    tree_nodes[largest][0].animate.set_fill(ORANGE, opacity=0.8),
                    run_time=0.5
                )
                
                # Animação de troca
                swap_anim(tree_nodes[current], tree_nodes[largest])
                swap_anim(array_nodes[current], array_nodes[largest])
                
                self.play(
                    MoveToTarget(tree_nodes[current]),
                    MoveToTarget(tree_nodes[largest]),
                    MoveToTarget(array_nodes[current]),
                    MoveToTarget(array_nodes[largest]),
                    run_time=1.5
                )
                
                # Sincronização Lógica e Visual (Crucial!)
                heap_arr[current], heap_arr[largest] = heap_arr[largest], heap_arr[current]
                tree_nodes[current], tree_nodes[largest] = tree_nodes[largest], tree_nodes[current]
                array_nodes[current], array_nodes[largest] = array_nodes[largest], array_nodes[current]
                
                # Restaura cores
                self.play(
                    tree_nodes[current][0].animate.set_fill(BLUE, opacity=0.5).set_stroke(WHITE, width=2),
                    tree_nodes[largest][0].animate.set_fill(BLUE, opacity=0.5).set_stroke(WHITE, width=2),
                    run_time=0.5
                )
                
                current = largest
        
        self.update_caption("Heap construída! Veja que todo pai > filhos.")
        self.wait(2)
        
        # Limpeza
        self.play(FadeOut(Group(tree_nodes, tree_edges, array_nodes, title)))

    def heap_insert_demo(self):
        title = Text("2. Inserção", font_size=32, color=GREEN).to_edge(UP)
        self.play(FadeIn(title))
        
        # Heap Inicial Válida
        heap_arr = [50, 30, 40, 10, 20, 5, 15]
        tree_nodes, tree_edges = self.create_heap_tree(heap_arr)
        array_nodes = self.create_heap_array(heap_arr)
        self.add(tree_nodes, tree_edges, array_nodes)
        
        # Novo valor
        new_val = 60
        self.update_caption(f"Vamos inserir o valor {new_val}.")
        
        # 1. Adicionar no fim
        heap_arr.append(new_val)
        n = len(heap_arr)
        
        # Cria visual
        new_node = createNode(new_val)
        # Posição calculada
        level = math.floor(math.log2(n))
        pos_in_level = (n - 1) - (2**level - 1)
        total_in_level = 2**level
        level_width = 5.0 / (1.7 ** level)
        x = (pos_in_level - (total_in_level - 1) / 2) * level_width
        y = 1.5 - level * 1.5
        target_pos = LEFT*3 + UP*0.5 + RIGHT * x + UP * y
        
        new_node.move_to(target_pos + DOWN)
        
        # Cria no array
        new_rect = createRectangleNode(new_val)
        last_rect = array_nodes[-1]
        new_rect.move_to(last_rect.get_center() + DOWN * 0.7)
        idx = Text(str(n-1), font_size=14, color=GRAY).next_to(new_rect, LEFT, buff=0.1)
        new_rect.add(idx)
        
        self.update_caption("1º Passo: Adicionar na primeira posição livre (final).")
        
        self.play(FadeIn(new_node), new_node.animate.move_to(target_pos), FadeIn(new_rect), run_time=1.5)
        tree_nodes.add(new_node)
        array_nodes.add(new_rect)
        
        # Desenha linha
        parent_idx = (n - 2) // 2
        p1 = tree_nodes[parent_idx].get_center()
        p2 = new_node.get_center()
        edge = Line(p1, p2, color=GRAY, stroke_width=2.5).set_z_index(-1)
        # Ajuste visual
        direction = p2 - p1
        unit = direction / np.linalg.norm(direction)
        edge.put_start_and_end_on(p1 + unit*0.4, p2 - unit*0.4)
        
        tree_edges.add(edge)
        self.play(Create(edge))
        
        # 2. Bubble Up
        self.update_caption("2º Passo: 'Subir' (Bubble-up) se for maior que o pai.")
        
        current_idx = n - 1
        while current_idx > 0:
            parent_idx = (current_idx - 1) // 2
            
            if heap_arr[current_idx] <= heap_arr[parent_idx]:
                self.update_caption("Menor que o pai. Posição correta!", 2)
                break
            
            self.update_caption(f"{heap_arr[current_idx]} > Pai ({heap_arr[parent_idx]}). Trocando posições.", 2)
            
            swap_anim(tree_nodes[current_idx], tree_nodes[parent_idx])
            swap_anim(array_nodes[current_idx], array_nodes[parent_idx])
            
            self.play(
                MoveToTarget(tree_nodes[current_idx]),
                MoveToTarget(tree_nodes[parent_idx]),
                MoveToTarget(array_nodes[current_idx]),
                MoveToTarget(array_nodes[parent_idx]),
                run_time=1.2
            )
            
            # Sync
            heap_arr[current_idx], heap_arr[parent_idx] = heap_arr[parent_idx], heap_arr[current_idx]
            tree_nodes[current_idx], tree_nodes[parent_idx] = tree_nodes[parent_idx], tree_nodes[current_idx]
            array_nodes[current_idx], array_nodes[parent_idx] = array_nodes[parent_idx], array_nodes[current_idx]
            
            current_idx = parent_idx
            
        self.update_caption("Elemento inserido corretamente.")
        self.wait(2)
        self.play(FadeOut(Group(tree_nodes, tree_edges, array_nodes, title)))

    def heap_remove_demo(self):
        title = Text("3. Remoção (Extract Max)", font_size=32, color=RED).to_edge(UP)
        self.play(FadeIn(title))
        
        # Heap
        heap_arr = [60, 50, 40, 10, 20, 5, 30]
        tree_nodes, tree_edges = self.create_heap_tree(heap_arr)
        array_nodes = self.create_heap_array(heap_arr)
        self.add(tree_nodes, tree_edges, array_nodes)
        
        self.update_caption("Na fila de prioridade, removemos sempre a Raiz (Max).")
        
        # Destacar Raiz
        self.play(tree_nodes[0][0].animate.set_fill(RED, opacity=0.8), run_time=1)
        
        # Troca
        last_idx = len(heap_arr) - 1
        last_val = heap_arr[last_idx]
        self.update_caption(f"1º: Trocamos a Raiz com o último elemento ({last_val}).", 2.5)
        
        swap_anim(tree_nodes[0], tree_nodes[last_idx])
        swap_anim(array_nodes[0], array_nodes[last_idx])
        
        self.play(
            MoveToTarget(tree_nodes[0]),
            MoveToTarget(tree_nodes[last_idx]),
            MoveToTarget(array_nodes[0]),
            MoveToTarget(array_nodes[last_idx]),
            run_time=1.5
        )
        
        # Sync obrigatório
        tree_nodes[0], tree_nodes[last_idx] = tree_nodes[last_idx], tree_nodes[0]
        array_nodes[0], array_nodes[last_idx] = array_nodes[last_idx], array_nodes[0]
        heap_arr[0], heap_arr[last_idx] = heap_arr[last_idx], heap_arr[0]
        
        # Remover
        self.update_caption("2º: Removemos o antigo máximo do final.", 2)
        
        obj_rem = tree_nodes[last_idx]
        rect_rem = array_nodes[last_idx]
        edge_rem = tree_edges[-1] # Simplificação válida para heap completa
        
        self.play(FadeOut(obj_rem), FadeOut(rect_rem), FadeOut(edge_rem))
        
        tree_nodes.remove(obj_rem)
        array_nodes.remove(rect_rem)
        tree_edges.remove(edge_rem)
        heap_arr.pop()
        
        # Bubble Down
        self.update_caption("3º: Ajustar a nova raiz (Bubble-down).", 2)
        
        current = 0
        n = len(heap_arr)
        self.play(tree_nodes[0][0].animate.set_fill(BLUE, opacity=0.5))
        
        while True:
            left = 2 * current + 1
            right = 2 * current + 2
            largest = current
            
            if left < n and heap_arr[left] > heap_arr[largest]:
                largest = left
            if right < n and heap_arr[right] > heap_arr[largest]:
                largest = right
                
            if largest == current:
                break
                
            self.update_caption(f"{heap_arr[current]} < Filho {heap_arr[largest]}. Trocando.", 2)
            
            swap_anim(tree_nodes[current], tree_nodes[largest])
            swap_anim(array_nodes[current], array_nodes[largest])
            
            self.play(
                MoveToTarget(tree_nodes[current]),
                MoveToTarget(tree_nodes[largest]),
                MoveToTarget(array_nodes[current]),
                MoveToTarget(array_nodes[largest]),
                run_time=1.2
            )
            
            # Sync
            heap_arr[current], heap_arr[largest] = heap_arr[largest], heap_arr[current]
            tree_nodes[current], tree_nodes[largest] = tree_nodes[largest], tree_nodes[current]
            array_nodes[current], array_nodes[largest] = array_nodes[largest], array_nodes[current]
            
            current = largest
            
        self.update_caption("Heap restaurada com sucesso.")
        self.wait(2)
        self.play(FadeOut(Group(tree_nodes, tree_edges, array_nodes, title)))

    def heapsort_demo(self):
        title = Text("4. Heapsort", font_size=32, color=GOLD).to_edge(UP)
        self.play(FadeIn(title))
        
        heap_arr = [50, 40, 30, 10, 20]
        self.update_caption("O Heapsort usa a remoção repetida para ordenar.")
        
        tree_nodes, tree_edges = self.create_heap_tree(heap_arr)
        array_nodes = self.create_heap_array(heap_arr)
        self.add(tree_nodes, tree_edges, array_nodes)
        self.wait(1)
        
        n = len(heap_arr)
        
        # Loop do Heapsort
        for i in range(n - 1, 0, -1):
            # Troca Raiz com Fim
            self.update_caption(f"Move o maior ({heap_arr[0]}) para o fim ordenado.", 1.5)
            
            swap_anim(tree_nodes[0], tree_nodes[i])
            swap_anim(array_nodes[0], array_nodes[i])
            
            self.play(
                MoveToTarget(tree_nodes[0]),
                MoveToTarget(tree_nodes[i]),
                MoveToTarget(array_nodes[0]),
                MoveToTarget(array_nodes[i]),
                run_time=1
            )
            
            # Sync
            heap_arr[0], heap_arr[i] = heap_arr[i], heap_arr[0]
            tree_nodes[0], tree_nodes[i] = tree_nodes[i], tree_nodes[0]
            array_nodes[0], array_nodes[i] = array_nodes[i], array_nodes[0]
            
            # Marca verde (Ordenado)
            self.play(
                tree_nodes[i][0].animate.set_fill(GREEN, opacity=0.8),
                array_nodes[i][0].animate.set_fill(GREEN, opacity=0.8),
                run_time=0.5
            )
            
            # Bubble Down na parte não ordenada
            if i > 1: # Só precisa explicar se não for o último
                self.update_caption("Reorganiza a parte restante...", 1)
            
            heap_size = i
            current = 0
            
            while True:
                left = 2 * current + 1
                right = 2 * current + 2
                largest = current
                
                if left < heap_size and heap_arr[left] > heap_arr[largest]:
                    largest = left
                if right < heap_size and heap_arr[right] > heap_arr[largest]:
                    largest = right
                    
                if largest == current:
                    break
                    
                swap_anim(tree_nodes[current], tree_nodes[largest])
                swap_anim(array_nodes[current], array_nodes[largest])
                
                self.play(
                    MoveToTarget(tree_nodes[current]),
                    MoveToTarget(tree_nodes[largest]),
                    MoveToTarget(array_nodes[current]),
                    MoveToTarget(array_nodes[largest]),
                    run_time=0.6 # Um pouco mais rápido no sort
                )
                
                heap_arr[current], heap_arr[largest] = heap_arr[largest], heap_arr[current]
                tree_nodes[current], tree_nodes[largest] = tree_nodes[largest], tree_nodes[current]
                array_nodes[current], array_nodes[largest] = array_nodes[largest], array_nodes[current]
                
                current = largest
        
        # Marca último
        self.play(
            tree_nodes[0][0].animate.set_fill(GREEN, opacity=0.8),
            array_nodes[0][0].animate.set_fill(GREEN, opacity=0.8)
        )
        
        self.update_caption("Array totalmente ordenado! [10, 20, 30, 40, 50]")
        self.wait(3)
        self.play(FadeOut(Group(tree_nodes, tree_edges, array_nodes, title)))

    def final_summary(self):
        title = Text("Resumo Final", font_size=36).to_edge(UP)
        self.play(Write(title))
        
        bullets = VGroup(
            Text("• Construção (Heapify): O(n)", font_size=24),
            Text("• Inserção: O(log n) - Bubble Up", font_size=24),
            Text("• Remoção Máx: O(log n) - Bubble Down", font_size=24),
            Text("• Heapsort: O(n log n)", font_size=24)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(ORIGIN)
        
        self.play(FadeIn(bullets, lag_ratio=0.5))
        self.update_caption("Fim da apresentação.", 2)
        self.wait(3)