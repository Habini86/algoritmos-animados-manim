"""Layer 2 tests: unit tests for pure algorithm logic inside the animation scripts."""

from __future__ import annotations

import pytest
from scene_registry import load_script_module


def _inorder_values(node) -> list:
    if node is None:
        return []
    return _inorder_values(node.left) + [node.value] + _inorder_values(node.right)


def _assert_all_avl_balanced(node, bf_fn) -> None:
    if node is None:
        return
    assert abs(bf_fn(node)) <= 1, f"AVL invariant violated at node {node.value} (bf={bf_fn(node)})"
    _assert_all_avl_balanced(node.left, bf_fn)
    _assert_all_avl_balanced(node.right, bf_fn)


def _rb_black_height(node, red_color, black_color) -> int:
    if node is None:
        return 1
    assert node.color in (red_color, black_color)
    if node.color == red_color:
        if node.left is not None:
            assert node.left.color == black_color, f"Red-red violation at {node.value} -> left {node.left.value}"
        if node.right is not None:
            assert node.right.color == black_color, f"Red-red violation at {node.value} -> right {node.right.value}"
    left_bh = _rb_black_height(node.left, red_color, black_color)
    right_bh = _rb_black_height(node.right, red_color, black_color)
    assert left_bh == right_bh, f"Black-height mismatch at {node.value}: left={left_bh}, right={right_bh}"
    return left_bh + (1 if node.color == black_color else 0)


# ---------------------------------------------------------------------------
# Unweighted Graphs: BFS & DFS
# ---------------------------------------------------------------------------


def test_bfs_traversal_and_steps() -> None:
    mod = load_script_module("grafos", "grafos.py")
    visited, steps = mod.bfs(mod.ADJ, "A")

    assert visited == ["A", "B", "C", "D", "E", "F", "G", "H"]
    assert set(visited) == set(mod.VERTICES)
    assert len(visited) == len(mod.VERTICES)

    for step in steps:
        assert step["action"] in {"enqueue", "dequeue"}
        assert step["node"] in mod.VERTICES
        assert isinstance(step["queue"], list)
        assert isinstance(step["msg"], str) and step["msg"]

    dequeue_order = [s["node"] for s in steps if s["action"] == "dequeue"]
    assert dequeue_order == visited


def test_dfs_traversal_and_steps() -> None:
    mod = load_script_module("grafos", "grafos.py")
    visited, steps = mod.dfs(mod.ADJ, "A")

    assert visited == ["A", "B", "D", "E", "H", "G", "C", "F"]
    assert set(visited) == set(mod.VERTICES)
    assert len(visited) == len(mod.VERTICES)

    actions = {s["action"] for s in steps}
    assert {"push", "pop", "visit"}.issubset(actions)
    visit_order = [s["node"] for s in steps if s["action"] == "visit"]
    assert visit_order == visited


# ---------------------------------------------------------------------------
# Weighted Graphs: Dijkstra & Bellman-Ford
# ---------------------------------------------------------------------------


def _reconstruct_path(pred: dict, start: str, target: str) -> list[str]:
    path = []
    cur = target
    while cur is not None:
        path.append(cur)
        if cur == start:
            break
        cur = pred[cur]
    path.reverse()
    assert path[0] == start
    return path


def _path_cost(path: list[str], edge_weights: dict[tuple[str, str], int]) -> int:
    return sum(edge_weights[(path[i], path[i + 1])] for i in range(len(path) - 1))


def test_dijkstra_and_bellman_ford_default_graph() -> None:
    mod = load_script_module("grafos", "dijkstra_bellmanford.py")

    dijkstra_steps = mod.dijkstra(mod.ADJ, "A")
    bellman_steps = mod.bellman_ford(mod.ADJ, mod.EDGES_W, "A")

    expected_dist = {"A": 0, "B": 4, "C": 3, "D": 4, "E": 6}
    d_final = dijkstra_steps[-1]
    b_final = bellman_steps[-1]

    assert d_final["dist"] == expected_dist
    assert b_final["dist"] == expected_dist
    assert d_final["pred"]["A"] is None
    assert b_final["pred"]["A"] is None

    weights: dict[tuple[str, str], int] = {}
    for u, v, w in mod.EDGES_W:
        weights[(u, v)] = w
        weights[(v, u)] = w

    for vertex, dist in expected_dist.items():
        assert _path_cost(_reconstruct_path(d_final["pred"], "A", vertex), weights) == dist
        assert _path_cost(_reconstruct_path(b_final["pred"], "A", vertex), weights) == dist


def test_dijkstra_and_bellman_ford_custom_multihop_shortcut() -> None:
    mod = load_script_module("grafos", "dijkstra_bellmanford.py")
    edges = [
        ("S", "X", 10),
        ("S", "A", 2),
        ("A", "B", 2),
        ("B", "X", 2),
    ]
    adj: dict[str, list[tuple[str, int]]] = {v: [] for v in ("S", "A", "B", "X")}
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    expected = {"S": 0, "A": 2, "B": 4, "X": 6}
    assert mod.dijkstra(adj, "S")[-1]["dist"] == expected
    assert mod.bellman_ford(adj, edges, "S")[-1]["dist"] == expected


