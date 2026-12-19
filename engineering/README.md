# GRC Engineering Projects

Runnable codebases that accompany the [ISMS template library](../portfolio/library.md), the [CIS crosswalk](../portfolio/cis-crosswalk.md), and the [evidence collector](../evidence-collector/README.md).

| Folder | What it covers | Entry point |
|---|---|---|
| [`mcp-policy-gate/`](mcp-policy-gate/README.md) | A local stdio proxy filters tools and checks signed approvals. Run `make -C engineering/mcp-policy-gate demo` from the repository root to compare eight decisions with two mock calls and generate OSCAL 1.2.2 Assessment Results. | [Case study](mcp-policy-gate/CASE-STUDY.md) |
| [`compliance-pipeline/`](compliance-pipeline/README.md) | Historical AWS demonstration with same-day teardown. Terraform implements four NIST SP 800-53 controls. CI runs nine OPA tests and three Conftest gates against committed plans. The signed bundle was an external artifact. | [Case study](compliance-pipeline/CASE-STUDY.md) |
| [`grc-labs/`](grc-labs/README.md) | Seven runnable projects: ITGC testing workbook (CIS and Lynis parsers, BSI C5:2026/DSGVO/ISO mappings, optional KaitoSec REST API push), 12-week Python GRC automation toolkit, 12-check IAM audit, compliance reporter, GitLab CI gate, assurance dashboard, and OPA AI-agent policy | [Labs overview](grc-labs/README.md) |
| [`oscal-control-lookup/`](oscal-control-lookup/README.md) | Offline NIST SP 800-53 Rev 5.2.0 lookup with reference-only OLIR mappings to six target frameworks. The `AC-2 --crosswalk --json` test requires a runtime of `<1500 ms`. | [Lookup CLI docs](oscal-control-lookup/README.md) |

AWS fixtures use example account IDs. Run `./scripts/verify-all.sh` from the repository root to check the projects locally.
