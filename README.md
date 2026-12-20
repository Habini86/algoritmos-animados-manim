# Data Structures & Algorithms Animated with Manim

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![Manim Community](https://img.shields.io/badge/Manim-Community%20Edition-brightgreen.svg)](https://www.manim.community/)
[![Scenes](https://img.shields.io/badge/scenes-32%20animations-purple.svg)](Videos)

> **English** | [Português (Brasil)](#português--brasil)

An actively maintained open-source collection of **27 Python scripts** implementing **32 step-by-step Manim animations** (plus **32 pre-rendered 1080p MP4 videos**) covering core **Data Structures and Algorithms (DSA)** topics taught in CS1/CS2 courses.

Originally developed as applied academic research (undergraduate thesis / TCC) at the **Federal Institute of Tocantins (IFTO) — Campus Araguaína (2026)**, the repository is now evolving into a modular, cross-platform, bilingual educational toolkit.

## Why This Project Exists

Students often understand the high-level idea of an algorithm while struggling to follow its internal memory mutations, pointer redirections, tree rotations, or graph relaxation steps. Each scene makes those intermediate states visible in real time—pairing clean visual transitions with synchronized state panels (e.g., distance/predecessor tables in Dijkstra and Bellman-Ford, balance-factor indicators in AVL trees, and dual tree + array views for Binary Heaps).

## Scene Catalog (32 Animations across 6 Modules)

| Module | Scripts | Scenes | Topics Covered | Pre-rendered Videos |
| :--- | :---: | :---: | :--- | :--- |
| **`pesquisa/`** | 2 | 2 | Sequential Search, Binary Search | [Videos/pesquisa](Videos/pesquisa) |
| **`listas/`** | 9 | 9 | Linear & Circular Lists (insertion, removal, update, traversal, rotation) | [Videos/listas](Videos/listas) |
| **`estruturas_de_dados/`** | 3 | 3 | Stack (`push`/`pop`/`peek`), Queue (`enqueue`/`dequeue`/`peek`), Heap & Heapsort | [Videos/estruturas_de_dados](Videos/estruturas_de_dados) |
| **`algoritmo_de_ordenacao/`** | 5 | 5 | Bubble Sort, Insertion Sort, Selection Sort, Merge Sort, Quick Sort | [Videos/algoritmo_de_ordenacao](Videos/algoritmo_de_ordenacao) |
| **`arvores_binarias/`** | 6 | 9 | BST (search, insert, remove), AVL rotations (LL, RR, LR, RL), Binary Tree Traversals, Red-Black Tree | [Videos/arvores_binarias](Videos/arvores_binarias) |
| **`grafos/`** | 2 | 4 | BFS, DFS, Dijkstra, Bellman-Ford | [Videos/grafos](Videos/grafos) |
| **Total** | **27** | **32** | **Data Structures I & II curriculum** | **[Videos/](Videos)** |

## Quick Start

### 1. Prerequisites

- Python `>=3.10`
- System dependencies required by [Manim Community Edition](https://docs.manim.community/en/stable/installation.html) (FFmpeg, Cairo/Pango, and optional LaTeX)

### 2. Installation

```bash
git clone https://github.com/Habini86/algoritmos-animados-manim.git
cd algoritmos-animados-manim
pip install -r requirements.txt
```

### 3. Render Any Animation

Use Manim's `-qh` flag for 1080p high quality (or `-ql` for fast 480p previews):

```bash
manim -qh algoritmo_de_ordenacao/bubble_sort.py BubbleSortScene
manim -ql arvores_binarias/avl_rotacoes.py AVLRotacaoLR
manim -qh grafos/dijkstra_bellmanford.py GrafoDijkstra
```

Rendered videos are saved inside Manim's default `media/` output directory.

## Roadmap

Planned engineering improvements are tracked publicly in [GitHub Issues](https://github.com/Habini86/algoritmos-animados-manim/issues):

- Refactor duplicated tree layout, array, and caption helpers into a reusable shared Manim package.
- Replace hardcoded Windows font references (`Consolas` / `Arial`) with cross-platform defaults and add a parameterized CLI runner.
- Add `pytest` unit tests for algorithm logic and Manim dry-run smoke tests to CI.
- Add bilingual i18n support (EN / PT-BR) for on-screen scene captions.
- Expand curriculum coverage with Kruskal/Prim MST, A\* Search, Hash Tables, and Dynamic Programming scenes.

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Academic Origin & Credits

This project originated as an applied research undergraduate thesis (TCC) presented in the **Analysis and Systems Development (ADS)** program at **Instituto Federal de Educação, Ciência e Tecnologia do Tocantins (IFTO) — Campus Araguaína**:

- **Title:** *Material de Apoio para a Disciplina de Estrutura de Dados: Visualização Animada de Algoritmos de Estrutura de Dados Utilizando Manim como Ferramenta Didática* (2026)
- **Authors:** Arthur Maciel de Oliveira & Vinicius Rodrigues Zerbini
- **Advisors:** Me. Evaldo da Silva Andrade (advisor) & Dr. Walisson Pereira de Sousa (co-advisor)

## License

Released under the [MIT License](LICENSE).

---

## Português — Brasil

Uma coleção open-source em evolução ativa com **27 scripts Python** que implementam **32 animações passo a passo em Manim** (além de **32 vídeos MP4 em 1080p pré-renderizados**) cobrindo os principais conteúdos de **Estrutura de Dados I e II**.

Originalmente desenvolvido como Trabalho de Conclusão de Curso (TCC) no **Instituto Federal do Tocantins (IFTO) — Campus Araguaína (2026)**, o repositório segue evoluindo com foco em modularização, portabilidade multiplataforma, suporte bilíngue e novos algoritmos.

### O que você encontra neste projeto

- Animações didáticas organizadas em 6 pastas temáticas:
  - [Algoritmos de Pesquisa](Videos/pesquisa) (`pesquisa/` — 2 cenas)
  - [Listas Simples e Circulares](Videos/listas) (`listas/` — 9 cenas)
  - [Estruturas de Dados Auxiliares](Videos/estruturas_de_dados) (`estruturas_de_dados/` — 3 cenas: Pilha, Fila e Heap/Heapsort)
  - [Algoritmos de Ordenação](Videos/algoritmo_de_ordenacao) (`algoritmo_de_ordenacao/` — 5 cenas)
  - [Árvores Binárias e Balanceadas](Videos/arvores_binarias) (`arvores_binarias/` — 9 cenas: BST, rotações AVL, percursos e Rubro-Negra)
  - [Grafos](Videos/grafos) (`grafos/` — 4 cenas: BFS, DFS, Dijkstra e Bellman-Ford)
- Painéis sincronizados de estado interno (tabelas de distância/predecessor em Dijkstra e Bellman-Ford, fator de balanceamento na AVL e visão dupla árvore + array no Heap).

### Ordem recomendada de estudo

Para melhor compreensão, recomenda-se assistir aos vídeos partindo das estruturas lineares e algoritmos mais simples (**Pesquisa → Listas → Pilha/Fila/Heap → Ordenação**) até as estruturas hierárquicas e relacionais (**Árvores → Grafos**). Todos os vídeos prontos estão em [Videos/](Videos).

### Como executar localmente

1. Instale as dependências (requer Python `>=3.10` e as dependências de sistema do Manim, como FFmpeg):
   ```bash
   pip install -r requirements.txt
   ```
2. Renderize qualquer cena informando o arquivo e o nome da classe (`-qh` para 1080p ou `-ql` para prévia rápida em 480p):
   ```bash
   manim -qh algoritmo_de_ordenacao/bubble_sort.py BubbleSortScene
   ```
3. O vídeo gerado ficará disponível na pasta padrão `media/` do Manim.

### Origem Acadêmica

Este projeto nasceu do Trabalho de Conclusão de Curso (aprovado em 23 de junho de 2026) no curso superior de **Tecnologia em Análise e Desenvolvimento de Sistemas** do **IFTO — Campus Araguaína**:

- **Título:** *Material de Apoio para a Disciplina de Estrutura de Dados: Visualização Animada de Algoritmos de Estrutura de Dados Utilizando Manim como Ferramenta Didática*
- **Autores:** Arthur Maciel de Oliveira e Vinicius Rodrigues Zerbini
- **Orientação:** Me. Evaldo da Silva Andrade (orientador) e Dr. Walisson Pereira de Sousa (coorientador)

### Contribuições e Licença

Contribuições são muito bem-vindas! Confira o guia em [CONTRIBUTING.md](CONTRIBUTING.md) e o roadmap público em [Issues](https://github.com/Habini86/algoritmos-animados-manim/issues). Distribuído sob a [Licença MIT](LICENSE).
