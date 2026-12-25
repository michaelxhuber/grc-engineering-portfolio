# Threat Model

Architecture-level threat model for `grc-engineering-portfolio`. This document defines the assets, actors, entry points, trust boundaries, and fail-closed invariants across every code and governance surface in the repository.

Automatic and human reviewers evaluate pull requests against these boundaries alongside the [Code Review Rules](AGENTS.md#code-review-rules). Every code, policy, workflow, or governance directory in this repository must belong to a boundary below; [`tools/check_threat_model.py`](tools/check_threat_model.py) enforces path existence and 100% directory coverage in CI.

## System Map

```mermaid
flowchart LR
  subgraph Untrusted["Untrusted / External Inputs"]
    OS["Host OS, Filesystems, Network & External APIs (OSV, KEV, GitHub, TSAs)"]
    PLANS["Terraform Plans & Agent Tool Requests"]
    EXPORTS["CSV / JSON Exports & Manual Test Logs"]
    PRS["Pull Requests, Commits & Third-Party Packages"]
  end

  subgraph Repo["Repository Trust Boundaries"]
    TM01["TM-01: Evidence Collector & Off-Server Proof"]
    TM02["TM-02: Policy-as-Code & IaC Gates"]
    TM03["TM-03: Runtime AI Agent Proxy"]
    TM04["TM-04: Assurance & Control-Status Tools"]
    TM05["TM-05: Offline GRC Labs & OSCAL Lookup"]
    TM06["TM-06: CI/CD, Frozen Governance & Privacy Gate"]
  end

  OS --> TM01
  PLANS --> TM02
  PLANS --> TM03
  EXPORTS --> TM04
  EXPORTS --> TM05
  PRS --> TM06
```

## Trust Boundaries

### TM-01: Host Evidence Collector and Off-Server Proof

- **Assets:** Integrity and completeness of Annex A evidence registers, NIST OSCAL 1.2.2 Assessment Results, CycloneDX 1.6 SBOMs, hash-chained daily records, RFC 3161 timestamps, off-server locked copies, and operator credentials (`ISMS_*` environment variables and object-storage write keys).
- **Actors:** Unprivileged collector user, separate off-server copy user, privileged host administrator (assumed capable of altering local files), external APIs (GitHub, CISA KEV, OSV, timestamp authorities, object storage), and external auditors running independent verification.
- **Entry points:** `evidence-collector/collect.py`, `evidence-collector/evidence_copy.py`, `evidence-collector/evidence_proof.py`, `evidence-collector/evidence_records.py`, `evidence-collector/collector_version.py`, host command outputs (`dpkg-query`, `systemctl`, `sshd`, `apt`, `sudo`, TLS probes), `ISMS_*` environment variables, and external HTTP/HTTPS responses.
- **Trust boundary:** Host command outputs, local state directories, remote vulnerability/advisory feeds, and network TLS endpoints are untrusted inputs. The unprivileged collector must not read off-server write credentials or alter the copy status stamp, and off-server verification must not trust local state hashes without independent timestamps and retention-locked copies.
- **Fail-closed invariants:** Any missing setting, unreadable file, truncated command output, unsupported OS/format, stale or future timestamp, unknown network exposure field, or incomplete population check must return `fail` or `error` (never `pass`). Secrets, raw tokens, and private account names must never appear in registers, OSCAL outputs, SBOMs, logs, or stamps. Temporary files and mounts must clean up on error or interruption.
- **Scope paths:** `evidence-collector`

### TM-02: Policy-as-Code and Infrastructure Compliance Gates

- **Assets:** Preventative deny decisions over cloud infrastructure plans and AI-agent authorization policies, plus parity between native OPA Rego evaluation and compiled WebAssembly policy bundles.
- **Actors:** Pull request authors submitting infrastructure or policy changes, CI runners executing OPA and Conftest, and downstream consumers reusing compiled policy bundles.
- **Entry points:** Terraform configurations and JSON plan files, Rego policy modules (`policies/`), Conftest CLI invocations, compiled `.wasm` policy artifacts, and Node.js Wasm parity runners.
- **Trust boundary:** Terraform plan JSON documents and policy inputs are untrusted; malformed, empty, or structurally incomplete plans must not bypass deny rules. Compiled `.wasm` artifacts must match source `.rego` decisions identically and contain no machine-local paths or sensitive strings.
- **Fail-closed invariants:** Empty `{}` or structurally missing resource arrays in plans must trigger explicit deny findings rather than an empty deny set. Wildcard resource/action grants or unencrypted storage configurations must deny unconditionally. Any divergence between OPA CLI and Wasm evaluation must fail CI.
- **Scope paths:** `engineering/compliance-pipeline`, `engineering/grc-labs/grc-policy-as-code`

### TM-03: Runtime AI Agent Authorization Proxy

- **Assets:** Downstream privileged tool execution boundary, human-and-agent effective permission intersection, single-use signed approval tokens, append-only audit logs, and OSCAL runtime assessment outputs.
- **Actors:** AI agent clients sending MCP JSON-RPC requests, registered human principals granting scoped approvals, the policy proxy evaluating OPA decisions, and downstream privileged MCP tool servers.
- **Entry points:** MCP stdio JSON-RPC messages, tool names and structured arguments, signed approval payloads, principal/agent registries, and OPA policy evaluation responses.
- **Trust boundary:** All agent requests and approval tokens are untrusted input. The proxy is the sole enforcement point before downstream tool dispatch; neither an agent nor an unregistered/unauthorized human may bypass policy evaluation or alter arguments after approval.
- **Fail-closed invariants:** Unregistered humans, out-of-scope permissions outside human-and-agent intersection, replayed or expired approvals, argument mismatches after signing (TOCTOU), OPA timeouts/errors, or audit-log write failures must block downstream dispatch (zero tool calls reaching upstream).
- **Scope paths:** `engineering/mcp-policy-gate`

### TM-04: Exported-List, Manual-Test, and Control-Status Assurance Tools

- **Assets:** Audit integrity of list-comparison findings, manual control test schedules and sign-off records, evidence file checksum verification, exception/acceptance expirations, and the unified 93-control status overview.
- **Actors:** GRC practitioners supplying exported system lists and manual test logs, control owners and independent testers, and auditors reading generated Markdown, JSON, and CSV outputs.
- **Entry points:** External CSV/JSON exports (`export-checks`), manual test logs and evidence directories (`manual-tests`), combined status inputs (`control-status`), CLI arguments (`--as-of`, `--evidence`, `--previous`, `--owner`, `--csv`), and exception/exclusion records.
- **Trust boundary:** All imported CSVs, JSON logs, filenames, and exception definitions are untrusted data. Evidence file paths must stay strictly inside the declared evidence root, and script outputs must never masquerade as human control-effectiveness conclusions.
- **Fail-closed invariants:** Missing, empty, truncated, stale, future-dated, or schema-invalid exports and logs must fail closed (never produce a clean pass). Population completeness checks against secondary sources must fail on missing rows. CSV outputs must neutralize spreadsheet formula prefixes, Markdown/HTML outputs must escape untrusted text, evidence checksums must fail on tamper or directory traversal, and expired or overly broad exceptions must not suppress findings.
- **Scope paths:** `engineering/grc-labs/export-checks`, `engineering/grc-labs/manual-tests`, `engineering/grc-labs/control-status`

### TM-05: Offline GRC Labs and Reference Lookups

- **Assets:** Accuracy of offline IAM/ITGC/compliance reports, XSS-free dashboard rendering, honest separation between reference crosswalks and preventive enforcement, and credential safety in optional live-mode connectors.
- **Actors:** Local users and reviewers running lab CLI tools against fixtures or optional read-only API exports, and readers inspecting generated HTML/Markdown/CSV/JSON artifacts.
- **Entry points:** Fixture and exported JSON/CSV files, CLI flags, NIST SP 800-53 OSCAL catalog lookups, optional HTTP API responses, and generated dashboard/report renderers.
- **Trust boundary:** External API responses, fixture inputs, and rendered report fields are untrusted data. Optional live connectors must validate URLs/redirects and never leak credentials into logs, URLs, or committed files. Reference lookups carry no enforcement authority.
- **Fail-closed invariants:** HTML and Markdown renderers must escape untrusted strings against script or markup injection. CSV writers must neutralize spreadsheet formulas. Stale, missing, or schema-broken input reports in CI gates must exit non-zero. Reference-only lookups must never claim control satisfaction.
- **Scope paths:** `engineering/grc-labs/assurance-dashboard`, `engineering/grc-labs/compliance-reporter`, `engineering/grc-labs/gitlab-ci-gate`, `engineering/grc-labs/grc-automation`, `engineering/grc-labs/iam-audit`, `engineering/grc-labs/itgc-workbook`, `engineering/oscal-control-lookup`

### TM-06: CI/CD Pipeline, Frozen Governance, and Public Privacy Gate

- **Assets:** Integrity of the `main` branch and signed releases, frozen `isms-templates/` governance baseline, repository traceability and risk-register consistency, non-disclosure of secrets/PII/private infrastructure details, and supply-chain pinning of all actions, tools, and dependencies.
- **Actors:** Pull request authors (including external forks and AI coding agents), GitHub Actions runners, Dependabot, advisory code reviewers, and repository maintainers.
- **Entry points:** Git commits, pull request titles/bodies/comments, workflow YAML files, local verification scripts, dependency manifests/lockfiles, third-party tool downloads, and adapted template inputs for the `adapt-isms-template` skill.
- **Trust boundary:** Pull request code, commit messages, PR descriptions, and PR comments are untrusted input. Advisory review workflows must never execute untrusted PR code with elevated permissions, interpolate untrusted text into shells, expose secrets to forks, or gain merge/approval authority.
- **Fail-closed invariants:** All GitHub Actions must be pinned to 40-character commit SHAs, all downloaded CI tools/schemas must pass SHA-256 verification before use, all test suites must run and pass the `QA gate` (`jq` exact-match rule), frozen `isms-templates/` must remain byte-identical to its pinned tree, secret/PII/private-mention scans must cover working tree and history without silent skips, and every security lint suppression requires an explicit rule ID and justification.
- **Scope paths:** `.github/workflows`, `.agents/skills`, `isms-templates`, `portfolio`, `scripts`, `tools`

## When to Update This Threat Model

Update `THREAT-MODEL.md` in the same pull request whenever a change:

1. Adds, renames, or removes a tool, lab, skill, workflow, or executable directory (enforced in CI by `tools/check_threat_model.py`).
2. Introduces a new network endpoint, external API, credential/environment variable, or file-write privilege boundary.
3. Changes how untrusted inputs (Terraform plans, CSV/JSON files, host outputs, MCP requests, PR metadata, or comments) are parsed, verified, or rendered.
4. Changes CI permissions, workflow triggers, frozen-folder rules, or security gate scope.

## Out of Scope

- Runtime security of external platforms hosting this repository (GitHub infrastructure, upstream PyPI/npm/OSV/CISA/TSA availability).
- Live cloud account configuration beyond offline Terraform plans, synthetic fixtures, and documented host-collector limits in [`QA.md`](QA.md#known-limits).
- Human governance conclusions and ISO/IEC 27001 A.8.32 independent change approval: automated CI gates and advisory AI reviews never replace a second human reviewer or set a control's effectiveness conclusion.
