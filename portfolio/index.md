# Governance behind the engineering projects

I use the [Statement of Applicability](soa.md) to record which controls apply and why. The [processes](processes.md) identify who does the work. When I review a control, I use those documents to decide what to test and whose evidence to ask for.

**Michael Huber** · ISMS, business continuity and GRC practitioner

[Five-minute reviewer guide](../REVIEWER-GUIDE.md) · [Engineering projects](../engineering/README.md) · [Repository overview](../README.md)

## From a control to a decision

**Risk → Requirement → Implementation → Test → Evidence → Assessment → Limitation**

The [engineering projects](../engineering/README.md#how-the-three-reviews-work) apply these stages to cloud infrastructure, evidence collection and AI agent authorization. The [cryptography template](../isms-templates/cryptography-management-and-key-control.md) illustrates why a single control can lead to different tests. It covers both storage and transport.

| Decision | Evidence a reviewer can inspect | What remains open |
|---|---|---|
| Does the plan configure encryption for the primary and log buckets? | [AWS case study](../engineering/compliance-pipeline/CASE-STUDY.md) · Compare the passing plan with two SC-28 failures. | The encryption state of deployed resources and stored objects. |
| Did the listed TLS endpoints present trusted certificates with at least 14 days left? | [Collector case study](../evidence-collector/CASE-STUDY.md) · Compare the certificate lifetime with the observation's expiry. | The condition of those endpoints after collection. |

Search [traceability.json](../traceability.json) for `ART-63572055`. The evidence IDs are `compliance.sc28_aws` for the historical plan check and `A.8.24.tls-certificates` for the collector's partial assessment. A reviewer can follow each record to its implementation and test.

## Applying the same method to authority

The [Change Control Procedure](../isms-templates/change-control-procedure.md) raises a question about human approval (A.8.32). The [GitHub check](../evidence-collector/README.md#what-counts-as-evidence) can verify an approval on the final revision. Review quality still calls for judgment.

[AI Agent Governance](../isms-templates/ai-agent-governance-control.md) raises a related question about delegated authority (A.8.2). The [MCP case study](../engineering/mcp-policy-gate/CASE-STUDY.md) compares a denied request with the calls a mock tool received. That result applies to the simulated session.

## Read the ISMS

- The [artefact library](library.md) groups **205 templates** by document type, including **90 control templates**. It also includes policies, procedures and records. Each template lists related requirements, for example from ISO 27002, NIS2, NIST CSF, PCI DSS and SOC 2. A reference means that the topics are related. It does not show that a requirement is met.
- The [framework mappings as data](framework-mappings.md) hold the same references as JSON, with a lookup by framework ID.
- The [Statement of Applicability](soa.md) records decisions for **93 ISO/IEC 27001:2022 Annex A controls**. These entries describe the intended design. One template can address several controls, and one control can lead to several tests.
- The [example risk register](risk-register.md) shows with 16 invented risks how a risk leads to a treatment decision and to controls. The Statement of Applicability links each control back to its risks or to another reason.
- The [process for each control](controls.md) shows for all **93 controls** what a script checks, what it leaves open and which manual test covers the control.
- The [18 ISMS processes](processes.md) describe owners, inputs, steps and outputs.
- The [`adapt-isms-template` agent skill](../.agents/skills/adapt-isms-template/SKILL.md) tailors these templates to an organization's roles, governance, jurisdiction and scope, or reviews adapted documents against the originals with `check_adapted.py`.

## Certifications

- [Certified in Governance, Risk and Compliance (CGRC)](https://www.credly.com/badges/f15e484f-9d3a-45eb-880b-3c1e0548a5a3) · ISC2 · April 2026 to April 2029
- [Systems Security Certified Practitioner (SSCP)](https://www.credly.com/badges/cfa865a3-2b2d-4155-931f-9557fd150265) · ISC2 · June 2025 to June 2028
- [CompTIA Security+](https://www.credly.com/badges/49fbce64-be52-4342-b7bf-069401063876/public_url) · CompTIA · May 2025 to May 2028

## Terms and credits

This personal project represents my own work and opinions. It carries no employer endorsement. The examples come without warranty or any claim of certification or regulatory compliance. Get legal and compliance advice before you use them in production. Standards are referenced by ID and short title. Trademarks belong to their owners.

The [GRC Engineering Club](https://www.grcengclub.com) provided the six-week AWS project structure. I developed the implementations, tests and extensions. The [NIST data sources](../engineering/oscal-control-lookup/README.md#data-provenance-and-licensing) include provenance, licences and SHA-256 digests.

[CC BY 4.0](../LICENSE) · Code under [MIT](../LICENSE-CODE) · Michael Huber
