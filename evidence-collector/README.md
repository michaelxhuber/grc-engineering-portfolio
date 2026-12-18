# Evidence collector and NIST OSCAL 1.2.2 generator (case study)

A standard-library Python collector that checks 14 ISO/IEC 27001:2022 Annex A controls against a Linux host and writes machine-readable evidence, including NIST OSCAL 1.2.2 Assessment Results validated against NIST's official JSON Schema in CI.

This folder holds the neutralized code and its 81-test suite. Live operational evidence, risk registers, and recovery plans for the author's infrastructure stay private.

## How it works

1. **Collect (`collect.py`).** Each check returns pass or fail, a detail line, and the timestamp of its newest underlying evidence.
2. **Judge freshness.** Each control has a freshness window. Evidence older than the window becomes stale, even if the check last passed. Collection errors fail closed as fail, never as skipped.
3. **Emit NIST OSCAL 1.2.2 (`oscal.py`).** Translates the register into a schema-conformant OSCAL 1.2.2 `assessment-results` document with deterministic UUIDv5 identifiers, Annex A control mappings, assessment methods (`EXAMINE` / `TEST`), and a SHA-256 back-matter hash binding the OSCAL document to the source register.
4. **Render offline dashboard (`dashboard.py`).** Generates a self-contained HTML dashboard using design-system tokens (`design_tokens.py`, no hardcoded hex colors, 12 px minimum font size) plus a Markdown status page with a 7-day trend (`history.log`).

## What it checks

| Control | Question checked |
|---|---|
| `A.8.32` Change management | Did every change on `main` go through a reviewed pull request? |
| `A.8.29` Security testing | Do CI tests pass on `main`? |
| `A.8.12` Data leakage prevention | Are tracked files and CI secret-scan runs free of secrets, hostnames, IPs, paths, or private emails? |
| `A.8.20` Networks security | Is the host firewall active with a deny-by-default inbound policy, and what listens on public interfaces? |
| `A.8.24` Use of cryptography | Do served TLS certificates verify and remain valid for at least 14 days? |
| `A.8.9` Configuration management | Does the configuration repo's CI pass, and is every locally added systemd unit under change control? |
| `A.8.16` Monitoring activities | Is the sync service running, logging, and succeeding within its freshness window? |
| `A.8.13` Information backup | Are encrypted backups fresh, non-empty, and verified off-host? |
| `A.8.2` Privileged access rights | Is the unprivileged automation user prevented from escalating privileges? |
| `A.8.15` Logging | Are operational logs and journald heartbeats actively written? |
| `A.8.5` Secure authentication | Does effective `sshd` configuration prohibit password login? |
| `A.8.8` Technical vulnerabilities | Are unattended security updates current, and are global tooling packages checked against OSV? |
| `A.8.17` Clock synchronisation | Is NTP enabled and synchronized? |
| `A.8.7` Protection against malware | Have packaged binaries been altered (`dpkg --verify`) or unexpected set-uid binaries added? |

## Design choices

- **Fail closed.** Exceptions, missing files, and stale timestamps count as fail, never green.
- **Freshness over presence.** A pass expires automatically when its evidence ages past its freshness window.
- **Least privilege.** Runs as an unprivileged user reading explicit stamps and metrics, noting visibility limits in the detail line.
- **Configuration by environment.** Every path, repository, unit, and threshold uses an `ISMS_*` environment variable with generic defaults.
- **No host leaks in OSCAL.** Hostnames, IP addresses, and secrets are never written to `oscal-assessment-results.json`.

## Run tests and checks

```bash
python3 -B -m unittest discover -s . -p 'test_*.py' -v
python3 collect.py --check
python3 collect.py --check --oscal
python3 oscal.py --validate ../site/assets/learning-artifacts/applied-oscal/assessment-results-sample.json
```

In GitHub Actions ([`.github/workflows/checks.yml`](../.github/workflows/checks.yml)), `test_oscal.py` also downloads NIST's official `oscal_assessment-results_schema.json` (v1.2.2, SHA-256 verified) and validates both generated output and the published site sample against the full NIST JSON Schema.
