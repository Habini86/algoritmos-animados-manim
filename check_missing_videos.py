import os
import re

# Pasta dos scripts e dos vídeos
scripts_dir = "."
videos_dir = os.path.join("media", "videos", "all")

# Lista de scripts de animação
scripts = [
    "avl_rotacoes.py",
    "binary_tree_traversals.py",
    "bst_busca.py",
    "bst_insercao_animada.py",
    "bst_remocao.py",
    "bubble_sort.py",
    "dijkstra_bellmanford.py",
    "grafos.py",
    "heap_operations.py",
    "insertion_sort.py",
    "lista_atualizacao.py",
    "lista_circular_insercao.py",
    "lista_circular_percurso.py",
    "lista_circular_remocao.py",
    "lista_circular_rotacao.py",
    "lista_insercao.py",
    "lista_remocao.py",
    "lista_simples_percurso.py",
    "lista_simples_rotacao.py",
    "merge_sort.py",
    "pesquisa_binaria.py",
    "pesquisa_sequencial.py",
    "queue_operations.py",
    "quick_sort.py",
    "rubro_negra.py",
    "selection_sort.py",
    "stack_operations.py",
]

# Função para extrair o nome da classe Scene principal do arquivo
def get_scene_class(pyfile):
    with open(pyfile, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"class\s+(\w+)\s*\(\s*Scene", line)
            if m:
                return m.group(1)
    return None

# Lista vídeos já existentes
videos = set()
if os.path.exists(videos_dir):
    for f in os.listdir(videos_dir):
        if f.endswith(".mp4"):
            videos.add(f)

# Verifica quais faltam
faltam = []
for script in scripts:
    py_path = os.path.join(scripts_dir, script)
    if not os.path.exists(py_path):
        continue
    scene = get_scene_class(py_path)
    if not scene:
        continue
    video_name = f"{scene}.mp4"
    if video_name not in videos:
        faltam.append((script, scene))

# Gera comandos manim para os que faltam
print("# Comandos para gerar os vídeos que faltam em 1080p:")
for script, scene in faltam:
    print(f"manim -pql {script} {scene} -r 1920,1080")