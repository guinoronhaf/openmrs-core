# Mutação Pitest — tarefa 11.3

## Objetivo

Avaliar se os testes gerados na tarefa 11.2 detectam defeitos, por meio do
Pitest, complementando a cobertura de linhas e ramos medida com JaCoCo.

## Escopo executado

- Branch: `testes-cobertura-mutacao`
- Unidades (lotes) com relatório: 16
- Classes com mutantes: 35
- Classes: as 35 classes de `org.openmrs` com testes válidos na 11.2
- Ambiente: Java 11 (`/usr/lib/jvm/temurin-11-jdk`), Maven, Pitest 1.30.2

## Metodologia

- Perfil `pitest` declarado em `api/pom.xml` (Pitest 1.30.2, saída HTML/CSV/XML).
- `targetClasses` e `targetTests` restritos a cada lote de classes.
- Configuração: 4 threads, `timeoutConst=5000`, `timeoutFactor=2.0`.
- Execução em 16 lotes para evitar perda de progresso, já que o Pitest é lento.
- `-DoutputDirectory` do Pitest não é respeitado neste setup: o relatório é
  copiado explicitamente de `api/target/pit-reports` após cada lote.
- Consolidação feita a partir dos `mutations.csv` exportados por lote.

## Resultado geral

| Métrica | Valor |
|---|---:|
| Mutantes gerados | 2256 |
| Mutantes mortos | 1001 |
| Mutantes sobreviventes | 697 |
| Mutantes sem cobertura | 558 |
| Mutantes com timeout | 0 |
| Outros | 0 |
| **Mutation score** | **44.37%** |
| **Test strength** | **58.95%** |

## Por grupo de custo

| Grupo | Classes | Gerados | Mortos | Sobrev. | Sem cob. | Score | Strength |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pequenas | 15 | 282 | 180 | 83 | 19 | 63.83% | 68.44% |
| Médias | 11 | 600 | 319 | 166 | 115 | 53.17% | 65.77% |
| Grandes | 9 | 1374 | 502 | 448 | 424 | 36.54% | 52.84% |

## Por classe

| Classe | Unidade | Gerados | Mortos | Sobrev. | Sem cob. | Score |
|---|---|---:|---:|---:|---:|---:|
| `org.openmrs.Allergy` | lote-07 | 80 | 28 | 17 | 35 | 35.00% |
| `org.openmrs.Cohort` | lote-06 | 79 | 59 | 12 | 8 | 74.68% |
| `org.openmrs.Concept` | lote-16 | 299 | 91 | 130 | 78 | 30.43% |
| `org.openmrs.ConceptAnswer` | lote-02 | 21 | 19 | 2 | 0 | 90.48% |
| `org.openmrs.ConceptDescription` | lote-01 | 13 | 12 | 1 | 0 | 92.31% |
| `org.openmrs.ConceptName` | lote-06 | 80 | 38 | 28 | 14 | 47.50% |
| `org.openmrs.ConceptNameTag` | lote-02 | 19 | 9 | 10 | 0 | 47.37% |
| `org.openmrs.ConceptNumeric` | lote-05 | 40 | 7 | 33 | 0 | 17.50% |
| `org.openmrs.ConceptProposal` | lote-03 | 19 | 18 | 1 | 0 | 94.74% |
| `org.openmrs.ConceptSet` | lote-01 | 12 | 10 | 0 | 2 | 83.33% |
| `org.openmrs.Condition` | lote-06 | 72 | 18 | 19 | 35 | 25.00% |
| `org.openmrs.Diagnosis` | lote-02 | 12 | 10 | 0 | 2 | 83.33% |
| `org.openmrs.Drug` | lote-03 | 28 | 10 | 14 | 4 | 35.71% |
| `org.openmrs.Encounter` | lote-13 | 163 | 55 | 36 | 72 | 33.74% |
| `org.openmrs.Field` | lote-01 | 17 | 9 | 8 | 0 | 52.94% |
| `org.openmrs.FormField` | lote-02 | 21 | 18 | 3 | 0 | 85.71% |
| `org.openmrs.FormResource` | lote-03 | 20 | 7 | 12 | 1 | 35.00% |
| `org.openmrs.Location` | lote-09 | 69 | 52 | 8 | 9 | 75.36% |
| `org.openmrs.MedicationDispense` | lote-04 | 28 | 28 | 0 | 0 | 100.00% |
| `org.openmrs.Obs` | lote-15 | 231 | 54 | 53 | 124 | 23.38% |
| `org.openmrs.Order` | lote-12 | 159 | 52 | 56 | 51 | 32.70% |
| `org.openmrs.OrderGroup` | lote-04 | 46 | 27 | 9 | 10 | 58.70% |
| `org.openmrs.OrderType` | lote-01 | 14 | 9 | 1 | 4 | 64.29% |
| `org.openmrs.Patient` | lote-07 | 59 | 39 | 20 | 0 | 66.10% |
| `org.openmrs.PatientIdentifier` | lote-03 | 19 | 11 | 8 | 0 | 57.89% |
| `org.openmrs.PatientIdentifierType` | lote-01 | 13 | 10 | 1 | 2 | 76.92% |
| `org.openmrs.PatientProgram` | lote-11 | 119 | 47 | 45 | 27 | 39.50% |
| `org.openmrs.PatientState` | lote-03 | 38 | 13 | 21 | 4 | 34.21% |
| `org.openmrs.Person` | lote-14 | 179 | 74 | 78 | 27 | 41.34% |
| `org.openmrs.PersonAddress` | lote-08 | 65 | 23 | 23 | 19 | 35.38% |
| `org.openmrs.PersonAttribute` | lote-05 | 39 | 14 | 15 | 10 | 35.90% |
| `org.openmrs.ProgramWorkflow` | lote-04 | 35 | 23 | 9 | 3 | 65.71% |
| `org.openmrs.Role` | lote-05 | 42 | 38 | 4 | 0 | 90.48% |
| `org.openmrs.User` | lote-10 | 90 | 54 | 19 | 17 | 60.00% |
| `org.openmrs.Visit` | lote-02 | 16 | 15 | 1 | 0 | 93.75% |

