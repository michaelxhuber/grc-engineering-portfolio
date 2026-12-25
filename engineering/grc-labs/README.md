# GRC Engineering Labs

Ten runnable GRC engineering projects covering Python automation, policy-as-code (Terraform, OPA/Rego, Conftest, browser Wasm), IAM auditing, comparisons of exported lists, a routine for manual control tests, multi-source compliance reporting, CI control gates, assurance dashboards, and ITGC testing. Part of the [GRC Engineering Portfolio](../../README.md).

## Projects

### Annex A control-process tools

These three standard-library tools form the offline 93-control Annex A workflow (run all three together with [`./scripts/demo.sh`](../../scripts/demo.sh)):

| Folder | Role |
|---|---|
| [`export-checks/`](export-checks/README.md) | Tests exported lists, for example of leavers, managed devices, incidents and sensors, for parts of 31 controls |
| [`manual-tests/`](manual-tests/README.md) | Lists the manual control tests that are due, the test records with gaps, and the findings without a fix or retest |
| [`control-status/`](control-status/README.md) | Joins server checks, exported lists and manual tests into one page for all 93 controls, urgent ones first |

### Standalone engineering labs

| Folder | Role |
|---|---|
| [`grc-policy-as-code/`](grc-policy-as-code/README.md) | Terraform, Rego, Conftest, and browser Wasm policy checks (including an AI-agent policy with CLI/browser parity checks) |
| [`iam-audit/`](iam-audit/README.md) | 12-check IAM fixture audit and response-lifecycle state machine |
| [`itgc-workbook/`](itgc-workbook/README.md) | ITGC testing workbook (based on a GRC Engineering Club project brief): CIS and Lynis Linux parsers, manual sampling sheets, risk-acceptance exception handling, multi-framework mappings (ISO 27001 Annex A, BSI C5:2026, DSGVO Art. 32, ISO 22301), and optional KaitoSec public REST API push (dry-run by default) |
| [`compliance-reporter/`](compliance-reporter/README.md) | Rollup of IAM, Security Hub, and CloudTrail inputs into CSV and Markdown reports |
| [`gitlab-ci-gate/`](gitlab-ci-gate/README.md) | GitLab CI fixture pipeline chaining IAM audit and compliance reporter gates |
| [`grc-automation/`](grc-automation/README.md) | Early Python tools for evidence freshness, access reviews, risk scoring, supplier triage, and control tests |
| [`assurance-dashboard/`](assurance-dashboard/README.md) | Early snapshot dashboard, evidence refresh, and local HTTP server |

Keep these projects as sibling folders because the GitLab CI gate expects that layout.

## Run fixture checks

From this directory (`engineering/grc-labs/`):

```bash
# Standard-library suites
python3 -B -m unittest discover -s itgc-workbook/tests -v
python3 -B -m unittest discover -s grc-automation/tests -v
python3 -B -m unittest discover -s iam-audit/tests -v
python3 -B -m unittest discover -s export-checks/tests -v
python3 -B -m unittest discover -s manual-tests/tests -v
python3 -B -m unittest discover -s control-status/tests -v
python3 -B -m unittest discover -s assurance-dashboard/tests -v

# Compliance reporter and GitLab CI gate (pandas)
python3 -m venv .venv
.venv/bin/python -m pip install -r compliance-reporter/requirements.txt
.venv/bin/python -B -m unittest discover -s compliance-reporter/tests -v
PYTHON="$PWD/.venv/bin/python" gitlab-ci-gate/scripts/run-ci.sh --reports-only
```

Policy checks require the pinned Terraform, OPA, Conftest, and Node versions listed in [`grc-policy-as-code/README.md`](grc-policy-as-code/README.md):

```bash
cd grc-policy-as-code
npm ci --ignore-scripts
./scripts/run-foundation-checks.sh
./scripts/build-agent-wasm.sh
node scripts/check-agent-parity.mjs
```

## Data boundary

Fixture checks require no AWS account or external API keys. Live collection and API push modes (`--apply`) remain opt-in. No credentials, live AWS reports, Terraform state, or precompiled Wasm binaries are committed here.
