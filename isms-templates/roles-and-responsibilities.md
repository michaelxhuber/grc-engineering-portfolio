# Roles and Responsibilities

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-68F1E9F9

This record states the information security roles, responsibilities, and authorities of the organization.

## Framework mapping

- ISO 27001: 5.3
- ISO 27002: 5.2, 5.3, 5.4
- SOC 2: CC1.3, CC1.5

## Template

### Purpose

This record states the information security roles, responsibilities, and authorities of the organization. It is the public statement of the canonical ISMS roles. Other ISMS artefacts use the role titles, risk levels, and acceptance authorities in this record.

The record supports ISO/IEC 27001:2022 5.3 (roles, responsibilities, and authorities) and ISO/IEC 27002:2022 5.2 (information security roles). It also supports ISO/IEC 27002:2022 5.3 (segregation of duties) and 5.4 (management responsibilities).

For ISO/IEC 27002 5.4, apply the [Management Responsibilities Control](management-responsibilities-control.md).

### Scope

This record applies to all ISMS roles within the approved [Scope of the ISMS](scope-of-the-isms.md). It defines titles, tiers, reporting lines, the ISMS Steering Committee, risk acceptance authority, and document ownership.

The [Organizational Chart](organizational-chart.md) records the persons who hold each role. This record does not name persons.

### Governance

The organization is a GmbH with fewer than 500 employees. Its shareholders act through the Gesellschafterversammlung. The Gesellschafterversammlung has no operational ISMS role. It oversees internal control. At least one managing director (the CEO or the CFO) is a shareholder. This oversight is therefore not independent of management. Once a year, the Gesellschafterversammlung reviews the ISMS oversight summary from the Internal ISMS Auditor and records its instructions to Top Management ([Internal Audit Procedure](internal-audit-procedure.md)). The organization has no Aufsichtsrat and no Beirat.

The Geschäftsführung consists of the Chief Executive Officer (CEO) and the Chief Financial Officer (CFO). These two roles are Top Management. The CEO is the chair. The CEO is the ISMS sponsor. This duty does not create a separate role.

The Chief Information Security Officer (CISO) reports to the CEO. The ISMS Manager reports to the CISO. The ISMS Manager is the Record Owner of this record. The CISO approves it. The CISO ensures that the ISMS conforms to ISO/IEC 27001 (clause 5.3 a). The ISMS Manager runs the ISMS day to day. The CISO reports ISMS performance to Top Management in the ISMS Steering Committee (clause 5.3 b).

### Role catalogue

Use Officer only in Chief … Officer titles and in functional appointments. There is no VP tier.

#### Top Management and C-level

| Role | Tier | Responsibilities and authorities |
|---|---|---|
| Top Management | Top Management (Geschäftsführung) | The CEO and the CFO. Takes ISMS decisions in the ISMS Steering Committee. Approves the Information Security Policy. Appoints the Data Protection Officer (DPO) and the Compliance Officer. |
| CEO | Top Management, C-level | Chairs Top Management and the ISMS Steering Committee. |
| CFO | Top Management, C-level | Member of Top Management. |
| COO (Chief Operating Officer) | C-level | Executive responsibility for a function. The COO is not a Geschäftsführer and is outside Top Management. Reports to the CEO. |
| CISO | C-level | Is accountable for the ISMS and its processes (ISO/IEC 27001 4.4). Approves ISMS process documents. Ensures that the ISMS conforms to ISO/IEC 27001 (5.3 a). Reports ISMS performance to Top Management in the ISMS Steering Committee (5.3 b). Reports to the CEO. Sits on the ISMS Steering Committee. The CISO is separate from Top Management. |

A C-level title alone does not make a person a Geschäftsführer.

#### Directors, managers, and leads

