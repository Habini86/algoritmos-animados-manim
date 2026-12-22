from manim import *
from dsa_manim.params import get_int_list, get_speed
from dsa_manim.theme import FONT_MONO
import numpy as np


RBC_RED = "#c0392b"
RBC_BLACK = "#2d3436"


class RBNode:
    def __init__(self, value, radius=0.33):
        self.value = value
        self.left = None
        self.right = None
        self.parent = None
        self.color = RBC_RED
        self.radius = radius

        self.circle = Circle(radius=radius).set_stroke(WHITE, 2)
        self.text = Text(str(value), font=FONT_MONO).scale(0.50).move_to(self.circle)
        self.mobj = VGroup(self.circle, self.text)
        self.update_color()

    def update_color(self):
        fill_color = RBC_RED if self.color == RBC_RED else RBC_BLACK
        self.circle.set_fill(fill_color, opacity=0.85)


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

    def dfs(n, depth):
        if not n:
            return
        depths[n] = depth
        dfs(n.left, depth + 1)
        dfs(n.right, depth + 1)

    dfs(root, 0)
    return depths


def layout_positions(root, x_spacing=1.6, y_spacing=1.2, top_y=3.0):
    if not root:
        return {}

    x_idx = inorder_positions(root)
    depths = depth_map(root)

    xs = [x_idx[n] for n in x_idx]
    center = sum(xs) / len(xs)

    pos = {}
    for n in x_idx:
        x = (x_idx[n] - center) * x_spacing
        y = top_y - depths[n] * y_spacing
        pos[n] = np.array([x, y, 0])
    return pos


def rotate_left(root, x):
    y = x.right
    x.right = y.left
    if y.left:
        y.left.parent = x
    y.parent = x.parent
    if x.parent is None:
        root = y
    elif x == x.parent.left:
        x.parent.left = y
    else:
        x.parent.right = y
    y.left = x
    x.parent = y
    return root


def rotate_right(root, y):
    x = y.left
    y.left = x.right
    if x.right:
        x.right.parent = y
    x.parent = y.parent
    if y.parent is None:
        root = x
    elif y == y.parent.left:
        y.parent.left = x
    else:
        y.parent.right = x
    x.right = y
    y.parent = x
    return root


def bst_insert(root, node):
    if root is None:
        return node

    cur = root
    while True:
        if node.value < cur.value:
            if cur.left is None:
                cur.left = node
                node.parent = cur
                break
            cur = cur.left
        else:
            if cur.right is None:
                cur.right = node
                node.parent = cur
                break
            cur = cur.right
    return root


def update_tree_colors(n):
    if not n:
        return
    n.update_color()
    update_tree_colors(n.left)
    update_tree_colors(n.right)


def fix_insert(root, k, log):
    log.append("Novo no entra vermelho por padrao; precisa garantir que nao haja dois vermelhos seguidos.")
    while k != root and k.parent and k.parent.color == RBC_RED:
        parent = k.parent
        grand = parent.parent
        if parent == grand.left:
            uncle = grand.right
            if uncle and uncle.color == RBC_RED:
                log.append("Pai e tio vermelhos: recolore pai/tio para preto e avo para vermelho (remove dois vermelhos consecutivos).")
                parent.color = RBC_BLACK
                uncle.color = RBC_BLACK
                grand.color = RBC_RED
                k = grand
            else:
                if k == parent.right:
                    log.append("Forma triangulo (esq-dir): rotaciona a esquerda no pai para alinhar.")
                    k = parent
                    root = rotate_left(root, k)
                    parent = k.parent
                    grand = parent.parent
                log.append("Rotaciona a direita no avo e recolore: pai preto, avo vermelho (corrige dois vermelhos).")
                parent.color = RBC_BLACK
                grand.color = RBC_RED
                root = rotate_right(root, grand)
        else:
            uncle = grand.left
            if uncle and uncle.color == RBC_RED:
                log.append("Pai e tio vermelhos: recolore pai/tio para preto e avo para vermelho (remove dois vermelhos consecutivos).")
                parent.color = RBC_BLACK
                uncle.color = RBC_BLACK
                grand.color = RBC_RED
                k = grand
            else:
                if k == parent.left:
                    log.append("Forma triangulo (dir-esq): rotaciona a direita no pai para alinhar.")
                    k = parent
                    root = rotate_right(root, k)
                    parent = k.parent
                    grand = parent.parent
                log.append("Rotaciona a esquerda no avo e recolore: pai preto, avo vermelho (corrige dois vermelhos).")
                parent.color = RBC_BLACK
                grand.color = RBC_RED
                root = rotate_left(root, grand)
    root.color = RBC_BLACK
    log.append("Raiz sempre preta: garante o mesmo numero de nos pretos em cada caminho.")
    update_tree_colors(root)
    return root


