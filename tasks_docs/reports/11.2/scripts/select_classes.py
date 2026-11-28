#!/usr/bin/env python3
"""Select the EvoSuite target classes from the CK class metrics.

The selection reproduces the criterion used in task 11.1: classes in the
top-level `org.openmrs` package whose cbo, wmc or lcom is at or above the
10th worst percentile of the whole `api` module (cbo >= 16, wmc >= 52,
lcom >= 186). Abstract classes, interfaces and enums are excluded because
EvoSuite cannot instantiate them.
"""

import argparse
import csv
import re
import sys
from pathlib import Path

THRESHOLDS = {"cbo": 16, "wmc": 52, "lcom": 186}
TOP_LEVEL_PACKAGE = re.compile(r"^org\.openmrs\.[^.]+$")


def repo_root() -> Path:
    return Path(__file__).resolve().parents[4]


def is_abstract(path: Path) -> bool:
    if not path.is_file():
        return True

    text = path.read_text(encoding="utf-8")
    match = re.search(
        r"^\s*public\s+(abstract\s+)?(class|interface|enum)\s+" + re.escape(path.stem) + r"\b",
        text,
        re.MULTILINE,
    )
    if match:
        return bool(match.group(1)) or match.group(2) in {"interface", "enum"}
    return True


def main() -> int:
    root = repo_root()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--csv",
        type=Path,
        default=root.parent / "resultados-metricas" / "coleta-api" / "class.csv",
        help="CK class.csv file",
    )
    parser.add_argument(
        "--source-dir",
        type=Path,
        default=root / "api" / "src" / "main" / "java",
        help="Root of the api source tree",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=root / "tasks_docs" / "reports" / "11.2",
        help="Directory for classes.txt and classes_selecionadas.csv",
    )
    args = parser.parse_args()

    if not args.csv.is_file():
        print(f"CK CSV not found: {args.csv}", file=sys.stderr)
        return 1

    with args.csv.open(newline="", encoding="utf-8") as handle:
        rows = [row for row in csv.DictReader(handle) if row["type"] == "class"]

    selected = []
    for row in rows:
        fqn = row["class"]
        if not TOP_LEVEL_PACKAGE.match(fqn):
            continue
        if not any(int(row[metric]) >= threshold for metric, threshold in THRESHOLDS.items()):
            continue

        source = args.source_dir / "org" / "openmrs" / f"{fqn.rsplit('.', 1)[-1]}.java"
        if is_abstract(source):
            continue

        selected.append(row)

    selected.sort(key=lambda row: row["class"])

    args.output_dir.mkdir(parents=True, exist_ok=True)
    classes_file = args.output_dir / "classes.txt"
    classes_file.write_text("".join(f"{row['class']}\n" for row in selected), encoding="utf-8")

    csv_file = args.output_dir / "classes_selecionadas.csv"
    with csv_file.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["class", "loc", "cbo", "wmc", "lcom"])
        for row in selected:
            writer.writerow([row["class"], row["loc"], row["cbo"], row["wmc"], row["lcom"]])

    print(f"CK type=class records: {len(rows)}")
    print(f"Selected concrete classes: {len(selected)}")
    print(f"Written: {classes_file}")
    print(f"Written: {csv_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
