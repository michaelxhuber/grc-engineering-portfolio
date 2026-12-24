#!/usr/bin/env bash
# The one list of Python test suites. CI, verify-all.sh and tools/pipeline_check.py read it.
# Two suites are missing on purpose: evidence-collector runs with a coverage limit, and mcp-policy-gate needs OPA.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."
PYTHON="${PYTHON:-python3}"

"$PYTHON" -B -m unittest discover -s tools -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s audit/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/compliance-pipeline/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/oscal-control-lookup/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/grc-labs/iam-audit/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/grc-labs/export-checks/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/grc-labs/manual-tests/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/grc-labs/control-status/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s .agents/skills/adapt-isms-template/scripts -p 'test_*.py'
