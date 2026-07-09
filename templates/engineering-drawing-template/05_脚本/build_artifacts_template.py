"""Generic artifact-building skeleton for engineering drawing projects.

Copy this file for a real project, then replace the TODO sections with
project-specific parsing, cleaning, statistics, and CAD-export logic.
"""

from __future__ import annotations

import argparse
import csv
import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ProjectPaths:
    root: Path
    input_dir: Path
    output_dir: Path


def resolve_paths(root: Path, round_name: str) -> ProjectPaths:
    """Resolve the standard vN input/output folders."""
    root = root.resolve()
    round_dir = root / "02_迭代" / round_name
    return ProjectPaths(
        root=root,
        input_dir=round_dir / "输入",
        output_dir=round_dir / "输出",
    )


def load_inputs(input_dir: Path) -> list[dict[str, Any]]:
    """Read project inputs and return normalized records.

    TODO:
    - Read Excel, CSV, Word, JSON, CAD exports, or manually prepared tables.
    - Keep raw files untouched.
    - Convert the project data into a list of dictionaries.
    """
    records: list[dict[str, Any]] = []
    for path in sorted(input_dir.glob("*")):
        if path.name.startswith(".") or path.is_dir():
            continue
        records.append(
            {
                "source_file": path.name,
                "note": "Replace load_inputs() with project-specific parsing.",
            }
        )
    return records


def clean_records(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Apply project-specific validation and cleaning rules.

    TODO:
    - Remove invalid rows.
    - Convert units.
    - Fill or flag missing values.
    - Record assumptions in progress notes.
    """
    return records


def build_artifacts(records: list[dict[str, Any]]) -> dict[str, Any]:
    """Create intermediate results for CAD, plotting, or delivery notes."""
    return {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "record_count": len(records),
        "next_step": "Replace build_artifacts() with real calculations.",
    }


def write_outputs(output_dir: Path, records: list[dict[str, Any]], summary: dict[str, Any]) -> None:
    """Write reusable outputs into the current round's output folder."""
    output_dir.mkdir(parents=True, exist_ok=True)

    csv_path = output_dir / "normalized_records.csv"
    fieldnames = sorted({key for row in records for key in row.keys()}) or ["note"]
    with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in records:
            writer.writerow(row)

    summary_path = output_dir / "summary.json"
    summary_path.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    notes_path = output_dir / "cad_notes.md"
    notes_path.write_text(
        "# CAD 制图说明\n\n"
        "- 本文件由脚本模板生成。\n"
        "- 请根据项目实际图层、单位、比例、统计口径补充说明。\n",
        encoding="utf-8",
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build project artifacts for one drawing iteration.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Project root folder. Defaults to the parent of 05_脚本.",
    )
    parser.add_argument(
        "--round",
        default="v1",
        help="Iteration folder name under 02_迭代, for example v1 or v2.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    paths = resolve_paths(args.root, args.round)
    records = load_inputs(paths.input_dir)
    clean = clean_records(records)
    summary = build_artifacts(clean)
    write_outputs(paths.output_dir, clean, summary)
    print(f"Artifacts generated in: {paths.output_dir}")


if __name__ == "__main__":
    main()
