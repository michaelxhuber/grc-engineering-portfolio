# Equipment Maintenance Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-77BBCE67

This procedure implements IT Security Policy for the organization.

## Framework mapping

- ISO 27002: 7.13, 8.13, 8.9, 7.14, 7.2
- NIS2: Article 21(2)(c), Article 21(2)(d), Article 21(2)(e)
- NIST CSF: PR.PS-03
- SOC 2: A1.2

## Template

### Purpose

This procedure implements [IT Security Policy](it-security-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Record authorised personnel, work scope, and maintenance evidence for 100% of maintenance activities.
- Complete 100% of critical equipment maintenance by the approved schedule or record an accepted exception before its due date.
- Verify security and function before 100% of maintained equipment returns to service.
- Update maintenance and asset records within 2 business days of completion.

The IT Operations Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers planned and reactive maintenance of equipment, including servers, endpoints, networks, power, cooling, and peripherals.
The Facilities Manager operates facility systems. The IT Operations Manager coordinates the maintenance process across the approved ISMS boundary.

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The IT Operations Manager is the Process Owner and the Document Owner of this procedure. The IT Director approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. Named substitutes need documented authority before they act.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Plan and schedule maintenance | IT Operations Manager | IT Manager | Facilities Manager; System Owner | ISMS Manager |
| Authorise provider and work scope | IT Operations Manager | IT Manager | ISMS Manager; Legal Counsel | System Owner |
| Execute approved maintenance | Named competent maintainer | IT Operations Manager | Facilities Manager; System Owner | Change Manager |
| Verify security and function | Verifier independent of maintainer | System Owner | ISMS Manager | IT Manager |
| Update assets and maintenance evidence | IT Asset Manager | IT Operations Manager | Facilities Manager | ISMS Manager |

### Prerequisites & Inputs

- The requirements in [IT Security Policy](it-security-policy.md).
- Current [Equipment Maintenance Programme](equipment-maintenance-programme.md), manufacturer requirements, safety rules, and approved maintenance dates.
- Asset identifiers and custody from [Information and Asset Inventory](information-and-asset-inventory.md).
- Approved change records under [Change Control Procedure](change-control-procedure.md) and supplier terms under [Supplier Management Policy](supplier-management-policy.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Plan and Authorise

Legal Counsel shall confirm applicable NIS2 duties in [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md). Apply stricter binding maintenance and supplier duties.

1. The IT Operations Manager shall maintain an annual preventive schedule based on manufacturer instructions, legal requirements, and assessed criticality.
2. Review due and overdue work monthly. Agree service windows and recovery safeguards with the System Owner before work.
3. Apply [Change Control Procedure](change-control-procedure.md) to configuration or production changes. Reactive repairs use the same security checks as planned maintenance.
4. The IT Manager shall authorise a competent maintainer and defined work scope before execution.
5. Verify supplier assurance, confidentiality terms, and lawful screening under [Personnel Screening Procedure](personnel-screening-procedure.md) before sensitive access.
6. Do not demand legally prohibited checks. Limit provider access to authorised purpose, systems, and work period.
7. Escort external visitors through [Working in Secure Areas Procedure](working-in-secure-areas-procedure.md). Record provider identity, entry, exit, and equipment carried.
8. Remote maintenance shall use approved secured connections, individual identities, limited privilege, and session logging.
9. Activate remote access only for the approved work period. Revoke access and active sessions immediately after work.

#### Protect Data and Execute

1. Assess data-loss and interruption risks before maintenance. Record affected data, recovery method, tested backup, and rollback requirements.
2. Verify a recoverable backup before work that could lose data, under [Backup Policy](backup-policy.md). Record the verification result.
3. Stop work if recovery safeguards are inadequate. Escalate an emergency through the change and risk acceptance routes.
4. Obtain prior CISO or IT Manager authorisation for an emergency change under [Change Control Procedure](change-control-procedure.md).
5. Record an urgent verbal decision immediately in the incident or change log. Supply full written evidence within 24 hours.
6. The Change Manager shall arrange CAB review within 3 business days. That review does not replace prior emergency authorisation.
7. Record asset ID, work scope, provider, start and end times, changes, replaced parts, test results, and outcome.
8. Stop and report unexpected access, malware, unexplained drift, or data exposure immediately. Preserve evidence before further alteration.
9. Apply safe isolation and site safety instructions to electrical, power, and cooling work. No security approval waives safety law.

#### Remove Components and Verify Recovery

1. Before equipment leaves the site, check classification, custody, retained data, encryption keys, and legal holds.
2. Remove storage before external repair where possible. Otherwise approve protective arrangements through [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md).
3. Sanitise or destroy removed storage only after retention, recovery, and legal hold checks permit it.
4. Do not destroy shared keys that retained data still needs. Apply [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md) for key transfer or rotation.
5. Use [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md) for disposal or reuse. Record asset status and custody, not an unexplained inventory deletion.
6. A verifier independent of the maintainer shall check secure configuration, protection agents, patch state, access, and logging after work.
7. Test affected functions and dependencies, and record results before service release. Verify rollback readiness where needed.
8. The System Owner shall approve return to service only after verification passes. Failed checks require correction or continued isolation.
9. The IT Asset Manager shall update [Information and Asset Inventory](information-and-asset-inventory.md) and [Equipment Maintenance Records](equipment-maintenance-records.md) within 2 business days.
10. Include actual work, sign-offs, security checks, component custody, contract changes, and next due date.
11. The ISMS Manager shall review a risk-based sample of maintenance security results monthly and record coverage and findings.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
Operational authorisation does not replace residual risk acceptance.
Acceptance does not waive law or extend statutory deadlines.
Apply Low 1–4, Medium 5–9, High 10–16, and Critical 17–25 to contextual risk scores.
Low needs the Risk Owner, for at most 24 months. Medium needs the Risk Owner and Business Function Head, for at most 12 months.
High needs the Risk Owner, CISO, and Accountable Executive, for at most 6 months.
Critical is normally not accepted. Exceptional acceptance needs Top Management and the Risk Owner, for at most 90 days.
Record Critical acceptance in ISMS Steering Committee minutes. Apply the consultation and notification duties in [Risk Acceptance Criteria](risk-acceptance-criteria.md).
Record the affected scope, safeguards, treatment, signatures, expiry, and review date. Acceptance expires without automatic extension.
Report suspected compromise immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The IT Operations Manager checks the objective targets monthly using the output records. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and test results of [Equipment Maintenance Programme](equipment-maintenance-programme.md). Its control measures remain authoritative.
The IT Operations Manager owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The IT Operations Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The IT Director approves changes. Company targets do not override shorter applicable duties.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Schedule, due dates, provider assurance, and authorised work | [Equipment Maintenance Programme](equipment-maintenance-programme.md) and approved change record | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Backup verification, actual work, emergency decision, tests, and service release | [Equipment Maintenance Records](equipment-maintenance-records.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Component custody, sanitisation authority, and current asset status | [Information and Asset Inventory](information-and-asset-inventory.md) and linked disposal evidence | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.
Use purpose-based retention for personal data. Review deletion dates; a security purpose does not justify indefinite storage.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
