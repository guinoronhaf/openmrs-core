#!/usr/bin/env python3
"""Extract the JaCoCo coverage of the classes tested in task 11.2.

Reads the classes that produced tests in task 11.2 from
``resultados_execucao.csv`` and joins them with JaCoCo's ``jacoco.csv``.
Only the top-level classes of the ``org.openmrs`` package are kept; inner
classes, generated EvoSuite tests and scaffolding are ignored.
"""

import csv
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[4]


def percentage(covered: int, missed: int) -> str:
    total = covered + missed
    if total == 0:
        return ""
    return f"{100.0 * covered / total:.2f}"


def main() -> int:
    root = repo_root()
    report = root / "tasks_docs" / "reports" / "11.3"
    execution = root / "tasks_docs" / "reports" / "11.2" / "resultados_execucao.csv"
    jacoco = root / "api" / "target" / "site" / "jacoco" / "jacoco.csv"

    tested = []
    evosuite_coverage = {}
    with execution.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["status_geracao"] == "ok":
                tested.append(row["classe"])
                evosuite_coverage[row["classe"]] = row["cobertura_evosuite"]

    coverage = {}
    with jacoco.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["PACKAGE"] != "org.openmrs":
                continue
            coverage[row["CLASS"]] = row

    fields = [
        "classe",
        "linhas_cobertas",
        "linhas_perdidas",
        "cobertura_linha_pct",
        "ramos_cobertos",
        "ramos_perdidos",
        "cobertura_ramo_pct",
        "instrucoes_cobertas",
        "instrucoes_perdidas",
        "cobertura_instrucao_pct",
        "metodos_cobertos",
        "metodos_perdidos",
        "cobertura_metodo_pct",
        "cobertura_evosuite_agregada",
    ]

    rows = []
    missing = []
    for fqn in sorted(tested):
        simple = fqn.rsplit(".", 1)[-1]
        data = coverage.get(simple)
        if data is None:
            missing.append(fqn)
            continue
        line_covered = int(data["LINE_COVERED"])
        line_missed = int(data["LINE_MISSED"])
        branch_covered = int(data["BRANCH_COVERED"])
        branch_missed = int(data["BRANCH_MISSED"])
        instruction_covered = int(data["INSTRUCTION_COVERED"])
        instruction_missed = int(data["INSTRUCTION_MISSED"])
        method_covered = int(data["METHOD_COVERED"])
        method_missed = int(data["METHOD_MISSED"])
        rows.append(
            {
                "classe": fqn,
                "linhas_cobertas": line_covered,
                "linhas_perdidas": line_missed,
                "cobertura_linha_pct": percentage(line_covered, line_missed),
                "ramos_cobertos": branch_covered,
                "ramos_perdidos": branch_missed,
                "cobertura_ramo_pct": percentage(branch_covered, branch_missed),
                "instrucoes_cobertas": instruction_covered,
                "instrucoes_perdidas": instruction_missed,
                "cobertura_instrucao_pct": percentage(instruction_covered, instruction_missed),
                "metodos_cobertos": method_covered,
                "metodos_perdidos": method_missed,
                "cobertura_metodo_pct": percentage(method_covered, method_missed),
                "cobertura_evosuite_agregada": evosuite_coverage[fqn],
            }
        )

    output = report / "cobertura_jacoco.csv"
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    total_lines_covered = sum(row["linhas_cobertas"] for row in rows)
    total_lines_missed = sum(row["linhas_perdidas"] for row in rows)
    total_branches_covered = sum(row["ramos_cobertos"] for row in rows)
    total_branches_missed = sum(row["ramos_perdidos"] for row in rows)
    line_pct = percentage(total_lines_covered, total_lines_missed)
    branch_pct = percentage(total_branches_covered, total_branches_missed)

    print(f"Classes testadas na 11.2: {len(tested)}")
    print(f"Classes encontradas no JaCoCo: {len(rows)}")
    print(f"Linhas: {total_lines_covered}/{total_lines_covered + total_lines_missed} ({line_pct}%)")
    print(
        "Ramos: "
        f"{total_branches_covered}/{total_branches_covered + total_branches_missed} ({branch_pct}%)"
    )
    if missing:
        print("Sem dados no JaCoCo: " + ", ".join(missing))
    print(f"CSV escrito: {output}")
    return 0 if not missing else 2


if __name__ == "__main__":
    raise SystemExit(main())