| Role | Tier | Responsibilities and authorities |
|---|---|---|
| IT Director | Director | Leads a department or several teams. Reports to the CEO. Sits above the IT Manager and the IT Operations Manager. Approves IT SOPs. Sits on the ISMS Steering Committee. |
| Commercial Director | Director | Leads a department or several teams. Reports to the CEO. |
| ISMS Manager | Manager | Runs the ISMS day to day and maintains its documentation. Reports to the CISO. Owns ISMS process documents. Runs document control (ISO/IEC 27001 7.5.2 and 7.5.3). Prepares and records risk acceptances. |
| IT Manager | Manager | Reports to the IT Director. Approves the SOP register. Is separate from the IT Director. |
| IT Operations Manager | Manager | Reports to the IT Director. Owns the SOP register and versions. |
| IT Asset Manager | Manager | Manages hardware and software assets. Reports to the IT Director. |
| Business Continuity Manager | Manager | Reports to the COO. |
| Incident Manager | Manager | Reports to the CISO. |
| Change Manager | Manager | Reports to the IT Director. |
| Facilities Manager | Manager | Is the one facilities role. Reports to the COO. |
| HR Manager | Manager | Reports to the CEO. |
| Customer Success Manager | Manager | Owns the customer relationship management process. Reports to the Commercial Director. |
| SOC Lead | Lead | Coordinates the SOC team. The SOC is a separate function. Reports to the CISO. |
| Legal Counsel | Specialist position | Does the legal duties. Holds the Compliance Officer appointment. Reports to the CEO. Joins the ISMS Steering Committee by invitation. |

When a row gives only a reporting line, the canonical roles reference sets no other duty for the role.

The canonical title of the internal auditor is Internal ISMS Auditor. The CISO assigns the Internal ISMS Auditor to each audit and approves an audit deferral. The CISO is accountable for audit conduct and for the verification of finding closure. The ISMS Manager runs the processes that the audits examine and does not hold these duties (ISO/IEC 27001:2022 9.2.2). The Internal ISMS Auditor verifies a completed corrective action for an internal audit finding. The ISMS Manager verifies each other completed corrective action. The CISO verifies it when the ISMS Manager is the Action Owner.

The Manager tier runs a team, a department, or a process. Line Manager is a relation. It identifies the direct manager at any tier. It is not a tier.

#### Functional appointments

| Appointment | Responsibilities and authorities |
|---|---|
| DPO | Top Management appoints the DPO. The DPO reports directly to Top Management for data protection matters. |
| Compliance Officer | Top Management appoints the Compliance Officer. Legal Counsel holds this appointment. Owns the legal and regulatory requirements register. Runs the whistleblower channel, which is the internal reporting office (interne Meldestelle) under the German Whistleblower Protection Act (Hinweisgeberschutzgesetz, HinSchG). |

These appointments have no tier and no executive rank.

#### Owner roles

Owner roles are assignments at any tier. They do not create management tiers.

| Owner role | Definition |
|---|---|
| Risk Owner | Person with the accountability and authority to manage a risk (ISO/IEC 27000). |
| Asset Owner | Owner of an information asset or other associated asset (ISO/IEC 27002 5.9). Information is an asset. |
| System Owner | Owner of an IT system, application, or IT or cloud service. |
| Process Owner | Owner of a business or ISMS process. Owns the procedure for that process. |
| Control Owner | Owner of an Annex A control or other ISMS control. Each control record names the role. |
| Action Owner | Owner of a corrective or treatment action. |
| Document Owner | Owner of the content of one document. |
| Record Owner | Owner of one record type. |
| Accountable Executive | The member of Top Management accountable for the affected business area. |
| Business Function Head | The head of the business function that owns the risk. |

### Reporting lines

The table shows only the approved reporting lines.

| Role | Reports to |
|---|---|
| CEO and CFO | Together they are Top Management. |
| CISO | CEO |
| COO | CEO |
| IT Director | CEO |
| Commercial Director | CEO |
| HR Manager | CEO |
| Customer Success Manager | Commercial Director |
| Legal Counsel | CEO |
| ISMS Manager | CISO |
| Incident Manager | CISO |
| SOC Lead | CISO |
| IT Manager | IT Director |
| IT Operations Manager | IT Director |
| IT Asset Manager | IT Director |
| Change Manager | IT Director |
| Business Continuity Manager | COO |
| Facilities Manager | COO |
| DPO | Top Management, for data protection matters |

This record sets no other reporting lines.

### ISMS Steering Committee

The ISMS Steering Committee is the forum where Top Management takes ISMS decisions. The CEO chairs the ISMS Steering Committee. The CFO, the CISO, and the IT Director are members.

- The CISO reports ISMS performance to Top Management in the ISMS Steering Committee (clause 5.3 b).
- The ISMS Manager records Critical risk acceptance decisions in the committee minutes.
- The committee receives High risk acceptance decisions.
- The ISO/IEC 27001 clause 9.3 management review takes place in the committee, in 2 of the 4 quarterly meetings. The 2 meetings together cover all clause 9.3 inputs.

