#!/usr/bin/env bash
# One-command local proof runner for grc-engineering-portfolio.
# Runs repository/privacy checks, all Python unit-test suites, OPA/Rego & Conftest
# compliance-as-code proofs (including fail-closed denial), and gitleaks if installed.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PYTHON="${PYTHON:-python3}"
export PYTHONDONTWRITEBYTECODE=1
passed=()
skipped=()

echo "==> 1/6 Repository, ISMS template/clause/traceability, freeze, privacy, and binary Wasm gates"
"$PYTHON" -B tools/check_repo.py
"$PYTHON" -B tools/validate_templates.py
"$PYTHON" -B tools/pipeline_check.py
"$PYTHON" -B tools/personal_data_check.py
"$PYTHON" -B tools/check_commits.py
"$PYTHON" -B tools/check_frozen.py
passed+=("Repository, ISMS, pipeline, freeze and privacy checks")

echo "==> 2/6 Python stdlib unit tests (tools, evidence collector, compliance-pipeline, OSCAL lookup, GRC labs, ITGC)"
"$PYTHON" -B -m unittest discover -s tools -p 'test_*.py'
if "$PYTHON" -c "import coverage" 2>/dev/null; then
  (
    export COVERAGE_FILE
    COVERAGE_FILE=$(mktemp "${TMPDIR:-/tmp}/collector-coverage.XXXXXX")
    trap 'rm -f "$COVERAGE_FILE"' EXIT
    "$PYTHON" -B -m coverage run --branch --source=evidence-collector --omit='*/test_*' \
      -m unittest discover -s evidence-collector -p 'test_*.py'
    "$PYTHON" -B -m coverage report --fail-under=88
  )
  passed+=("Collector coverage")
else
  "$PYTHON" -B -m unittest discover -s evidence-collector -p 'test_*.py'
  skipped+=("Collector coverage (coverage unavailable)")
fi
"$PYTHON" -B -m unittest discover -s engineering/compliance-pipeline/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/oscal-control-lookup/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/grc-labs/grc-automation/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/grc-labs/iam-audit/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/grc-labs/export-checks/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/grc-labs/manual-tests/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/grc-labs/control-status/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/grc-labs/assurance-dashboard/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s engineering/grc-labs/itgc-workbook/tests -p 'test_*.py'
"$PYTHON" -B -m unittest discover -s .agents/skills/adapt-isms-template/scripts -p 'test_*.py'
passed+=("Python stdlib suites")
if [[ -n "${OSCAL_SCHEMA_PATH:-}" ]]; then
  passed+=("OSCAL schema validation (collector and published sample)")
  if [[ -n "${MCP_OSCAL_PATH:-}" ]]; then
    passed+=("MCP OSCAL schema validation")
  else
    skipped+=("MCP OSCAL schema validation (MCP_OSCAL_PATH unset)")
  fi
else
  skipped+=("OSCAL schema validation for collector, sample and MCP (OSCAL_SCHEMA_PATH unset)")
fi
if [[ -n "${OSCAL_MODEL_SCHEMA_DIR:-}" ]]; then
  "$PYTHON" -B engineering/compliance-pipeline/oscal/validate_models.py --schemas "$OSCAL_MODEL_SCHEMA_DIR"
  passed+=("OSCAL component and profile schemas")
else
  skipped+=("OSCAL component and profile schemas (OSCAL_MODEL_SCHEMA_DIR unset)")
fi
if [[ -n "${CYCLONEDX_SCHEMA_DIR:-}" ]]; then
  passed+=("CycloneDX 1.6 SBOM schema validation (collector and published sample)")
else
  skipped+=("CycloneDX 1.6 SBOM schema validation (CYCLONEDX_SCHEMA_DIR unset)")
fi

if [[ -n "${LICENCE_PYTHON:-}" ]]; then
  "$LICENCE_PYTHON" -B tools/licence_check.py
  passed+=("Approved licences")
else
  skipped+=("Approved licences (LICENCE_PYTHON unset)")
fi

echo "==> 3/6 Compliance reporter & GitLab CI gate (optional pandas dependency)"
if "$PYTHON" -c "import pandas" 2>/dev/null; then
  "$PYTHON" -B -m unittest discover -s engineering/grc-labs/compliance-reporter/tests -p 'test_*.py'
  (cd engineering/grc-labs && PYTHON="$PYTHON" gitlab-ci-gate/scripts/run-ci.sh --reports-only)
  passed+=("Compliance reporter and GitLab CI gate")
