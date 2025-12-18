from manim import *
import numpy as np

# -----------------------------
# Nó AVL (lógica + visual)
# -----------------------------
class AVLNode:
    def __init__(self, value, radius=0.33):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1

        self.radius = radius
        self.circle = Circle(radius=radius).set_stroke(WHITE, 2).set_fill(GRAY, opacity=1)

        # Texto com contorno para legibilidade
        self.text = Text(str(value), font="Consolas").scale(0.50)
        self.text.set_color(WHITE)
        self.text.set_stroke(BLACK, width=6, background=True)
        self.text.move_to(self.circle)

        self.mobj = VGroup(self.circle, self.text)


def h(n):
    return n.height if n else 0


def upd(n):
    n.height = 1 + max(h(n.left), h(n.right))


def bf(n):
    return h(n.left) - h(n.right) if n else 0


# -----------------------------
# Layout (estável) para árvore
# -----------------------------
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
    d = {}

    def dfs(n, depth):
        if not n:
            return
        d[n] = depth
        dfs(n.left, depth + 1)
        dfs(n.right, depth + 1)

    dfs(root, 0)
    return d


def layout_positions(root, x_spacing=1.85, y_spacing=1.25, top_y=2.8):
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


# -----------------------------
# Rotações AVL
# -----------------------------
def rotate_right(y):
    x = y.left
    T2 = x.right

    x.right = y
    y.left = T2

    upd(y)
    upd(x)
    return x


def rotate_left(x):
    y = x.right
    T2 = y.left

    y.left = x
    x.right = T2

    upd(x)
    upd(y)
    return y


# Inserção simples (sem balancear) para montar a árvore e rotacionar depois
def bst_insert(root, node):
    if root is None:
        return node
    cur = root
    while True:
        if node.value < cur.value:
            if cur.left is None:
                cur.left = node
                break
            cur = cur.left
        else:
            if cur.right is None:
                cur.right = node
                break
            cur = cur.right
    return root


def recompute_heights(n):
    if not n:
        return 0
    n.height = 1 + max(recompute_heights(n.left), recompute_heights(n.right))
    return n.height