def rb_insert(root, node):
    log = []
    if root is None:
        node.color = RBC_BLACK
        node.update_color()
        log.append("Arvore vazia: raiz deve ser preta.")
        return node, log
    root = bst_insert(root, node)
    root = fix_insert(root, node, log)
    return root, log


class ArvoreRubroNegra(Scene):
    VALORES = [10, 5, 15, 1, 7, 12, 18, 6]
    SPEED = 1.6  # deixa a animação mais lenta para acompanhar

    def construct(self):
        valores = get_int_list(list(self.VALORES))
        speed = get_speed(self.SPEED)

        def rt(t):
            return t * speed

        legenda = Text("Arvore Rubro-Negra: insercao", font=FONT_MONO, font_size=28).to_edge(DOWN)
        self.play(Write(legenda), run_time=rt(0.6))

        root = None
        nodes = []  # lista para iterar sobre todos os nos
        arrows = VGroup()

        def safe_arrow(parent, child):
            if child is None:
                return VGroup()
            return Arrow(
                parent.mobj.get_center(),
                child.mobj.get_center(),
                buff=parent.radius + 0.05,
                stroke_width=2.5,
                color=YELLOW,
            )

        def rebuild_arrows():
            nonlocal arrows
            if len(arrows) > 0:
                self.remove(arrows)
            arrows = VGroup()

            def add_for(n):
                if not n:
                    return
                arrows.add(always_redraw(lambda nn=n: safe_arrow(nn, nn.left)))
                arrows.add(always_redraw(lambda nn=n: safe_arrow(nn, nn.right)))
                add_for(n.left)
                add_for(n.right)

            add_for(root)
            if len(arrows) > 0:
                self.add(arrows)

        def relayout(run_time=0.7):
            pos = layout_positions(root)
            anims = []
            for n in nodes:
                if n in pos:
                    anims.append(n.mobj.animate.move_to(pos[n]))
            if anims:
                self.play(*anims, run_time=run_time)

        def flash(node, color=BLUE, opacity=0.25, t=0.18):
            glow = (
                Circle(radius=node.radius)
                .move_to(node.mobj)
                .set_fill(color, opacity=opacity)
                .set_stroke(width=0)
            )
            self.play(FadeIn(glow), run_time=t)
            self.play(FadeOut(glow), run_time=t)

        for idx, v in enumerate(valores, start=1):
            novo = RBNode(v)
            nodes.append(novo)
            novo.mobj.move_to([0, 3.6, 0])
            self.play(FadeIn(novo.mobj), run_time=rt(0.4))
            flash(novo, t=rt(0.12))

            legenda_step = Text(
                f"Inserindo {v} ({idx}/{len(valores)})", font=FONT_MONO, font_size=24
            ).to_edge(DOWN)
            self.play(Transform(legenda, legenda_step), run_time=rt(0.45))

            root, passos = rb_insert(root, novo)
            rebuild_arrows()
            relayout(run_time=rt(0.9))

            # Explica as mudanças de cor/regras aplicadas nesta inserção
            for msg in passos:
                explic = Text(msg, font=FONT_MONO, font_size=22, color=YELLOW).to_edge(DOWN)
                self.play(Transform(legenda, explic), run_time=rt(0.6))
                self.wait(rt(0.15))

            done_text = Text(f"No {v} posicionado", font=FONT_MONO, font_size=24, color=GREEN).to_edge(DOWN)
            self.play(Transform(legenda, done_text), run_time=rt(0.45))
            self.wait(rt(0.25))

        final_text = Text("Rubro-Negra pronta", font=FONT_MONO, font_size=26, color=GREEN).to_edge(DOWN)
        self.play(Transform(legenda, final_text), run_time=rt(0.55))
        self.wait(rt(1.0))

        self.play(
            FadeOut(arrows),
            FadeOut(legenda),
            *[FadeOut(n.mobj) for n in nodes],
        )
