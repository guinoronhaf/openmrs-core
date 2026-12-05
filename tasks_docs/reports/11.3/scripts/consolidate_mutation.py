#!/usr/bin/env python3
"""Consolidate the per-unit Pitest reports into a single mutation CSV.

Pitest exports ``mutations.csv`` without a header, with seven columns:

    sourceFile, className, mutator, method, line, status, killingTest

The script scans ``tasks_docs/reports/11.3/pitest-lotes/<unit>/mutations.csv``,
aggregates the status counts per class and writes
``tasks_docs/reports/11.3/mutacao_pitest.csv`` plus ``resumo_mutacao.md``.
"""

import collections
import csv
from pathlib import Path

STATUSES = [
    "KILLED",
    "SURVIVED",
    "NO_COVERAGE",
    "TIMED_OUT",
    "NON_VIABLE",
    "MEMORY_ERROR",
    "RUN_ERROR",
    "NOT_STARTED",
    "STARTED",
]


def repo_root() -> Path:
    return Path(__file__).resolve().parents[4]


def percent(numerator: int, denominator: int) -> str:
    if denominator == 0:
        return ""
    return f"{100.0 * numerator / denominator:.2f}"


def main() -> int:
    root = repo_root()
    report = root / "tasks_docs" / "reports" / "11.3"
    units_dir = report / "pitest-lotes"

    # class -> unit -> Counter(status)
    per_class: dict[str, dict[str, collections.Counter]] = {}
    unit_files = sorted(units_dir.glob("*/mutations.csv"))
    if not unit_files:
        print(f"Nenhum mutations.csv encontrado em {units_dir}")
        return 1

    for mutations_csv in unit_files:
        unit = mutations_csv.parent.name
        with mutations_csv.open(newline="", encoding="utf-8") as handle:
            for row in csv.reader(handle):
                if len(row) < 6:
                    continue
                class_name = row[1]
                status = row[5]
                per_class.setdefault(class_name, {}).setdefault(
                    unit, collections.Counter()
                )[status] += 1

    fields = [
        "classe",
        "unidade",
        "mutantes_gerados",
        "mortos",
        "sobreviventes",
        "sem_cobertura",
        "timed_out",
        "outros",
        "score_mutacao_pct",
        "test_strength_pct",
    ]

    rows = []
    totals = collections.Counter()
    for class_name in sorted(per_class):
        for unit in sorted(per_class[class_name]):
            counts = per_class[class_name][unit]
            generated = sum(counts.values())
            killed = counts.get("KILLED", 0)
            survived = counts.get("SURVIVED", 0)
            no_coverage = counts.get("NO_COVERAGE", 0)
            timed_out = counts.get("TIMED_OUT", 0)
            others = generated - killed - survived - no_coverage - timed_out
            rows.append(
                {
                    "classe": class_name,
                    "unidade": unit,
                    "mutantes_gerados": generated,
                    "mortos": killed,
                    "sobreviventes": survived,
                    "sem_cobertura": no_coverage,
                    "timed_out": timed_out,
                    "outros": others,
                    "score_mutacao_pct": percent(killed, generated),
                    "test_strength_pct": percent(killed, killed + survived),
                }
            )
            totals["gerados"] += generated
            totals["mortos"] += killed
            totals["sobreviventes"] += survived
            totals["sem_cobertura"] += no_coverage
            totals["timed_out"] += timed_out
            totals["outros"] += others

    output = report / "mutacao_pitest.csv"
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    total_generated = totals["gerados"]
    total_killed = totals["mortos"]
    total_survived = totals["sobreviventes"]
    overall_score = percent(total_killed, total_generated)
    overall_strength = percent(total_killed, total_killed + total_survived)

    # Markdown summary.
    lines = [
        "# Mutação Pitest — tarefa 11.3",
        "",
        "## Escopo executado",
        "",
        f"- Unidades com relatório: {len(unit_files)}",
        f"- Classes com mutantes: {len(per_class)}",
        "",
        "## Resultado geral",
        "",
        "| Métrica | Valor |",
        "|---|---:|",
        f"| Mutantes gerados | {total_generated} |",
        f"| Mutantes mortos | {total_killed} |",
        f"| Mutantes sobreviventes | {total_survived} |",
        f"| Mutantes sem cobertura | {totals['sem_cobertura']} |",
        f"| Mutantes com timeout | {totals['timed_out']} |",
        f"| Outros | {totals['outros']} |",
        f"| **Mutation score** | **{overall_score}%** |",
        f"| **Test strength** | **{overall_strength}%** |",
        "",
        "## Por classe",
        "",
        "| Classe | Unidade | Gerados | Mortos | Sobrev. | Sem cob. | Score |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| `{row['classe']}` | {row['unidade']} | {row['mutantes_gerados']} | "
            f"{row['mortos']} | {row['sobreviventes']} | {row['sem_cobertura']} | "
            f"{row['score_mutacao_pct']}% |"
        )
    lines.append("")
    (report / "resumo_mutacao.md").write_text("\n".join(lines), encoding="utf-8")

    print(f"Unidades: {len(unit_files)}")
    print(f"Classes: {len(per_class)}")
    print(
        f"Mutantes: {total_generated} gerados, {total_killed} mortos "
        f"({overall_score}%), {total_survived} sobreviventes, "
        f"{totals['sem_cobertura']} sem cobertura"
    )
    print(f"Test strength: {overall_strength}%")
    print(f"CSV escrito: {output}")
    print(f"Resumo escrito: {report / 'resumo_mutacao.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
