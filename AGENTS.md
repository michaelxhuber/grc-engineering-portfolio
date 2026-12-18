# AGENTS.md

Notes for AI coding agents (Claude Code, Codex, Cursor, Copilot and others) and for people working in this repository.

## What this repository is

A public GRC engineering portfolio:
- `isms-templates/`: 205 ISO/IEC 27001:2022 templates.
- `portfolio/`: the library, Statement of Applicability, processes and CIS crosswalk.
- `evidence-collector/`: the Annex A evidence collector with NIST OSCAL 1.2.2 output.
- `engineering/`: an AWS compliance-as-code pipeline, GRC labs and an OSCAL lookup CLI.
- `site/`: an offline site.

Most of it is **generated**. `tools/sync-portfolio.py` exports these folders from the author's private sources and replaces them on every sync:
- `site/`, `portfolio/` and `isms-templates/`
- `evidence-collector/`
- the `engineering/` subfolders
- `llms.txt`, `LICENSE` and `LICENSE-CODE`

An edit to those paths in this repository is overwritten the next time the maintainer syncs from the private source repos. External contributors can still open PRs against these paths normally—just note in the PR which generated files changed so the maintainer can mirror accepted changes upstream. Root files such as `README.md`, `CHANGELOG.md` and this file, plus `.github/`, `.agents/`, `.claude/`, `tools/` and `scripts/`, are kept between syncs.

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
- **Write for public readers.** User-facing docs (`README.md`, `CHANGELOG.md`, `portfolio/`, `.agents/skills/`) are read by people who don't have the maintainer's private repos or sync scripts. Keep internal sync/export details out of user-facing docs and scoped to `AGENTS.md` and `tools/sync-portfolio.py`.
- **Keep the counts true.** If you add tests, templates or controls, update the numbers in `README.md`. Counts in synced files (`evidence-collector/README.md`, `llms.txt`) must change in the source too.
- **Changelog.** Add a line under a new version in `CHANGELOG.md` for every user-visible change. Versions follow Semantic Versioning.

## Pull requests

Keep each pull request to one change. Link an issue (`Fixes #N`), say how to reproduce a bug, and list what you ran. Use the `bug`, `enhancement`, `documentation` and `evidence-collector` labels.

## Skills

`.agents/skills/` holds skills for people who use these templates. Claude Code also finds them through `.claude/skills/`.
- `adapt-isms-template`: adapts one or more ISMS templates to your own organization (roles, governance, scope and links), then checks the result.
