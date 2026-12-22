"""Environment-based runtime parameter helpers preserving original defaults."""

from __future__ import annotations

import os


def get_int_list(default: list[int], env_var: str = "DSA_DATA") -> list[int]:
    """Parse a comma-separated list of integers from env_var, or return a copy of default."""
    raw = os.environ.get(env_var, "").strip()
    if not raw:
        return list(default)

    parts = [part.strip() for part in raw.split(",")]
    if not parts or any(part == "" for part in parts):
        raise ValueError(f"Invalid integer list in {env_var}: {raw!r}. Use comma-separated integers such as 5,2,9,1.")

    try:
        return [int(part) for part in parts]
    except ValueError as exc:
        raise ValueError(f"Invalid integer value in {env_var}: {raw!r}") from exc


def get_int_param(default: int, env_var: str = "DSA_TARGET") -> int:
    """Parse a single integer from env_var, or return default when unset."""
    raw = os.environ.get(env_var, "").strip()
    if not raw:
        return default

    try:
        return int(raw)
    except ValueError as exc:
        raise ValueError(f"Invalid integer in {env_var}: {raw!r}") from exc


def get_speed(default: float = 1.0, env_var: str = "DSA_SPEED") -> float:
    """Parse a positive float speed multiplier from env_var, or return default when unset."""
    raw = os.environ.get(env_var, "").strip()
    if not raw:
        return default

    try:
        value = float(raw)
    except ValueError as exc:
        raise ValueError(f"Invalid float in {env_var}: {raw!r}") from exc

    if value <= 0:
        raise ValueError(f"Speed multiplier in {env_var} must be greater than zero, got {value}")
    return value
