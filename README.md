# GRC Engineering Portfolio

[![Repository checks](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml/badge.svg)](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml)

I turn governance requirements into executable controls, test how they fail, and produce evidence a reviewer can check independently.

**Michael Huber** · ISMS and business continuity practitioner · [CGRC, SSCP and Security+](portfolio/index.md#certifications)

[Five-minute reviewer guide](REVIEWER-GUIDE.md) · [Engineering projects](engineering/README.md) · [Governance documents](portfolio/index.md)

## 1. Can an analyst deploy through a more powerful agent?

A release agent can deploy software. The analyst directing it can only read tickets and propose changes. Under [AI Agent Governance](isms-templates/ai-agent-governance-control.md), even a manager's approval cannot extend the analyst's authority.

The [Model Context Protocol (MCP) proxy](engineering/mcp-policy-gate/proxy/server.py) checks both identities and requires a single-use approval for a release. [Clone the repository](#verify-the-repository), then run the simulation from its root with Python 3, Make and Open Policy Agent (OPA) 1.x. It takes under a minute and needs no accounts or API keys.

```bash
make -C engineering/mcp-policy-gate demo
```

**Eight decisions. Two authorized mock tool calls. Zero unauthorized dispatches.** The mock records the analyst's ticket read and the release engineer's approved deployment to staging. Changing the target or replaying the approval produces no additional call.

The [runtime test](engineering/mcp-policy-gate/tests/test_demo.py) compares the proxy's audit log with the mock's independent record. The NIST OSCAL 1.2.2 finding covers this simulation only.

[Read the MCP case study](engineering/mcp-policy-gate/CASE-STUDY.md) · [Run the demo](engineering/mcp-policy-gate/README.md)

## 2. Does the proposed cloud configuration encrypt both buckets?

The [cryptography control](isms-templates/cryptography-management-and-key-control.md) (A.8.24) applies to data at rest. In this 80-second walkthrough, a Rego policy catches an S3 bucket that lacks a matching encryption configuration.

https://github.com/user-attachments/assets/7517d5e8-0e68-4b43-87bf-a128e5ff7925

The AWS resources were torn down the same day. You can compare the committed plans locally. Signature verification requires the original external evidence bundle.

[Read the AWS case study](engineering/compliance-pipeline/CASE-STUDY.md) · [Run the plan checks](engineering/compliance-pipeline/README.md#run-the-checks)

## 3. Is the operating evidence still valid?

A.8.24 also applies to data in transit. Does each served TLS certificate verify and have at least 14 days left? The [evidence collector](evidence-collector/README.md) checks 14 Annex A controls using Linux and GitHub evidence. The 90 collector tests include missing evidence, expired observations and changes merged without verified approval.

[Read the collector case study](evidence-collector/CASE-STUDY.md) · [Inspect the OSCAL tests](evidence-collector/test_oscal.py)

## How the controls fit together

The three examples assess separate systems. Each starts with a requirement in the information security management system (ISMS). [Traceability records](traceability.json) connect each mapped check to its template, test, evidence identifier and coverage limit. [CI validates the mappings](tools/validate_templates.py).

```text
ISO/IEC 27001:2022 control objectives
└── ISMS templates and traceability.json
    ├── Agent authority    → MCP proxy        → audit and dispatch logs
    ├── Cloud encryption   → Terraform plan   → policy decisions
    └── Operating controls → Linux and GitHub → evidence register
```

- The [library](portfolio/library.md) contains 205 templates. The [Statement of Applicability](portfolio/soa.md) covers 93 Annex A controls, and [18 processes](portfolio/processes.md) describe who performs the work.
- The [offline NIST lookup](engineering/oscal-control-lookup/README.md) reaches six target frameworks. The [CIS Ubuntu crosswalk](portfolio/cis-crosswalk.md) relates 274 recommendation IDs to other frameworks. A mapping alone cannot establish that a requirement is satisfied.
- The [seven engineering labs](engineering/grc-labs/README.md) cover supporting techniques, including the agent authorization policy reused by the proxy.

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
