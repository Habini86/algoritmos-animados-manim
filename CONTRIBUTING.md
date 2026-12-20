# Contributing to algoritmos-animados-manim

Thank you for your interest in contributing! This repository is an open-source educational collection of Manim animations for Data Structures and Algorithms.

## How You Can Help

- **Report issues** (visual bugs, incorrect algorithm steps, portability errors on Linux/macOS).
- **Work on roadmap items** listed in [GitHub Issues](https://github.com/Habini86/algoritmos-animados-manim/issues).
- **Add new DSA animations** (e.g., Kruskal/Prim MST, A\* Search, Hash Tables, Dynamic Programming).
- **Improve code quality** (refactoring shared helpers, cross-platform fonts, docstrings, tests, bilingual captions).

## Development Setup

```bash
git clone https://github.com/Habini86/algoritmos-animados-manim.git
cd algoritmos-animados-manim
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install ruff pytest
```

## Checks Before Opening a Pull Request

Run the same syntax and lint checks configured in CI:

```bash
python -m compileall -q algoritmo_de_ordenacao arvores_binarias estruturas_de_dados grafos listas pesquisa
ruff check .
```

If you modify or add a Manim scene, verify that it renders cleanly at low quality before pushing:

```bash
manim -ql path/to/scene_file.py SceneClassName
```

Please **do not commit** the generated `media/` folder or large `.mp4` files in pull requests.

## Commit & Pull Request Guidelines

- Fork the repository and create a descriptive feature branch (`feat/...`, `fix/...`, `docs/...`, `refactor/...`).
- Keep pull requests focused on a single improvement or algorithm scene.
- Reference the related GitHub issue when applicable (e.g., `Closes #3`).

---

## Como Contribuir (Resumo em Português)

1. Faça um fork e crie uma branch específica (`feat/...`, `fix/...`, `docs/...`, `refactor/...`).
2. Instale as dependências (`pip install -r requirements.txt` e `pip install ruff pytest`).
3. Antes de abrir o Pull Request, valide a sintaxe e o lint (`python -m compileall` e `ruff check .`) e teste a renderização da cena com `manim -ql`.
4. **Não envie** a pasta `media/` nem novos arquivos `.mp4` grandes nos PRs.
5. Descreva claramente o que foi alterado e referencie a Issue relacionada, se houver.
