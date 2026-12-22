# Threat Intelligence

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-815956EC

This record captures the organization's threat intelligence sources, landscape assessment, threat-to-control mappings, and intelligence action log.

## Framework mapping

- ISO 27002: 5.7
- ISO 27001: 6.1.2, 9.1
- NIST CSF: ID.RA-03
- NIST RMF: Monitor
- SOC 2: CC3.2, CC3.4

## Template

### Record Purpose

This record captures the organization's threat intelligence sources, landscape assessment, threat-to-control mappings, and intelligence action log. It is the primary evidence record for [Threat Intelligence Management](threat-intelligence-management.md) and supports [Engagement with Special Interest Groups](engagement-with-special-interest-groups.md).

Record Owner: SOC Lead, who is accountable for this record and for [Threat Intelligence Management](threat-intelligence-management.md). Operator: ISMS Manager, who maintains the record and routes intelligence into the risk assessment. Approver: Chief Information Security Officer (CISO).

Source intelligence is not verified fact about the organization. All assessments distinguish source-reported information from the organization's own determination. Claims are attributed to their source. Source confidence is a separate assessment from TLP; TLP governs sharing restrictions only. The TLP label on each intelligence item is set by the originator per item, not inferred from the source subscription or feed type. When a TLP label is absent or unclear on a received item, no TLP label is assigned or inferred: the source restriction is recorded as unknown; the most restrictive handling warranted is applied; sharing is restricted to known named recipients only; and clarification is sought from the originator before any redistribution.

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain intelligence sources and register | ISMS Manager | SOC Lead | IT Director; Risk Owners | CISO; Top Management |
| Assess threat relevance to the organization | ISMS Manager | SOC Lead | Asset Owners; Control Owners | Risk Owners |
| Route actionable intelligence, including into the risk assessment | ISMS Manager | SOC Lead | Incident Manager | Risk Owners; Control Owners |
| Annual source value review | ISMS Manager | SOC Lead | — | CISO |

### Intelligence Sources

Source confidence ratings: **High** — trusted, corroborated, consistent track record. **Medium** — credible but limited corroboration. **Low** — unverified, single-source, or speculative.

TLP 2.0 (FIRST): CLEAR — no restriction, copyright applies. GREEN — security community, not public. AMBER — organisation and clients where needed to protect themselves. AMBER+STRICT — organisation only. RED — named recipients only.

The TLP column in this table records an illustrative observed per-item label from this source — it is not a source default or assumed handling for unlabelled items. Actual TLP is always the originator's per-item label. When no per-item originator label is present, no TLP label shall be assigned or inferred: record the source restriction as unknown, apply the most restrictive handling warranted, restrict sharing to known named recipients only, and seek clarification from the originator before any redistribution, per [Information from Special Interest Groups](information-from-special-interest-groups.md) TLP 2.0 Handling Rules. AMBER+STRICT applies only when explicitly labelled per item by the originator — it shall not be assumed. Source confidence (default) is an illustrative starting point; confidence shall be assessed per item based on corroboration, track record, and context.

| Source ID | Source name | Source type | Illustrative observed TLP (per-item originator label — not a source default) | The organization representative | Membership / subscription | Source confidence (default) | Review date |
|---|---|---|---|---|---|---|---|
| SRC-01 [EXAMPLE] | Example ISAC [EXAMPLE] | Sector ISAC | AMBER [EXAMPLE — illustrative; actual per item] | SOC Lead [EXAMPLE] | Member [EXAMPLE] | High [EXAMPLE — assess per item] | [EXAMPLE] |
| SRC-02 [EXAMPLE] | Example Vendor Advisory Feed [EXAMPLE] | Vendor advisory | CLEAR [EXAMPLE — illustrative; actual per item] | IT Director [EXAMPLE] | Contracted [EXAMPLE] | Medium [EXAMPLE — assess per item] | [EXAMPLE] |
| SRC-03 [EXAMPLE] | Example Gov CERT [EXAMPLE] | National CERT | AMBER [EXAMPLE — illustrative; AMBER+STRICT only when explicitly labeled per item by originator] | SOC Lead [EXAMPLE] | Subscriber [EXAMPLE] | High [EXAMPLE — assess per item] | [EXAMPLE] |

