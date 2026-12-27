# Changelog

All notable changes to this project are documented in this file.

## [0.2.0] - 2026-12-27

### Added
- Shared `dsa_manim` Python package containing `BaseAlgorithmScene`, binary tree layout utilities, array and linked list builders, caption helpers, live state panels, and weighted-graph distance tables.
- Unified `dsa-manim` CLI runner with `list` and `render` subcommands supporting `--module`, `--quality`, `--data`, `--target`, `--speed`, `--lang`, `--dry-run`, `--media-dir`, and `--print-cmd`.
- Bilingual `pt-BR` and `en-US` localization layer via `dsa_manim.i18n` with 145 synchronized keys in JSON catalogs covering sorting, search, graphs, dynamic programming, hash tables, and shared state panels.
- Eight new bilingual animations expanding the catalog from 32 to 40 scenes across 7 modules: Kruskal MST, Prim MST, A\* Search, Kahn Topological Sort, Hash Tables with separate chaining and linear probing, 0/1 Knapsack, and Longest Common Subsequence.
- Automated `pytest` suite covering scene inventory, pure algorithm invariants, a 40-scene deterministic dry-run oracle, 7 real PNG frame smoke renders via Cairo and Pango, bilingual parity checks, and CLI tests.
- GitHub Actions CI workflow validating Python `3.11` syntax and Ruff checks alongside the Python `3.13` test suite, plus a manual workflow for rendering release video artifacts.

### Changed
- Replaced 206 hardcoded `Consolas` and 2 hardcoded `Arial` font references with cross-platform font resolution and environment overrides.
- Removed 3 deprecated `set_max_width` calls and color emoji characters that caused Pango fallback warnings on Linux.
- Refactored 23 existing scripts onto `dsa_manim`, removing over 550 lines of duplicated code while keeping the 32 original scene baselines and MP4 videos intact.
- Updated dependency bounds to `manim>=0.19.0,<1.0.0` and `numpy>=1.26.0,<3.0.0`, and switched license metadata to the SPDX `MIT` string.

## [0.1.0] - 2025-12-19

### Added
- Initial open-source academic release derived from undergraduate applied research at IFTO — Campus Araguaína, containing 27 standalone Manim scripts and 32 pre-rendered 1080p MP4 animations across 6 Data Structures I and II modules under the MIT License.
