# Visitor Logs

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-1D47C603

This record is the visitor log of the organization.

## Framework mapping

- ISO 27002: 7.2, 7.4, 6.6
- NIST CSF: PR.AA-06
- SOC 2: CC6.4

## Template

### Purpose

This record is the visitor log of the organization. It shows that each visitor is registered, identified, badged, escorted where required, and signed out. The [Physical Security Policy](physical-security-policy.md) sets the requirements. [Physical Entry Security Control](physical-entry-security-control.md) is the implementing control. This record supports ISO/IEC 27002:2022 7.2.

### Scope

All visitors to the organization premises within the ISMS boundary who do not hold a current access badge of the organization. This includes offices, secure areas such as server rooms, and any co-location or shared facility where the organization has a secure area.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) and the Data Protection Officer (DPO) are the canonical role abbreviations in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| Facilities Manager | Record Owner. Runs visitor handling and reception, approves secure-area visits as given in [Working in Secure Areas Procedure](working-in-secure-areas-procedure.md), and authorises corrections. |
| Host | The employee who invites the visitor. Pre-registers the visitor and stays responsible for the visitor on site. |
| Escort | A named person who accompanies the visitor in every area beyond the visitor's access level. |
| ISMS Manager | Reviews the log each month for anomalies. |
| CISO | Approves this record template and template changes. |

### Visitor Log

The rows below are examples. They are not company facts.

| Visit ID | Date | Visitor Name | Organisation | Host | Purpose | Areas Accessed | Arrival | Departure | ID Document Type Checked | Badge No. | Badge Level | Escorted By | Secure-Area Approval | Confidentiality Agreement | Badge Returned | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] VIS-2026-0201 | 2026-03-10 | A. Thompson | Acme Consulting Ltd | J. Smith (IT) | Project kickoff meeting | Meeting Room B (Floor 2) | 09:15 | 11:45 | National identity card | VB-0042 | Green (general) | J. Smith | N/A | Not required: no access to confidential information | Y | None |
| [EXAMPLE] VIS-2026-0202 | 2026-03-10 | B. Lee | GlobalTech Support | IT Operations Manager | Server hardware maintenance | Server Room A (Floor 3), designated rack only | 10:00 | 13:30 | Passport | VB-0043 | Red (secure area) | IT Operations Manager, throughout | APPR-2026-012 (Facilities Manager) | NDA-2025-061 on the supplier agreement | Y | Work under maintenance record EMR-2026-014 |
| [EXAMPLE] VIS-2026-0203 | 2026-03-12 | C. Nowak | Supervisory authority | CISO | Regulatory inspection | Meeting Room A; IT area, supervised | 14:00 | 16:30 | Official identity card | VB-0044 | Yellow (authority) | CISO and Legal Counsel | Agreed scope recorded by the CISO | Not applicable: statutory confidentiality of the authority | Y | Visit recorded for the compliance audit trail |
| [EXAMPLE] VIS-2026-0204 | 2026-03-15 | D. Santos | Job candidate | HR Manager | Job interview | Meeting Room C (Floor 1) | 09:45 | 11:00 | Driving licence | VB-0045 | Green (general) | HR Manager | N/A | Not required: no access to confidential information | Y | None |
| [EXAMPLE] VIS-2026-0205 | 2026-03-18 | E. Williams | FireSafe Ltd | Facilities Manager | Annual fire suppression inspection | Server Room A (Floor 3), plant room | 08:30 | 12:00 | Passport | VB-0046 | Red (secure area) | Facilities Manager and IT Operations engineer | APPR-2026-015 (Facilities Manager) | NDA-2025-078 on the supplier agreement | Y | Scheduled maintenance |
| [EXAMPLE] VIS-2026-0206 | 2026-03-20 | F. Müller | Key account customer | {Name} (Sales) | Customer briefing and product demonstration | Executive meeting suite, demo area | 11:00 | 14:30 | National identity card | VB-0047 | Green (general) | {Name} (Sales) | N/A | Covered by the customer contract | Y | No access to operational areas |

### Visitor Rules

#### Registration and Identification

- The host pre-registers each visitor at least 24 hours in advance.
- An unannounced visit, for example by an authority or an emergency contractor, needs approval by the Facilities Manager. The host meets the visitor at reception at once.
- Reception checks a valid photo identity document and records only the document type. Reception does not copy or keep the document.
- A secure-area visit needs prior approval as given in [Working in Secure Areas Procedure](working-in-secure-areas-procedure.md). Record the approval reference.
- A visitor who gets access to confidential information needs a signed confidentiality agreement before access, as given in [Non-disclosure Agreement (NDA)](non-disclosure-agreement-nda.md).

#### Badge Levels and Escort

| Badge Level | Areas Permitted | Escort |
|---|---|---|
| Green (general) | General office areas, meeting rooms, reception, canteen | The host, for each visitor group |
| Yellow (authority) | The areas agreed for the purpose of the visit | The CISO or Legal Counsel, one escort per visitor |
| Red (secure area) | The approved secure area only | A named escort who stays with the visitor throughout; one escort per visitor |

- A visitor is never unescorted in an area beyond their badge level.
- Reception issues badges at arrival and deactivates them at departure. Reception reconciles the badge log at the end of each business day.
- Deactivate an unreturned badge within 30 minutes of the expected departure. Report it to the Facilities Manager.

#### Evacuation

The host or escort takes the visitor to the assembly point and confirms the visitor at the roll call. Reception brings the visitor log to the assembly point. The Facilities Manager receives the report of any missing visitor.

### Completion Instructions

- **Visit ID**: Format `VIS-[YEAR]-[SEQ]`, assigned at registration.
- **Arrival / Departure**: Record in real time.
- **Badge Returned**: Reception confirms the return. Escalate a missing badge at once and record the outcome in Notes.
- **Monitoring**: At least 98% of visitor records are complete with host, purpose, and entry and exit times, as given in [Physical Entry Security Control](physical-entry-security-control.md).

### Retention and Protection

This record contains personal data. Record only the data in the columns above. Give access only to reception, the Facilities Manager, the ISMS Manager, the CISO, and auditors on request. Retain the log according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md) and the [Privacy Policy](privacy-policy.md). The DPO advises on the period. A secure-area visit or an authority visit can need a longer period; record the basis in the schedule. Apply legal holds before disposal.

### Corrections

Do not overwrite an entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the Facilities Manager.

### Exceptions

Record each missing entry, unreturned badge, or escort breach as a deviation with an owner and a target date. Report a suspected security event through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
