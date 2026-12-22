# Organizational Chart

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-7FCEA78D

This record documents ISMS roles, responsibilities, and reporting relationships within the organization as required by ISO 27001:2022 Clause 5.3.

## Framework mapping

- ISO 27001: 5.3, 6.1.1
- ISO 27002: 5.2, 5.4
- SOC 2: CC1.3, CC1.5

## Template

### Purpose

This record documents ISMS roles, responsibilities, and reporting relationships within the organization as required by ISO 27001:2022 Clause 5.3. It ensures that accountability for information security is clearly assigned, communicated, and maintained.

### Scope

This register covers all formally appointed ISMS roles within the organization, including Top Management responsibilities, operational security roles, and committee memberships. It applies across all departments within the ISMS boundary as defined in [Scope of the ISMS](scope-of-the-isms.md).

### Ownership and Responsibilities

The Record Owner is the ISMS Manager. The Chief Information Security Officer (CISO) approves this record. The ISMS Manager is accountable for completeness, accuracy, access control, and review. Assigned contributors shall create or update entries promptly and retain supporting evidence.

### ISMS Roles and Responsibilities Register

| Role | Key Responsibilities | Appointed To | Authorised Substitute | Appointment Date | Review Date |
|---|---|---|---|---|---|
| [EXAMPLE] CEO — ISMS Steering Committee Chair | Approve Information Security Policy; ensure resources; chair ISMS Steering Committee; sign Critical risk acceptances jointly with CFO and Risk Owner | [Name and title] | [Name and title] | [Date] | Annual |
| [EXAMPLE] CFO | Co-sign Critical risk acceptances; approve Information Security Policy through the ISMS Steering Committee | [Name and title] | [Name and title] | [Date] | Annual |
| [EXAMPLE] CISO | Ensure the ISMS conforms to ISO 27001:2022 requirements (Clause 5.3(a)); own the ISMS; approve ISMS process documents, including the ISMS scope; co-accept High risk with Risk Owner and Accountable Executive; report ISMS performance to Top Management; member of ISMS Steering Committee | [Name and title] | [Name and title] | [Date] | Annual |
| [EXAMPLE] ISMS Manager | Day-to-day ISMS operation; own and maintain ISMS process documentation; coordinate audit, risk, and objectives; prepare performance reports for CISO | [Name and title] | [Name and title] | [Date] | Annual |
| [EXAMPLE] IT Director | Member of ISMS Steering Committee; Risk Owner assignment for IT infrastructure risks is documented per the risk register | [Name and title] | [Name and title] | [Date] | Annual |
| [EXAMPLE] Data Protection Officer (DPO) | GDPR compliance oversight; advise on personal data risk decisions; liaison with supervisory authority — statutory appointment; reports directly to Top Management | [Name and title] | N/A — statutory; escalate to Top Management | [Date] | N/A |
| [EXAMPLE] Internal ISMS Auditor | Conduct internal audits per audit programme; report findings independently to CISO and Top Management | [Name and title] | [Name and title] | [Date] | Annual |
| [EXAMPLE] Incident Manager | Coordinate incident response; report to CISO | [Name and title] | [Name and title] | [Date] | Annual |
| [EXAMPLE] SOC Lead | Monitor security alerts; maintain security tooling; own threat intelligence, including the [Threat Intelligence](threat-intelligence.md) record and [Threat Intelligence Management](threat-intelligence-management.md) (the ISMS Manager operates them); report to CISO | [Name and title] | [Name and title] | [Date] | Annual |
| [EXAMPLE] Business Continuity Manager | Maintain BCP and DRP; coordinate continuity exercises; reports to COO | [Name and title] | [Name and title] | [Date] | Annual |

When a role is vacant, record Vacant and the date the vacancy arose, then notify the CISO immediately. The authorised substitute activates as soon as the primary is unavailable; no waiting period applies before activation.

### Reporting Lines