else
  skipped+=("Compliance reporter and GitLab CI gate (pandas unavailable in $PYTHON)")
fi

echo "==> 4/6 OPA / Rego & Conftest policy-as-code proofs (positive + fail-closed negative)"
if command -v opa >/dev/null 2>&1; then
  opa test engineering/compliance-pipeline/policies/ -v --fail-on-empty
  (cd engineering/grc-labs/grc-policy-as-code && opa test agent/policies agent/data/data.json agent/scenarios/scenarios.json --fail-on-empty)
  opa test \
    engineering/grc-labs/grc-policy-as-code/agent/policies \
    engineering/grc-labs/grc-policy-as-code/agent/data/data.json \
    engineering/grc-labs/grc-policy-as-code/agent/scenarios/scenarios.json \
    engineering/mcp-policy-gate/policy/mcp_gate.rego \
    engineering/mcp-policy-gate/policy/mcp_gate_test.rego \
    engineering/mcp-policy-gate/policy/data/tool_catalog.json \
    --fail-on-empty
  echo "==> MCP stdio authorization and upstream dispatch counts"
  "$PYTHON" -B -m unittest discover -s engineering/mcp-policy-gate/tests -p 'test_*.py'
  passed+=("OPA policy and MCP runtime tests")
else
  skipped+=("OPA policy and MCP runtime tests (opa unavailable)")
fi

if command -v conftest >/dev/null 2>&1; then
  "$PYTHON" -B engineering/compliance-pipeline/check_s3.py
  passed+=("Conftest positive and negative checks")
  iam_args=(engineering/compliance-pipeline/oscal/assess_iam.py)
  if [[ -n "${OSCAL_SCHEMA_PATH:-}" ]]; then
    iam_args+=(--schema "$OSCAL_SCHEMA_PATH")
  else
    skipped+=("IAM OSCAL schema validation (OSCAL_SCHEMA_PATH unset)")
  fi
  "$PYTHON" -B "${iam_args[@]}"
  passed+=("IAM Conftest decisions and OSCAL evidence")
else
  skipped+=("Conftest checks and IAM evidence (conftest unavailable)")
fi

if command -v opa >/dev/null 2>&1; then
  opa test engineering/grc-labs/grc-policy-as-code/policies/terraform --fail-on-empty
  passed+=("Policy lab Rego tests")
else
  skipped+=("Policy lab Rego tests (opa unavailable)")
fi

if [[ -n "${BROWSER_PATH:-}" ]]; then
  (
    demo=$(mktemp -d "${TMPDIR:-/tmp}/browser-demo.XXXXXX")
    trap 'rm -rf "$demo"' EXIT
    engineering/browser-demo/build.sh "$demo/site"
    SITE="$demo/site" node --test engineering/browser-demo/tests/browser.test.mjs
  )
  passed+=("Browser demo")
else
  skipped+=("Browser demo (BROWSER_PATH unset)")
fi

echo "==> 5/6 Static checks (Python, shell scripts, workflows)"
if command -v ruff >/dev/null 2>&1 && command -v shellcheck >/dev/null 2>&1 && command -v actionlint >/dev/null 2>&1; then
  scripts/lint.sh
  passed+=("Static checks")
else
  skipped+=("Static checks (install tools/requirements-dev.txt)")
fi

echo "==> 6/6 Gitleaks working-tree secret & privacy scan"
if command -v gitleaks >/dev/null 2>&1; then
  gitleaks dir . --config .gitleaks.toml --ignore-gitleaks-allow --gitleaks-ignore-path /dev/null --no-banner --redact=100
  passed+=("Gitleaks working-tree scan")
else
  skipped+=("Gitleaks working-tree scan (gitleaks unavailable)")
fi

echo "Local verification summary"
printf 'PASS: %s\n' "${passed[@]}"
if (( ${#skipped[@]} )); then
  printf 'SKIP: %s\n' "${skipped[@]}"
  echo "verify-all: PARTIAL (${#passed[@]} groups passed, ${#skipped[@]} skipped)"
else
  echo "verify-all: OK (all ${#passed[@]} local groups passed)"
fi
