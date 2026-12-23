from manim import *
from dsa_manim.layouts.tree import (
    BSTNode as Node,
    depth_map_with_max as depth_map,
    inorder_positions,
    layout_positions,
    tree_arrow,
)
from dsa_manim.params import get_int_list
from dsa_manim.theme import FONT_MONO


class BSTInsercaoAnimada(Scene):
    def construct(self):
        # Adicionei um valor extra (0) para criar mais um nível de profundidade
        valores_para_inserir = get_int_list([7, 3, 9, 1, 5, 8, 10, 0])

        legenda = Text("BST — Inserção", font=FONT_MONO, font_size=28).to_edge(DOWN)
        self.play(Write(legenda), run_time=1.0)
        self.wait(0.5)

        root = None
        all_nodes = []

        def add_arrows_for(node):
            if node.left and node.arrow_left is None:
                node.arrow_left = always_redraw(
                    lambda n=node: tree_arrow(n, n.left)
                )
                self.add(node.arrow_left)
            if node.right and node.arrow_right is None:
                node.arrow_right = always_redraw(
                    lambda n=node: tree_arrow(n, n.right)
                )
                self.add(node.arrow_right)

        def highlight(node, color=BLUE, opacity=0.35, t=0.25):
            glow = (
                Circle(radius=node.radius)
                .move_to(node.mobj)
                .set_fill(color, opacity=opacity)
                .set_stroke(width=0)
            )
            self.play(FadeIn(glow), run_time=t)
            self.play(FadeOut(glow), run_time=t)

        def bst_insert(value, step_idx, total_steps):
            nonlocal root

            def step_text(msg):
                return Text(
                    f"Passo {step_idx}/{total_steps}: {msg}",
                    font=FONT_MONO,
                    font_size=24,
                    color=YELLOW,
                ).to_edge(DOWN)

            self.play(Transform(legenda, step_text(f"inserir {value}")), run_time=0.6)
            self.wait(0.3)

            new_node = Node(value)
            # Nasce no canto superior esquerdo, um pouco mais baixo para não cortar no topo
            new_node.mobj.move_to([-6.0, 3.1, 0])
            self.play(FadeIn(new_node.mobj), run_time=0.5)

            if root is None:
                root = new_node
                all_nodes.append(new_node)
                pos = layout_positions(root)
                self.play(new_node.mobj.animate.move_to(pos[root]), run_time=0.9)
                self.play(
                    Transform(legenda, step_text(f"inserido {value} como raiz")),
                    run_time=0.6,
                )
                self.wait(0.6)
                return

            cur = root
            while True:
                highlight(cur, color=YELLOW, opacity=0.25)
                if value < cur.value:
                    msg = step_text(f"{value} < {cur.value} → seguir à esquerda")
                    self.play(Transform(legenda, msg), run_time=0.6)
                    self.wait(0.3)
                    if cur.left is None:
                        cur.left = new_node
                        all_nodes.append(new_node)
                        add_arrows_for(cur)
                        break
                    cur = cur.left
                else:
                    msg = step_text(f"{value} ≥ {cur.value} → seguir à direita")
                    self.play(Transform(legenda, msg), run_time=0.6)
                    self.wait(0.3)
                    if cur.right is None:
                        cur.right = new_node
                        all_nodes.append(new_node)
                        add_arrows_for(cur)
                        break
                    cur = cur.right

            pos = layout_positions(root)
            self.play(new_node.mobj.animate.move_to([pos[new_node][0], 3.0, 0]), run_time=0.6)
            self.play(new_node.mobj.animate.move_to(pos[new_node]), run_time=0.7)

            anims = [n.mobj.animate.move_to(pos[n]) for n in all_nodes]
            self.play(*anims, run_time=1.0)

            self.play(Transform(legenda, step_text(f"inserção concluída: {value}")), run_time=0.6)
            self.wait(0.8)

        total = len(valores_para_inserir)
        for idx, v in enumerate(valores_para_inserir, start=1):
            bst_insert(v, idx, total)

        self.play(
            Transform(
                legenda,
                Text("BST — Inserções finalizadas", font=FONT_MONO, font_size=26, color=GREEN).to_edge(DOWN),
            ),
            run_time=0.8,
        )
        self.wait(1.4)
