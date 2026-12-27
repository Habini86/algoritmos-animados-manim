"""Unit and bilingual dry-run tests for Day 5 advanced DSA animations."""

from __future__ import annotations

from pathlib import Path

import pytest
from scene_registry import (
    get_scene_class,
    load_script_module,
    run_scene_dry_run,
    scene_key,
)
from test_scenes_smoke import _load_baseline

NEW_SCENES: tuple[tuple[str, str, str], ...] = (
    ("grafos", "mst_kruskal_prim.py", "GrafoKruskal"),
    ("grafos", "mst_kruskal_prim.py", "GrafoPrim"),
    ("grafos", "astar_search.py", "GrafoAStar"),
    ("grafos", "ordenacao_topologica.py", "GrafoOrdenacaoTopologica"),
    ("estruturas_de_dados", "hash_table.py", "HashTableChainingScene"),
    ("estruturas_de_dados", "hash_table.py", "HashTableLinearProbingScene"),
    ("programacao_dinamica", "dp_algoritmos.py", "Knapsack01Scene"),
    ("programacao_dinamica", "dp_algoritmos.py", "LCSDynamicProgrammingScene"),
)


def _is_subsequence(candidate: str, text: str) -> bool:
    it = iter(text)
    return all(ch in it for ch in candidate)


def test_kruskal_and_prim_agree_on_optimal_mst() -> None:
    mod = load_script_module("grafos", "mst_kruskal_prim.py")
    k_edges, k_total, k_steps = mod.kruskal_mst(mod.VERTICES, mod.EDGES_W)
    p_edges, p_total, p_steps = mod.prim_mst(mod.ADJ, "A")

    assert k_total == 10
    assert p_total == 10
    assert len(k_edges) == len(mod.VERTICES) - 1
    assert len(p_edges) == len(mod.VERTICES) - 1
    assert len(k_steps) >= 5
    assert len(p_steps) >= 5


def test_astar_matches_dijkstra_and_heuristic_admissible() -> None:
    astar_mod = load_script_module("grafos", "astar_search.py")
    weighted_mod = load_script_module("grafos", "dijkstra_bellmanford.py")

    path, cost, steps = astar_mod.astar_search(astar_mod.ADJ, astar_mod.HEURISTIC, "A", "F")
    assert path == ["A", "B", "E", "F"]
    assert cost == 8
    assert len(steps) >= 4

    dist_from_goal = weighted_mod.dijkstra(astar_mod.ADJ, "F")[-1]["dist"]
    for vertex, h_val in astar_mod.HEURISTIC.items():
        assert h_val <= dist_from_goal[vertex], f"Inadmissible heuristic at {vertex}"

    d_cost = weighted_mod.dijkstra(astar_mod.ADJ, "A")[-1]["dist"]["F"]
    assert cost == d_cost


def test_kahn_topological_sort_valid_and_detects_cycles() -> None:
    mod = load_script_module("grafos", "ordenacao_topologica.py")
    order, steps = mod.kahn_topological_sort(mod.VERTICES, mod.DIRECTED_EDGES)

    assert len(order) == len(mod.VERTICES)
    assert set(order) == set(mod.VERTICES)
    pos = {node: idx for idx, node in enumerate(order)}
    for u, v in mod.DIRECTED_EDGES:
        assert pos[u] < pos[v], f"Edge {u}->{v} violates topological order"
    assert len(steps) >= 6

    with pytest.raises(ValueError):
        mod.kahn_topological_sort(["X", "Y", "Z"], [("X", "Y"), ("Y", "Z"), ("Z", "X")])


def test_hash_table_chaining_and_linear_probing() -> None:
    mod = load_script_module("estruturas_de_dados", "hash_table.py")
    keys = [12, 22, 7, 17, 5]

    buckets, c_steps = mod.hash_chaining_insert(keys, size=5)
    assert buckets[2] == [12, 22, 7, 17]
    assert buckets[0] == [5]
    assert sum(len(b) for b in buckets) == len(keys)
    assert any(st["collision"] for st in c_steps)

    slots, p_steps = mod.hash_linear_probing_insert(keys, size=5)
    assert len(slots) == 5
    assert set(slots) == set(keys)
    assert any(st["action"] == "collide" for st in p_steps)

    overflow_slots, overflow_steps = mod.hash_linear_probing_insert([1, 2, 3, 4], size=3)
    assert len(overflow_slots) == 3
    assert any(st["action"] == "full" for st in overflow_steps)


def test_knapsack_01_matches_bruteforce() -> None:
    mod = load_script_module("programacao_dinamica", "dp_algoritmos.py")
    weights = [2, 3, 4]
    values = [3, 4, 5]
    capacity = 5

    max_val, selected, dp, steps = mod.knapsack_01(weights, values, capacity)
    assert max_val == 7
    assert sum(weights[idx] for idx in selected) <= capacity
    assert sum(values[idx] for idx in selected) == max_val
    assert len(dp) == len(weights) + 1
    assert len(steps) >= 10

    best_brute = 0
    for mask in range(1 << len(weights)):
        tw = sum(weights[i] for i in range(len(weights)) if mask & (1 << i))
        tv = sum(values[i] for i in range(len(weights)) if mask & (1 << i))
        if tw <= capacity and tv > best_brute:
            best_brute = tv
    assert max_val == best_brute


def test_lcs_dp_finds_valid_optimal_subsequence() -> None:
    mod = load_script_module("programacao_dinamica", "dp_algoritmos.py")
    lcs_str, dp, steps = mod.lcs_dp("ABCB", "BDCB")
    assert len(lcs_str) == 3
    assert dp[-1][-1] == 3
    assert _is_subsequence(lcs_str, "ABCB")
    assert _is_subsequence(lcs_str, "BDCB")
    assert len(steps) >= 10

    lcs_two, dp_two, _ = mod.lcs_dp("AGGTAB", "GXTXAYB")
    assert len(lcs_two) == 4
    assert dp_two[-1][-1] == 4
    assert _is_subsequence(lcs_two, "AGGTAB")
    assert _is_subsequence(lcs_two, "GXTXAYB")


@pytest.mark.parametrize(
    ("category", "filename", "scene_name"),
    NEW_SCENES,
    ids=[scene_key(c, f, s) for c, f, s in NEW_SCENES],
)
def test_new_scenes_dry_run_in_english(
    category: str,
    filename: str,
    scene_name: str,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    baseline = _load_baseline()
    key = scene_key(category, filename, scene_name)
    monkeypatch.setenv("DSA_LANG", "en-US")

    scene_cls = get_scene_class(category, filename, scene_name)
    metrics = run_scene_dry_run(scene_cls, tmp_path)
    expected = baseline[key]

    assert metrics["play_count"] == expected["play_count"]
    assert metrics["wait_count"] == expected["wait_count"]
    assert metrics["mobjects_at_end"] == expected["mobjects_at_end"]
