from __future__ import annotations

from manim import *

from dsa_manim.base import BaseAlgorithmScene
from dsa_manim.i18n import t
from dsa_manim.theme import FONT_MONO


def knapsack_01(
    weights: list[int],
    values: list[int],
    capacity: int,
) -> tuple[int, list[int], list[list[int]], list[dict]]:
    """Solve 0/1 Knapsack using bottom-up dynamic programming."""
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    steps: list[dict] = [
        {"i": 0, "w": 0, "val": 0, "action": "init", "msg": t("dp.knapsack.init_table", cap=capacity)}
    ]

    for i in range(1, n + 1):
        wt = weights[i - 1]
        val = values[i - 1]
        for cap in range(capacity + 1):
            skip = dp[i - 1][cap]
            if wt <= cap:
                take = val + dp[i - 1][cap - wt]
                chosen = max(skip, take)
                dp[i][cap] = chosen
                steps.append(
                    {
                        "i": i,
                        "w": cap,
                        "val": chosen,
                        "action": "compare",
                        "msg": t("dp.knapsack.cell_compare", idx=i, w=wt, v=val, skip=skip, take=take),
                    }
                )
            else:
                dp[i][cap] = skip
                steps.append(
                    {
                        "i": i,
                        "w": cap,
                        "val": skip,
                        "action": "skip",
                        "msg": t("dp.knapsack.cell_skip", idx=i, w=wt, cap=cap, skip=skip),
                    }
                )

    selected: list[int] = []
    rem = capacity
    for i in range(n, 0, -1):
        if dp[i][rem] != dp[i - 1][rem]:
            selected.append(i - 1)
            rem -= weights[i - 1]
    selected.reverse()

    return dp[n][capacity], selected, dp, steps


