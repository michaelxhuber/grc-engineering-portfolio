# Governance behind the engineering projects

I design information security management systems around decisions people need to make. Who can authorize a change? Which configuration should a reviewer reject? When should an operator collect fresh evidence?

**Michael Huber** · ISMS, business continuity and GRC practitioner

[Five-minute reviewer guide](../REVIEWER-GUIDE.md) · [Engineering projects](../engineering/README.md) · [Repository overview](../README.md)

## Follow a requirement into a test

| Governance document | Decision to check | Evidence a reviewer can inspect |
|---|---|---|
| [AI Agent Governance](../isms-templates/ai-agent-governance-control.md) · A.8.2 | Can an analyst use a release agent's broader permissions? | [MCP case study](../engineering/mcp-policy-gate/CASE-STUDY.md) · Compare the proxy audit with the calls received by the mock. |
| [Cryptography Management and Key Control](../isms-templates/cryptography-management-and-key-control.md) · A.8.24 | Does the proposed S3 configuration cover both buckets? | [Historical AWS case study](../engineering/compliance-pipeline/CASE-STUDY.md) · Compare accepted and rejected Terraform plans. |
| [Cryptography Management and Key Control](../isms-templates/cryptography-management-and-key-control.md) · A.8.24 | Can every listed TLS endpoint present a trusted certificate with 14 days left? | [Collector case study](../evidence-collector/CASE-STUDY.md) · Inspect the expiry threshold and observation age. |
| [Change Control Procedure](../isms-templates/change-control-procedure.md) · A.8.32 | Did an independent reviewer approve the revision that was merged? | [Approval checks](../evidence-collector/README.md#what-counts-as-evidence) · Distinguish missing approval evidence from an unmatched commit. |

Each template has an artefact ID. Search [traceability.json](../traceability.json) for `ART-AF60662E` to see how the agent governance document maps to policy tests and the local runtime simulation. The coverage field describes the scope of each check.

## Read the ISMS

- The [artefact library](library.md) groups **205 templates** by document type, including **90 control templates**. It also includes policies, procedures and records.
- The [Statement of Applicability](soa.md) records decisions for **93 ISO/IEC 27001:2022 Annex A controls**. These entries describe the intended design. One template can address several controls, and one control can lead to several tests.
- The [18 ISMS processes](processes.md) describe owners, inputs, steps and outputs.
- The [CIS Ubuntu 26.04 L1 crosswalk](cis-crosswalk.md) relates 274 recommendation IDs to six frameworks. Use it to find relevant requirements. Assess implementation separately.

## Certifications

- [Certified in Governance, Risk and Compliance (CGRC)](https://www.credly.com/badges/f15e484f-9d3a-45eb-880b-3c1e0548a5a3) · ISC2 · April 2026 to April 2029
- [Systems Security Certified Practitioner (SSCP)](https://www.credly.com/badges/cfa865a3-2b2d-4155-931f-9557fd150265) · ISC2 · June 2025 to June 2028
- [CompTIA Security+](https://www.credly.com/badges/49fbce64-be52-4342-b7bf-069401063876/public_url) · CompTIA · May 2025 to May 2028

[CC BY 4.0](../LICENSE) · Code under [MIT](../LICENSE-CODE) · Michael Huber
