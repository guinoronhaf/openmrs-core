#!/usr/bin/env python3
"""Remove EvoSuite tests that only assert generation-time missing classes.

EvoSuite 1.2.0 only works with the minimal classpath (api/target/classes).
When a class under test calls code that needs a third-party dependency,
EvoSuite records the resulting NoClassDefFoundError as an expected
exception. Those tests are artifacts of the restricted classpath: when the
same suite runs with the full Maven test classpath the exception does not
happen, so the assertion always fails.

EvoSuite writes this artifact in two shapes:

1. An "undeclared exception" test, marked with "// Undeclared exception!".
2. A declared-exception test, with
   fail("Expecting exception: NoClassDefFoundError") followed by a
   catch(NoClassDefFoundError e) block.

This script removes test methods that match either shape and writes a CSV
describing what was removed. The CSV is merged with an existing log so
re-running the script does not lose earlier removals.
"""

import argparse
import csv
import re
import sys
from pathlib import Path

MARKER = "// Undeclared exception!"
EXCEPTION = "NoClassDefFoundError"
EXPECTED_FAILURE = f'fail("Expecting exception: {EXCEPTION}")'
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
        if EXCEPTION not in block:
            continue
        if MARKER not in block and EXPECTED_FAILURE not in block:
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

    # Merge with the previous log so repeated runs keep the full history.
    previous = []
    if args.log.is_file():
        with args.log.open(newline="", encoding="utf-8") as handle:
            previous = list(csv.DictReader(handle))

    seen = {(row["file"], row["test"]) for row in removed}
    merged = [row for row in previous if (row["file"], row["test"]) not in seen]
    merged.extend(removed)
    merged.sort(key=lambda row: (row["file"], row["test"]))

    args.log.parent.mkdir(parents=True, exist_ok=True)
    with args.log.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["file", "test", "reason", "missing_class"])
        writer.writeheader()
        writer.writerows(merged)

    for row in removed:
        print(f"removed {row['file']}#{row['test']} ({row['missing_class']})")
    print(f"Files scanned: {len(files)}")
    print(f"Tests removed now: {len(removed)}")
    print(f"Tests removed in total: {len(merged)}")
    print(f"Log written: {args.log}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