### Threat Landscape Assessment

Remediation deadlines per [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md): Critical ≤24 h, High ≤72 h, Medium ≤30 d, Low ≤90 d from discovery. The discovery clock never resets on triage, reassignment, failed deployment, or reopening. Active exploitation or CISA KEV listing: 24 h maximum, regardless of CVSS.

Risk bands: Low 1–4; Medium 5–9; High 10–16; Critical 17–25.

CVSS score reflects vendor-assessed vulnerability severity and is distinct from the organization's Likelihood × Impact risk assessment. A high CVSS does not automatically produce a high risk band. The risk band in this record is based on the organization's contextual assessment. Where a threat cannot be remediated within the required deadline, any permitted treatment exception shall be routed through [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md), which governs the required safeguards, concurrence requirements, and caps. Where risk acceptance is permitted under that procedure, it requires the signatories defined in [Risk Acceptance Criteria](risk-acceptance-criteria.md). Risk acceptance does not suspend the remediation deadline; it documents that the risk is owned pending a future remediation target date. Exception handling details and caps are owned by [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md) and are not duplicated here.

| Threat ID | Threat | Level | Source | Source-reported likelihood | Source confidence | The organization relevance assessment | Likelihood × Impact | Inherent score | Band | Controls | Residual L × I | Residual score | Residual band | Last reviewed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TI-01 [EXAMPLE] | Ransomware targeting manufacturing sector [EXAMPLE] | Strategic | SRC-01 [EXAMPLE] | High (source-reported) | High | Confirmed relevant: The organization operates OT-adjacent systems [EXAMPLE] | 4×5 | 20 | Critical | Endpoint protection, network segmentation, backup and recovery [EXAMPLE] | 2×5 | 10 | High | [EXAMPLE] |
| TI-02 [EXAMPLE] | Credential stuffing via exposed API endpoints [EXAMPLE] | Tactical | SRC-02 [EXAMPLE] | Medium (source-reported) | Medium | Assessed relevant: public-facing API present [EXAMPLE] | 3×4 | 12 | High | MFA, API rate limiting, WAF [EXAMPLE] | 2×4 | 8 | Medium | [EXAMPLE] |
| TI-03 [EXAMPLE] | Supply-chain compromise via build tooling [EXAMPLE] | Operational | SRC-03 [EXAMPLE] | Medium (source-reported) | High | Under assessment: CI/CD pipeline review in progress [EXAMPLE] | 3×5 | 15 | High | SBOM controls, pipeline access control, integrity verification [EXAMPLE] | 2×4 | 8 | Medium | [EXAMPLE] |

Arithmetic check: 4×5=20 (Critical); residual 2×5=10 (High). 3×4=12 (High); residual 2×4=8 (Medium). 3×5=15 (High); residual 2×4=8 (Medium). All residual scores are numeric; no non-canonical bands are used.

### Intelligence Action Log

