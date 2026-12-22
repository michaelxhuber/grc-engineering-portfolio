# Equipment Maintenance Records

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-131E30C9

This record captures actual maintenance work performed on IT equipment within the ISMS scope of the organization.

## Framework mapping

- ISO 27002: 7.13, 8.8, 5.20
- NIST CSF: RS.MI-02, PR.PS-03
- SOC 2: A1.2

## Template

### Purpose

This record captures actual maintenance work performed on IT equipment within the ISMS scope of the organization. It provides auditable evidence that the [Equipment Maintenance Programme](equipment-maintenance-programme.md) is being executed securely and that equipment is returned to service only after independent verification. It is distinct from the Programme, which holds the schedule, due dates, and provider contracts.

### Scope

All planned and reactive maintenance of IT equipment within the approved ISMS boundary, including servers, endpoints, network devices, security appliances, power and cooling infrastructure, OT devices, and peripherals.

### Ownership and Responsibilities

| Role | Responsibility |
|---|---|
| IT Operations Manager | Record Owner: accountable for completeness, accuracy, access control, annual review, and material-trigger review. |
| Chief Information Security Officer (CISO) | Approves this template and any changes to it under [Equipment Maintenance Procedure](equipment-maintenance-procedure.md); operational maintenance authorities (work authorisation, service release, emergency authority) are separately assigned to named roles below and are not delegated to the CISO by this template. |
| IT Manager | Authorises maintainer and work scope before execution. |
| Named competent maintainer | Creates the entry at the point of activity or as soon as reasonably practicable. |
| Independent verifier (not the maintainer) | Completes the Verification section before service release. |
| System Owner | Authorises return to service in writing after verification passes only. |
| IT Asset Manager | Updates [Information and Asset Inventory](information-and-asset-inventory.md) and this record within 2 business days of completion; records the actual update timestamp and reference. |
| ISMS Manager | Reviews a risk-based security results sample monthly; records coverage and findings in the Monthly Sample Review section. |

Access is restricted to assigned cases on a need-to-know basis. The Record Owner grants and reviews access.

### How to Use This Record

1. Assign a unique Activity ID at first entry.
2. Complete the Primary Log row (Section A) at the time of authorisation.
3. Complete the Detail Form (Section B) fields in sequence as work progresses. Do not leave fields blank; enter "N/A — [reason]" only where a field is genuinely inapplicable.
4. Mandatory linked case fields (marked **→ linked case required**) must reference a separately stored case, ticket, or evidence artefact. The reference must be resolvable.
5. Keep example rows clearly labelled `[EXAMPLE — NOT EVIDENCE]`. Remove examples before first operational use or retain only if the repository enforces the label.
6. Never silently overwrite an entry. Use the Correction Log (Section C) for all corrections.

---

### Section A — Primary Activity Log

> One row per maintenance activity. Complete at time of work authorisation. Link to the corresponding Section B Detail Form by Activity ID.

| Activity ID | Asset ID | Maintenance Type | Programme Ref | Scheduled Due Date | IT Manager Work Auth Ref | IT Manager Auth Time (TZ) | Actual Start (TZ) | Actual End (TZ) | Maintainer Name / Role | Outcome Summary | Section B Ref |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE — NOT EVIDENCE] ACT-001 | SRV-001 | Planned — preventive | EMP-2026-SRV-001 | 2026-04-15 | CHG-2026-042 | 2026-04-10T09:00+01:00 | 2026-04-15T08:30+01:00 | 2026-04-15T12:00+01:00 | J. Smith — Vendor Field Technician | Completed; fan replaced | B-ACT-001 |

---

### Section B — Maintenance Detail Form

> Complete one form per Activity ID. File or link supporting evidence against each field that requires it.

#### B.[Activity ID] — Detail Form

##### B1. Work Authorisation and Provider Access

| Field | Entry |
|---|---|
| Activity ID | |
| Asset ID | |
| Component IDs (stable; list all affected) | |
| Maintenance type | ☐ Planned — preventive ☐ Planned — corrective ☐ Reactive — urgent ☐ Emergency |
| Programme ref and scheduled due date | |
| Critical maintenance: due date met OR prior-accepted exception ref (exception must be accepted BEFORE due date; retrospective schedule changes are not permitted) | ☐ Due date met ☐ Prior-accepted exception — ref: ☐ Not critical |
| IT Manager prior work authorisation ref and time (TZ) | |
| Maintainer name, role, and employer | |
| Provider competence evidence ref (qualification, certification, or contract clause) | |
| Supplier assurance, confidentiality terms, and lawful screening confirmed before sensitive access? | ☐ Yes — ref: ☐ Not required — reason: ☐ Not confirmed — work stopped (see Section D) |
| Access type | ☐ On-site ☐ Remote ☐ Both |
| On-site: entry time (TZ), exit time (TZ), escort name, equipment carried log ref | |
| Remote: approved connection method, individual identity ref, privilege scope, session log ref | |
| Remote access activated time (TZ) | |
| Remote access and ALL active sessions revoked immediately after work — actual revocation time (TZ) | |
| Revocation executed by (name / role) | |
| Revocation confirmed in session log — log ref | |
| Next maintenance due date for this asset | |