# -----------------------------
# Base de cena para rotação
# -----------------------------
class _AVLBase(Scene):
    VALORES = []
    ROTACAO = None
    TITULO = "AVL"
    MOSTRAR_BF = True
    SPEED = 1.8

    def construct(self):
        legenda = Text(self.TITULO, font="Consolas", font_size=28).to_edge(DOWN)

        def rt(t): return t * self.SPEED
        def wt(t): return t * self.SPEED

        self.play(Write(legenda), run_time=rt(0.6))

        root = None
        nodes = {}  # value -> AVLNode
        arrows = VGroup()

        # -----------------------------
        # Setas pai->filho
        # -----------------------------
        def safe_arrow(parent, side: str):
            child = parent.left if side == "L" else parent.right
            if child is None:
                return VGroup()
            return Arrow(
                parent.mobj.get_center(),
                child.mobj.get_center(),
                buff=parent.radius + 0.05,
                stroke_width=2.5,
                color=YELLOW
            )

        def rebuild_arrows():
            nonlocal arrows
            if len(arrows) > 0:
                self.remove(arrows)
            arrows = VGroup()

            def add_for(n):
                if not n:
                    return
                arrows.add(always_redraw(lambda nn=n: safe_arrow(nn, "L")))
                arrows.add(always_redraw(lambda nn=n: safe_arrow(nn, "R")))
                add_for(n.left)
                add_for(n.right)

            add_for(root)
            self.add(arrows)

        # -----------------------------
        # Layout
        # -----------------------------
        def relayout(run_time=0.7):
            pos = layout_positions(root)
            anims = []
            for obj in nodes.values():
                if obj in pos:
                    anims.append(obj.mobj.animate.move_to(pos[obj]))
            if anims:
                self.play(*anims, run_time=rt(run_time))

        def relayout_curved(run_time=0.7, arc_angle=PI / 2, direction="L"):
            pos = layout_positions(root)
            anims = []
            for obj in nodes.values():
                if obj not in pos:
                    continue
                start = obj.mobj.get_center()
                end = pos[obj]
                if np.linalg.norm(end - start) < 1e-3:
                    continue
                angle = arc_angle if direction == "L" else -arc_angle
                path = ArcBetweenPoints(start, end, angle=angle) if angle else Line(start, end)
                anims.append(MoveAlongPath(obj.mobj, path))
            if anims:
                self.play(*anims, run_time=rt(run_time))

        # -----------------------------
        # Destaques (com contraste bom)
        # -----------------------------
        def set_node_style(node, fill_color=GRAY, opacity=1.0, stroke_color=WHITE, stroke_width=2):
            node.circle.set_fill(fill_color, opacity=opacity)
            node.circle.set_stroke(stroke_color, stroke_width)

            # Amarelo/Laranja -> texto preto; demais -> branco
            if fill_color in (YELLOW, ORANGE, GOLD, GOLD_A, YELLOW_A, YELLOW_B, YELLOW_C, YELLOW_D):
                node.text.set_color(BLACK)
                node.text.set_stroke(WHITE, width=6, background=True)
            else:
                node.text.set_color(WHITE)
                node.text.set_stroke(BLACK, width=6, background=True)

        def reset_all_nodes():
            for n in nodes.values():
                set_node_style(n, fill_color=GRAY, opacity=1.0)

        def emphasize_nodes(path_nodes, color=YELLOW, opacity=1.0, run_time=0.35):
            anims = []
            for n in path_nodes:
                anims.append(n.circle.animate.set_fill(color, opacity=opacity))
            if anims:
                self.play(*anims, run_time=rt(run_time))
            for n in path_nodes:
                set_node_style(n, fill_color=color, opacity=opacity)

        def pulse(node, factor=1.06, run_time=0.22):
            self.play(node.mobj.animate.scale(factor), run_time=rt(run_time))
            self.play(node.mobj.animate.scale(1 / factor), run_time=rt(run_time))

        def paint_subtree(n, color=GREEN):
            if not n:
                return
            set_node_style(n, fill_color=color, opacity=1.0)
            paint_subtree(n.left, color=color)
            paint_subtree(n.right, color=color)

        # -----------------------------
        # Painel BF (com regra BF > 1 / BF < -1)
        # -----------------------------
        bf_panel = None
        height_markers = VGroup()

        def legend_bf(node, rotation_msg=""):
            lh = h(node.left)
            rh = h(node.right)
            b = bf(node)

            if b > 1:
                regra = "BF > 1  → está pesado à ESQUERDA  → precisamos girar para a DIREITA"
            elif b < -1:
                regra = "BF < -1 → está pesado à DIREITA  → precisamos girar para a ESQUERDA"
            else:
                regra = "BF entre -1 e 1 → está equilibrado ✅"

            line = VGroup(
                Text(f"BF({node.value}) =", font="Consolas", font_size=22, color=WHITE),
                Text(f"h(esq)={lh}", font="Consolas", font_size=22, color=BLUE),
                Text("-", font="Consolas", font_size=22, color=WHITE),
                Text(f"h(dir)={rh}", font="Consolas", font_size=22, color=ORANGE),
                Text("=", font="Consolas", font_size=22, color=WHITE),
                Text(str(b), font="Consolas", font_size=22, color=YELLOW),
            ).arrange(RIGHT, buff=0.06)

            line2 = Text(regra, font="Consolas", font_size=22, color=GREEN)

            if rotation_msg:
                line3 = Text(rotation_msg, font="Consolas", font_size=22, color=YELLOW)
                grp = VGroup(line, line2, line3).arrange(DOWN, aligned_edge=LEFT, buff=0.10)
            else:
                grp = VGroup(line, line2).arrange(DOWN, aligned_edge=LEFT, buff=0.10)

            return grp.to_edge(DOWN)

        def bf_calc_panel(node):
            lh = h(node.left)
            rh = h(node.right)
            b = bf(node)

            if b > 1:
                regra = "Como BF > 1 → ação: girar para a DIREITA"
            elif b < -1:
                regra = "Como BF < -1 → ação: girar para a ESQUERDA"
            else:
                regra = "Como -1 ≤ BF ≤ 1 → está OK"

            title = Text(f"Verificando BF no nó {node.value}", font="Consolas", font_size=22, color=WHITE)
            line1 = Text(f"h(esq) = {lh}", font="Consolas", font_size=20, color=BLUE)
            line2 = Text(f"h(dir) = {rh}", font="Consolas", font_size=20, color=ORANGE)
            line3 = Text(f"BF = {lh} - {rh} = {b}", font="Consolas", font_size=20, color=YELLOW)
            line4 = Text(regra, font="Consolas", font_size=20, color=GREEN)

            panel = VGroup(title, line1, line2, line3, line4).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            panel.next_to(node.mobj, RIGHT + UP, buff=1.1)
            return panel

        def build_height_markers(node):
            lh = h(node.left)
            rh = h(node.right)

            def marker(val, side, color):
                child = node.left if side == "esq" else node.right
                base = node.mobj.get_center()
                if child:
                    target = child.mobj.get_center() + UP * 0.6
                    start = base + UP * 0.4
                else:
                    target = base + (LEFT if side == "esq" else RIGHT) * 1.1 + DOWN * 0.3
                    start = base + UP * 0.4

                arr = Arrow(start, target, buff=0, stroke_width=4, color=color, max_tip_length_to_length_ratio=0.18)
                label = Text(f"{val}", font="Consolas", font_size=18, color=color)
                label.next_to(arr, UP, buff=0.1)
                return VGroup(arr, label)

            return VGroup(marker(lh, "esq", BLUE), marker(rh, "dir", ORANGE))

        def show_bf(node, rotation_msg=""):
            nonlocal bf_panel, height_markers
            if not self.MOSTRAR_BF:
                return
            if bf_panel:
                self.play(FadeOut(bf_panel), FadeOut(height_markers), run_time=rt(0.25))

            self.play(Transform(legenda, legend_bf(node, rotation_msg=rotation_msg)), run_time=rt(0.45))
            bf_panel = bf_calc_panel(node)
            height_markers = build_height_markers(node)
            self.play(FadeIn(VGroup(bf_panel, height_markers)), run_time=rt(0.35))

        def hide_bf():
            nonlocal bf_panel, height_markers
            if bf_panel:
                self.play(FadeOut(VGroup(bf_panel, height_markers)), run_time=rt(0.25))
                bf_panel = None
                height_markers = VGroup()

        # -----------------------------
        # Rotação didática
        # -----------------------------
        def animate_rotation(tag):
            nonlocal root
            if tag is None:
                return

            recompute_heights(root)
            reset_all_nodes()

            self.play(Transform(
                legenda,
                Text(f"Agora vamos arrumar a árvore (caso {tag})", font="Consolas", font_size=26, color=YELLOW).to_edge(DOWN)
            ), run_time=rt(0.45))
            self.wait(wt(0.2))

            # LL
            if tag == "LL":
                node_problem = root
                left = node_problem.left
                leftleft = left.left if left else None

                self.play(Transform(
                    legenda,
                    Text("1) Esse nó ficou mais alto do lado esquerdo", font="Consolas", font_size=24, color=YELLOW).to_edge(DOWN)
                ), run_time=rt(0.55))

                set_node_style(node_problem, fill_color=RED, opacity=1.0)
                pulse(node_problem)

                show_bf(node_problem, rotation_msg="Caminho do problema: esquerda → esquerda (LL)")
                self.wait(wt(0.15))
                hide_bf()

                self.play(Transform(
                    legenda,
                    Text("2) Vamos destacar o caminho do problema", font="Consolas", font_size=24, color=YELLOW).to_edge(DOWN)
                ), run_time=rt(0.55))

                path = [node_problem]
                if left: path.append(left)
                if leftleft: path.append(leftleft)
                emphasize_nodes(path, color=YELLOW, opacity=1.0, run_time=0.45)

                if left:
                    set_node_style(left, fill_color=ORANGE, opacity=1.0)
                    pulse(left)

                self.play(Transform(
                    legenda,
                    Text("3) Ação: girar para a DIREITA para equilibrar", font="Consolas", font_size=24, color=YELLOW).to_edge(DOWN)
                ), run_time=rt(0.55))

                root = rotate_right(root)
                recompute_heights(root)
                relayout_curved(run_time=1.25, arc_angle=PI/2, direction="R")
                rebuild_arrows()

                reset_all_nodes()
                paint_subtree(root, color=GREEN)

                self.play(Transform(
                    legenda,
                    Text("Pronto, a árvore voltou a ficar equilibrada", font="Consolas", font_size=24, color=GREEN).to_edge(DOWN)
                ), run_time=rt(0.55))
                self.wait(wt(0.35))

            # RR
            elif tag == "RR":
                node_problem = root
                right = node_problem.right
                rightright = right.right if right else None

                self.play(Transform(
                    legenda,
                    Text("1) Esse nó ficou mais alto do lado direito", font="Consolas", font_size=24, color=YELLOW).to_edge(DOWN)
                ), run_time=rt(0.55))

                set_node_style(node_problem, fill_color=RED, opacity=1.0)
                pulse(node_problem)

                show_bf(node_problem, rotation_msg="Caminho do problema: direita → direita (RR)")
                self.wait(wt(0.15))
                hide_bf()

                self.play(Transform(
                    legenda,
                    Text("2) Vamos destacar o caminho do problema", font="Consolas", font_size=24, color=YELLOW).to_edge(DOWN)
                ), run_time=rt(0.55))

                path = [node_problem]
                if right: path.append(right)
                if rightright: path.append(rightright)
                emphasize_nodes(path, color=YELLOW, opacity=1.0, run_time=0.45)

                if right:
                    set_node_style(right, fill_color=ORANGE, opacity=1.0)
                    pulse(right)

                self.play(Transform(
                    legenda,
                    Text("3) Ação: girar para a ESQUERDA para equilibrar", font="Consolas", font_size=24, color=YELLOW).to_edge(DOWN)
                ), run_time=rt(0.55))

                root = rotate_left(root)
                recompute_heights(root)
                relayout_curved(run_time=1.25, arc_angle=PI/2, direction="L")
                rebuild_arrows()

                reset_all_nodes()
                paint_subtree(root, color=GREEN)

                self.play(Transform(
                    legenda,
                    Text("Pronto, a árvore voltou a ficar equilibrada", font="Consolas", font_size=24, color=GREEN).to_edge(DOWN)
                ), run_time=rt(0.55))
                self.wait(wt(0.35))

            # LR
            elif tag == "LR":
                node_problem = root
                left = node_problem.left
                lr_mid = left.right if left else None

                self.play(Transform(
                    legenda,
                    Text("1) Pesado à esquerda --> a rotação é para a direita (LR)", font="Consolas", font_size=22, color=YELLOW).to_edge(DOWN)
                ), run_time=rt(0.55))

                set_node_style(node_problem, fill_color=RED, opacity=1.0)
                pulse(node_problem)

                show_bf(node_problem, rotation_msg="Aqui vamos fazer 2 giros: 1) no filho, 2) no nó de cima")
                self.wait(wt(0.15))
                hide_bf()

                path = [node_problem]
                if left: path.append(left)
                if lr_mid: path.append(lr_mid)
                emphasize_nodes(path, color=YELLOW, opacity=1.0, run_time=0.45)

                if lr_mid:
                    set_node_style(lr_mid, fill_color=ORANGE, opacity=1.0)
                    pulse(lr_mid)

                self.play(Transform(
                    legenda,
                    Text("2) Primeiro giro: girar para a ESQUERDA no filho esquerdo", font="Consolas", font_size=22, color=YELLOW).to_edge(DOWN)
                ), run_time=rt(0.55))

                node_problem.left = rotate_left(node_problem.left)
                recompute_heights(root)
                relayout_curved(run_time=1.10, arc_angle=PI/2, direction="L")
                rebuild_arrows()

                reset_all_nodes()
                set_node_style(node_problem, fill_color=RED, opacity=1.0)
                pulse(node_problem)

                self.play(Transform(
                    legenda,
                    Text("3) Segundo giro: girar para a DIREITA para equilibrar tudo", font="Consolas", font_size=22, color=YELLOW).to_edge(DOWN)
                ), run_time=rt(0.55))

                root = rotate_right(node_problem)
                recompute_heights(root)
                relayout_curved(run_time=1.25, arc_angle=PI/2, direction="R")
                rebuild_arrows()

                reset_all_nodes()
                paint_subtree(root, color=GREEN)

                self.play(Transform(
                    legenda,
                    Text("Pronto, a árvore voltou a ficar equilibrada", font="Consolas", font_size=24, color=GREEN).to_edge(DOWN)
                ), run_time=rt(0.55))
                self.wait(wt(0.35))

            # RL
            elif tag == "RL":
                node_problem = root
                right = node_problem.right
                rl_mid = right.left if right else None

                self.play(Transform(
                    legenda,
                    Text("1) Pesado à direita --> a rotação é para a esquerda", font="Consolas", font_size=22, color=YELLOW).to_edge(DOWN)
                ), run_time=rt(0.55))

                set_node_style(node_problem, fill_color=RED, opacity=1.0)
                pulse(node_problem)

                show_bf(node_problem, rotation_msg="Aqui vamos fazer 2 giros: 1) no filho, 2) no nó de cima")
                self.wait(wt(0.15))
                hide_bf()

                path = [node_problem]
                if right: path.append(right)
                if rl_mid: path.append(rl_mid)
                emphasize_nodes(path, color=YELLOW, opacity=1.0, run_time=0.45)

                if rl_mid:
                    set_node_style(rl_mid, fill_color=ORANGE, opacity=1.0)
                    pulse(rl_mid)

                self.play(Transform(
                    legenda,
                    Text("2) Primeiro giro: girar para a DIREITA no filho direito", font="Consolas", font_size=22, color=YELLOW).to_edge(DOWN)
                ), run_time=rt(0.55))

                node_problem.right = rotate_right(node_problem.right)
                recompute_heights(root)
                relayout_curved(run_time=1.10, arc_angle=PI/2, direction="R")
                rebuild_arrows()

                reset_all_nodes()
                set_node_style(node_problem, fill_color=RED, opacity=1.0)
                pulse(node_problem)

                self.play(Transform(
                    legenda,
                    Text("3) Segundo giro: girar para a ESQUERDA para equilibrar tudo", font="Consolas", font_size=22, color=YELLOW).to_edge(DOWN)
                ), run_time=rt(0.55))

                root = rotate_left(node_problem)
                recompute_heights(root)
                relayout_curved(run_time=1.25, arc_angle=PI/2, direction="L")
                rebuild_arrows()

                reset_all_nodes()
                paint_subtree(root, color=GREEN)

                self.play(Transform(
                    legenda,
                    Text("Pronto, a árvore voltou a ficar equilibrada", font="Consolas", font_size=24, color=GREEN).to_edge(DOWN)
                ), run_time=rt(0.55))
                self.wait(wt(0.35))

            hide_bf()
            self.play(Transform(
                legenda,
                Text(f"Caso {tag} finalizado", font="Consolas", font_size=26, color=GREEN).to_edge(DOWN)
            ), run_time=rt(0.45))
            self.wait(wt(0.35))

        # -----------------------------
        # Monta a árvore (BST) e depois aplica o caso/rotação
        # -----------------------------
        for v in self.VALORES:
            nnode = AVLNode(v)
            nodes[v] = nnode
            nnode.mobj.move_to([0, 3.9, 0])
            self.play(FadeIn(nnode.mobj), run_time=rt(0.45))

            if root is None:
                root = nnode
            else:
                self.play(Transform(
                    legenda,
                    Text(f"Colocando {v} na árvore...", font="Consolas", font_size=26).to_edge(DOWN)
                ), run_time=rt(0.35))
                root = bst_insert(root, nnode)

            recompute_heights(root)
            relayout(run_time=0.9)
            rebuild_arrows()

            self.play(Transform(
                legenda,
                Text(f"{v} entrou ✅", font="Consolas", font_size=26, color=GREEN).to_edge(DOWN)
            ), run_time=rt(0.35))
            self.wait(wt(0.25))

        animate_rotation(self.ROTACAO)

        self.play(Transform(
            legenda,
            Text("Fim ✅", font="Consolas", font_size=26, color=GREEN).to_edge(DOWN)
        ), run_time=rt(0.4))
        self.wait(wt(1.2))

        self.play(
            FadeOut(arrows),
            FadeOut(legenda),
            *[FadeOut(obj.mobj) for obj in nodes.values()]
        )


# -----------------------------
# Cenas (uma por caso)
# -----------------------------
class AVLRotacaoLL(_AVLBase):
    TITULO = "AVL — Caso LL (girar para a direita)"
    ROTACAO = "LL"
    VALORES = [30, 20, 10]


class AVLRotacaoRR(_AVLBase):
    TITULO = "AVL — Caso RR (girar para a esquerda)"
    ROTACAO = "RR"
    VALORES = [10, 20, 30]


class AVLRotacaoLR(_AVLBase):
    TITULO = "AVL — Caso LR (dois giros)"
    ROTACAO = "LR"
    VALORES = [30, 10, 20]


class AVLRotacaoRL(_AVLBase):
    TITULO = "AVL — Caso RL (dois giros)"
    ROTACAO = "RL"
    VALORES = [10, 30, 20]
