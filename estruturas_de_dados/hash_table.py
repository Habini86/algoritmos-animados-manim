from __future__ import annotations

from manim import *

from dsa_manim.base import BaseAlgorithmScene
from dsa_manim.i18n import t
from dsa_manim.params import get_int_list
from dsa_manim.theme import FONT_MONO


def hash_chaining_insert(keys: list[int], size: int = 5) -> tuple[list[list[int]], list[dict]]:
    """Insert integer keys into a hash table using separate chaining."""
    buckets: list[list[int]] = [[] for _ in range(size)]
    steps: list[dict] = []

    for key in keys:
        idx = key % size
        steps.append(
            {
                "action": "hash",
                "key": key,
                "bucket": idx,
                "collision": len(buckets[idx]) > 0,
                "buckets": [list(b) for b in buckets],
                "msg": t("hash.chaining.compute_hash", item_key=key, size=size, bucket=idx),
            }
        )
        collision = len(buckets[idx]) > 0
        buckets[idx].append(key)
        msg_key = "hash.chaining.collision_append" if collision else "hash.chaining.insert_empty"
        steps.append(
            {
                "action": "insert",
                "key": key,
                "bucket": idx,
                "collision": collision,
                "buckets": [list(b) for b in buckets],
                "msg": t(msg_key, bucket=idx, item_key=key),
            }
        )

    return buckets, steps


def hash_linear_probing_insert(
    keys: list[int],
    size: int = 5,
) -> tuple[list[int | None], list[dict]]:
    """Insert integer keys into a hash table using linear probing."""
    slots: list[int | None] = [None] * size
    steps: list[dict] = []

    for key in keys:
        start = key % size
        steps.append(
            {
                "action": "hash",
                "key": key,
                "slot": start,
                "next_slot": None,
                "placed": False,
                "slots": list(slots),
                "msg": t("hash.probing.compute_hash", item_key=key, size=size, slot=start),
            }
        )
        placed = False
        for offset in range(size):
            idx = (start + offset) % size
            if slots[idx] is None:
                slots[idx] = key
                placed = True
                steps.append(
                    {
                        "action": "place",
                        "key": key,
                        "slot": idx,
                        "next_slot": None,
                        "placed": True,
                        "slots": list(slots),
                        "msg": t("hash.probing.slot_free", slot=idx, item_key=key),
                    }
                )
                break
            nxt = (idx + 1) % size
            steps.append(
                {
                    "action": "collide",
                    "key": key,
                    "slot": idx,
                    "next_slot": nxt,
                    "placed": False,
                    "slots": list(slots),
                    "msg": t("hash.probing.collision_probe", slot=idx, next_slot=nxt),
                }
            )
        if not placed:
            steps.append(
                {
                    "action": "full",
                    "key": key,
                    "slot": start,
                    "next_slot": None,
                    "placed": False,
                    "slots": list(slots),
                    "msg": t("hash.probing.table_full", item_key=key),
                }
            )

    return slots, steps


