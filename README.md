# GRC Engineering Portfolio

[![Repository checks](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml/badge.svg)](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml)

An ISO/IEC 27001:2022 ISMS specification paired with runnable GRC engineering code — mechanically linked back to frozen ISMS Artefact IDs (`ART-*`) via [`traceability.json`](traceability.json) and enforced in CI.

By Michael Huber, ISMS / BCMS and GRC practitioner · CGRC · SSCP · Security+

## Watch: is your log bucket actually encrypted? (80 seconds)

https://github.com/user-attachments/assets/7517d5e8-0e68-4b43-87bf-a128e5ff7925

One ISO 27001 control (A.8.24) followed from the Statement of Applicability, through a Rego policy that catches unencrypted S3 buckets, to the evidence an auditor would inspect.

## ISMS-anchored engineering pillars

Each engineering surface maps mechanically to its governing documents in [`isms-templates/`](isms-templates) via [`traceability.json`](traceability.json) (validated by [`tools/validate_templates.py`](tools/validate_templates.py)). The Linux evidence collector and the historical AWS compliance-as-code pipeline test **independent domains** (host vs. Terraform plan) rather than verifying one another.

| Pillar | What it does (and exact boundary) | Entry point |
|---|---|---|
| Live host evidence collector + OSCAL 1.2.2 | Python checks for 14 Annex A controls on a real Linux host (freshness windows, fail-closed errors, least-privilege execution, NIST OSCAL 1.2.2 Assessment Results validated against NIST's official JSON Schema in CI, 82 unit tests) | [`evidence-collector/README.md`](evidence-collector/README.md) |
| Historical AWS compliance-as-code pipeline | Historical six-week AWS demonstration (same-day teardown; signed bundle stored as external CI artifact): Terraform implements NIST SP 800-53 controls (`SC-28`, `AC-3`, `CM-6`, `AU-3`), fail-closed Rego/Conftest policies reject unencrypted/public/untagged/empty plans, keyless Cosign verifies signed bundles, and OSCAL models the four controls | [`engineering/compliance-pipeline/CASE-STUDY.md`](engineering/compliance-pipeline/CASE-STUDY.md) |
| AI agent authorization policy (runtime proxy next) | Static OPA/Rego policy (`agent_authorization.rego` + `decision.rego`) implementing `allow` / `require_approval` / `deny` anchored to `ART-AF60662E` ([`ai-agent-governance-control.md`](isms-templates/ai-agent-governance-control.md)); fail-closed runtime MCP enforcement proxy is the next build | [`engineering/grc-labs/grc-policy-as-code/README.md`](engineering/grc-labs/grc-policy-as-code/README.md) |
| Mechanical traceability & quality gates | CI enforces [`traceability.json`](traceability.json) against `isms-templates/` `ART-*` IDs and clauses (`tools/validate_templates.py`), freezes `site/` and `isms-templates/` at `v1.1.0` (`e72855e`), runs unit tests, NIST OSCAL 1.2.2 schema validation, fail-closed OPA/Conftest checks (including empty `{}` plans), and pinned `gitleaks 8.30.1` | [`.github/workflows/checks.yml`](.github/workflows/checks.yml) |

## Reference lookups (reference-only, not enforcement)

| Reference | Contents & boundary | Entry point |
|---|---|---|
| NIST 800-53 OSCAL/OLIR lookup CLI | Offline stdlib Python CLI querying NIST SP 800-53 Rev 5.2.0 (1,196 catalog IDs in `.json.gz`) and NIST OLIR ID-to-ID crosswalks reaching **6 target frameworks** (direct: `nist-csf-v2`, `fedramp-20x-ksi`, `kubernetes-stig-v2r4`; via CSF 2.0: `iso-27001-2022`, `pci-dss-v4`, `cis-controls-v8`), tested under `<1500 ms` with fail-closed mutation proofs | [`engineering/oscal-control-lookup/README.md`](engineering/oscal-control-lookup/README.md) |
| CIS Ubuntu 26.04 L1 crosswalk | 274 CIS Level 1 Server recommendation IDs linked to related ISO 27001, NIST CSF 2.0, NIS2, PCI DSS v4.0.1, BSI IT-Grundschutz, and CIS Controls v8 IDs (**relatedness links only — does not claim satisfaction**) | [`portfolio/cis-crosswalk.md`](portfolio/cis-crosswalk.md) ([JSON](portfolio/cis-crosswalk.json)) |

## Frozen ISMS templates & static site (`v1.1.0`, `e72855e`)

`isms-templates/` (205 templates) and `site/` (11 static HTML pages) are frozen at `v1.1.0` (`e72855e`) and protected by a CI diff gate.

| Start here | Contents |
|---|---|
| [Portfolio overview](portfolio/index.md) | Scope, key counts, and verified credentials |
| [Template library](portfolio/library.md) | All 205 templates by type, each linked to [`isms-templates/`](isms-templates) |
| [Statement of Applicability](portfolio/soa.md) | 93 Annex A controls with applicability decision, target status, and justification |
| [ISMS processes](portfolio/processes.md) | Owners, inputs, steps, and outputs of 18 ISMS processes |

<details>
<summary>Foundational learning labs (demoted — kept intact for frozen site links and CI)</summary>

Earlier learning exercises live in [`engineering/grc-labs/`](engineering/grc-labs/README.md): `itgc-workbook/`, `grc-policy-as-code/`, `iam-audit/`, `grc-automation/`, `compliance-reporter/`, `gitlab-ci-gate/`, and `assurance-dashboard/`. All run on synthetic fixtures with no live credentials or external orchestrators.

</details>

## Verify locally

Run repository, template/clause/traceability, freeze, unit-test, OPA/Conftest (including empty-plan fail-closed checks), and secret-scan checks with one command:

```bash
git clone https://github.com/michaelxhuber/grc-engineering-portfolio.git
cd grc-engineering-portfolio
./scripts/verify-all.sh
```

## Interactive local site (frozen at `v1.1.0`)

```bash
cd site
python3 -m http.server 8000
```

Open <http://localhost:8000>. No accounts, cookies, external CDN requests, or tracking.

## How it is built

```text
isms-templates/ (frozen at e72855e) ──traceability.json──▶ tools/validate_templates.py (CI)
        │
        ├─ live host checks (Ubuntu) ────────────▶ evidence-collector/ (OSCAL 1.2.2)
        ├─ historical AWS IaC demo ──────────────▶ engineering/compliance-pipeline/
        ├─ static agent policy (proxy next) ─────▶ engineering/grc-labs/grc-policy-as-code/agent/
        └─ reference lookups (non-enforcing) ────▶ engineering/oscal-control-lookup/ + portfolio/cis-crosswalk.*
```

[`tools/check-site.py`](tools/check-site.py), [`tools/validate_templates.py`](tools/validate_templates.py), and [`.github/workflows/checks.yml`](.github/workflows/checks.yml) block secrets, private emails, real AWS account IDs, tailnet hostnames, machine paths, invalid framework clauses, broken traceability rows, and edits to frozen `site/` or `isms-templates/`. For AI agents, [`llms.txt`](llms.txt) indexes the plain-text Markdown files.

## Terms of use and credits

- **Personal project**: this repository is independent personal work and does not represent the views, work, or endorsement of any current or past employer.
- **Licence**: content (templates, pages, crosswalks, texts, learning artefacts) under [CC BY 4.0](LICENSE) with credit to Michael Huber. Code (`site/assets/*.js`, `evidence-collector/`, `engineering/`, `tools/`, `scripts/`) under [MIT](LICENSE-CODE). NIST SP 800-53 Rev 5 OSCAL and OLIR datasets in `engineering/oscal-control-lookup/data/` are U.S. government public-domain works with recorded SHA-256 hashes.
- **GRC Engineering Club**: the six-week pipeline structure in [`engineering/compliance-pipeline/`](engineering/compliance-pipeline/README.md) and the ITGC workbook project brief in [`engineering/grc-labs/itgc-workbook/`](engineering/grc-labs/itgc-workbook/README.md) originate from the [GRC Engineering Club](https://www.grcengclub.com) curriculum. All code implementations, extensions, tests, ISMS templates, evidence collector, and crosswalks in this repository are original work.
- **Not legal or compliance advice**: the templates, crosswalks, and code examples are generic reference material. Review, adapt, and test everything before production use; nothing here replaces legal, audit, or compliance advice or implies certification.
- **No warranty**: provided as is, without warranty of accuracy, completeness, or currency.
- **Fonts and icons**: Geist and Geist Mono fonts under the SIL Open Font License 1.1 (`site/assets/design-system/fonts/OFL.txt`); icons from [Lucide](https://lucide.dev), ISC licence.
- **Standards and trademarks**: ISO/IEC 27001/27002 controls appear by number and short title only; CIS Benchmark entries appear by recommendation ID only; normative text is not reproduced. ISO, AICPA (SOC 2), PCI DSS, CIS, BSI, NIST, and other named frameworks belong to their respective owners and are referenced or described in our own words.
