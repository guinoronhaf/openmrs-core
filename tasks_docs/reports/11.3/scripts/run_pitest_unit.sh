#!/usr/bin/env bash
# Run Pitest for one unit (one or more classes) and preserve its report.
#
# Usage:
#   run_pitest_unit.sh UNIT CLASS [CLASS...]
#
# Each CLASS is a fully-qualified name such as org.openmrs.Visit. The matching
# test is derived as <CLASS>_ESTest. The script:
#   1. removes any previous api/target/pit-reports;
#   2. runs Pitest with the profile already declared in api/pom.xml;
#   3. streams/records the log in tasks_docs/reports/11.3/logs/pitest-<UNIT>.log;
#   4. copies the report to tasks_docs/reports/11.3/pitest-lotes/<UNIT>/;
#   5. appends a status line to tasks_docs/reports/11.3/pitest-status.csv.
#
# Pitest ignores -DoutputDirectory in this setup, so the copy step is explicit.
set -uo pipefail

if [ "$#" -lt 2 ]; then
  echo "usage: $0 UNIT CLASS [CLASS...]" >&2
  exit 64
fi

UNIT="$1"
shift

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
REPORT="$ROOT/tasks_docs/reports/11.3"
LOG="$REPORT/logs/pitest-$UNIT.log"
OUT="$REPORT/pitest-lotes/$UNIT"
STATUS="$REPORT/pitest-status.csv"
PIT_REPORTS="$ROOT/api/target/pit-reports"

export JAVA_HOME="${JAVA_HOME:-/usr/lib/jvm/temurin-11-jdk}"
export PATH="$JAVA_HOME/bin:$PATH"

THREADS="${PITEST_THREADS:-4}"
TIMEOUT_CONST="${PITEST_TIMEOUT_CONST:-5000}"
TIMEOUT_FACTOR="${PITEST_TIMEOUT_FACTOR:-2.0}"

CLASSES_CSV="$(IFS=,; echo "$*")"
TESTS_CSV=""
for class_name in "$@"; do
  if [ -z "$TESTS_CSV" ]; then
    TESTS_CSV="${class_name}_ESTest"
  else
    TESTS_CSV="$TESTS_CSV,${class_name}_ESTest"
  fi
done

mkdir -p "$REPORT/logs" "$REPORT/pitest-lotes"
[ -f "$STATUS" ] || echo "unidade,classes,status,duracao_s,mutantes_gerados,mortos,sobreviventes,sem_cobertura,score,test_strength" > "$STATUS"

rm -rf "$PIT_REPORTS"
rm -rf "$OUT"

echo "=== Unidade: $UNIT ==="
echo "Classes: $CLASSES_CSV"
echo "Testes:  $TESTS_CSV"
echo "Threads=$THREADS timeoutConst=$TIMEOUT_CONST timeoutFactor=$TIMEOUT_FACTOR"

START_TS="$(date +%s)"
mvn -pl api -P evosuite,pitest test-compile pitest:mutationCoverage \
    -DtargetClasses="$CLASSES_CSV" \
    -DtargetTests="$TESTS_CSV" \
    -Dthreads="$THREADS" \
    -DtimeoutConst="$TIMEOUT_CONST" \
    -DtimeoutFactor="$TIMEOUT_FACTOR" 2>&1 | tee "$LOG"
MVN_STATUS="${PIPESTATUS[0]}"
END_TS="$(date +%s)"
DURATION="$((END_TS - START_TS))"

if [ "$MVN_STATUS" -eq 0 ]; then
  RESULT="ok"
else
  RESULT="falha"
fi

if [ -d "$PIT_REPORTS" ]; then
  cp -a "$PIT_REPORTS" "$OUT"
fi

# Derive the exact counts from the exported mutations.csv (headerless, 7 cols).
GENERATED=""; KILLED=""; SURVIVED=""; NO_COV=""; SCORE=""; STRENGTH=""
if [ -f "$OUT/mutations.csv" ]; then
  SUMMARY="$(python3 - "$OUT/mutations.csv" <<'PY'
import collections
import csv
import sys

rows = list(csv.reader(open(sys.argv[1], newline="", encoding="utf-8")))
counts = collections.Counter(row[5] for row in rows if len(row) >= 6)
generated = len(rows)
killed = counts.get("KILLED", 0)
survived = counts.get("SURVIVED", 0)
no_coverage = counts.get("NO_COVERAGE", 0)
score = f"{100.0 * killed / generated:.2f}" if generated else ""
strength = f"{100.0 * killed / (killed + survived):.2f}" if (killed + survived) else ""
print(generated, killed, survived, no_coverage, score, strength)
PY
)"
  read -r GENERATED KILLED SURVIVED NO_COV SCORE STRENGTH <<< "$SUMMARY"
fi

echo "$UNIT,\"$CLASSES_CSV\",$RESULT,$DURATION,$GENERATED,$KILLED,$SURVIVED,$NO_COV,$SCORE,$STRENGTH" >> "$STATUS"

echo "=== $UNIT: $RESULT em ${DURATION}s (generated=${GENERATED:-?} killed=${KILLED:-?} survived=${SURVIVED:-?} no_cov=${NO_COV:-?} score=${SCORE:-?}% strength=${STRENGTH:-?}%) ==="
[ "$MVN_STATUS" -eq 0 ]
