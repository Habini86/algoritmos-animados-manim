from manim import *
from dsa_manim.theme import FONT_MONO

class BinaryTreeTraversalsScene(MovingCameraScene):
    def construct(self):
        # Título
        title = Text("Percursos em Árvores Binárias", font_size=36, font=FONT_MONO)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Definir a estrutura da árvore pequena (diminuindo o tamanho)
        nodes = {
            'A': {'pos': ORIGIN, 'value': 'A'},
            'B': {'pos': LEFT * 1.5 + DOWN * 1.5, 'value': 'B'},
            'C': {'pos': RIGHT * 1.5 + DOWN * 1.5, 'value': 'C'},
            'D': {'pos': LEFT * 2.25 + DOWN * 3, 'value': 'D'},
            'E': {'pos': LEFT * 0.75 + DOWN * 3, 'value': 'E'},
            'F': {'pos': RIGHT * 2.25 + DOWN * 3, 'value': 'F'}
        }

        # Criar círculos para os nós e salvar referências
        node_objects = VGroup()
        self.node_dict = {}
        for key, data in nodes.items():
            circle = Circle(radius=0.4, color=WHITE, fill_opacity=0.3, stroke_width=2)
            circle.set_fill(BLUE, opacity=0.5)
            circle.move_to(data['pos'])
            
            # Texto com fundo para melhor visibilidade
            text = Text(data['value'], font_size=28, font=FONT_MONO, color=WHITE, weight=BOLD)
            text.move_to(circle.get_center())
            
            # Adiciona um fundo circular escuro atrás do texto
            text_bg = Circle(radius=0.3, color=BLACK, fill_opacity=0.95, stroke_width=0)
            text_bg.move_to(circle.get_center())
            
            node = VGroup(circle, text_bg, text)
            node_objects.add(node)
            self.node_dict[key] = node

        # Criar arestas com cor mais suave
        edges = VGroup()
        edges.add(Line(nodes['A']['pos'], nodes['B']['pos'], color=GRAY, stroke_width=2.5))
        edges.add(Line(nodes['A']['pos'], nodes['C']['pos'], color=GRAY, stroke_width=2.5))
        edges.add(Line(nodes['B']['pos'], nodes['D']['pos'], color=GRAY, stroke_width=2.5))
        edges.add(Line(nodes['B']['pos'], nodes['E']['pos'], color=GRAY, stroke_width=2.5))
        edges.add(Line(nodes['C']['pos'], nodes['F']['pos'], color=GRAY, stroke_width=2.5))


        # Mover a árvore inteira para o centro (subir um pouco)
        node_objects.move_to(ORIGIN + UP * 1)
        edges.move_to(ORIGIN + UP * 1)

        # Adiciona os objetos na cena NA ORDEM CORRETA
        self.add(edges)
        for node in node_objects:
            self.add(node[0])  # Círculos
        for node in node_objects:
            self.add(node[1])  # Fundos dos textos
        for node in node_objects:
            self.add(node[2])  # Textos por último (ficam na frente)

        # Remover o título após a criação da árvore
        self.play(FadeOut(title), run_time=0.5)

        # Ajustar a câmera para focar na árvore (subir um pouco)
        self.play(self.camera.frame.animate.move_to(UP * 1.5), run_time=1)

        # Função auxiliar para mostrar o nome do percurso no topo
        def show_traversal(traversal_name, traversal_desc, color, order):
            # Texto fixo no topo com descrição (relativo à câmera)
            top_text = Text(f"{traversal_name}: {traversal_desc}", font_size=28, color=color, font=FONT_MONO)
            top_text.move_to(self.camera.frame.get_center() + UP * 2.5)
            self.play(FadeIn(top_text), run_time=0.5)

            # Texto dinâmico embaixo mostrando os nós visitados (relativo à câmera)
            visited = []
            dynamic_text = None  # Começa sem texto

            for node_key in order:
                visited.append(node_key)
                # Atualiza o texto dinâmico embaixo com as letras visitadas
                new_text = Text(
                    f"{traversal_name}: " + " → ".join(visited), 
                    font_size=24, 
                    font=FONT_MONO,
                    color=color
                )
                new_text.move_to(self.camera.frame.get_center() + DOWN * 2.8)
                
                node = self.node_dict[node_key]
                
                # Anima o destaque do nó e atualiza o texto
                if dynamic_text is None:
                    # Primeira iteração: apenas destaca o nó e adiciona o texto
                    self.play(
                        node[0].animate.set_fill(color, opacity=0.7),
                        node[0].animate.set_stroke(color, width=5),
                        node[1].animate.set_fill(color, opacity=0.9),
                        run_time=0.5
                    )
                    self.add(new_text)
                    dynamic_text = new_text
                else:
                    # Iterações seguintes: remove o texto antigo e adiciona o novo
                    self.play(
                        FadeOut(dynamic_text, run_time=0.2),
                        node[0].animate.set_fill(color, opacity=0.7),
                        node[0].animate.set_stroke(color, width=5),
                        node[1].animate.set_fill(color, opacity=0.9),
                        run_time=0.5
                    )
                    self.add(new_text)
                    dynamic_text = new_text
                
                self.wait(1.5)  # Tempo para visualizar o nó selecionado
                
                # Volta o nó ao estado normal
                self.play(
                    node[0].animate.set_fill(BLUE, opacity=0.5),
                    node[0].animate.set_stroke(WHITE, width=2),
                    node[1].animate.set_fill(BLACK, opacity=0.95),
                    run_time=0.3
                )
            
            self.wait(2)
            self.play(FadeOut(dynamic_text), FadeOut(top_text), run_time=0.5)

        # ========== PERCURSO PRÉ-ORDEM ==========
        show_traversal(
            "Pré-Ordem",
            "Raiz → Esquerda → Direita",
            GREEN,
            ['A', 'B', 'D', 'E', 'C', 'F']
        )

        # ========== PERCURSO EM ORDEM ==========
        show_traversal(
            "Em Ordem",
            "Esquerda → Raiz → Direita",
            YELLOW,
            ['D', 'B', 'E', 'A', 'C', 'F']
        )

        # ========== PERCURSO PÓS-ORDEM ==========
        show_traversal(
            "Pós-Ordem",
            "Esquerda → Direita → Raiz",
            RED,
            ['D', 'E', 'B', 'F', 'C', 'A']
        )

        # Remove a árvore antes da explicação final
        self.play(
            FadeOut(node_objects),
            FadeOut(edges),
            run_time=1
        )
        self.wait(0.5)

        # Explicação final
        final_text = (
            "Resumo dos Percursos:\n\n"
            "• Pré-ordem: Visita raiz primeiro, depois subárvores\n"
            "• Em ordem: Visita subárvore esquerda, raiz, direita\n"
            "• Pós-ordem: Visita subárvores primeiro, raiz por último\n\n"
            "Úteis para expressões, avaliação de árvores, etc."
        )
        final_explanation = Paragraph(
            final_text,
            alignment="left",
            font_size=20,
            line_spacing=0.8,
            font=FONT_MONO
        ).set(max_width=11)
        final_explanation.move_to(self.camera.frame.get_center())

        self.play(FadeIn(final_explanation), run_time=1.2)
        self.wait(10)

        self.play(FadeOut(final_explanation), run_time=1)
        self.wait(1)