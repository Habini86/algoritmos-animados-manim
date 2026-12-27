"""Lightweight localization helpers supporting Brazilian Portuguese and English."""

from __future__ import annotations

import json
import os
from functools import lru_cache
from pathlib import Path
from typing import Any

SUPPORTED_LANGS: tuple[str, ...] = ("pt-BR", "en-US")
DEFAULT_LANG: str = "pt-BR"

_LANG_ALIASES: dict[str, str] = {
    "pt": "pt-BR",
    "pt-br": "pt-BR",
    "pt_br": "pt-BR",
    "en": "en-US",
    "en-us": "en-US",
    "en_us": "en-US",
}

_LOCALE_FILES: dict[str, str] = {
    "pt-BR": "pt_BR.json",
    "en-US": "en_US.json",
}


def normalize_lang(code: str | None) -> str:
    """Normalize a language code or alias to a canonical supported locale."""
    if code is None:
        return DEFAULT_LANG
    cleaned = code.strip().lower()
    if not cleaned:
        return DEFAULT_LANG
    canonical = _LANG_ALIASES.get(cleaned)
    if canonical is None:
        supported = ", ".join(SUPPORTED_LANGS)
        raise ValueError(f"Unsupported language {code!r}. Supported languages: {supported}")
    return canonical


def get_lang(env_var: str = "DSA_LANG") -> str:
    """Return the active canonical language resolved from env_var."""
    return normalize_lang(os.environ.get(env_var))


@lru_cache(maxsize=len(_LOCALE_FILES))
def load_catalog(lang: str) -> dict[str, str]:
    """Load and cache the JSON translation dictionary for the given locale."""
    canonical = normalize_lang(lang)
    catalog_path = Path(__file__).resolve().parent / "locales" / _LOCALE_FILES[canonical]
    data = json.loads(catalog_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Locale catalog must be a JSON object: {catalog_path}")
    return {str(key): str(value) for key, value in data.items()}


def t(key: str, *, lang: str | None = None, **kwargs: Any) -> str:
    """Translate key using the requested or active locale and format placeholders."""
    active_lang = normalize_lang(lang) if lang is not None else get_lang()
    catalog = load_catalog(active_lang)
    if key not in catalog:
        raise KeyError(f"Missing translation key {key!r} in locale {active_lang}")
    template = catalog[key]
    return template.format(**kwargs) if kwargs else template
