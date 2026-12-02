#!/usr/bin/env python3
"""Generate EvoSuite tests for every class listed in classes.txt.

Each class runs in its own EvoSuite process with a 60 second search budget.
Four classes are generated in parallel, and each execution writes a separate
log and report directory. Classes that fail to produce a test file are
recorded in resultados_geracao.csv and their partial output is removed.
"""

import argparse
import csv
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

SEED = "20261128"
SEARCH_BUDGET = "60"
TIMEOUT_SECONDS = 240
MAX_WORKERS = 4


def repo_root() -> Path:
    return Path(__file__).resolve().parents[4]


def java_bin() -> Path:
    java_home = os.environ.get("JAVA_HOME", "/usr/lib/jvm/temurin-11-jdk")
    return Path(java_home) / "bin" / "java"


def simple_name(fqn: str) -> str:
    return fqn.rsplit(".", 1)[-1]


def generate(
    fqn: str,
    root: Path,
    java: Path,
    jar: Path,
    test_dir: Path,
    log_dir: Path,
    report_dir: Path,
) -> dict[str, str | int]:
    simple = simple_name(fqn)
    log_path = log_dir / f"{fqn}.log"
    class_test_dir = test_dir / "org" / "openmrs"
    expected_test = class_test_dir / f"{simple}_ESTest.java"

    cmd = [
        str(java),
        "-jar",
        str(jar),
        "-class",
        fqn,
        "-projectCP",
        str(root / "api" / "target" / "classes"),
        "-seed",
        SEED,
        f"-Dsearch_budget={SEARCH_BUDGET}",
        f"-Dtest_dir={test_dir}",
        f"-Dreport_dir={report_dir / simple}",
    ]

    started = time.monotonic()
    status = "ok"
    error = ""
    with log_path.open("w", encoding="utf-8") as log:
        try:
            completed = subprocess.run(
                cmd,
                cwd=root,
                stdout=log,
                stderr=subprocess.STDOUT,
                timeout=TIMEOUT_SECONDS,
                check=False,
            )
            exit_code = completed.returncode
        except subprocess.TimeoutExpired:
            exit_code = -1
            status = "timeout"
            error = f"timeout after {TIMEOUT_SECONDS}s"

    elapsed = round(time.monotonic() - started, 3)

    if status == "ok" and (exit_code != 0 or not expected_test.is_file()):
        status = "failed"
        if exit_code != 0:
            error = f"exit code {exit_code}"
        else:
            error = "test file not produced"

    if status != "ok":
        # Do not leave partially generated sources for a failed class.
        for partial in class_test_dir.glob(f"{simple}_ESTest*.java"):
            partial.unlink()

    return {
        "class": fqn,
        "status": status,
        "exit_code": exit_code,
        "generated_file": "yes" if expected_test.is_file() else "no",
        "elapsed_s": elapsed,
        "error": error,
    }


def main() -> int:
    root = repo_root()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--classes",
        type=Path,
        default=root / "tasks_docs" / "reports" / "11.2" / "classes.txt",
        help="File with one fully qualified class name per line",
    )
    parser.add_argument(
        "--test-dir",
        type=Path,
        default=root / "api" / "evosuite-tests",
        help="Directory where generated tests are written",
    )
    parser.add_argument(
        "--log-dir",
        type=Path,
        default=root / "tasks_docs" / "reports" / "11.2" / "logs" / "geracao",
        help="Directory for per-class generation logs",
    )
    parser.add_argument(
        "--report-dir",
        type=Path,
        default=root / "tasks_docs" / "reports" / "11.2" / "evosuite-report",
        help="Directory for EvoSuite statistics",
    )
    parser.add_argument(
        "--summary",
        type=Path,
        default=root / "tasks_docs" / "reports" / "11.2" / "resultados_geracao.csv",
        help="CSV with one row per class",
    )
    parser.add_argument("--jobs", type=int, default=MAX_WORKERS)
    args = parser.parse_args()

    classes = [
        line.strip()
        for line in args.classes.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if not classes:
        print(f"No classes found in {args.classes}", file=sys.stderr)
        return 1

    java = java_bin()
    jar = root / "tools" / "evosuite" / "evosuite-1.2.0.jar"
    if not java.is_file():
        print(f"Java 11 not found at {java}", file=sys.stderr)
        return 1
    if not jar.is_file():
        print(f"EvoSuite jar not found at {jar}", file=sys.stderr)
        return 1

    # Start from a clean slate so stale tests from other runs are not executed.
    generated_package = args.test_dir / "org" / "openmrs"
    if generated_package.exists():
        shutil.rmtree(generated_package)

    args.log_dir.mkdir(parents=True, exist_ok=True)
    args.test_dir.mkdir(parents=True, exist_ok=True)
    args.report_dir.mkdir(parents=True, exist_ok=True)
    args.summary.parent.mkdir(parents=True, exist_ok=True)

    print(f"Generating {len(classes)} classes with {args.jobs} workers")
    results = []
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = {
            pool.submit(
                generate,
                fqn,
                root,
                java,
                jar,
                args.test_dir,
                args.log_dir,
                args.report_dir,
            ): fqn
            for fqn in classes
        }
        for future in as_completed(futures):
            result = future.result()
            results.append(result)
            print(f"[{result['status']:>7}] {result['class']} ({result['elapsed_s']}s)")

    results.sort(key=lambda row: row["class"])
    with args.summary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["class", "status", "exit_code", "generated_file", "elapsed_s", "error"],
        )
        writer.writeheader()
        writer.writerows(results)

    failed = [row for row in results if row["status"] != "ok"]
    print(f"Generated: {len(results) - len(failed)}/{len(results)}")
    for row in failed:
        print(f"FAILED {row['class']}: {row['error']} (log: {args.log_dir / (row['class'] + '.log')})")
    print(f"Summary written: {args.summary}")
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
