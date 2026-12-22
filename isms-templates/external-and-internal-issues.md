# External and Internal Issues

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-D1C81256

This register captures the internal and external context factors relevant to the ISMS of the organization, including whether climate-related or environmental conditions are relevant to information security and continuity outcomes.

## Framework mapping

- ISO 27001: 4.1, 4.2, 4.3
- NIS2: Article 20
- NIST RMF: Prepare
- NIST CSF: GV.PO-01, GV.RR-02
- SOC 2: CC3.1, CC3.4

## Template

### Purpose

This register captures the internal and external context factors relevant to the ISMS of the organization, including whether climate-related or environmental conditions are relevant to information security and continuity outcomes. It enables informed decisions about ISMS scope, objectives, and risk treatment priorities in accordance with ISO 27001:2022 Clause 4.1.

### Scope

This register covers the full ISMS scope of the organization and considers all relevant internal organisational factors as well as external influences from the legal, technological, market, and societal environment. It is reviewed at least annually and after any material change to the business environment.

This is an unfilled template. Rows marked [EXAMPLE] are examples. They do not establish facts about the organization. During instantiation, the ISMS Manager shall confirm the company conditions, issues, obligations, regulatory applicability, and review dates with evidence. The Compliance Officer confirms obligations and regulatory applicability through [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md). Replace or remove each [EXAMPLE] row. The Chief Information Security Officer (CISO) approves the register only after these confirmations.

### Ownership and Responsibilities

The ISMS Manager is the Record Owner of this register and authorises corrections. The CISO approves the register.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain issues register | ISMS Manager | CISO | Process Owners | Top Management |
| Identify new or changed issues | All staff | CISO | Legal Counsel, IT Manager | ISMS Manager |
| Annual review and update | ISMS Manager | CISO | Top Management | ISMS Steering Committee |
| Feed register into risk assessment | ISMS Manager | CISO | Risk Owners | Top Management |

### Issues Register — Internal and External Context
| Issue | Type | Category (PESTLE / SWOT) | Effect on Intended Outcomes | Impact (H/M/L) | Owner | Review Date |
|---|---|---|---|---|---|---|
| [EXAMPLE] NIS2 Directive — applicability to be confirmed on instantiation | External | Political / Legal (PESTLE) | If NIS2 applies: requirements on security measures, significant-incident reporting under the [Information Security Incident Response Procedure](information-security-incident-response-procedure.md), and management accountability | H | CISO | [YYYY-MM-DD] |
| [EXAMPLE] GDPR — ongoing compliance requirements | External | Legal (PESTLE) | Lawful processing of personal data. Notify the supervisory authority without undue delay and, where feasible, within 72 hours of awareness of a personal data breach, unless the breach is unlikely to result in a risk to the rights and freedoms of natural persons (GDPR Art. 33(1)). NIS2 significant-incident reporting is a separate duty with its own clock: see the [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) | H | Data Protection Officer (DPO) | [YYYY-MM-DD] |
| [EXAMPLE] Increasing ransomware threat across the sector | External | Technological (PESTLE) | Elevated risk of data loss and operational disruption; drives investment in backup and incident response | H | CISO | [YYYY-MM-DD] |
| [EXAMPLE] Shortage of qualified information security personnel | External | Social / Economic (PESTLE) | Difficulty attracting and retaining skilled staff; increases reliance on internal upskilling | M | HR Manager | [YYYY-MM-DD] |
| [EXAMPLE] Growing dependency on cloud services | Internal | Strength / Risk (SWOT) | Expanded attack surface and data sovereignty concerns; also enables scalability and resilience | M | IT Manager | [YYYY-MM-DD] |
| [EXAMPLE] Absence of formalised ISMS processes at baseline | Internal | Weakness (SWOT) | Inconsistent security practices across business units; primary driver of current ISMS implementation | H | CISO | [YYYY-MM-DD] |
| [EXAMPLE] Strategic organisational growth and M&A activity | Internal | Opportunity / Risk (SWOT) | New IT systems and personnel outside existing ISMS scope; integration risk | M | Top Management | [YYYY-MM-DD] |
| [EXAMPLE] Supply chain attacks and third-party compromise risk | External | Technological / Legal (PESTLE) | Risk from compromised software components or suppliers; drives third-party risk management programme | H | CISO | [YYYY-MM-DD] |
| [EXAMPLE] Climate-related and environmental continuity conditions | External | Environmental / Legal (PESTLE) | Extreme weather, utility stress, site access disruption, or supplier regional exposure may affect availability, resilience, and continuity planning | M | Business Continuity Manager | [YYYY-MM-DD] |
| [EXAMPLE] Stable economic environment in the operating region | External | Economic (PESTLE) | Adequate budget available for ISMS investment; no immediate cost-reduction pressures anticipated | L | Top Management | [YYYY-MM-DD] |
| [EXAMPLE] High staff turnover in the IT department | Internal | Weakness / Risk (SWOT) | Loss of security-relevant knowledge; elevated risk of access rights not being revoked promptly | M | HR Manager | [YYYY-MM-DD] |

The Impact (H/M/L) rating shows only the significance of an issue for the context review. Risks that result from an issue are assessed under the [Risk Assessment Criteria](risk-assessment-criteria.md). The rating does not set a risk level or the acceptance authority.

### Climate Change Decision

The ISMS Manager shall determine whether climate change is a relevant issue. Record the decision even when climate change is not relevant. Use the same fields as [Scope of the ISMS](scope-of-the-isms.md).

| Climate Change Relevant? | Evidence and Rationale | Effect on Scope / Dependencies | Decision Owner / Review Date |
|---|---|---|---|
| [Yes or no] | [Basis for the decision] | [Effect or reason for no change] | [Role and date] |

### Completion Instructions

Complete all applicable fields, use `N/A` with justification where a field does not apply, identify the preparer and reviewer, and record approval where required. For each review cycle, explicitly record whether climate-related or environmental conditions are relevant to ISMS scope, risk assessment, continuity planning, supplier exposure, or interested-party requirements. Record this decision in the Climate Change Decision table.

### Retention and Protection

Store the completed register in the approved ISMS repository with access appropriate to its classification. Attach each reviewed version to the ISMS Steering Committee minutes of the management review. Retain the current and superseded versions according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Apply legal holds before disposal.

### Corrections

Do not overwrite an approved entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the ISMS Manager.

### Exceptions

Issues that cannot be classified within the PESTLE/SWOT framework (e.g. novel emerging risks) are documented as free-form entries with rationale. The ISMS Manager enters each resulting risk in the risk assessment. The Risk Owner decides the risk treatment within 30 days under the [Risk Treatment Plan](risk-treatment-plan.md), and the CISO is informed. High-impact issues identified between scheduled review cycles must be reported to the CISO immediately and entered in this register without delay.

Changes in this register are a clause 9.3.2 b) input to the management review in the ISMS Steering Committee, as given in the [Management Review Procedure](management-review-procedure.md). The register feeds directly into the risk assessment (Cl. 6.1). The PESTLE/SWOT categorisation supports structured discussion at management review; issues may belong to more than one category where relevant.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