##### B2. Pre-Work Risk and Recovery Readiness

| Field | Entry |
|---|---|
| Risk to data assessed? | ☐ Yes ☐ No — reason: |
| Risk to service continuity assessed? | ☐ Yes ☐ No — reason: |
| Could this work cause data loss? | ☐ Yes ☐ No |
| If yes — tested backup verified before work? | ☐ Yes — backup ref and verification result: ☐ No — work stopped (see Section D) |
| Rollback plan confirmed? | ☐ Yes — ref: ☐ Not required — reason: |
| Recovery safeguards adequate to proceed? | ☐ Yes ☐ No — work stopped (see Section D) |

##### B3. Change Classification and Approval

| Field | Entry |
|---|---|
| Does this work include a configuration or production change? | ☐ Yes ☐ No |
| If yes — [Change Control Procedure](change-control-procedure.md) approval ref (separate from maintenance work authority) | |
| Emergency change? | ☐ Yes ☐ No |
| If emergency — prior CISO or IT Manager authority ref and time (TZ) | |
| If emergency — urgent verbal decision logged immediately in incident/change log? | ☐ Yes — log ref: ☐ No — reason: |
| If emergency — full written evidence supplied within 24 hours? | ☐ Yes — ref: ☐ Pending — due: |
| CAB review within 3 business days? | ☐ Yes — ref: ☐ Pending — due: ☐ Not applicable |

> Emergency CAB review does not replace prior authorisation and is not a retrospective approval substitute.

##### B4. Work Performed

| Field | Entry |
|---|---|
| Actual scope of work performed | |
| Firmware / software versions before | |
| Firmware / software versions after | |
| Configuration changes made (detail or ref) | |
| Parts replaced (part ID, description, serial, disposition of old part) | |
| Unexpected findings (access anomaly, malware indicator, unexplained drift, data exposure) | ☐ None ☐ Yes — WORK STOPPED IMMEDIATELY; evidence preserved in place; reported immediately through [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md) — incident ref: |
| All findings | |
| Resolution of each finding (ref change ticket where applicable) | |
| Next actions (each with owner role and due date) | |

##### B5. Component Offsite Custody (complete only if a component leaves the site)

| Field | Entry |
|---|---|
| Component ID and description | |
| Information classification of component or retained data | |
| Retained data present? | ☐ Yes ☐ No |
| Storage removed before dispatch? | ☐ Yes ☐ No — approved protective arrangement ref: |
| Data classification and retention obligations checked BEFORE erasure — ref | ☐ Yes — ref: ☐ No — erasure must not proceed |
| Recovery / backup obligations checked BEFORE erasure | ☐ Yes — ref: ☐ No — erasure must not proceed |
| Legal hold applicable? | ☐ Yes — written Legal Counsel release required and obtained before erasure — hold ref and release ref: ☐ No |
| Legal hold release — Legal Counsel written release ref and date | |
| Retained encryption key dependencies (list key IDs; do not record key material) | |
| Keys needed for retained data — retained or transferred per [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md)? No retained data key may be lost. | ☐ Retained — ref: ☐ Transferred/rotated — ref: ☐ Not applicable |
| Offsite handling and protection follows [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md) — confirmed | ☐ Yes — ref: ☐ Not applicable — reason: |
| Approved protection / sanitisation / disposal method | |
| Sanitisation or disposal evidence **→ linked case required** (record actual evidence when disposal occurs; field may be pending if disposal has not yet taken place) | |
| Custody chain ref | |

> Do not delete inventory entries without a recorded status change and custody ref. Do not destroy keys that retained data still needs. Erasure must not proceed until data, retention, recovery, and legal-hold checks are completed; scoped legal holds require written Legal Counsel release.

##### B6. Independent Verification (before service release)

> The verifier must not be the maintainer who performed the work.

| Field | Entry |
|---|---|
| Verifier name and role | |
| Verification performed before service release? | ☐ Yes ☐ No — service release blocked |
| Secure configuration checked — actual method | |
| Secure configuration checked — actual actor (name / role) | |
| Secure configuration checked — actual time (TZ) | |
| Secure configuration checked — result and detail | ☐ Pass ☐ Fail — detail: |
| Protection agents (AV, EDR, host firewall) checked — actual method | |
| Protection agents checked — actual actor (name / role) | |
| Protection agents checked — actual time (TZ) | |
| Protection agents checked — result and detail | ☐ Pass ☐ Fail — detail: |
| Patch state checked — actual method | |
| Patch state checked — actual actor (name / role) | |
| Patch state checked — actual time (TZ) | |
| Patch state checked — result and detail | ☐ Pass ☐ Fail — detail: |
| Access controls and logging checked — actual method | |
| Access controls and logging checked — actual actor (name / role) | |
| Access controls and logging checked — actual time (TZ) | |
| Access controls and logging checked — result and detail | ☐ Pass ☐ Fail — detail: |
| Affected functions and dependencies tested — actual method | |
| Affected functions and dependencies tested — actual actor (name / role) | |
| Affected functions and dependencies tested — actual time (TZ) | |
| Affected functions and dependencies tested — result and detail | ☐ Pass ☐ Fail — detail: |
| Rollback readiness verified — actual method | |
| Rollback readiness verified — actual actor (name / role) | |
| Rollback readiness verified — actual time (TZ) | |
| Rollback readiness verified — result | ☐ Pass ☐ Fail ☐ Not applicable |
| Overall verification result | ☐ All checks passed ☐ One or more checks failed — correction required or equipment remains isolated |
| Verification completion time (TZ) | |
| Verification evidence ref **→ linked case required** | |

