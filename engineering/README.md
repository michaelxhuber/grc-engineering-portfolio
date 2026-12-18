# GRC Engineering Projects

Runnable codebases that accompany the [ISMS template library](../portfolio/library.md), the [CIS crosswalk](../portfolio/cis-crosswalk.md), and the [evidence collector](../evidence-collector/README.md).

| Folder | What it covers | Entry point |
|---|---|---|
| [`compliance-pipeline/`](compliance-pipeline/README.md) | Six-week AWS compliance-as-code pipeline (from the GRC Engineering Club challenge): Terraform implements NIST 800-53 controls (`SC-28`, `AC-3`, `CM-6`, `AU-3`), Rego/OPA and Conftest enforce them in a fail-closed CI gate (`ci/grc-gate.yml`), keyless Cosign signs evidence bundles, CloudTrail/Security Hub capture findings, and OSCAL models the controls | [Case study](compliance-pipeline/CASE-STUDY.md) |
| [`grc-labs/`](grc-labs/README.md) | Seven runnable projects: ITGC testing workbook (CIS and Lynis parsers, BSI C5:2026/DSGVO/ISO mappings, optional KaitoSec REST API push), 12-week Python GRC automation toolkit, 12-check IAM audit, compliance reporter, GitLab CI gate, assurance dashboard, and OPA AI-agent policy | [Labs overview](grc-labs/README.md) |
| [`oscal-control-lookup/`](oscal-control-lookup/README.md) | Offline Python CLI querying the official NIST SP 800-53 Rev 5.2.0 OSCAL catalog (586 KB `.json.gz`) and NIST OLIR crosswalks across 11 frameworks in under 100 ms, with mutation-proof tests | [Lookup CLI docs](oscal-control-lookup/README.md) |

All AWS account IDs in fixtures use AWS documentation examples (`111122223333`, `123456789012`, or `444455556666`). No credentials, Terraform state, private emails, tailnet hostnames, or machine-local paths are committed.