# ---------------------------------------------------------------------------
# AVL Rotations & Tree Layout
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("values", "kind", "expected_root"),
    [
        ([30, 20, 10], "LL", 20),
        ([10, 20, 30], "RR", 20),
        ([30, 10, 20], "LR", 20),
        ([10, 30, 20], "RL", 20),
    ],
)
def test_avl_rotations_restore_balance_and_order(
    values: list[int],
    kind: str,
    expected_root: int,
) -> None:
    mod = load_script_module("arvores_binarias", "avl_rotacoes.py")
    root = None
    for v in values:
        root = mod.bst_insert(root, mod.AVLNode(v))
    mod.recompute_heights(root)

    if kind == "LL":
        assert mod.bf(root) == 2
        root = mod.rotate_right(root)
    elif kind == "RR":
        assert mod.bf(root) == -2
        root = mod.rotate_left(root)
    elif kind == "LR":
        assert mod.bf(root) == 2
        root.left = mod.rotate_left(root.left)
        root = mod.rotate_right(root)
    elif kind == "RL":
        assert mod.bf(root) == -2
        root.right = mod.rotate_right(root.right)
        root = mod.rotate_left(root)

    mod.recompute_heights(root)
    assert root.value == expected_root
    assert _inorder_values(root) == sorted(values)
    _assert_all_avl_balanced(root, mod.bf)


def test_tree_layout_positions_monotonic() -> None:
    mod = load_script_module("arvores_binarias", "avl_rotacoes.py")
    root = None
    for v in [20, 10, 30, 5, 15, 25, 35]:
        root = mod.bst_insert(root, mod.AVLNode(v))

    x_idx = mod.inorder_positions(root)
    depths = mod.depth_map(root)
    positions = mod.layout_positions(root)

    ordered_nodes = sorted(x_idx.keys(), key=lambda n: n.value)
    xs = [positions[n][0] for n in ordered_nodes]
    assert xs == sorted(xs)
    assert len(set(xs)) == len(ordered_nodes)

    for node, depth in depths.items():
        if node.left:
            assert positions[node.left][1] < positions[node][1]
            assert depths[node.left] == depth + 1
        if node.right:
            assert positions[node.right][1] < positions[node][1]
            assert depths[node.right] == depth + 1


# ---------------------------------------------------------------------------
# BST Insert & Remove
# ---------------------------------------------------------------------------


def test_bst_insert_and_remove_all_cases() -> None:
    mod = load_script_module("arvores_binarias", "bst_remocao.py")
    values = [7, 3, 9, 1, 5, 8, 10, 0]
    root = None
    for v in values:
        root = mod.insert_bst(root, v)
    assert _inorder_values(root) == sorted(values)

    # Case 0: missing value
    root, removed = mod.remove_bst(root, 999)
    assert removed is None
    assert _inorder_values(root) == sorted(values)

    # Case 1: leaf removal (0)
    root, removed = mod.remove_bst(root, 0)
    assert removed is not None and removed.value == 0
    remaining = [v for v in values if v != 0]
    assert _inorder_values(root) == sorted(remaining)

    # Case 2: two-child removal (root 7)
    root, removed = mod.remove_bst(root, 7)
    assert removed is not None
    remaining = [v for v in remaining if v != 7]
    assert _inorder_values(root) == sorted(remaining)

    # Case 3: one-child removal (10 after removing 9's right? Use fresh tree for deterministic 1-child)
    one_child_root = None
    for v in [10, 5, 2]:
        one_child_root = mod.insert_bst(one_child_root, v)
    one_child_root, removed = mod.remove_bst(one_child_root, 5)
    assert removed is not None and removed.value == 5
    assert _inorder_values(one_child_root) == [2, 10]


def test_bst_busca_insert_preserves_order() -> None:
    mod = load_script_module("arvores_binarias", "bst_busca.py")
    values = [7, 3, 9, 1, 5, 8, 10]
    root = None
    for v in values:
        root = mod.insert_bst(root, v)
    assert _inorder_values(root) == sorted(values)


# ---------------------------------------------------------------------------
# Red-Black Tree
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "values",
    [
        [10, 5, 15, 1, 7, 12, 18, 6],
        [1, 2, 3, 4, 5, 6, 7],
        [7, 6, 5, 4, 3, 2, 1],
    ],
)
def test_red_black_tree_invariants(values: list[int]) -> None:
    mod = load_script_module("arvores_binarias", "rubro_negra.py")
    root = None
    for v in values:
        root, log = mod.rb_insert(root, mod.RBNode(v))
        assert len(log) >= 1
        assert root.color == mod.RBC_BLACK
        _rb_black_height(root, mod.RBC_RED, mod.RBC_BLACK)
        assert _inorder_values(root) == sorted(_inorder_values(root))

    assert _inorder_values(root) == sorted(values)
