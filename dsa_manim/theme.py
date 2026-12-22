"""Cross-platform font resolution with environment variable overrides."""

from __future__ import annotations

import os
import sys

MONO_CANDIDATES: tuple[str, ...] = (
    "Consolas",
    "DejaVu Sans Mono",
    "Liberation Mono",
    "Menlo",
    "Monaco",
    "monospace",
)

SANS_CANDIDATES: tuple[str, ...] = (
    "Arial",
    "DejaVu Sans",
    "Liberation Sans",
    "Helvetica",
    "sans-serif",
)


def _installed_fonts() -> set[str]:
    """Return available system font names via manimpango, or an empty set on failure."""
    try:
        import manimpango

        return set(manimpango.list_fonts())
    except Exception:
        return set()


def resolve_font(env_var: str, candidates: tuple[str, ...]) -> str:
    """Resolve a font name using env override, Windows default, or installed system fonts."""
    override = os.environ.get(env_var, "").strip()
    if override:
        return override

    if sys.platform == "win32":
        return candidates[0]

    available = _installed_fonts()
    if available:
        for name in candidates:
            if name in available:
                return name

    return candidates[-1]


FONT_MONO: str = resolve_font("DSA_FONT_MONO", MONO_CANDIDATES)
FONT_SANS: str = resolve_font("DSA_FONT_SANS", SANS_CANDIDATES)
