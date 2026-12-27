# Contributing to algoritmos-animados-manim

Thank you for your interest in contributing! This repository is an open-source educational collection of Manim animations for Data Structures and Algorithms.

## How You Can Help

- **Report issues** covering visual bugs, incorrect algorithm steps, or portability errors on Linux and macOS.
- **Work on roadmap items** listed in [GitHub Issues](https://github.com/Habini86/algoritmos-animados-manim/issues).
- **Add new DSA animations** such as Kruskal and Prim MST, A\* Search, Hash Tables, and Dynamic Programming.
- **Improve code quality** through refactoring shared helpers, cross-platform fonts, docstrings, tests, and bilingual captions.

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

Run the same syntax, lint, and test checks configured in CI:

```bash
python -m compileall -q algoritmo_de_ordenacao arvores_binarias estruturas_de_dados grafos listas pesquisa tests
ruff check .
pytest -v
```

If you modify or add a Manim scene, verify that it renders cleanly at low quality before pushing:

```bash
manim -ql path/to/scene_file.py SceneClassName
```

Please **do not commit** the generated `media/` folder or large `.mp4` files in pull requests.

## Adding or Updating Translations

On-screen captions for migrated modules live in `dsa_manim/locales/pt_BR.json` and `dsa_manim/locales/en_US.json`. To add or edit text:

1. Add the exact same key and placeholder names to both JSON files.
2. Read the string at runtime inside `construct` or helper functions using `t` from `dsa_manim.i18n`, never at module import time.
3. Run `pytest tests/test_i18n.py -v` to confirm key parity, placeholder matching, and English dry-run rendering.

## Commit & Pull Request Guidelines

- Fork the repository and create a descriptive feature branch such as `feat/...`, `fix/...`, `docs/...`, or `refactor/...`.
- Keep pull requests focused on a single improvement or algorithm scene.
- Reference the related GitHub issue when applicable, for example `Closes #3`.

---

## Como Contribuir — Resumo em Português

1. Faça um fork e crie uma branch específica usando prefixos como `feat/...`, `fix/...`, `docs/...` ou `refactor/...`.
2. Instale as dependências com `pip install -r requirements.txt` e `pip install ruff pytest`.
3. Antes de abrir o Pull Request, valide a sintaxe, o lint e os testes com `python -m compileall`, `ruff check .` e `pytest -v`, e teste a renderização da cena com `manim -ql`.
4. **Não envie** a pasta `media/` nem novos arquivos `.mp4` grandes nos PRs.
5. Para legendas bilíngues, adicione as mesmas chaves e placeholders em `dsa_manim/locales/pt_BR.json` e `dsa_manim/locales/en_US.json`, usando `t` de `dsa_manim.i18n` em tempo de execução e validando com `pytest tests/test_i18n.py -v`.
6. Descreva claramente o que foi alterado e referencie a Issue relacionada, se houver.
