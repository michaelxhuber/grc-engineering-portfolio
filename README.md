# GRC Engineering Portfolio

[![Repository checks](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml/badge.svg)](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml)

When I check whether S3 access logs are encrypted, I start by looking at [where the logs go](engineering/compliance-pipeline/terraform/main.tf#L101-L107). In this Terraform project, `primary` sends its logs to a second bucket, `log`. If I stop at `primary`, I miss the files I came to check.

I wrote a [Rego rule](engineering/compliance-pipeline/policies/sc28_encryption_aws.rego) that checks both buckets in the Terraform plan. The [five-minute reviewer guide](REVIEWER-GUIDE.md) shows how I test that rule and what I still need to see before I can sign off on encryption at rest.

**Michael Huber** · ISMS and business continuity practitioner · [CGRC, SSCP and Security+](portfolio/index.md#certifications)

[Engineering projects](engineering/README.md) · [Governance documents](portfolio/index.md) · [Verify the repository](#verify-the-repository)

## S3 encryption and [A.8.24, Use of cryptography](isms-templates/cryptography-management-and-key-control.md)

| Stage | What I check |
|---|---|
| **Risk** | Access logs can contain sensitive details. The bucket that receives them needs its own review. |
| **Requirement** | For this project, I require an explicit encryption configuration for each S3 bucket in the Terraform root module. |
| **Implementation** | In [Terraform](engineering/compliance-pipeline/terraform/main.tf#L32-L58), one encryption configuration points to `primary` and the other to `log`. The rule checks those references. |
| **Test** | I run Conftest on the [saved plan](engineering/compliance-pipeline/plan.json) and on a [copy with both encryption configurations removed](engineering/compliance-pipeline/evidence/plan-broken-sc28.json). |
| **Evidence** | Both buckets pass in the original plan. On the copy, Conftest flags both `aws_s3_bucket.log` and `aws_s3_bucket.primary`. |
| **Assessment** | I'd send the second plan back and ask for an encryption configuration for each bucket. |
| **Limitation** | To verify encryption at rest, I'd check the deployed bucket settings and the encryption metadata on the stored log files. |

The [December assessment](site/assets/learning-artifacts/applied-oscal/assessment-results-sample.json#L980-L1021) records a pass under A.8.24 for a different system. It tells me the first HTTPS certificate due to expire had 64 days left. I'd use that to plan a renewal. It doesn't tell me how S3 stored the logs.

## Three case studies

### 1. S3 encryption before deployment · A.8.24

I took the [AWS environment](engineering/compliance-pipeline/CASE-STUDY.md) down the day I built it. You can still [run both plan checks](REVIEWER-GUIDE.md#4-test) locally with Conftest, without an AWS account.

The original 80-second walkthrough below shows an earlier version of the repository.

https://github.com/user-attachments/assets/7517d5e8-0e68-4b43-87bf-a128e5ff7925

### 2. Certificate expiry and change approval · A.8.24 and A.8.32

In the [collector case study](evidence-collector/CASE-STUDY.md), I shorten a certificate's lifetime by one second to test the 14-day renewal threshold. For change approval, I check whether someone other than the author approved the final revision of a pull request before it merged.

The [collector](evidence-collector/README.md) uses Linux and GitHub data to check 14 Annex A controls and writes NIST OSCAL 1.2.2 Assessment Results. The 90 collector tests run offline with sample data.

### 3. Deployment rights for AI agents · A.8.2

In the [Model Context Protocol (MCP) demo](engineering/mcp-policy-gate/CASE-STUDY.md), an analyst asks an agent to deploy a release. The proxy blocks the request because the analyst lacks deployment rights. To verify that, I check the mock server's log. It shows only the analyst's ticket read and the release engineer's approved deployment.

[Run the local simulation](engineering/mcp-policy-gate/README.md#run-the-demo) with Python 3, Make and Open Policy Agent (OPA) 1.x.

## Where the requirements come from

The [Statement of Applicability](portfolio/soa.md) records the intended design for all 93 Annex A controls in ISO/IEC 27001:2022. The [ISMS library](portfolio/library.md) contains 205 templates, and [18 processes](portfolio/processes.md) describe who performs the work.

[Traceability records](traceability.json) connect each mapped requirement to an implementation, test, evidence identifier and coverage limit. Search for `ART-63572055` to see the two independent A.8.24 checks. [CI validates the mappings](tools/validate_templates.py).

The [offline NIST lookup](engineering/oscal-control-lookup/README.md) and [CIS Ubuntu crosswalk](portfolio/cis-crosswalk.md) identify related requirements. The [seven engineering labs](engineering/grc-labs/README.md) include an IAM audit and an IT general controls workbook.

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
