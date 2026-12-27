"""Single source of truth for all 40 concrete Manim animation scenes."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

# Exact 32 scenes originally published with pre-rendered TCC MP4 videos
TCC_PRERENDERED_SCENES: tuple[tuple[str, str, str], ...] = (
    # algoritmo_de_ordenacao: 5 scripts and 5 scenes
    ("algoritmo_de_ordenacao", "bubble_sort.py", "BubbleSortScene"),
    ("algoritmo_de_ordenacao", "insertion_sort.py", "InsertionSortScene"),
    ("algoritmo_de_ordenacao", "merge_sort.py", "MergeSortScene"),
    ("algoritmo_de_ordenacao", "quick_sort.py", "QuickSortScene"),
    ("algoritmo_de_ordenacao", "selection_sort.py", "SelectionSortScene"),
    # arvores_binarias: 6 scripts and 9 scenes
    ("arvores_binarias", "avl_rotacoes.py", "AVLRotacaoLL"),
    ("arvores_binarias", "avl_rotacoes.py", "AVLRotacaoRR"),
    ("arvores_binarias", "avl_rotacoes.py", "AVLRotacaoLR"),
    ("arvores_binarias", "avl_rotacoes.py", "AVLRotacaoRL"),
    ("arvores_binarias", "binary_tree_traversals.py", "BinaryTreeTraversalsScene"),
    ("arvores_binarias", "bst_busca.py", "BSTBusca"),
    ("arvores_binarias", "bst_insercao_animada.py", "BSTInsercaoAnimada"),
    ("arvores_binarias", "bst_remocao.py", "BSTRemocao"),
    ("arvores_binarias", "rubro_negra.py", "ArvoreRubroNegra"),
    # estruturas_de_dados: 3 scripts and 3 scenes
    ("estruturas_de_dados", "heap_operations.py", "HeapDidaticaScene"),
    ("estruturas_de_dados", "queue_operations.py", "QueueOperationsScene"),
    ("estruturas_de_dados", "stack_operations.py", "StackOperationsScene"),
    # grafos: 2 scripts and 4 scenes
    ("grafos", "dijkstra_bellmanford.py", "GrafoDijkstra"),
    ("grafos", "dijkstra_bellmanford.py", "GrafoBellmanFord"),
    ("grafos", "grafos.py", "GrafoBFS"),
    ("grafos", "grafos.py", "GrafoDFS"),
    # listas: 9 scripts and 9 scenes
    ("listas", "lista_atualizacao.py", "ListaAtualizacao"),
    ("listas", "lista_circular_insercao.py", "ListaCircularInsercao"),
    ("listas", "lista_circular_percurso.py", "ListaCircularPercurso"),
    ("listas", "lista_circular_remocao.py", "ListaCircularRemocao"),
    ("listas", "lista_circular_rotacao.py", "ListaCircularRotacao"),
    ("listas", "lista_insercao.py", "ListaInsercao"),
    ("listas", "lista_remocao.py", "ListaRemocao"),
    ("listas", "lista_simples_percurso.py", "ListaSimplesPercurso"),
    ("listas", "lista_simples_rotacao.py", "ListaSimplesRotacao"),
    # pesquisa: 2 scripts and 2 scenes
    ("pesquisa", "pesquisa_binaria.py", "PesquisaBinaria"),
    ("pesquisa", "pesquisa_sequencial.py", "PesquisaSequencial"),
)

# Each entry stores category_dir, script_filename, and scene_class_name
EXPECTED_SCENES: tuple[tuple[str, str, str], ...] = TCC_PRERENDERED_SCENES + (
    # estruturas_de_dados expansion: 1 script and 2 scenes
    ("estruturas_de_dados", "hash_table.py", "HashTableChainingScene"),
    ("estruturas_de_dados", "hash_table.py", "HashTableLinearProbingScene"),
    # grafos expansion: 3 scripts and 4 scenes
    ("grafos", "astar_search.py", "GrafoAStar"),
    ("grafos", "mst_kruskal_prim.py", "GrafoKruskal"),
    ("grafos", "mst_kruskal_prim.py", "GrafoPrim"),
    ("grafos", "ordenacao_topologica.py", "GrafoOrdenacaoTopologica"),
    # programacao_dinamica: 1 script and 2 scenes
    ("programacao_dinamica", "dp_algoritmos.py", "Knapsack01Scene"),
    ("programacao_dinamica", "dp_algoritmos.py", "LCSDynamicProgrammingScene"),
)

# One fast representative scene per module for Cairo and Pango PNG frame smoke tests
REPRESENTATIVE_RENDER_SCENES: tuple[tuple[str, str, str], ...] = (
    ("pesquisa", "pesquisa_sequencial.py", "PesquisaSequencial"),
    ("listas", "lista_atualizacao.py", "ListaAtualizacao"),
    ("estruturas_de_dados", "stack_operations.py", "StackOperationsScene"),
    ("algoritmo_de_ordenacao", "bubble_sort.py", "BubbleSortScene"),
    ("arvores_binarias", "bst_busca.py", "BSTBusca"),
    ("grafos", "dijkstra_bellmanford.py", "GrafoDijkstra"),
    ("programacao_dinamica", "dp_algoritmos.py", "Knapsack01Scene"),
)

SCRIPT_CATEGORIES: tuple[str, ...] = tuple(sorted({category for category, _, _ in EXPECTED_SCENES}))


@dataclass(frozen=True)
class SceneEntry:
    """Metadata describing a registered Manim scene."""

    category: str
    filename: str
    scene_name: str
    script_stem: str

    @property
    def relative_script_path(self) -> str:
        """Return the repository-relative POSIX path to the Python script."""
        return f"{self.category}/{self.filename}"


SCENE_ENTRIES: tuple[SceneEntry, ...] = tuple(
    SceneEntry(
        category=category,
        filename=filename,
        scene_name=scene_name,
        script_stem=Path(filename).stem,
    )
    for category, filename, scene_name in EXPECTED_SCENES
)


def list_scenes(module: str | None = None) -> tuple[SceneEntry, ...]:
    """Return registered scene entries grouped by module folder name."""
    if not module:
        return tuple(sorted(SCENE_ENTRIES, key=lambda entry: entry.category))
    normalized = module.strip().lower()
    matches = tuple(entry for entry in SCENE_ENTRIES if entry.category.lower() == normalized)
    if not matches:
        available = ", ".join(SCRIPT_CATEGORIES)
        raise ValueError(f"Unknown module {module!r}. Available modules: {available}")
    return matches


def resolve_scene(query: str) -> SceneEntry:
    """Resolve a scene by class name, unique script stem, or category/scene_name."""
    raw = query.strip()
    if not raw:
        raise ValueError("Scene query cannot be empty")
    normalized = raw.lower()

    if "/" in normalized:
        category_part, scene_part = normalized.split("/", 1)
        exact_path_matches = [
            entry
            for entry in SCENE_ENTRIES
            if entry.category.lower() == category_part
            and scene_part in {entry.scene_name.lower(), entry.script_stem.lower()}
        ]
        if len(exact_path_matches) == 1:
            return exact_path_matches[0]
        if len(exact_path_matches) > 1:
            names = ", ".join(entry.scene_name for entry in exact_path_matches)
            raise ValueError(f"Ambiguous scene query {raw!r}. Matches: {names}")
        raise ValueError(f"No scene found matching {raw!r}. Run dsa-manim list to inspect available names.")

    name_matches = [entry for entry in SCENE_ENTRIES if entry.scene_name.lower() == normalized]
    if len(name_matches) == 1:
        return name_matches[0]

    stem_matches = [entry for entry in SCENE_ENTRIES if entry.script_stem.lower() == normalized]
    if len(stem_matches) == 1:
        return stem_matches[0]
    if len(stem_matches) > 1:
        names = ", ".join(entry.scene_name for entry in stem_matches)
        raise ValueError(f"Ambiguous script stem {raw!r}. Specify one of: {names}")

    raise ValueError(f"No scene found matching {raw!r}. Run dsa-manim list to inspect available names.")
