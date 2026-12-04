#!/usr/bin/env bash
# Measure JaCoCo coverage of the tests generated in task 11.2.
#
# EvoSuite runs the system under test with separateClassLoader=true. In that
# mode the JaCoCo on-the-fly agent does not record the classes under test, so
# this script uses JaCoCo offline instrumentation instead.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
REPORT="$ROOT/tasks_docs/reports/11.3"
LOG_DIR="$REPORT/logs"
EXEC="$ROOT/api/target/jacoco-offline.exec"
JACOCO_JAR="$HOME/.m2/repository/org/jacoco/org.jacoco.agent/0.8.12/org.jacoco.agent-0.8.12-runtime.jar"
TEST_CLASSES="$ROOT/api/target/test-classes"

export JAVA_HOME="${JAVA_HOME:-/usr/lib/jvm/temurin-11-jdk}"
export PATH="$JAVA_HOME/bin:$PATH"

mkdir -p "$LOG_DIR"

mvn -q -pl api -P evosuite test-compile

rm -f "$EXEC"
# The offline-instrumented classes need the JaCoCo runtime on the test classpath.
unzip -qo "$JACOCO_JAR" -d "$TEST_CLASSES"
printf 'destfile=%s\n' "$EXEC" > "$TEST_CLASSES/jacoco-agent.properties"

restore() {
  mvn -q -pl api jacoco:restore-instrumented-classes || true
}
trap restore EXIT

mvn -q -pl api jacoco:instrument
mvn -pl api -P evosuite surefire:test | tee "$LOG_DIR/jacoco-offline-tests.log"

restore
trap - EXIT

mvn -pl api jacoco:report -Djacoco.dataFile="$EXEC" | tee "$LOG_DIR/jacoco-report.log"
python3 "$REPORT/scripts/consolidate_coverage.py"