> Failed checks require correction or continued isolation. No blanket exception bypasses this gate.

##### B7. Return to Service

| Field | Entry |
|---|---|
| System Owner name and role | |
| Verification result reviewed and all checks passed? | ☐ Yes ☐ No — return to service not authorised |
| System Owner written authorisation to return to service — actual authorisation timestamp (TZ) | ☐ Authorised — ref: ☐ Not authorised — reason: |
| Actual return-to-service time (TZ) — separate from authorisation timestamp; must not precede authorisation | |

##### B8. Asset Record Update

| Field | Entry |
|---|---|
| IT Asset Manager name | |
| [Information and Asset Inventory](information-and-asset-inventory.md) updated? | ☐ Yes ☐ No — reason: |
| This record updated? | ☐ Yes ☐ No — reason: |
| Actual update timestamp (TZ) | |
| Asset record update ref | |
| Update completed within 2 business days of completion? | ☐ Yes ☐ No — reason: |

---

### Section C — Correction Log

> The Record Owner (IT Operations Manager) must authorise each correction. Record the prior value, corrected value, reason, actor, actual time with time zone, and approval reference below. Preserve correction history according to the approved lawful retention and erasure schedule.

| Activity ID | Field corrected | Prior value | Corrected value | Reason for correction | Correcting actor name / role | Actual correction time (TZ) | Approval ref |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

> Prior and corrected values, reasons, actors, times, and approval references must be preserved in accordance with lawful retention obligations. Erasure of correction log entries is only permitted where a documented retention or erasure basis exists, as determined by the Record Owner in accordance with [Documents and Records Policy](documents-and-records-policy.md). Retention of each entry must serve a documented purpose; entries are not retained unconditionally or permanently without reviewed justification.

---

### Section D — Work-Stopped Log

> Record each instance where work was stopped due to inadequate safeguards. Escalate through emergency or risk acceptance routes as applicable.

| Activity ID | Stop reason | Time stopped (TZ) | Stopped by (name / role) | Escalation route used | Resolution ref | Work resumed or cancelled |
|---|---|---|---|---|---|---|
| | | | | | | |

---

### Section E — Exceptions

> Each exception must be documented, risk-assessed, time-limited, and accepted by the signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the applicable risk level. Exceptions cannot waive law or substitute for failed verification.

| Activity ID | Exception description | Canonical risk acceptance ref | Accepting signers | Affected scope | Safeguards in place | Expiry date | Treatment ref |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

> Critical-level exceptions require Top Management and Risk Owner acceptance for at most 90 days, recorded in ISMS Steering Committee minutes. Acceptance expires without automatic extension.

---

### Section F — Monthly Programme and Sample Review Links

> The IT Operations Manager links each monthly due/overdue programme check here. The ISMS Manager links each risk-based security results sample review. Record actual coverage, population, and findings. Do not duplicate control targets held in the [Equipment Maintenance Programme](equipment-maintenance-programme.md).

| Review date | Review type | Reviewer name / role | Population (assets / activities) | Items reviewed | Overdue or exceptions found | Findings summary | Ref |
|---|---|---|---|---|---|---|---|
| | ☐ Monthly programme check — IT Ops Manager ☐ Risk-based sample — ISMS Manager | | | | | | |

---

### Retention and Protection

Retention is governed by [Documents and Records Policy](documents-and-records-policy.md) and the approved retention schedule. Before operational use, the Record Owner must record the approved schedule, purpose, jurisdiction, start trigger, retention period, deletion-date calculation, and approval. Record the calculated deletion date once the trigger occurs. Record actual disposal evidence when disposal occurs.

| Field | Entry |
|---|---|
| Retention schedule ID | |
| Retention purpose | |
| Jurisdiction(s) | |
| Start trigger | |
| Approved retention period | |
| Deletion-date calculation per approved schedule | |
| Calculated deletion date (YYYY-MM-DD; pending trigger if not yet known) | |
| Authorising approval ref | |
| Disposal evidence ref | — to be entered at the time of actual disposal; must not be completed prior to disposal occurring |
| Legal hold status | ☐ None ☐ Active — Legal Counsel written release required before disposal — hold ref: |

Records are stored in the ISMS controlled repository. Access is restricted to assigned cases on a need-to-know basis. No raw secrets or sensitive raw HR proofing data are recorded in this record. Retention does not continue indefinitely without a documented justification reviewed by the Record Owner.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
