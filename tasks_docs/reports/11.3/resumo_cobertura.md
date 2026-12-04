# Cobertura JaCoCo — tarefa 11.3

## Escopo

- Branch: `testes-cobertura-mutacao`
- Testes: os 1.969 testes gerados na tarefa 11.2
- Classes medidas: as 35 classes de `org.openmrs` que tiveram geração e execução bem-sucedidas na 11.2
- Ambiente: Java 11 (`/usr/lib/jvm/temurin-11-jdk`) e Maven 3.9.16

## Como a medição foi feita

Os testes do EvoSuite usam `separateClassLoader = true`. Nesse modo, o agente
JaCoCo *on-the-fly* não registra as classes sob teste; a primeira tentativa
com `mvn -P evosuite test jacoco:report` mediu apenas classes auxiliares
carregadas pelo classloader principal.

Por isso a medição final usou **instrumentação offline** do JaCoCo:

1. compilar as classes e os testes;
2. instrumentar `api/target/classes` com `jacoco:instrument`;
3. disponibilizar o runtime do JaCoCo no classpath de teste;
4. executar a suíte com `surefire:test`;
5. restaurar as classes originais;
6. gerar o relatório com `jacoco:report`.

O processo completo está em `scripts/run_coverage.sh`.

## Resultado geral

| Métrica | Cobertos | Total | Percentual |
|---|---:|---:|---:|
| Linhas | 3.134 | 3.910 | **80,15%** |
| Ramos | 961 | 1.788 | **53,75%** |

- Média de cobertura de linha por classe: **87,56%**
- Menor cobertura de linha: `org.openmrs.Obs`, **55,81%**
- Maior cobertura de linha: **100%** em `Visit`, `Role`, `MedicationDispense`, `FormField` e `Field`
- Menor cobertura de ramo: `org.openmrs.ConceptSet`, **0%**
- Maior cobertura de ramo: `org.openmrs.PatientIdentifier`, **100%**

## Comparação com a cobertura informada pelo EvoSuite na 11.2

A coluna `cobertura_evosuite_agregada` em `cobertura_jacoco.csv` traz o valor
registrado pelo EvoSuite. Ele é um agregado de vários critérios (linha, ramo,
exceção, mutação fraca, saída, método etc.), não cobertura de linha pura, então
não deve ser comparado diretamente com `cobertura_linha_pct`. A média simples
desse agregado na 11.2 foi 82,22%; a cobertura de linha medida pelo JaCoCo tem
média simples de 87,56% e 80,15% ponderada pelo total de linhas.

## Artefatos

- `cobertura_jacoco.csv`: cobertura por classe
- `jacoco-html.zip`: relatório HTML completo gerado pelo JaCoCo
- `logs/jacoco-offline-tests.log`: execução da suíte instrumentada
- `logs/jacoco-report.log`: geração do relatório
- `logs/jacoco-on-the-fly.log`: tentativa inicial com agente on-the-fly
- `scripts/run_coverage.sh`: reprodução completa
- `scripts/consolidate_coverage.py`: filtro das 35 classes e geração do CSV