## Tempo por lote

| Unidade | Classes | Duração (s) |
|---|---|---:|
| lote-01 | ConceptDescription, ConceptSet, Field, OrderType, PatientIdentifierType | 19 |
| lote-02 | ConceptAnswer, ConceptNameTag, Diagnosis, FormField, Visit | 25 |
| lote-03 | ConceptProposal, Drug, FormResource, PatientIdentifier, PatientState | 39 |
| lote-04 | MedicationDispense, OrderGroup, ProgramWorkflow | 41 |
| lote-05 | ConceptNumeric, PersonAttribute, Role | 52 |
| lote-06 | Cohort, ConceptName, Condition | 158 |
| lote-07 | Allergy, Patient | 99 |
| lote-08 | PersonAddress | 65 |
| lote-09 | Location | 93 |
| lote-10 | User | 161 |
| lote-11 | PatientProgram | 278 |
| lote-12 | Order | 395 |
| lote-13 | Encounter | 284 |
| lote-14 | Person | 938 |
| lote-15 | Obs | 422 |
| lote-16 | Concept | 2535 |

## Dificuldades e Aprendizados

- **JaCoCo on-the-fly vs. EvoSuite:** os testes usam `separateClassLoader=true`;
  o agente on-the-fly não registra as classes sob teste. A cobertura precisou de
  instrumentação **offline** do JaCoCo.
- **Pitest lento:** a classe `Concept` levou ~42 min; o passo todo ~1h33. A
  execução por lotes evitou perder progresso em caso de interrupção.
- **`-DoutputDirectory` ignorado:** foi necessário copiar `api/target/pit-reports`
  manualmente após cada lote.
- **Dependência do `separateClassLoader`:** sem ele, testes do EvoSuite falham
  (ex.: UUIDs divergentes), reforçando a necessidade da instrumentação offline.
- **JUnit 5 no classpath:** o Pitest avisa que falta o plugin JUnit 5, mas os
  testes são JUnit 4 e executaram normalmente.
- **Thresholds zerados:** `mutationThreshold`/`coverageThreshold` = 0 para não
  quebrar o build; o objetivo era medir, não exigir um mínimo.

## Justificativa de escopo e tempo

O escopo **não foi reduzido**: as 35 classes da 11.2 foram medidas. O custo total
ficou em torno de 1h30, dominado por `Concept` (~42 min). Como o Pitest é lento,
a divisão em 16 lotes foi a estratégia adotada para tornar a execução
retomável. Caso o escopo precise ser reduzido no futuro, as classes pequenas e
médias concentram os melhores resultados, e as grandes respondem pelo maior custo.

## Artefatos

- `mutacao_pitest.csv`: mutantes por classe.
- `resumo_mutacao.md`: este documento.
- `pitest-status.csv`: status e duração por lote.
- `pitest-lotes/<lote>/`: relatórios HTML/CSV/XML do Pitest.
- `logs/pitest-lote-*.log`: logs de execução por lote.
- `scripts/run_pitest_unit.sh`: execução de um lote.
- `scripts/consolidate_mutation.py`: consolidação dos resultados.
