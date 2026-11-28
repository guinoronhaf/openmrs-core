#!/usr/bin/env python3
"""Remove EvoSuite tests that only assert generation-time missing classes.

EvoSuite 1.2.0 only works with the minimal classpath (api/target/classes).
When a class under test calls code that needs a third-party dependency,
EvoSuite records the resulting NoClassDefFoundError as an expected
exception. Those tests are artifacts of the restricted classpath: when the
same suite runs with the full Maven test classpath the exception does not
happen, so the assertion always fails.

This script removes test methods that contain EvoSuite's
"// Undeclared exception!" marker together with NoClassDefFoundError, and
writes a CSV describing what was removed.
"""

import argparse
import csv
import re
import sys
from pathlib import Path

MARKER = "// Undeclared exception!"
EXCEPTION = "NoClassDefFoundError"
MISSING_CLASS = re.compile(r"^\s*//\s*([\w./$]+)\s*$", re.MULTILINE)


def method_name(block: str) -> str:
    match = re.search(r"\bvoid\s+(\w+)\s*\(", block)
    return match.group(1) if match else "<unknown>"


def method_end(text: str, start: int) -> int:
    """Return the index just after the closing brace of a method block."""
    brace = text.find("{", start)
    if brace == -1:
        return -1

    depth = 0
    i = brace
    in_string = False
    in_char = False
    in_line_comment = False
    in_block_comment = False

    while i < len(text):
        char = text[i]
        nxt = text[i + 1] if i + 1 < len(text) else ""

        if in_line_comment:
            if char == "\n":
                in_line_comment = False
        elif in_block_comment:
            if char == "*" and nxt == "/":
                in_block_comment = False
                i += 1
        elif in_string:
            if char == "\\":
                i += 1
            elif char == '"':
                in_string = False
        elif in_char:
            if char == "\\":
                i += 1
            elif char == "'":
                in_char = False
        elif char == "/" and nxt == "/":
            in_line_comment = True
            i += 1
        elif char == "/" and nxt == "*":
            in_block_comment = True
            i += 1
        elif char == '"':
            in_string = True
        elif char == "'":
            in_char = True
        elif char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1

    return -1


def clean_file(path: Path) -> list[dict[str, str]]:
    text = path.read_text(encoding="utf-8")
    removals = []

    starts = [match.start() for match in re.finditer(r"(?m)^\s*@Test\b", text)]
    for start in reversed(starts):
        end = method_end(text, start)
        if end == -1:
            continue

        block = text[start:end]
        if MARKER not in block or EXCEPTION not in block:
            continue

        missing = MISSING_CLASS.findall(block)
        removals.append(
            {
                "file": path.name,
                "test": method_name(block),
                "reason": "generation-time missing class",
                "missing_class": missing[0] if missing else "",
            }
        )

        # Also remove the blank line that follows the method.
        while end < len(text) and text[end] in " \t\r\n":
            end += 1
        text = text[:start] + text[end:]

    if removals:
        path.write_text(text, encoding="utf-8")
    return removals


def main() -> int:
    root = Path(__file__).resolve().parents[4]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--test-dir",
        type=Path,
        default=root / "api" / "evosuite-tests",
        help="Directory with the generated *_ESTest.java files",
    )
    parser.add_argument(
        "--log",
        type=Path,
        default=root / "tasks_docs" / "reports" / "11.2" / "logs" / "geracao" / "testes_descartados.csv",
        help="CSV describing the removed tests",
    )
    args = parser.parse_args()

    files = sorted(args.test_dir.rglob("*_ESTest.java"))
    if not files:
        print(f"No generated tests found in {args.test_dir}", file=sys.stderr)
        return 1

    removed = []
    for path in files:
        removed.extend(clean_file(path))

    args.log.parent.mkdir(parents=True, exist_ok=True)
    with args.log.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["file", "test", "reason", "missing_class"])
        writer.writeheader()
        writer.writerows(removed)

    for row in removed:
        print(f"removed {row['file']}#{row['test']} ({row['missing_class']})")
    print(f"Files scanned: {len(files)}")
    print(f"Tests removed: {len(removed)}")
    print(f"Log written: {args.log}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