- The **CISO** reports to the **CEO** on ISMS performance and all significant security matters.
- The **ISMS Manager** reports to the **CISO** for all operational ISMS matters.
- The **Incident Manager** and **SOC Lead** report to the **CISO**.
- The **IT Director** reports to the **CEO** and sits on the ISMS Steering Committee. The IT Manager, IT Operations Manager, IT Asset Manager, and Change Manager report to the IT Director.
- The **COO** is C-level but is outside Top Management and reports to the **CEO**. The Business Continuity Manager and Facilities Manager report to the COO.
- The **HR Manager**, **Legal Counsel**, and **Commercial Director** report to the **CEO**.
- The **Customer Success Manager** reports to the **Commercial Director**.
- The **DPO** is appointed by Top Management and reports directly to **Top Management** for data protection matters. This reporting line is independent of the CISO.
- **Legal Counsel** holds the **Compliance Officer** appointment — a functional appointment with no management tier.
- The **Internal ISMS Auditor** reports findings directly to the CISO and Top Management to preserve auditor independence. Once a year, the Internal ISMS Auditor also sends an ISMS oversight summary directly to the Gesellschafterversammlung.

Top Management (Geschäftsführung) consists of the CEO and CFO. There is no Deputy CEO and no CTO role. There is no Aufsichtsrat or Beirat. The shareholders' Gesellschafterversammlung is the owners' organ. It holds no operational ISMS role. It oversees internal control. At least one managing director (the CEO or the CFO) is a shareholder. This oversight is therefore not independent of management.

### ISMS Committees

#### ISMS Steering Committee

| Attribute | Detail |
|---|---|
| Purpose | Strategic ISMS oversight; forum where Top Management takes ISMS decisions; minutes record Critical risk acceptance (score 17–25) by Top Management and the Risk Owner; receive High risk acceptance (score 10–16) for information; risk levels as given in [Risk Acceptance Criteria](risk-acceptance-criteria.md); serve as the ISO 27001:2022 Clause 9.3 management review forum — 2 of the 4 quarterly meetings together cover all required inputs |
| Members | CEO (Chair), CFO, CISO, IT Director |
| Invited by exception | Legal Counsel |
| Frequency | Quarterly minimum; ad hoc for material incidents or risk decisions |
| Quorum | CEO and 2 other members |
| Minutes retention | At least 6 years |

The COO and DPO are not standing members of the ISMS Steering Committee.

### Decision Authority

Risk acceptance follows the scale and signers in ISMS Roles and Terminology (score = Likelihood × Impact, each 1–5). CVSS sets vulnerability remediation deadlines only; it does not set risk levels or acceptance authority.

| Decision | Required Authority |
|---|---|
| Approve Information Security Policy | Top Management (CEO and CFO) |
| Approve ISMS scope | Per [Scope of the ISMS](scope-of-the-isms.md) |
| Approve ISMS process documents | CISO |
| Accept Critical risk (score 17–25) | Top Management and Risk Owner — recorded in ISMS Steering Committee minutes. Normally not accepted; maximum 90 days |
| Accept High risk (score 10–16) | Risk Owner, CISO, and Accountable Executive; Top Management and ISMS Steering Committee informed; maximum 6 months |
| Accept Medium risk (score 5–9) | Risk Owner and Business Function Head; CISO informed; maximum 12 months |
| Accept Low risk (score 1–4) | Risk Owner; CISO informed; maximum 24 months |

### Completion Instructions

- **Appointed To**: Record the full name and job title. Vacant roles are escalated immediately to the CISO.
- **Authorised Substitute**: Must be formally briefed. Activates immediately when the primary is unavailable.
- **Review Date**: Reviewed at least annually; quarterly ISMS Steering Committee meetings (2 of 4 covering all ISO 27001:2022 Clause 9.3 inputs) are not the sole review trigger. Personnel changes trigger an administrative update within 5 business days; this deadline does not delay substitute activation or access removal, which take effect immediately.

### Retention and Protection

Retain this register and all prior approved versions per the approved purpose-based schedule in [Documents and Records Policy](documents-and-records-policy.md); the 5-year baseline starts from the date of supersession — a longer legal, regulatory, or contractual requirement takes priority; retention of any version is only per a justified approved schedule or active hold; holds suspend disposal. Appointment letters are co-filed with HR records where relevant. Access is restricted to the ISMS Manager, CISO, and HR Manager. Protected fields (Appointed To, Authorised Substitute, Appointment Date, Evidence Reference) shall not be altered after approval without recording the correcting authority, date, reason, and prior value; corrections are approved by the CISO.

### Exceptions

Document omissions, overdue updates, and unavailable evidence. Assign an owner and target date. Escalate material exceptions to the ISMS Manager and CISO.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
