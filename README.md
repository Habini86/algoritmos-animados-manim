# Data Structures & Algorithms Animated with Manim

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![Manim Community](https://img.shields.io/badge/Manim-Community%20Edition-brightgreen.svg)](https://www.manim.community/)
[![Scenes](https://img.shields.io/badge/scenes-40%20animations-purple.svg)](Videos)
[![Release](https://img.shields.io/github/v/release/Habini86/algoritmos-animados-manim?color=orange)](https://github.com/Habini86/algoritmos-animados-manim/releases)

> **English** | [Português — Brasil](#português--brasil)

An actively maintained open-source collection of **32 Python scripts** implementing **40 step-by-step Manim animations** alongside **32 pre-rendered 1080p MP4 videos from the original academic release**, covering core and advanced **Data Structures and Algorithms** topics taught in CS1 and CS2 courses.

Originally developed as applied academic research for an undergraduate thesis at the **Federal Institute of Tocantins, IFTO — Campus Araguaína, in 2026**, the repository is now evolving into a modular, cross-platform, bilingual educational toolkit.

## Why This Project Exists

Students often understand the high-level idea of an algorithm while struggling to follow its internal memory mutations, pointer redirections, tree rotations, or graph relaxation steps. Each scene makes those intermediate states visible in real time, pairing clean visual transitions with synchronized state panels such as distance and predecessor tables in Dijkstra and Bellman-Ford, balance-factor indicators in AVL trees, and dual tree plus array views for Binary Heaps.

## Scene Catalog — 40 Animations across 7 Modules

| Module | Scripts | Scenes | Topics Covered | Pre-rendered Videos |
| :--- | :---: | :---: | :--- | :--- |
| **`pesquisa/`** | 2 | 2 | Sequential Search, Binary Search | [Videos/pesquisa](Videos/pesquisa) |
| **`listas/`** | 9 | 9 | Linear and Circular Lists covering insertion, removal, update, traversal, and rotation | [Videos/listas](Videos/listas) |
| **`estruturas_de_dados/`** | 4 | 5 | Stack using `push`, `pop`, and `peek`; Queue using `enqueue`, `dequeue`, and `peek`; Heap and Heapsort; Hash Tables using chaining and linear probing | [Videos/estruturas_de_dados](Videos/estruturas_de_dados) |
| **`algoritmo_de_ordenacao/`** | 5 | 5 | Bubble Sort, Insertion Sort, Selection Sort, Merge Sort, Quick Sort | [Videos/algoritmo_de_ordenacao](Videos/algoritmo_de_ordenacao) |
| **`arvores_binarias/`** | 6 | 9 | BST covering search, insert, and remove; AVL rotations LL, RR, LR, and RL; Binary Tree Traversals; Red-Black Tree | [Videos/arvores_binarias](Videos/arvores_binarias) |
| **`grafos/`** | 5 | 8 | BFS, DFS, Dijkstra, Bellman-Ford, Kruskal MST, Prim MST, A\* Search, Topological Sort using Kahn algorithm | [Videos/grafos](Videos/grafos) |
| **`programacao_dinamica/`** | 1 | 2 | 0/1 Knapsack, Longest Common Subsequence | Render via `dsa-manim` |
| **Total** | **32** | **40** | **Data Structures I, II, and advanced DSA** | **[Videos/](Videos)** |

## Quick Start

### 1. Prerequisites

- Python `>=3.10`
- System dependencies required by [Manim Community Edition](https://docs.manim.community/en/stable/installation.html) using FFmpeg, Cairo, Pango, and optional LaTeX

### 2. Installation

```bash
git clone https://github.com/Habini86/algoritmos-animados-manim.git
cd algoritmos-animados-manim
pip install -e .
```

### 3. Render Any Animation

You can render scenes using the unified `dsa-manim` CLI runner, which resolves cross-platform fonts automatically and supports custom input datasets on sorting, search, and tree scenes:

```bash
dsa-manim list
dsa-manim render bubble_sort --quality low --data "5,2,9,1" --lang en-US
dsa-manim render PesquisaBinaria --quality low --data "2,4,6,8,10" --target 6 --lang en-US
dsa-manim render GrafoDijkstra --quality high --lang en-US
```

You can also invoke Manim directly using `-qh` for 1080p high quality, or `-ql` for fast 480p previews:

```bash
manim -qh algoritmo_de_ordenacao/bubble_sort.py BubbleSortScene
manim -ql arvores_binarias/avl_rotacoes.py AVLRotacaoLR
manim -qh grafos/dijkstra_bellmanford.py GrafoDijkstra
```

Rendered videos are saved inside Manim's default `media/` output directory.

## Roadmap

Completed milestones shipped in [v0.2.0](CHANGELOG.md):

- Automated `pytest` test suite covering scene inventory, pure algorithm logic, a 40-scene dry-run baseline oracle, and 7 PNG smoke renders in GitHub Actions CI.
- Cross-platform font theme replacing hardcoded Windows references for `Consolas` and `Arial`, clean removal of deprecated Manim calls and emoji fallback warnings, and the parameterized `dsa-manim` CLI runner.
- Modular `dsa_manim` package extracting `BaseAlgorithmScene`, shared binary tree layouts, array and list builders, caption helpers, and state panel components across tree, list, sorting, search, and graph scripts.
- Bilingual `pt-BR` and `en-US` localization layer using `dsa_manim.i18n` and JSON catalogs, plus the CLI `--lang` flag covering sorting, graph, search, and shared state panel captions.
- Curriculum expansion adding 8 bilingual animations covering Kruskal and Prim MST, A\* Search, Topological Sort using Kahn algorithm, Hash Tables using chaining and linear probing, 0/1 Knapsack, and LCS.

Next cycle — v0.3.0 roadmap tracked in [GitHub Issues](https://github.com/Habini86/algoritmos-animados-manim/issues):

- Complete bilingual `en-US` and `pt-BR` localization across the remaining 21 tree, list, and linear structure scenes.
- Extend runtime CLI parameterization across all 40 scenes including graphs, heaps, AVL rotations, and linked lists.
- Add a synchronized pseudocode highlight and live operation counter panel to `dsa_manim`.
- Embed lightweight GIF previews in README and automate PyPI publishing on tagged releases.
- Add indexing and all-pairs graph animations covering Trie prefix trees, B-Trees, and Floyd-Warshall.

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Academic Origin & Credits

This project originated as an applied research undergraduate thesis presented in the **Analysis and Systems Development** program at **Instituto Federal de Educação, Ciência e Tecnologia do Tocantins, IFTO — Campus Araguaína**:

- **Title:** *Material de Apoio para a Disciplina de Estrutura de Dados: Visualização Animada de Algoritmos de Estrutura de Dados Utilizando Manim como Ferramenta Didática*, 2026
- **Authors:** Arthur Maciel de Oliveira & Vinicius Rodrigues Zerbini
- **Advisors:** Me. Evaldo da Silva Andrade as advisor & Dr. Walisson Pereira de Sousa as co-advisor

## License

Released under the [MIT License](LICENSE).

---

## Português — Brasil

Uma coleção open-source em evolução ativa com **32 scripts Python** que implementam **40 animações passo a passo em Manim**, além de **32 vídeos MP4 em 1080p pré-renderizados** da edição acadêmica original, cobrindo os principais conteúdos de **Estrutura de Dados I, II e tópicos avançados**.

Originalmente desenvolvido como Trabalho de Conclusão de Curso no **Instituto Federal do Tocantins, IFTO — Campus Araguaína, em 2026**, o repositório segue evoluindo com foco em modularização, portabilidade multiplataforma, suporte bilíngue e novos algoritmos.

### O que você encontra neste projeto

- Animações didáticas organizadas em 7 pastas temáticas:
  - [Algoritmos de Pesquisa](Videos/pesquisa) na pasta `pesquisa/`, com 2 cenas
  - [Listas Simples e Circulares](Videos/listas) na pasta `listas/`, com 9 cenas
  - [Estruturas de Dados Auxiliares](Videos/estruturas_de_dados) na pasta `estruturas_de_dados/`, com 5 cenas: Pilha, Fila, Heap com Heapsort e Tabelas Hash com encadeamento e sondagem linear
  - [Algoritmos de Ordenação](Videos/algoritmo_de_ordenacao) na pasta `algoritmo_de_ordenacao/`, com 5 cenas
  - [Árvores Binárias e Balanceadas](Videos/arvores_binarias) na pasta `arvores_binarias/`, com 9 cenas: BST, rotações AVL, percursos e Rubro-Negra
  - [Grafos](Videos/grafos) na pasta `grafos/`, com 8 cenas: BFS, DFS, Dijkstra, Bellman-Ford, Kruskal, Prim, Busca A\* e Ordenação Topológica com Kahn
  - Programação Dinâmica na pasta `programacao_dinamica/`, com 2 cenas: Mochila 0/1 e LCS
- Painéis sincronizados de estado interno, incluindo tabelas de distância e predecessor em Dijkstra e Bellman-Ford, fator de balanceamento na AVL e visão dupla de árvore com array no Heap.

### Ordem recomendada de estudo

Para melhor compreensão, recomenda-se assistir aos vídeos partindo das estruturas lineares e algoritmos mais simples — **Pesquisa → Listas → Pilha, Fila e Heap → Ordenação** — até as estruturas hierárquicas e relacionais — **Árvores → Grafos**. Todos os vídeos prontos estão em [Videos/](Videos).

### Como executar localmente

1. Instale o pacote e as dependências — requer Python `>=3.10` e as dependências de sistema do Manim usando FFmpeg:
   ```bash
   pip install -e .
   ```
2. Liste ou renderize qualquer cena usando a CLI `dsa-manim`, que seleciona fontes compatíveis com o sistema operacional e aceita entradas customizadas e idioma via `--lang`:
   ```bash
   dsa-manim list
   dsa-manim render bubble_sort --quality low --data "5,2,9,1" --lang en-US
   dsa-manim render PesquisaBinaria --quality low --data "2,4,6,8,10" --target 6 --lang pt-BR
   ```
3. Se preferir, execute o Manim diretamente usando `-qh` para 1080p ou `-ql` para prévia rápida em 480p:
   ```bash
   manim -qh algoritmo_de_ordenacao/bubble_sort.py BubbleSortScene
   ```
4. O vídeo gerado ficará disponível na pasta padrão `media/` do Manim.

### Origem Acadêmica

Este projeto nasceu do Trabalho de Conclusão de Curso aprovado em 23 de junho de 2026 no curso superior de **Tecnologia em Análise e Desenvolvimento de Sistemas** do **IFTO — Campus Araguaína**:

- **Título:** *Material de Apoio para a Disciplina de Estrutura de Dados: Visualização Animada de Algoritmos de Estrutura de Dados Utilizando Manim como Ferramenta Didática*
- **Autores:** Arthur Maciel de Oliveira e Vinicius Rodrigues Zerbini
- **Orientação:** Me. Evaldo da Silva Andrade como orientador e Dr. Walisson Pereira de Sousa como coorientador

### Contribuições e Licença

Contribuições são muito bem-vindas! Confira o guia em [CONTRIBUTING.md](CONTRIBUTING.md) e o roadmap público em [Issues](https://github.com/Habini86/algoritmos-animados-manim/issues). Distribuído sob a [Licença MIT](LICENSE).
