#!/usr/bin/env bash
# Local equivalent of .gitlab-ci.yml. Fixture path only. No live AWS.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="${ROOT}/iam-audit:${ROOT}/compliance-reporter${PYTHONPATH:+:${PYTHONPATH}}"

PYTHON="${PYTHON:-python3}"
if [[ -x "${ROOT}/compliance-reporter/.venv/bin/python" ]]; then
  PYTHON="${ROOT}/compliance-reporter/.venv/bin/python"
fi

echo "== iam-audit tests =="
"$PYTHON" -m unittest discover -s iam-audit/tests -v

echo "== compliance-reporter tests =="
"$PYTHON" -m unittest discover -s compliance-reporter/tests -v

OUT="${ROOT}/gitlab-ci-gate/reports/ci"
# Start without the reports of an earlier run, so a tool that crashes cannot pass with them.
rm -rf "${OUT:?}/iam" "${OUT:?}/compliance" "${OUT:?}/response"
mkdir -p "${OUT}/iam" "${OUT}/compliance"

echo "== write reports (finding FAIL does not fail this script) =="
set +e
"$PYTHON" -m iam_audit --out "${OUT}/iam"
IAM_RC=$?
"$PYTHON" -m compliance_reporter --out "${OUT}/compliance"
REP_RC=$?
set -e
{
  echo "iam_audit_exit=${IAM_RC}"
  echo "compliance_reporter_exit=${REP_RC}"
} > "${OUT}/run.txt"

test -f "${OUT}/iam/iam-audit.md"
test -f "${OUT}/compliance/compliance-report.md"
"$PYTHON" gitlab-ci-gate/scripts/check-reports.py "${OUT}"

"$PYTHON" -m iam_audit.response_demo --out "${OUT}/response"

echo "CI local run OK. Reports in ${OUT}"
