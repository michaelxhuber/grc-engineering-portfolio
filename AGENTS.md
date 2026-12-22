# AGENTS.md

Notes for AI coding agents (Claude Code, Codex, Cursor, Copilot and others) and for people working in this repository.

## What this repository is

A public GRC engineering portfolio:
- `isms-templates/`: 205 ISO/IEC 27001:2022 templates.
- `portfolio/`: the library, Statement of Applicability, processes and CIS crosswalk.
- `evidence-collector/`: the Annex A evidence collector with NIST OSCAL 1.2.2 output.
- `engineering/`: an AWS compliance-as-code pipeline, GRC labs and an OSCAL lookup CLI.
- `site/`: an offline site.

Change everything here, through pull requests, with one exception: `site/` and `isms-templates/` are frozen. `traceability.json` pins their content, and `tools/check_frozen.py` fails in CI on any change to them.

`evidence-collector/` reads all host-specific values from `ISMS_*` environment variables. Keep host names, unit names and metric prefixes out of the code and in those variables.

## Checks

Run everything with one command before you open a pull request:

```bash
./scripts/verify-all.sh
```

It runs:
- `tools/check-site.py`: links, privacy and binary checks.
- `tools/validate_templates.py`: template structure and framework clause IDs.
- `tools/check_commits.py`: addresses, AI lines, session links and task IDs in commits you have not merged yet.
- All the Python unit test suites.
- OPA/Conftest checks, if `opa` is installed.
- `scripts/lint.sh`: static checks for Python, shell scripts and workflows, if the tools in `tools/requirements-dev.txt` are installed.
- gitleaks, if it is installed.

CI (`.github/workflows/checks.yml`) runs the same checks on every pull request, plus NIST OSCAL JSON Schema validation, a coverage limit for the collector, the Terraform checks and the Wasm comparison. [QA.md](QA.md) explains the test levels, the bug severities and the release checklist.

## Rules

- **Stay fail-closed.** In `evidence-collector/` and the policy code, a missing configuration, file or permission must produce `fail` or `error`, never `pass`. Add a test for every new check, covering both the passing and the failing case.
- **New test folders and tools.** Add a new test folder to `checks.yml` and `verify-all.sh`, and pin every new tool. `tools/test_qa_gates.py` fails otherwise.
- **Standard library only** for the Python in `evidence-collector/`, `engineering/oscal-control-lookup/`, `tools/` and `.agents/skills/`. Don't add dependencies without asking.
- **No private data.** Don't commit:
  - real hostnames or tailnet names;
  - email addresses or AWS account IDs;
  - machine paths such as `/Users/...` or `/home/...`, including inside `.wasm` binaries;
  - secrets.

  The privacy gate and gitleaks block these.
- **Framework references by ID only.** Cite ISO, CIS, PCI DSS and other standards by clause or control ID and short title. Never copy normative text. `tools/validate_templates.py` holds the allowed ID formats for all 11 frameworks.
- **Write for public readers.** Docs, code comments and PR text in this repository are read by people outside it. Describe only what is in this repository; don't mention other repositories, hosts or internal workflows. `tools/private_mentions.py` finds many of these, in files as well as in commits and pull request texts. It stores the names as hashes. Don't write such a name down to explain a finding.
- **Keep the counts true.** If you add tests, templates or controls, update the numbers in `README.md`, `evidence-collector/README.md` and `llms.txt`.
- **Changelog.** Add a line under a new version in `CHANGELOG.md` for every user-visible change. Versions follow Semantic Versioning.

## Commits

Everything you push to this public repository stays visible, even after you change it. Before your first push, turn on the check that stops a bad push on your computer:

```bash
git config core.hooksPath .githooks
```

- **Address:** commit with your GitHub noreply address as author and committer (`git config user.email`). You find it in your GitHub email settings.
- **No AI lines:** leave out `Co-Authored-By` lines for an AI agent, `Claude-Session` lines and links to AI sessions. This also applies to pull request descriptions, together with lines about who requested the change in which thread.
- **No internal task IDs** in commit messages, branch names or pull request titles.

If a commit breaks a rule, fix it before you push. If you have already pushed it, start a new branch from `main` with clean commits. `python3 tools/check_commits.py` checks the commits that `origin/main` doesn't have. Add `--title` and `--body-file` to check a pull request's text before you open it. CI repeats the check on the commits of each pull request.

## Pull requests

- **Branch:** a type prefix and a short slug, for example `docs/readme-walkthrough-video`, `fix/collector-metric-prefix` or `feat/mcp-policy-gate-proxy`. Use `docs/`, `fix/`, `feat/`, `test/` or `chore/`. Don't name branches after the agent (`claude/`, `agy/`, `codex/`).
- **Title:** an imperative sentence in sentence case. Add the version in parentheses when the PR ships one, for example `(v1.3.2)`.
- **Body:** a short summary of what changed and why, then `## Verification` with what you ran and the results.
- **Label:** add one of `documentation`, `bug`, `enhancement`, `evidence-collector` or `accessibility` when you open the PR.
- Keep each pull request to one change. Link an issue (`Fixes #N`) and say how to reproduce a bug.

## Skills

`.agents/skills/` holds skills for people who use these templates. Claude Code also finds them through `.claude/skills/`.
- `adapt-isms-template`: adapts one or more ISMS templates to your own organization (roles, governance, scope and links), then checks the result.
