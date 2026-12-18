# GRC Engineering Portfolio

[![Repository checks](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml/badge.svg)](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml)

An ISO/IEC 27001:2022 management system paired with runnable GRC engineering code: 205 structured ISMS/BCMS templates mapped across 11 frameworks (including post-quantum cryptography / CBOM and BSI C5:2026 updates), a 6-framework CIS Ubuntu 26.04 L1 crosswalk, a NIST OSCAL 1.2.2 Annex A evidence collector, an AWS compliance-as-code pipeline (Terraform, Rego, fail-closed CI, keyless Cosign, OSCAL), 7 runnable GRC engineering labs, and an offline NIST SP 800-53 Rev 5 OSCAL/OLIR lookup CLI.

By Michael Huber, ISMS / BCMS and GRC practitioner · CGRC · SSCP · Security+

## Watch: is your log bucket actually encrypted? (80 seconds)

https://github.com/user-attachments/assets/7517d5e8-0e68-4b43-87bf-a128e5ff7925

One ISO 27001 control (A.8.24) followed from the Statement of Applicability, through a Rego policy that catches two unencrypted S3 buckets, to the evidence an auditor would see.

## Engineering projects

| Component | What it does | Entry point |
|---|---|---|
| Evidence collector + OSCAL 1.2.2 | Python checks for 14 Annex A controls with freshness windows, fail-closed errors, least-privilege execution, offline dashboard and 7-day trend, NIST OSCAL 1.2.2 Assessment Results validated against NIST's official JSON Schema in CI, and 81 unit tests | [`evidence-collector/README.md`](evidence-collector/README.md) |
| AWS compliance-as-code pipeline | Terraform implements NIST SP 800-53 controls (`SC-28`, `AC-3`, `CM-6`, `AU-3`), Rego/OPA and Conftest enforce them in a fail-closed PR gate, keyless Cosign signs tamper-evident bundles, CloudTrail and Security Hub capture drift, and OSCAL models the controls | [`engineering/compliance-pipeline/CASE-STUDY.md`](engineering/compliance-pipeline/CASE-STUDY.md) |
| GRC engineering labs | Seven runnable projects: ITGC testing workbook (CIS and Lynis parsers, BSI C5:2026/DSGVO/ISO mappings, optional KaitoSec REST API push), 12-week Python GRC automation toolkit, 12-check IAM audit, compliance reporter, GitLab CI gate, assurance dashboard, and OPA AI-agent policy (CLI and browser Wasm) | [`engineering/grc-labs/README.md`](engineering/grc-labs/README.md) |
| NIST 800-53 OSCAL/OLIR lookup CLI | Zero-dependency offline Python CLI querying the official NIST SP 800-53 Rev 5.2.0 OSCAL catalog (`.json.gz`) and NIST OLIR crosswalks across 11 frameworks in under 100 ms, with mutation-proof tests | [`engineering/oscal-control-lookup/README.md`](engineering/oscal-control-lookup/README.md) |
| Quality and privacy gates | CI runs template and framework-clause validation (`tools/validate_templates.py`), link/wikilink/Wasm/privacy checks (`tools/check-site.py`), 186+ Python unit tests, NIST OSCAL 1.2.2 JSON Schema validation, OPA/Conftest positive and deliberate-failure proofs, and pinned `gitleaks 8.30.1` | [`.github/workflows/checks.yml`](.github/workflows/checks.yml) |

## ISMS templates and crosswalks

| Start here | Contents |
|---|---|
| [Portfolio overview](portfolio/index.md) | Scope, key counts, and verified credentials |
| [Template library](portfolio/library.md) | All 205 templates by type, each linked to its full Markdown text in [`isms-templates/`](isms-templates) |
| [Statement of Applicability](portfolio/soa.md) | 93 Annex A controls with applicability decision, target status, and justification |
| [ISMS processes](portfolio/processes.md) | Owners, inputs, steps, and outputs of 18 ISMS processes |
| [CIS Ubuntu 26.04 L1 crosswalk](portfolio/cis-crosswalk.md) | 274 CIS Level 1 Server recommendations (IDs only) mapped to ISO 27001 Annex A, NIST CSF 2.0, NIS2 Art. 21(2), PCI DSS v4.0.1, BSI IT-Grundschutz 2023/++, and CIS Controls v8 ([JSON](portfolio/cis-crosswalk.json)) |

