# GRC Engineering Portfolio

[![Repository checks](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml/badge.svg)](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml)

**Would you sign off on encryption for the log bucket?** A.8.24 is marked `satisfied` in the sample assessment. The same control leads to two failures in a Terraform plan. Both results are correct.

I turn governance requirements into tests and use the evidence to decide which claims I can defend.

**Michael Huber** · ISMS and business continuity practitioner · [CGRC, SSCP and Security+](portfolio/index.md#certifications)

[Five-minute reviewer guide](REVIEWER-GUIDE.md) · [Engineering projects](engineering/README.md) · [Governance documents](portfolio/index.md)

## From risk to evidence

**Risk → Requirement → Implementation → Test → Evidence → Assessment → Limitation**

| Stage | A.8.24 · Use of cryptography |
|---|---|
| **Risk** | Sensitive details may appear in access logs. A review of the primary bucket alone would miss the bucket that receives those logs. |
| **Requirement** | The [cryptography control](isms-templates/cryptography-management-and-key-control.md) covers data at rest and in transit. For this project I require an explicit encryption configuration for each S3 bucket. |
| **Implementation** | [Terraform](engineering/compliance-pipeline/terraform/main.tf) configures both buckets. A [Rego rule](engineering/compliance-pipeline/policies/sc28_encryption_aws.rego) checks that each bucket has a matching encryption resource in the plan. |
| **Test** | Run the rule against the [passing plan](engineering/compliance-pipeline/plan.json) and a [deliberately broken copy](engineering/compliance-pipeline/evidence/plan-broken-sc28.json). |
| **Evidence** | The broken plan fails for both `log` and `primary`. The [passing A.8.24 finding](site/assets/learning-artifacts/applied-oscal/assessment-results-sample.json#L980-L1024) describes TLS certificates on a separate system. |
| **Assessment** | Reject the broken plan. Accept the certificate result only for the endpoints and observation time it describes. |
| **Limitation** | To sign off on stored logs, I would still need evidence from the deployed bucket and the objects in scope. |

[Run the plan checks and inspect the historical TLS finding](REVIEWER-GUIDE.md) with Conftest and Python 3. No cloud account is required.

## Three case studies

### 1. Cloud policy enforcement · A.8.24

The [AWS case study](engineering/compliance-pipeline/CASE-STUDY.md) shows how the rule catches missing configuration before deployment. The original environment was torn down the same day. The committed plans remain available for local testing.

**Watch the original 80-second walkthrough.** It shows an earlier version of the repository. The [current guide](REVIEWER-GUIDE.md) includes the commands and expected results.

https://github.com/user-attachments/assets/7517d5e8-0e68-4b43-87bf-a128e5ff7925

### 2. Operational assurance · A.8.24 and A.8.32

A certificate can pass today and cross the renewal threshold tomorrow. A change can reach `main` without evidence of independent approval. The [collector case study](evidence-collector/CASE-STUDY.md) shows how those decisions appear in NIST OSCAL 1.2.2 Assessment Results. The [collector](evidence-collector/README.md) checks 14 Annex A controls using Linux and GitHub evidence. The 90 collector tests use fixtures.

### 3. AI agent authorization · A.8.2

Can an analyst borrow a release agent's deployment rights? The [Model Context Protocol (MCP) case study](engineering/mcp-policy-gate/CASE-STUDY.md) compares authorization decisions with the calls a mock server actually received. Eight decisions produce one ticket read and one approved simulated release. The analyst's deployment request never reaches the tool.

[Run the local simulation](engineering/mcp-policy-gate/README.md#run-the-demo) with Python 3, Make and Open Policy Agent (OPA) 1.x.

## Where the requirements come from

The [Statement of Applicability](portfolio/soa.md) records the intended design for all 93 Annex A controls in ISO/IEC 27001:2022. The [ISMS library](portfolio/library.md) contains 205 templates, and [18 processes](portfolio/processes.md) describe who performs the work.

[Traceability records](traceability.json) connect each mapped requirement to an implementation, test, evidence identifier and coverage limit. Search for `ART-63572055` to see the two independent A.8.24 checks. [CI validates the mappings](tools/validate_templates.py).

The [offline NIST lookup](engineering/oscal-control-lookup/README.md) and [CIS Ubuntu crosswalk](portfolio/cis-crosswalk.md) identify related requirements. The [seven engineering labs](engineering/grc-labs/README.md) cover supporting techniques.

## Verify the repository

```bash
git clone https://github.com/michaelxhuber/grc-engineering-portfolio.git
cd grc-engineering-portfolio
./scripts/verify-all.sh
```

The [runner](scripts/verify-all.sh) lists each group that passed or was skipped. `OK` means every group passed. `PARTIAL` exits successfully when optional checks were skipped. A failed check stops the run with a nonzero exit. [GitHub Actions](.github/workflows/checks.yml) installs the required tools and validates the collector, published sample and MCP results against the pinned NIST schema.

<details>
<summary>Explore the offline site</summary>

The [site](site/index.html) and [templates](isms-templates/) are preserved at v1.1.0 (`e72855e`). From the repository root, run the following command and open <http://localhost:8000>.

```bash
python3 -m http.server 8000 --bind localhost --directory site
```

</details>

[Changelog](CHANGELOG.md) · [Plain-text index](llms.txt)

## Terms and credits

This independent personal project represents my own work and opinions. It carries no employer endorsement. The examples are provided without warranty and make no claim of certification or regulatory compliance. Seek appropriate legal and compliance advice before using them in production.

Content is licensed under [CC BY 4.0](LICENSE) with credit to Michael Huber. Code is licensed under [MIT](LICENSE-CODE). The [NIST data sources](engineering/oscal-control-lookup/README.md#data-provenance-and-licensing) include provenance, licences and SHA-256 digests.

The [GRC Engineering Club](https://www.grcengclub.com) provided the six-week AWS project structure and the [ITGC workbook](engineering/grc-labs/itgc-workbook/README.md) brief. I developed the implementations, tests and extensions. Standards are referenced by ID and short title. Trademarks belong to their owners.

The site uses Geist and Geist Mono under the [SIL Open Font License](site/assets/design-system/fonts/OFL.txt) and icons from [Lucide](https://lucide.dev).