def lcs_dp(seq_a: str, seq_b: str) -> tuple[str, list[list[int]], list[dict]]:
    """Compute the Longest Common Subsequence using bottom-up dynamic programming."""
    m, n = len(seq_a), len(seq_b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    steps: list[dict] = [
        {"i": 0, "j": 0, "val": 0, "match": False, "msg": t("dp.lcs.init_table", seq_a=seq_a, seq_b=seq_b)}
    ]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if seq_a[i - 1] == seq_b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                steps.append(
                    {
                        "i": i,
                        "j": j,
                        "val": dp[i][j],
                        "match": True,
                        "msg": t("dp.lcs.cell_match", ch_a=seq_a[i - 1], ch_b=seq_b[j - 1], val=dp[i][j]),
                    }
                )
            else:
                up = dp[i - 1][j]
                left = dp[i][j - 1]
                dp[i][j] = max(up, left)
                steps.append(
                    {
                        "i": i,
                        "j": j,
                        "val": dp[i][j],
                        "match": False,
                        "msg": t(
                            "dp.lcs.cell_mismatch",
                            ch_a=seq_a[i - 1],
                            ch_b=seq_b[j - 1],
                            up=up,
                            left=left,
                            val=dp[i][j],
                        ),
                    }
                )

    chars: list[str] = []
    i, j = m, n
    while i > 0 and j > 0:
        if seq_a[i - 1] == seq_b[j - 1]:
            chars.append(seq_a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    chars.reverse()

    return "".join(chars), dp, steps


def _build_grid(
    row_labels: list[str],
    col_labels: list[str],
    cell_w: float = 0.85,
    cell_h: float = 0.65,
) -> tuple[VGroup, dict[tuple[int, int], tuple[Rectangle, Text]]]:
    grid_group = VGroup()
    cells: dict[tuple[int, int], tuple[Rectangle, Text]] = {}
    rows = len(row_labels)
    cols = len(col_labels)
    start_x = -((cols) * cell_w) / 2
    start_y = ((rows - 1) * cell_h) / 2

    for c, col_txt in enumerate(col_labels):
        hdr = Text(col_txt, font=FONT_MONO, font_size=18, color=BLUE_B)
        hdr.move_to(np.array([start_x + (c + 1) * cell_w, start_y + cell_h, 0.0]))
        grid_group.add(hdr)

    for r, row_txt in enumerate(row_labels):
        rhdr = Text(row_txt, font=FONT_MONO, font_size=18, color=BLUE_B)
        rhdr.move_to(np.array([start_x, start_y - r * cell_h, 0.0]))
        grid_group.add(rhdr)
        for c in range(cols):
            rect = Rectangle(width=cell_w, height=cell_h, stroke_color=WHITE, stroke_width=1.5)
            pos = np.array([start_x + (c + 1) * cell_w, start_y - r * cell_h, 0.0])
            rect.move_to(pos)
            init_txt = Text("0" if r == 0 or c == 0 else "-", font=FONT_MONO, font_size=18, color=WHITE).move_to(pos)
            grid_group.add(rect, init_txt)
            cells[(r, c)] = (rect, init_txt)

    return grid_group, cells


class Knapsack01Scene(BaseAlgorithmScene):
    """Animated 0/1 Knapsack dynamic programming table scene."""

    SPEED = 1.0

    def construct(self) -> None:
        weights = [2, 3, 4]
        values = [3, 4, 5]
        capacity = 5

        title = Text(t("dp.knapsack.title"), font=FONT_MONO, font_size=26, color=BLUE_B).to_edge(UP)
        caption = Text("", font=FONT_MONO, font_size=20, color=YELLOW).to_edge(DOWN)
        row_labels = ["0"] + [f"i{i+1}" for i in range(len(weights))]
        col_labels = [str(w) for w in range(capacity + 1)]
        grid, cells = _build_grid(row_labels, col_labels)

        self.play(Write(title), Create(grid), run_time=self.rt(0.8))
        self.add(caption)

        max_val, selected, _, steps = knapsack_01(weights, values, capacity)

        for st in steps:
            new_cap = Text(st["msg"], font=FONT_MONO, font_size=20, color=YELLOW).to_edge(DOWN)
            self.play(Transform(caption, new_cap), run_time=self.rt(0.2))
            if st["action"] == "init":
                continue
            r, c = st["i"], st["w"]
            rect, txt = cells[(r, c)]
            new_val = Text(str(st["val"]), font=FONT_MONO, font_size=18, color=GREEN if st["action"] == "compare" else WHITE).move_to(
                rect.get_center()
            )
            self.play(
                rect.animate.set_fill(BLUE_E, opacity=0.45),
                Transform(txt, new_val),
                run_time=self.rt(0.2),
            )

        chosen_msg = Text(
            t("dp.knapsack.backtrack", items=", ".join(f"i{idx+1}" for idx in selected), total=max_val),
            font=FONT_MONO,
            font_size=22,
            color=GREEN,
        ).to_edge(DOWN)
        self.play(Transform(caption, chosen_msg), run_time=self.rt(0.5))
        self.wait(self.wt(0.7))

        done = Text(t("dp.knapsack.completed", total=max_val), font=FONT_MONO, font_size=24, color=GREEN).to_edge(DOWN)
        self.play(Transform(caption, done), run_time=self.rt(0.4))
        self.wait(self.wt(0.7))
        self.play(FadeOut(title), FadeOut(grid), FadeOut(caption))


class LCSDynamicProgrammingScene(BaseAlgorithmScene):
    """Animated Longest Common Subsequence dynamic programming table scene."""

    SPEED = 1.0

    def construct(self) -> None:
        seq_a = "ABCB"
        seq_b = "BDCB"

        title = Text(t("dp.lcs.title"), font=FONT_MONO, font_size=26, color=BLUE_B).to_edge(UP)
        caption = Text("", font=FONT_MONO, font_size=20, color=YELLOW).to_edge(DOWN)
        row_labels = ["0"] + list(seq_a)
        col_labels = ["0"] + list(seq_b)
        grid, cells = _build_grid(row_labels, col_labels)

        self.play(Write(title), Create(grid), run_time=self.rt(0.8))
        self.add(caption)

        lcs_str, _, steps = lcs_dp(seq_a, seq_b)

        for st in steps:
            color = GREEN if st["match"] else YELLOW
            new_cap = Text(st["msg"], font=FONT_MONO, font_size=20, color=color).to_edge(DOWN)
            self.play(Transform(caption, new_cap), run_time=self.rt(0.2))
            if st["i"] == 0 and st["j"] == 0:
                continue
            r, c = st["i"], st["j"]
            rect, txt = cells[(r, c)]
            fill = GREEN_E if st["match"] else BLUE_E
            new_val = Text(str(st["val"]), font=FONT_MONO, font_size=18, color=WHITE).move_to(rect.get_center())
            self.play(rect.animate.set_fill(fill, opacity=0.5), Transform(txt, new_val), run_time=self.rt(0.2))

        done = Text(t("dp.lcs.completed", lcs=lcs_str, length=len(lcs_str)), font=FONT_MONO, font_size=24, color=GREEN).to_edge(DOWN)
        self.play(Transform(caption, done), run_time=self.rt(0.5))
        self.wait(self.wt(0.8))
        self.play(FadeOut(title), FadeOut(grid), FadeOut(caption))
