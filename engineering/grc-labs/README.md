# Annex A Tools and Supporting Labs

Five runnable projects supporting the [GRC Engineering Portfolio](../../README.md): the three standard-library tools that run the 93-control Annex A workflow, plus the IAM audit and policy-as-code / WebAssembly modules tied to `traceability.json` and `mcp-policy-gate`.

*(Earlier standalone learning exercises — `grc-automation`, `assurance-dashboard`, `compliance-reporter`, `gitlab-ci-gate`, and `itgc-workbook` — were removed after being superseded by the core tools; they remain available in Git history and the `v1.13.0` release.)*

## Annex A control-process tools

These three standard-library tools form the offline 93-control Annex A workflow (run all three together in a few seconds with [`./scripts/demo.sh`](../../scripts/demo.sh)):

| Folder | Role |
|---|---|
| [`export-checks/`](export-checks/README.md) | Tests exported lists (leavers, managed devices, incidents, sensors, role conflicts) for parts of 31 controls |
| [`manual-tests/`](manual-tests/README.md) | Tracks due manual control tests, test-record gaps, and findings without a fix or retest |
| [`control-status/`](control-status/README.md) | Joins server checks, exported lists, and manual tests into one priority page for all 93 controls |

## Supporting policy and IAM labs

| Folder | Role |
|---|---|
| [`grc-policy-as-code/`](grc-policy-as-code/README.md) | Terraform, Rego, Conftest, and browser Wasm policy checks (including the AI-agent policy used by `mcp-policy-gate`, with CLI/browser parity checks) |
| [`iam-audit/`](iam-audit/README.md) | 12-check IAM fixture audit and response-lifecycle state machine |

## Run fixture checks

From this directory (`engineering/grc-labs/`):

```bash
python3 -B -m unittest discover -s export-checks/tests -v
python3 -B -m unittest discover -s manual-tests/tests -v
python3 -B -m unittest discover -s control-status/tests -v
python3 -B -m unittest discover -s iam-audit/tests -v
```

Policy and WebAssembly parity checks require the pinned Terraform, OPA, Conftest, and Node versions listed in [`grc-policy-as-code/README.md`](grc-policy-as-code/README.md):

```bash
cd grc-policy-as-code
npm ci --ignore-scripts
./scripts/run-foundation-checks.sh
./scripts/build-agent-wasm.sh
node scripts/check-agent-parity.mjs
```

## Data boundary

Fixture checks require no AWS account or external API keys. Live AWS read-only collection in `iam-audit` remains opt-in. No credentials, live AWS reports, Terraform state, or precompiled Wasm binaries are committed here.