Legal Counsel joins the committee by invitation. The quorum is the CEO and 2 other members. The committee meets quarterly. The committee keeps its minutes for at least 6 years.

### Authorities

#### Risk levels

Risk score equals likelihood × impact. Both scales use values from 1 to 5.

| Risk level | Score |
|---|---|
| Low | 1–4 |
| Medium | 5–9 |
| High | 10–16 |
| Critical | 17–25 |

The [Risk Assessment Criteria](risk-assessment-criteria.md) define the likelihood and impact scales.

#### Risk acceptance RACI

R prepares the acceptance request and records it in the risk register.
A identifies every role that must sign the acceptance. Each role joined by and must sign.
C gives advice before the decision. I receives the decision.

| Risk level | R | A | C | I | Max. period |
|---|---|---|---|---|---|
| **Low** (1–4) | ISMS Manager | Risk Owner | Control Owner; System Owner or Asset Owner | CISO | 24 months |
| **Medium** (5–9) | ISMS Manager | Risk Owner **and** Business Function Head | Control Owner; System Owner or Asset Owner; DPO, Compliance Officer if relevant | CISO | 12 months |
| **High** (10–16) | ISMS Manager | Risk Owner **and** CISO **and** Accountable Executive | Control Owner; Compliance Officer; DPO if personal data is affected | Top Management; ISMS Steering Committee | 6 months |
| **Critical** (17–25) | ISMS Manager | Top Management, recorded in ISMS Steering Committee minutes, **and** Risk Owner. Normally not accepted. | CISO (written recommendation); Compliance Officer; DPO | Affected Control Owners | 90 days |

Critical risk is normally not accepted. An exceptional acceptance lasts no more than 90 days.
Top Management and the Risk Owner sign Critical acceptance. The ISMS Manager records the decision in ISMS Steering Committee minutes.
A higher authority can accept a lower risk. A lower authority cannot accept a higher risk.
Acceptance ends when its period ends. A new acceptance needs a new decision.
The ISMS Manager reports all open acceptances at each management review under clause 9.3.

The [Risk Acceptance Criteria](risk-acceptance-criteria.md) give the conditions for each acceptance.

#### Documentation ownership

Each document states one owner role, one approver, and a review interval.

| Document type | Owner / maintains (R) | Approves (A) | Consulted (C) | Informed (I) |
|---|---|---|---|---|
| Information Security Policy (5.2) | ISMS Manager | Top Management | CISO; Legal Counsel; DPO | All staff |
| ISMS process documents for clauses 4–10 (scope, risk method, SoA, internal audit, management review, corrective action, document control) | ISMS Manager | CISO | Process Owners; Legal Counsel and DPO where relevant | Top Management |
| Topic-specific policies | Document Owner (default: ISMS Manager) | CISO | Process Owners; Control Owners | Affected staff |
| Operational procedures and SOPs | Process Owner or System Owner (as Document Owner) | Manager of the function (for IT SOPs: IT Director) | ISMS Manager | Users of the procedure |
| SOP register and versions | IT Operations Manager | IT Manager | ISMS Manager | None |
| ISMS registers and records | Record Owner (ISMS registers: ISMS Manager) | CISO | None | None |
| Process references (18) | ISMS Manager | CISO | Process Owners | None |
| Legal and regulatory requirements register | Compliance Officer | CISO | ISMS Manager; DPO | None |

### Segregation of duties

These rules separate conflicting duties (ISO/IEC 27002 5.3):

- The ISMS Manager prepares and records each risk acceptance (R). The roles in column A sign the acceptance.
- The CISO does not accept a High risk alone. The Risk Owner and the Accountable Executive also sign.
- The ISMS Manager maintains ISMS process documents. The CISO approves them.

When one person holds conflicting duties, apply the [Segregation of Duties Control](segregation-of-duties-control.md).

### Appointment and review

Top Management assigns and communicates the ISMS roles and authorities. Top Management appoints the DPO and the Compliance Officer. The [Organizational Chart](organizational-chart.md) records each appointment.

This record is an ISMS process document for clause 5.3. The ISMS Manager owns and maintains it. The CISO approves it. Process Owners, Legal Counsel, and the DPO are consulted where relevant. Top Management is informed.

The ISMS Manager reviews this record at least annually and on organisational change.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
