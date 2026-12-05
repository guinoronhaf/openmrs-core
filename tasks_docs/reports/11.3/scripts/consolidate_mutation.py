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

    # Durations (seconds) from the per-unit status file, when available.
    durations: dict[str, str] = {}
    status_path = report / "pitest-status.csv"
    if status_path.exists():
        with status_path.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                durations[row["unidade"]] = row.get("duracao_s", "")

    def group_for(unit_name: str) -> str:
        try:
            number = int(unit_name.rsplit("-", 1)[-1])
        except ValueError:
            return "Outros"
        if number <= 3:
            return "Pequenas"
        if number <= 7:
            return "Médias"
        return "Grandes"

    group_order = ["Pequenas", "Médias", "Grandes", "Outros"]
    group_rows: dict[str, list[dict]] = {name: [] for name in group_order}
    unit_classes: dict[str, list[str]] = {}
    for row in rows:
        group_rows[group_for(row["unidade"])].append(row)
        unit_classes.setdefault(row["unidade"], []).append(row["classe"])

    def group_totals(group: list[dict]) -> tuple[int, int, int, int, str, str]:
        generated = sum(int(item["mutantes_gerados"]) for item in group)
        killed = sum(int(item["mortos"]) for item in group)
        survived = sum(int(item["sobreviventes"]) for item in group)
        no_coverage = sum(int(item["sem_cobertura"]) for item in group)
        return (
            generated,
            killed,
            survived,
            no_coverage,
            percent(killed, generated),
            percent(killed, killed + survived),
        )

    lines = [
        "# Mutação Pitest — tarefa 11.3",
        "",
        "## Objetivo",
        "",
        "Avaliar se os testes gerados na tarefa 11.2 detectam defeitos, por meio do",
        "Pitest, complementando a cobertura de linhas e ramos medida com JaCoCo.",
        "",
        "## Escopo executado",
        "",
        "- Branch: `testes-cobertura-mutacao`",
        f"- Unidades (lotes) com relatório: {len(unit_files)}",
        f"- Classes com mutantes: {len(per_class)}",
        "- Classes: as 35 classes de `org.openmrs` com testes válidos na 11.2",
        "- Ambiente: Java 11 (`/usr/lib/jvm/temurin-11-jdk`), Maven, Pitest 1.30.2",
        "",
        "## Metodologia",
        "",
        "- Perfil `pitest` declarado em `api/pom.xml` (Pitest 1.30.2, saída HTML/CSV/XML).",
        "- `targetClasses` e `targetTests` restritos a cada lote de classes.",
        "- Configuração: 4 threads, `timeoutConst=5000`, `timeoutFactor=2.0`.",
        f"- Execução em {len(unit_files)} lotes para evitar perda de progresso, já que o Pitest é lento.",
        "- `-DoutputDirectory` do Pitest não é respeitado neste setup: o relatório é",
        "  copiado explicitamente de `api/target/pit-reports` após cada lote.",
        "- Consolidação feita a partir dos `mutations.csv` exportados por lote.",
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
        "## Por grupo de custo",
        "",
        "| Grupo | Classes | Gerados | Mortos | Sobrev. | Sem cob. | Score | Strength |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for name in group_order:
        group = group_rows[name]
        if not group:
            continue
        generated, killed, survived, no_coverage, score, strength = group_totals(group)
        lines.append(
            f"| {name} | {len(group)} | {generated} | {killed} | {survived} | "
            f"{no_coverage} | {score}% | {strength}% |"
        )

    lines += [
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

    if unit_classes:
        lines += [
            "",
            "## Tempo por lote",
            "",
            "| Unidade | Classes | Duração (s) |",
            "|---|---|---:|",
        ]
        for unit_name in sorted(unit_classes):
            classes = ", ".join(
                sorted(name.rsplit(".", 1)[-1] for name in unit_classes[unit_name])
            )
            lines.append(
                f"| {unit_name} | {classes} | {durations.get(unit_name, '?')} |"
            )

    lines += [
        "",
        "## Dificuldades e Aprendizados",
        "",
        "- **JaCoCo on-the-fly vs. EvoSuite:** os testes usam `separateClassLoader=true`;",
        "  o agente on-the-fly não registra as classes sob teste. A cobertura precisou de",
        "  instrumentação **offline** do JaCoCo.",
        "- **Pitest lento:** a classe `Concept` levou ~42 min; o passo todo ~1h33. A",
        "  execução por lotes evitou perder progresso em caso de interrupção.",
        "- **`-DoutputDirectory` ignorado:** foi necessário copiar `api/target/pit-reports`",
        "  manualmente após cada lote.",
        "- **Dependência do `separateClassLoader`:** sem ele, testes do EvoSuite falham",
        "  (ex.: UUIDs divergentes), reforçando a necessidade da instrumentação offline.",
        "- **JUnit 5 no classpath:** o Pitest avisa que falta o plugin JUnit 5, mas os",
        "  testes são JUnit 4 e executaram normalmente.",
        "- **Thresholds zerados:** `mutationThreshold`/`coverageThreshold` = 0 para não",
        "  quebrar o build; o objetivo era medir, não exigir um mínimo.",
        "",
        "## Justificativa de escopo e tempo",
        "",
        "O escopo **não foi reduzido**: as 35 classes da 11.2 foram medidas. O custo total",
        "ficou em torno de 1h30, dominado por `Concept` (~42 min). Como o Pitest é lento,",
        f"a divisão em {len(unit_files)} lotes foi a estratégia adotada para tornar a execução",
        "retomável. Caso o escopo precise ser reduzido no futuro, as classes pequenas e",
        "médias concentram os melhores resultados, e as grandes respondem pelo maior custo.",
        "",
        "## Artefatos",
        "",
        "- `mutacao_pitest.csv`: mutantes por classe.",
        "- `resumo_mutacao.md`: este documento.",
        "- `pitest-status.csv`: status e duração por lote.",
        "- `pitest-lotes/<lote>/`: relatórios HTML/CSV/XML do Pitest.",
        "- `logs/pitest-lote-*.log`: logs de execução por lote.",
        "- `scripts/run_pitest_unit.sh`: execução de um lote.",
        "- `scripts/consolidate_mutation.py`: consolidação dos resultados.",
        "",
    ]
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