class HashTableChainingScene(BaseAlgorithmScene):
    """Animated hash table insertion scene demonstrating separate chaining."""

    SPEED = 1.0

    def construct(self) -> None:
        size = 5
        keys = get_int_list([12, 22, 7, 17, 5])

        title = Text(t("hash.chaining.title"), font=FONT_MONO, font_size=28, color=BLUE_B).to_edge(UP)
        caption = Text("", font=FONT_MONO, font_size=22, color=YELLOW).to_edge(DOWN)
        self.play(Write(title), run_time=self.rt(0.5))

        bucket_boxes = VGroup()
        bucket_labels = VGroup()
        for i in range(size):
            rect = Rectangle(width=1.0, height=0.65, stroke_color=WHITE, stroke_width=2)
            rect.move_to(LEFT * 3.5 + UP * (1.5 - i * 0.85))
            lbl = Text(f"[{i}]", font=FONT_MONO, font_size=20, color=GRAY).next_to(rect, LEFT, buff=0.25)
            bucket_boxes.add(rect)
            bucket_labels.add(lbl)

        self.play(Create(bucket_boxes), Write(bucket_labels), run_time=self.rt(0.6))
        self.add(caption)

        _, steps = hash_chaining_insert(keys, size=size)
        chain_counts = [0] * size
        chain_mobjects = VGroup()

        for st in steps:
            new_cap = Text(st["msg"], font=FONT_MONO, font_size=22, color=YELLOW).to_edge(DOWN)
            self.play(Transform(caption, new_cap), run_time=self.rt(0.3))
            idx = st["bucket"]
            if st["action"] == "hash":
                self.play(bucket_boxes[idx].animate.set_fill(YELLOW, opacity=0.35), run_time=self.rt(0.25))
            else:
                depth = chain_counts[idx]
                node_rect = Rectangle(width=0.9, height=0.55, stroke_color=GREEN, fill_color=GREEN_E, fill_opacity=0.6)
                node_pos = bucket_boxes[idx].get_center() + RIGHT * (1.4 + depth * 1.35)
                node_rect.move_to(node_pos)
                node_txt = Text(str(st["key"]), font=FONT_MONO, font_size=20, color=WHITE).move_to(node_pos)
                prev_anchor = (
                    bucket_boxes[idx].get_edge_center(RIGHT)
                    if depth == 0
                    else bucket_boxes[idx].get_edge_center(RIGHT) + RIGHT * (1.35 * depth + 0.05)
                )
                arrow = Arrow(prev_anchor, node_rect.get_edge_center(LEFT), buff=0.05, stroke_width=2, color=WHITE)
                entry_grp = VGroup(arrow, node_rect, node_txt)
                chain_mobjects.add(entry_grp)
                chain_counts[idx] += 1
                self.play(
                    FadeIn(entry_grp),
                    bucket_boxes[idx].animate.set_fill(BLACK, opacity=0.0),
                    run_time=self.rt(0.4),
                )

        done = Text(t("hash.chaining.completed"), font=FONT_MONO, font_size=24, color=GREEN).to_edge(DOWN)
        self.play(Transform(caption, done), run_time=self.rt(0.4))
        self.wait(self.wt(0.7))
        self.play(FadeOut(title), FadeOut(bucket_boxes), FadeOut(bucket_labels), FadeOut(chain_mobjects), FadeOut(caption))


class HashTableLinearProbingScene(BaseAlgorithmScene):
    """Animated hash table insertion scene demonstrating linear probing."""

    SPEED = 1.0

    def construct(self) -> None:
        size = 5
        keys = get_int_list([12, 22, 7, 17, 5])

        title = Text(t("hash.probing.title"), font=FONT_MONO, font_size=28, color=BLUE_B).to_edge(UP)
        caption = Text("", font=FONT_MONO, font_size=22, color=YELLOW).to_edge(DOWN)
        self.play(Write(title), run_time=self.rt(0.5))

        slot_boxes = VGroup()
        slot_indices = VGroup()
        for i in range(size):
            box = Square(side_length=1.1, stroke_color=WHITE, stroke_width=2)
            box.move_to(RIGHT * (i - (size - 1) / 2) * 1.45)
            idx_lbl = Text(f"[{i}]", font=FONT_MONO, font_size=18, color=GRAY).next_to(box, DOWN, buff=0.2)
            slot_boxes.add(box)
            slot_indices.add(idx_lbl)

        self.play(Create(slot_boxes), Write(slot_indices), run_time=self.rt(0.6))
        self.add(caption)

        _, steps = hash_linear_probing_insert(keys, size=size)
        placed_labels = VGroup()

        for st in steps:
            color = GREEN if st["action"] == "place" else (RED if st["action"] in {"collide", "full"} else YELLOW)
            new_cap = Text(st["msg"], font=FONT_MONO, font_size=22, color=color).to_edge(DOWN)
            self.play(Transform(caption, new_cap), run_time=self.rt(0.25))
            idx = st["slot"]
            if st["action"] == "hash":
                self.play(slot_boxes[idx].animate.set_fill(YELLOW, opacity=0.35), run_time=self.rt(0.2))
            elif st["action"] == "collide":
                self.play(slot_boxes[idx].animate.set_fill(RED, opacity=0.45), run_time=self.rt(0.2))
                self.play(slot_boxes[idx].animate.set_fill(BLUE_E, opacity=0.35), run_time=self.rt(0.15))
            elif st["action"] == "place":
                val_lbl = Text(str(st["key"]), font=FONT_MONO, font_size=24, color=WHITE).move_to(
                    slot_boxes[idx].get_center()
                )
                placed_labels.add(val_lbl)
                self.play(
                    slot_boxes[idx].animate.set_fill(BLUE_E, opacity=0.35),
                    Write(val_lbl),
                    run_time=self.rt(0.35),
                )

        done = Text(t("hash.probing.completed"), font=FONT_MONO, font_size=24, color=GREEN).to_edge(DOWN)
        self.play(Transform(caption, done), run_time=self.rt(0.4))
        self.wait(self.wt(0.7))
        self.play(FadeOut(title), FadeOut(slot_boxes), FadeOut(slot_indices), FadeOut(placed_labels), FadeOut(caption))
