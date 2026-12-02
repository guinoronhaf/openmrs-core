#!/usr/bin/env python3
"""Consolidate generation, filtering, execution and coverage into one CSV.

Sources:
  * resultados_geracao.csv  - generation status and duration
  * testes_descartados.csv  - tests removed by filter_generated_tests.py
  * surefire-reports/TEST-*_ESTest.xml - execution counts
  * evosuite-report/<Class>/statistics.csv - EvoSuite coverage
"""

import csv
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

FIELDS = [
    "classe",
    "status_geracao",
    "gerados",
    "descartados",
    "executados",
    "falhas",
    "erros",
    "tempo_execucao_s",
    "cobertura_evosuite",
]


def repo_root() -> Path:
    return Path(__file__).resolve().parents[4]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def simple_name(fqn: str) -> str:
    return fqn.rsplit(".", 1)[-1]


def main() -> int:
    root = repo_root()
    report = root / "tasks_docs" / "reports" / "11.2"
    generation = {row["class"]: row for row in read_csv(report / "resultados_geracao.csv")}
    discarded: dict[str, int] = {}
    for row in read_csv(report / "logs" / "geracao" / "testes_descartados.csv"):
        key = row["file"].replace("_ESTest.java", "")
        discarded[key] = discarded.get(key, 0) + 1

    surefire = root / "api" / "target" / "surefire-reports"
    execution: dict[str, dict[str, str]] = {}
    for xml in sorted(surefire.glob("TEST-org.openmrs.*_ESTest.xml")):
        suite = ET.parse(xml).getroot()
        simple = Path(xml.name).name[len("TEST-org.openmrs.") : -len("_ESTest.xml")]
        execution[simple] = {
            "tests": suite.get("tests", "0"),
            "failures": suite.get("failures", "0"),
            "errors": suite.get("errors", "0"),
            "time": suite.get("time", "0"),
        }

    rows = []
    for fqn in sorted(generation):
        simple = simple_name(fqn)
        executed = execution.get(simple)
        coverage = ""
        stats = report / "evosuite-report" / simple / "statistics.csv"
        if stats.is_file():
            data = read_csv(stats)
            if data:
                coverage = data[0]["Coverage"]

        rows.append(
            {
                "classe": fqn,
                "status_geracao": generation[fqn]["status"],
                "gerados": "",
                "descartados": str(discarded.get(simple, 0)) if simple in discarded or generation[fqn]["status"] == "ok" else "",
                "executados": executed["tests"] if executed else "",
                "falhas": executed["failures"] if executed else "",
                "erros": executed["errors"] if executed else "",
                "tempo_execucao_s": executed["time"] if executed else "",
                "cobertura_evosuite": coverage,
            }
        )

    # Generated = executed + discarded for classes that produced a suite.
    for row in rows:
        if row["executados"]:
            row["gerados"] = str(int(row["executados"]) + int(row["descartados"]))

    output = report / "resultados_execucao.csv"
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    ok = sum(1 for row in rows if row["status_geracao"] == "ok")
    total_tests = sum(int(row["executados"]) for row in rows if row["executados"])
    total_failures = sum(int(row["falhas"]) for row in rows if row["falhas"])
    total_errors = sum(int(row["erros"]) for row in rows if row["erros"])
    total_discarded = sum(int(row["descartados"]) for row in rows if row["descartados"])

    print(f"Classes: {len(rows)} (geracao ok: {ok})")
    print(f"Gerados: {total_tests + total_discarded}")
    print(f"Descartados: {total_discarded}")
    print(f"Executados: {total_tests}")
    print(f"Falhas: {total_failures} | Erros: {total_errors}")
    print(f"CSV escrito: {output}")
    return 0 if total_failures == 0 and total_errors == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