Each template states its purpose, the frameworks and clauses it covers (ISO 27001/27002, ISO 22301, ISO 42001, NIS2, NIST CSF, NIST RMF, SOC 2, PCI DSS, CIS Controls v8, GDPR), and its PDCA phase. Copy, adapt, and replace `{Company}` placeholders.

## Verify locally

Run the repository, template/clause, unit test, OPA/Conftest, and secret-scan checks with one command:

```bash
git clone https://github.com/michaelxhuber/grc-engineering-portfolio.git
cd grc-engineering-portfolio
./scripts/verify-all.sh
```

## Interactive local site

Search, multi-framework filters, the PDCA view, an interactive NIST OSCAL 1.2.2 Assessment Results viewer, a browser-native OPA Wasm Policy Simulator, and a browser-only Workbench:

```bash
cd site
python3 -m http.server 8000
```

Open <http://localhost:8000>. No accounts, cookies, external CDN requests, or tracking.

## How it is built

```text
private knowledge base ──tools/sync-portfolio.py──▶ isms-templates/, portfolio/, site/
        │
        ├─ applied to a real Linux server ────────▶ evidence-collector/ (neutralized sample)
        │                                           + portfolio/cis-crosswalk.{md,json}
        ├─ AWS compliance-as-code pipeline ───────▶ engineering/compliance-pipeline/
        ├─ 7 runnable GRC engineering labs ───────▶ engineering/grc-labs/
        └─ NIST 800-53 Rev 5 OSCAL/OLIR CLI ──────▶ engineering/oscal-control-lookup/
```

The public export is assembled by [`tools/sync-portfolio.py`](tools/sync-portfolio.py) and gated by [`tools/check-site.py`](tools/check-site.py), [`tools/validate_templates.py`](tools/validate_templates.py), and [`.github/workflows/checks.yml`](.github/workflows/checks.yml) to block secrets, private emails, real AWS account IDs, tailnet hostnames, machine paths (including inside `.wasm` binaries), invalid framework clauses, and broken references. Much of the tooling and scaffolding was written with AI coding agents under reviewed pull requests, automated tests, NIST schema validation, and fail-closed secret scanning. Operational records from the author's own infrastructure stay private. For AI agents, [`llms.txt`](llms.txt) indexes the plain-text Markdown files.

## Terms of use and credits

- **Personal project**: this repository is independent personal work and does not represent the views, work, or endorsement of any current or past employer.
- **Licence**: content (templates, pages, crosswalks, texts, learning artefacts) under [CC BY 4.0](LICENSE) with credit to Michael Huber. Code (`site/assets/*.js`, `evidence-collector/`, `engineering/`, `tools/`, `scripts/`) under [MIT](LICENSE-CODE). NIST SP 800-53 Rev 5 OSCAL and OLIR datasets in `engineering/oscal-control-lookup/data/` are U.S. government public-domain works with recorded SHA-256 hashes.
- **GRC Engineering Club**: the six-week pipeline structure in [`engineering/compliance-pipeline/`](engineering/compliance-pipeline/README.md) and the ITGC workbook project brief in [`engineering/grc-labs/itgc-workbook/`](engineering/grc-labs/itgc-workbook/README.md) originate from the [GRC Engineering Club](https://www.grcengclub.com) curriculum. All code implementations, extensions, tests, ISMS templates, evidence collector, and crosswalks in this repository are original work.
- **Not legal or compliance advice**: the templates, crosswalks, and code examples are generic reference material. Review, adapt, and test everything before production use; nothing here replaces legal, audit, or compliance advice or implies certification.
- **No warranty**: provided as is, without warranty of accuracy, completeness, or currency.
- **Fonts and icons**: Geist and Geist Mono fonts under the SIL Open Font License 1.1 (`site/assets/design-system/fonts/OFL.txt`); icons from [Lucide](https://lucide.dev), ISC licence.
- **Standards and trademarks**: ISO/IEC 27001/27002 controls appear by number and short title only; CIS Benchmark entries appear by recommendation ID only; normative text is not reproduced. ISO, AICPA (SOC 2), PCI DSS, CIS, BSI, NIST, and other named frameworks belong to their respective owners and are referenced or described in our own words.
