import os
import shutil

grupos = {
    "algoritmo_de_ordenacao": [
        "BubbleSortScene",
        "InsertionSortScene",
        "SelectionSortScene",
        "MergeSortScene",
        "QuickSortScene"
    ],
    "estruturas_de_dados": [
        "StackOperationsScene",
        "QueueOperationsScene",
        "HeapDidaticaScene"
    ],
    "arvores_binarias": [
        "BinaryTreeTraversalsScene",
        "BSTBusca",
        "BSTInsercaoAnimada",
        "BSTRemocao",
        "AVLRotacaoLL",
        "AVLRotacaoLR",
        "AVLRotacaoRL",
        "AVLRotacaoRR",
        "ArvoreRubroNegra"
    ],
    "listas": [
        "ListaInsercao",
        "ListaRemocao",
        "ListaAtualizacao",
        "ListaCircularInsercao",
        "ListaCircularRemocao",
        "ListaCircularPercurso",
        "ListaCircularRotacao",
        "ListaSimplesPercurso",
        "ListaSimplesRotacao"
    ],
    "pesquisa": [
        "PesquisaSequencial",
        "PesquisaBinaria"
    ],
    "grafos": [
        "GrafoBellmanFord",
        "GrafoBFS",
        "GrafoDFS",
        "GrafoDijkstra"
    ]
}

base_dir = os.path.join("media", "videos", "all")

# Cria as subpastas se não existirem
for grupo in grupos:
    os.makedirs(os.path.join(base_dir, grupo), exist_ok=True)

# Move os vídeos para as subpastas correspondentes
for file in os.listdir(base_dir):
    if not file.endswith(".mp4"):
        continue
    nome = os.path.splitext(file)[0]
    moved = False
    for grupo, cenas in grupos.items():
        if nome in cenas:
            src = os.path.join(base_dir, file)
            dst = os.path.join(base_dir, grupo, file)
            shutil.move(src, dst)
            print(f"Movido: {file} -> {grupo}/")
            moved = True
            break
    if not moved:
        print(f"Não categorizado: {file}")