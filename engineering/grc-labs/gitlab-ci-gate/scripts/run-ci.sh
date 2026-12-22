#!/usr/bin/env bash
# Local equivalent of .gitlab-ci.yml. Fixture path only. No live AWS.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="${ROOT}/iam-audit:${ROOT}/compliance-reporter${PYTHONPATH:+:${PYTHONPATH}}"

if [[ $# -gt 1 || ( $# -eq 1 && ${1:-} != --reports-only ) ]]; then
  echo "Usage: run-ci.sh [--reports-only]" >&2
  exit 2
fi

if [[ -z "${PYTHON:-}" && -x "${ROOT}/compliance-reporter/.venv/bin/python" ]]; then
  PYTHON="${ROOT}/compliance-reporter/.venv/bin/python"
fi
PYTHON="${PYTHON:-python3}"

if [[ $# -eq 0 ]]; then
  echo "== iam-audit tests =="
  "$PYTHON" -m unittest discover -s iam-audit/tests -v

  echo "== compliance-reporter tests =="
  "$PYTHON" -m unittest discover -s compliance-reporter/tests -v
fi

OUT="${ROOT}/gitlab-ci-gate/reports/ci"
# Start without the reports of an earlier run, so a tool that crashes cannot pass with them.
rm -rf "${OUT:?}/iam" "${OUT:?}/compliance" "${OUT:?}/response" "${OUT:?}/run.txt"
mkdir -p "${OUT}/iam" "${OUT}/compliance"

echo "== write reports and verify the expected fixture findings =="
IAM_RC=0
REP_RC=0
"$PYTHON" -m iam_audit --out "${OUT}/iam" || IAM_RC=$?
"$PYTHON" -m compliance_reporter --out "${OUT}/compliance" || REP_RC=$?
{
  echo "iam_audit_exit=${IAM_RC}"
  echo "compliance_reporter_exit=${REP_RC}"
} > "${OUT}/run.txt"

"$PYTHON" gitlab-ci-gate/scripts/check-reports.py "${OUT}"

"$PYTHON" -m iam_audit.response_demo --out "${OUT}/response"
test -s "${OUT}/response/response-demo.md"

echo "CI local run OK. Reports in ${OUT}"
