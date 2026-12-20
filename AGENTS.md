# AGENTS.md

Notes for AI coding agents (Claude Code, Codex, Cursor, Copilot and others) and for people working in this repository.

## What this repository is

A public GRC engineering portfolio:
- `isms-templates/`: 205 ISO/IEC 27001:2022 templates.
- `portfolio/`: the library, Statement of Applicability, processes and CIS crosswalk.
- `evidence-collector/`: the Annex A evidence collector with NIST OSCAL 1.2.2 output.
- `engineering/`: an AWS compliance-as-code pipeline, GRC labs and an OSCAL lookup CLI.
- `site/`: an offline site.

Change everything here, through pull requests, with one exception: `site/` and `isms-templates/` are frozen at v1.1.0 (`e72855e`), and CI fails on any change to them.

`evidence-collector/` reads all host-specific values from `ISMS_*` environment variables. Keep host names, unit names and metric prefixes out of the code and in those variables.

## Checks

Run everything with one command before you open a pull request:

```bash
./scripts/verify-all.sh
```

It runs:
- `tools/check-site.py`: links, privacy and binary checks.
- `tools/validate_templates.py`: template structure and framework clause IDs.
- All the Python unit test suites.
- OPA/Conftest checks, if `opa` is installed.
- gitleaks, if it is installed.

CI (`.github/workflows/checks.yml`) runs the same checks, plus NIST OSCAL JSON Schema validation, on every pull request.

## Rules

- **Stay fail-closed.** In `evidence-collector/` and the policy code, a missing configuration, file or permission must produce `fail` or `error`, never `pass`. Add a test for every new check, covering both the passing and the failing case.
- **Standard library only** for the Python in `evidence-collector/`, `engineering/oscal-control-lookup/`, `tools/` and `.agents/skills/`. Don't add dependencies without asking.
- **No private data.** Don't commit:
  - real hostnames or tailnet names;
  - email addresses or AWS account IDs;
  - machine paths such as `/Users/...` or `/home/...`, including inside `.wasm` binaries;
  - secrets.

  The privacy gate and gitleaks block these.
- **Framework references by ID only.** Cite ISO, CIS, PCI DSS and other standards by clause or control ID and short title. Never copy normative text. `tools/validate_templates.py` holds the allowed ID formats for all 11 frameworks.
- **Write for public readers.** Docs, code comments and PR text in this repository are read by people outside it. Describe only what is in this repository; don't mention other repositories, hosts or internal workflows.
- **Keep the counts true.** If you add tests, templates or controls, update the numbers in `README.md`, `evidence-collector/README.md` and `llms.txt`.
- **Changelog.** Add a line under a new version in `CHANGELOG.md` for every user-visible change. Versions follow Semantic Versioning.

## Pull requests

- **Branch:** a type prefix and a short slug, for example `docs/readme-walkthrough-video`, `fix/collector-metric-prefix` or `feat/mcp-policy-gate-proxy`. Use `docs/`, `fix/`, `feat/`, `test/` or `chore/`. Don't name branches after the agent (`claude/`, `agy/`, `codex/`).
- **Title:** an imperative sentence in sentence case. Add the version in parentheses when the PR ships one, for example `(v1.3.2)`.
- **Body:** a short summary of what changed and why, then `## Verification` with what you ran and the results.
- **Label:** add one of `documentation`, `bug`, `enhancement`, `evidence-collector` or `accessibility` when you open the PR.
- Keep each pull request to one change. Link an issue (`Fixes #N`) and say how to reproduce a bug.

## Skills

`.agents/skills/` holds skills for people who use these templates. Claude Code also finds them through `.claude/skills/`.
- `adapt-isms-template`: adapts one or more ISMS templates to your own organization (roles, governance, scope and links), then checks the result.
