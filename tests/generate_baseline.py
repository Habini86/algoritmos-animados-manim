"""Generate the golden dry-run baseline snapshot for all 32 current scenes.

Run from the repository root:
    python tests/generate_baseline.py
"""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
if str(TESTS_DIR) not in sys.path:
    sys.path.insert(0, str(TESTS_DIR))

from scene_registry import EXPECTED_SCENES, get_scene_class, run_scene_dry_run, scene_key  # noqa: E402

BASELINE_PATH = TESTS_DIR / "snapshots" / "scenes_baseline.json"


def main() -> None:
    baseline: dict[str, dict[str, int]] = {}
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        for index, (category, filename, scene_name) in enumerate(EXPECTED_SCENES, start=1):
            key = scene_key(category, filename, scene_name)
            scene_cls = get_scene_class(category, filename, scene_name)
            metrics = run_scene_dry_run(scene_cls, tmp_path / scene_name)
            baseline[key] = metrics
            print(f"[{index:02d}/{len(EXPECTED_SCENES)}] {key} -> {metrics}")

    BASELINE_PATH.parent.mkdir(parents=True, exist_ok=True)
    BASELINE_PATH.write_text(
        json.dumps(baseline, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(f"\nSaved baseline snapshot to {BASELINE_PATH}")


if __name__ == "__main__":
    main()
