"""Unified cross-platform CLI runner for listing and rendering DSA Manim scenes."""

from __future__ import annotations

import argparse
import os
import shlex
import subprocess
import sys

from dsa_manim.catalog import REPO_ROOT, SCRIPT_CATEGORIES, SceneEntry, list_scenes, resolve_scene
from dsa_manim.i18n import normalize_lang

QUALITY_FLAGS: dict[str, str] = {
    "low": "-ql",
    "medium": "-qm",
    "high": "-qh",
}


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the dsa-manim command line tool."""
    parser = argparse.ArgumentParser(
        prog="dsa-manim",
        description="List and render Manim animations for classic Data Structures and Algorithms.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    list_parser = subparsers.add_parser("list", help="List available scenes grouped by module.")
    list_parser.add_argument(
        "--module",
        choices=SCRIPT_CATEGORIES,
        default=None,
        help="Optional module folder filter.",
    )

    render_parser = subparsers.add_parser("render", help="Render a scene with optional custom parameters.")
    render_parser.add_argument("scene", help="Scene class name, script stem, or category/scene_name.")
    render_parser.add_argument(
        "--quality",
        choices=tuple(QUALITY_FLAGS.keys()),
        default="high",
        help="Render quality preset: low for 480p, medium for 720p, or high for 1080p.",
    )
    render_parser.add_argument(
        "--data",
        default=None,
        help="Comma-separated integers passed via DSA_DATA to parameterized scenes.",
    )
    render_parser.add_argument(
        "--target",
        type=int,
        default=None,
        help="Target integer passed via DSA_TARGET to search and tree removal scenes.",
    )
    render_parser.add_argument(
        "--speed",
        type=float,
        default=None,
        help="Positive speed multiplier passed via DSA_SPEED to supported scenes.",
    )
    render_parser.add_argument(
        "--lang",
        default=None,
        help="Caption language code passed via DSA_LANG, such as pt-BR or en-US.",
    )
    render_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Pass --dry_run to Manim so frames are not written to disk.",
    )
    render_parser.add_argument(
        "--media-dir",
        default=None,
        help="Custom output directory passed to Manim via --media_dir.",
    )
    render_parser.add_argument(
        "--print-cmd",
        action="store_true",
        help="Print the resolved Manim command without executing it.",
    )

    return parser


def build_manim_command(
    entry: SceneEntry,
    quality: str = "high",
    dry_run: bool = False,
    media_dir: str | None = None,
) -> list[str]:
    """Build the subprocess argument list invoking Manim for a resolved scene entry."""
    cmd = [sys.executable, "-m", "manim", QUALITY_FLAGS[quality]]
    if dry_run:
        cmd.append("--dry_run")
    if media_dir:
        cmd.extend(["--media_dir", media_dir])
    cmd.extend([entry.relative_script_path, entry.scene_name])
    return cmd


def build_env(
    data: str | None = None,
    target: int | None = None,
    speed: float | None = None,
    lang: str | None = None,
) -> dict[str, str]:
    """Build the process environment with optional DSA parameter overrides."""
    env = os.environ.copy()
    if data is not None:
        env["DSA_DATA"] = data
    if target is not None:
        env["DSA_TARGET"] = str(target)
    if speed is not None:
        if speed <= 0:
            raise ValueError(f"--speed must be greater than zero, got {speed}")
        env["DSA_SPEED"] = str(speed)
    if lang is not None:
        env["DSA_LANG"] = normalize_lang(lang)
    return env


def _print_scene_list(module: str | None) -> int:
    entries = list_scenes(module)
    current_category = None
    for entry in entries:
        if entry.category != current_category:
            current_category = entry.category
            print(f"\n[{current_category}]")
        print(f"  {entry.scene_name:<28} {entry.relative_script_path}")
    print(f"\nTotal: {len(entries)} scenes")
    return 0


def main(argv: list[str] | None = None) -> int:
    """Entry point for the dsa-manim CLI."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "list":
            return _print_scene_list(args.module)

        entry = resolve_scene(args.scene)
        cmd = build_manim_command(
            entry=entry,
            quality=args.quality,
            dry_run=args.dry_run,
            media_dir=args.media_dir,
        )
        env = build_env(data=args.data, target=args.target, speed=args.speed, lang=args.lang)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.print_cmd:
        print(shlex.join(cmd))
        return 0

    completed = subprocess.run(cmd, env=env, cwd=REPO_ROOT)
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
