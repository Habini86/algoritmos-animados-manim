from manim import *
from dsa_manim.params import get_int_list, get_int_param
from dsa_manim.theme import FONT_MONO
import numpy as np


class Node:
    def __init__(self, value, radius=0.35):
        self.value = value
        self.left = None
        self.right = None
        self.radius = radius
        circle = Circle(radius=radius).set_stroke(WHITE, 2)
        text = Text(str(value), font=FONT_MONO).scale(0.55).move_to(circle.get_center())
        self.mobj = VGroup(circle, text)
        self.arrow_left = None
        self.arrow_right = None


def insert_bst(root, value):
    if root is None:
        return Node(value)
    cur = root
    while True:
        if value < cur.value:
            if cur.left is None:
                cur.left = Node(value)
                return root
            cur = cur.left
        else:
            if cur.right is None:
                cur.right = Node(value)
                return root
            cur = cur.right


def inorder_positions(root):
    order = []

    def dfs(n):
        if not n:
            return
        dfs(n.left)
        order.append(n)
        dfs(n.right)

    dfs(root)
    return {node: i for i, node in enumerate(order)}


def depth_map(root):
    depths = {}
    max_depth = 0

    def dfs(n, depth):
        nonlocal max_depth
        if not n:
            return
        depths[n] = depth
        max_depth = max(max_depth, depth)
        dfs(n.left, depth + 1)
        dfs(n.right, depth + 1)

    dfs(root, 0)
    return depths, max_depth


def layout_positions(root, x_spacing=1.3, y_spacing=1.2, top_y=3.2):
    if not root:
        return {}
    x_idx = inorder_positions(root)
    depths, _ = depth_map(root)
    xs = [x_idx[n] for n in x_idx]
    center = sum(xs) / len(xs)
    pos = {}
    for n in x_idx:
        x = (x_idx[n] - center) * x_spacing
        y = top_y - depths[n] * y_spacing
        pos[n] = np.array([x, y, 0])
    return pos


class BSTBusca(Scene):
    def construct(self):
        valores = get_int_list([7, 3, 9, 1, 5, 8, 10, 0])
        alvo = get_int_param(8)  # busca 8 para percorrer bem a árvore

        # constrói BST
        root = None
        for v in valores:
            root = insert_bst(root, v)

        pos = layout_positions(root)

        # cria nós e posiciona
        nodes = []
        for n in pos:
            n.mobj.move_to(pos[n])
            nodes.append(n)

        # cria setas
        arrows = VGroup()

        def arrow_between(a, b):
            return Arrow(
                start=a.mobj.get_center(),
                end=b.mobj.get_center(),
                buff=a.radius + 0.05,
                stroke_width=2.5,
                color=YELLOW,
            )

        for n in pos:
            if n.left:
                arr = arrow_between(n, n.left)
                arrows.add(arr)
                n.arrow_left = arr
            if n.right:
                arr = arrow_between(n, n.right)
                arrows.add(arr)
                n.arrow_right = arr

        legend = Text("BST — Busca", font=FONT_MONO, font_size=28).to_edge(DOWN)
        self.play(Write(legend), run_time=1.2)
        self.play(*[FadeIn(n.mobj) for n in nodes], run_time=1.2)
        self.play(Create(arrows), run_time=1.0)
        self.wait(0.6)

        def step_text(msg, color=YELLOW, size=24):
            return Text(msg, font=FONT_MONO, font_size=size, color=color).to_edge(DOWN)

        active_arrow = None

        def highlight_arrow(new_arrow):
            nonlocal active_arrow
            anims = []
            if active_arrow and active_arrow is not new_arrow:
                anims.append(active_arrow.animate.set_color(YELLOW))
            if new_arrow and new_arrow is not active_arrow:
                anims.append(new_arrow.animate.set_color(RED))
            if anims:
                self.play(*anims, run_time=0.35)
            active_arrow = new_arrow

        cur = root
        def contar_passos(node, target):
            cnt = 0
            cur = node
            while cur:
                cnt += 1
                if cur.value == target:
                    break
                cur = cur.left if target < cur.value else cur.right
            return cnt

        passo = 1
        total_passos = contar_passos(root, alvo)

        while cur:
            # legenda de passo
            self.play(
                Transform(legend, step_text(f"Passo {passo}/{total_passos}: visitar {cur.value}")),
                run_time=0.9,
            )
            self.wait(0.7)

            # destaque
            glow = (
                Circle(radius=cur.radius)
                .move_to(cur.mobj)
                .set_fill(YELLOW, opacity=0.35)
                .set_stroke(width=0)
            )
            self.play(FadeIn(glow), run_time=0.55)

            if cur.value == alvo:
                self.play(glow.animate.set_fill(GREEN, opacity=0.45), run_time=0.65)
                self.play(
                    Transform(legend, step_text(f"Encontrado: {alvo}", color=GREEN, size=26)),
                    run_time=1.0,
                )
                self.wait(1.0)
                self.play(FadeOut(glow), run_time=0.4)
                break
            elif alvo < cur.value:
                self.play(
                    Transform(legend, step_text(f"{alvo} < {cur.value} → ir para a esquerda")),
                    run_time=0.9,
                )
                self.wait(0.7)
                self.play(FadeOut(glow), run_time=0.35)
                highlight_arrow(cur.arrow_left)
                cur = cur.left
            else:
                self.play(
                    Transform(legend, step_text(f"{alvo} ≥ {cur.value} → ir para a direita")),
                    run_time=0.9,
                )
                self.wait(0.7)
                self.play(FadeOut(glow), run_time=0.35)
                highlight_arrow(cur.arrow_right)
                cur = cur.right
            passo += 1

        if cur is None:
            highlight_arrow(None)
            self.play(Transform(legend, step_text(f"{alvo} não encontrado", color=RED, size=26)), run_time=0.9)
            self.wait(1.0)

        self.wait(1.4)
        self.play(FadeOut(VGroup(*[n.mobj for n in nodes], arrows, legend)), run_time=1.0)