| Action ID | Source timestamp | Discovery timestamp | Computed deadline (from discovery) | Source | TLP (per-item originator label) | Intelligence summary | Source confidence (per item) | Action type | Assigned to | Due | Vuln deadline | Validation result | Verified by | Outcome / evidence | IOC expiry / withdrawal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACT-2026-001 [EXAMPLE] | [EXAMPLE] | [EXAMPLE] | T+24 h [EXAMPLE] | SRC-03 [EXAMPLE] | AMBER+STRICT [EXAMPLE — per-item originator label] | Active exploitation of CVE-XXXX-YYYY reported in sector [EXAMPLE] | High [EXAMPLE — per-item assessment] | Immediate — 24 h per TVM Procedure | IT Director [EXAMPLE] | T+24 h [EXAMPLE] | T+24 h [EXAMPLE] | Patch confirmed applied; effectiveness independently verified [EXAMPLE] | [Verifier name] [EXAMPLE] | Patch applied and verified [EXAMPLE] | N/A — no IOC [EXAMPLE] |
| ACT-2026-002 [EXAMPLE] | [EXAMPLE] | [EXAMPLE] | T+3 d [EXAMPLE] | SRC-01 [EXAMPLE] | AMBER [EXAMPLE — per-item originator label] | Emerging phishing campaign targeting sector finance teams [EXAMPLE] | High [EXAMPLE — per-item assessment] | Awareness alert + detection rule update | SOC Lead [EXAMPLE] | T+3 d [EXAMPLE] | N/A | Alert confirmed sent; detection rule active — effectiveness to be assessed at next review, not assumed from deployment [EXAMPLE] | [Verifier name] [EXAMPLE] | Alert sent; detection rule deployed [EXAMPLE] | [IOC hash/indicator: expiry date or "withdrawn: date"] [EXAMPLE] |

### Annual Source Value Assessment

Source review cadence: full source value review at least annually; threat landscape assessment updated at least quarterly; immediate reassessment on any material change in the threat environment or source reliability. Source confidence ratings shall be updated in the Intelligence Sources table when a review changes the assessment.

Completed actions are verified closed with evidence — not merely resolved in a tracking system. Action closure requires evidence that the action was executed and, where applicable, that the action was effective. Deployment alone does not confirm effectiveness.

| Source ID | Assessment period | Value delivered | Actions generated | Actions verified closed | Renewal decision | Decision owner |
|---|---|---|---|---|---|---|
| SRC-01 [EXAMPLE] | [EXAMPLE] | High — 3 actionable advisories [EXAMPLE] | 3 | 3 [EXAMPLE — each confirmed with closure evidence] | Renew [EXAMPLE] | SOC Lead [EXAMPLE] |

### Record Administration

#### Review and Update

This record shall be reviewed at least annually by the SOC Lead and updated immediately on any of the following events: new intelligence source added or removed; threat landscape assessment revised; actionable intelligence received; action closed or overdue; source value review completed; material change in the organization's sector, technology, or threat environment.

#### Retention

| Purpose | Retention period | Basis |
|---|---|---|
| Intelligence action log | Internal baseline: 3 years from action closure, subject to the approved retention schedule per [Documents and Records Policy](documents-and-records-policy.md) — record approved period, start trigger, and basis on instantiation | Audit trail; incident investigation |
| Threat landscape assessments | Internal baseline: 3 years from assessment date, subject to the approved retention schedule per [Documents and Records Policy](documents-and-records-policy.md) — record approved period, start trigger, and basis on instantiation | Risk audit; certification evidence |
| Source value assessments | Internal baseline: 3 years from assessment date, subject to the approved retention schedule per [Documents and Records Policy](documents-and-records-policy.md) — record approved period, start trigger, and basis on instantiation | Sourcing and procurement governance |
| IOC records | Until IOC expiry or confirmed withdrawal; post-expiry period per approved retention schedule — record period and basis on instantiation per [Documents and Records Policy](documents-and-records-policy.md) | Incident investigation; forensic use |

Legal hold, investigation, litigation, or regulatory request suspends all routine disposal until the hold is lifted in writing.

On instantiation, the owner shall record the approved retention period, start trigger, and approval basis for each row. Entries left with no approved period shall not be accepted on instantiation.

#### Access and Custody

Access is restricted to personnel with an intelligence, security operations, or risk role. TLP handling restrictions apply to each item per the originator's label; this record or its contents shall not be shared beyond the permitted audience for each TLP level. The SOC Lead is the evidence custodian. Entries shall not be silently overwritten. Corrections shall be traceable: record the original value, reason for change, and the identity and date of the person making the change.

#### Disposal

Disposal after retention expiry requires SOC Lead authorisation and shall be recorded. Disposal method shall be appropriate to the classification and any TLP restrictions of the record. Records under active legal hold or active IOC validity period are not eligible for disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
