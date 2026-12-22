# Legal, Statutory and Regulatory Requirements

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-C9164B93

This register records the legal, statutory, regulatory, and contractual requirements that are relevant to the ISMS of the organization.

## Framework mapping

- ISO 27001: 4.2
- ISO 27002: 5.31, 5.36
- NIS2: Article 20
- NIST CSF: GV.OC-03
- SOC 2: CC2.3, CC3.1

## Template

### Purpose

This register records the legal, statutory, regulatory, and contractual requirements that are relevant to the ISMS of the organization. For each requirement, it records the applicability decision, the owner, the implementing controls, and the compliance status. The [Compliance Management Policy](compliance-management-policy.md) sets the requirements. [Legal Compliance Verification](legal-compliance-verification.md) is the implementing control. This register supports ISO/IEC 27001:2022 clause 4.2 and ISO/IEC 27002:2022 5.31.

### Scope

This register covers the full ISMS scope of the organization in all jurisdictions where the organization operates. It also covers the requirements that apply to business continuity, as the [Business Continuity Policy](business-continuity-policy.md) requires.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) and the Data Protection Officer (DPO) are the canonical role abbreviations in this record. ISMS Roles and Terminology defines the roles. Legal Counsel holds the Compliance Officer appointment.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain the register | Compliance Officer | CISO | ISMS Manager; DPO | None |
| Monitor changes to laws, regulations, and contracts | Compliance Officer | CISO | Legal Counsel; DPO | ISMS Manager |
| Decide applicability and assign the requirement owner | Compliance Officer | CISO | ISMS Manager; DPO; affected Process Owners | Affected Control Owners |
| Change controls after a legal change | ISMS Manager | CISO | Compliance Officer; IT Manager; affected Control Owners | Top Management |

The requirement owner of each entry confirms its compliance status with evidence. The CISO approves the register. Legal signing authority for contracts is separate from the approval of this register.

### Legal Register

The rows below are examples. They are not company facts and they are not legal advice. Before approval, Legal Counsel validates each jurisdiction, applicability decision, obligation, status, and date. Do not record a status as Compliant without an evidence reference.

| Req. ID | Requirement | Jurisdiction | Source | Articles / Sections | Applicability Decision and Rationale | Requirement Owner | Advisers | Implementing Controls | Compliance Status and Evidence | Last Review | Next Review |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] LEG-01 | General Data Protection Regulation (GDPR) | EU / EEA | Regulation (EU) 2016/679 | Art. 5, 6, 13, 17, 25, 28, 30, 32, 33, 34 | {Applicable / Not applicable}: The organization processes personal data of data subjects in the EU / EEA. Decision {date}. | Compliance Officer | DPO | {Control references} | Not yet assessed | {Date} | {Date} |
| [EXAMPLE] LEG-02 | NIS2 Directive (national transposition law) | EU / national | Directive (EU) 2022/2555 and the national transposition law | Art. 20, 21, 23, 24 | To be assessed: depends on the sector, size, and services of the organization, and on the national law. Record the entity classification decision. | CISO | Legal Counsel | {Control references} | Not yet assessed | {Date} | {Date} |
| [EXAMPLE] LEG-03 | ePrivacy rules (national implementation) | EU / national | Directive 2002/58/EC and national law | Art. 5, 6, 13 | {Applicable / Not applicable}: websites with cookies and electronic communications. Decision {date}. | Commercial Director | DPO | {Control references} | Not yet assessed | {Date} | {Date} |
| [EXAMPLE] LEG-04 | National data protection act | National | National law that supplements the GDPR | {Sections} | {Applicable / Not applicable}: supplements the GDPR, including employee data processing. Decision {date}. | Compliance Officer | DPO | {Control references} | Not yet assessed | {Date} | {Date} |
| [EXAMPLE] LEG-05 | Employment law: employee data and monitoring | National | National employment law | {Sections} | {Applicable / Not applicable}: processing of employee personal data and workplace monitoring. Decision {date}. | HR Manager | Legal Counsel; DPO | {Control references} | Not yet assessed | {Date} | {Date} |
| [EXAMPLE] LEG-06 | Commercial and tax record retention | National | Commercial code and tax code | {Sections} | {Applicable / Not applicable}: retention of accounting, tax, and business records. Legal Counsel confirms each period. Decision {date}. | CFO | Legal Counsel | Retention schedule under [Documents and Records Policy](documents-and-records-policy.md) | Not yet assessed | {Date} | {Date} |
| [EXAMPLE] LEG-07 | Contractual security requirements of customers | Per contract | Customer contracts, for example a SOC 2 Type II report requirement | Per contract | {Applicable / Not applicable}: list the commitments and their contract references in the [Commitments Register](requirements-of-interested-parties.md#commitments-register). Decision {date}. | CISO | Legal Counsel | {Control references} | Not yet assessed | {Date} | {Date} |
| [EXAMPLE] LEG-08 | Sector-specific security regulation | National / EU | Sector law or regulation | {Articles} | To be assessed: depends on the sector classification of the organization. | Compliance Officer | Legal Counsel | {Control references} | Not yet assessed | {Date} | {Date} |

ISO/IEC 27001 certification is a business decision, not a legal requirement. Record certification commitments to customers as contractual requirements.

### Completion Instructions

- **Applicability Decision and Rationale**: Record Applicable, Not applicable, or To be assessed, with the reason and the decision date. A To be assessed entry has a decision date within 30 days.
- **Requirement Owner**: One role per requirement. The requirement owner confirms the compliance status with evidence.
- **Advisers**: The roles that give advice. Advice does not make a role the owner.
- **Implementing Controls**: The controls in the [Statement of Applicability (SoA)](statement-of-applicability-soa.md) or other ISMS controls that meet the requirement.
- **Compliance Status and Evidence**: Compliant, Partially compliant, Not compliant, or Not yet assessed. Give the evidence reference for each status. Record each gap with its remediation plan and date.
- **Contractual requirements**: Record the contractual security commitments to each customer in the [Commitments Register](requirements-of-interested-parties.md#commitments-register), with the agreement reference. Record the contractual security commitments of each supplier in [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md). Add a separate entry here when a contract class sets a security obligation for the ISMS.

**Update frequency:**

- The Compliance Officer monitors changes through authoritative sources, for example official journals and supervisory authority publications.
- Assess a new or changed requirement and enter it in this register within 30 days of the date it becomes known, as given in [Compliance Review Control](compliance-review-control.md). Then review the affected controls.
- Report a high-impact change to the CISO at once.
- Review every entry at least every 12 months. Report the status and the material gaps to the management review in the ISMS Steering Committee through [ISMS Review and Monitoring](isms-review-and-monitoring.md).

### Retention and Protection

Store this register in the approved ISMS repository with access appropriate to its classification. Retain it and its superseded versions according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Apply legal holds before disposal.

### Corrections

Do not overwrite an approved entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the Compliance Officer.

### Exceptions

No exception permits a breach of a legal or regulatory requirement. A known gap to such a requirement needs a documented remediation plan with a date, interim measures, and Legal Counsel informed. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the gap. Acceptance does not waive the law or extend a statutory deadline. Where requirements of different jurisdictions conflict, Legal Counsel gives direction and the Compliance Officer records the resolved position.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
