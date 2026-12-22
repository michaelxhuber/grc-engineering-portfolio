# Termination or Change of Employment Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-F37C33B5

This procedure implements Human Resources Security Policy for the organization.

## Framework mapping

- ISO 27002: 6.5, 5.18, 5.11
- GDPR: Article 17
- SOC 2: CC6.2, CC6.3

## Template

### Purpose

This procedure implements [Human Resources Security Policy](human-resources-security-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Disable 100% of leaver access no later than the authorised relationship end time.
- Remove obsolete mover rights at the effective change time before new rights start, unless continued need is approved.
- Record an asset return decision and continuing obligations for 100% of departures.
- Reconcile 100% of lifecycle events with access and asset evidence monthly.

The HR Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers employees, contractors, temporary personnel, departures, role changes, and extended leave across the ISMS scope.
The HR Manager supplies workforce events. The System Owner supplies equivalent supplier end events.

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The HR Manager is the Process Owner and the Document Owner of this procedure. The CEO approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. Named substitutes need documented authority before they act.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Notify and coordinate lifecycle event | HR Manager | HR Manager | Line Manager; Legal Counsel | IT Operations Manager; Facilities Manager |
| Revoke and verify logical access | IT Operations Manager | System Owner | ISMS Manager; SOC Lead | HR Manager |
| Revoke physical access | Facilities Manager | Facilities Manager | HR Manager | IT Operations Manager |
| Recover assets and transfer custody | Line Manager | IT Asset Manager | System Owner | HR Manager |
| Confirm continuing obligations and lawful retention | HR Manager | HR Manager | Legal Counsel; DPO | Departing person |

### Prerequisites & Inputs

- The requirements in [Human Resources Security Policy](human-resources-security-policy.md).
- An authoritative event with person, effective time, time zone, risk, affected systems, and accountable manager.
- Current rights in [Access Rights Records](access-rights-records.md) and assets in [Information and Asset Inventory](information-and-asset-inventory.md).
- Applicable contract terms and [Employment Contractual Agreements](employment-contractual-agreements.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Notify and Plan

1. The HR Manager shall notify the IT Operations Manager and Facilities Manager when the end or change becomes known.
2. Give planned events at least 5 business days of lead time where known. Late notice never extends the access deadline.
3. For involuntary or high-risk departure, coordinate restrictions before or at the departure meeting, at the authorised time.
4. Notify the SOC Lead immediately if compromise is suspected. Use emergency isolation if normal revocation fails.
5. For planned leave exceeding 30 consecutive days, the Line Manager shall assess access suspension before leave starts.
6. Record any access retained during leave, its necessity, scope, reviewer, and review date. Reassess before return.

#### Remove or Change Access

1. Execute [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md) for every affected logical and physical entitlement.
2. Disable all leaver access by the authorised relationship end time, including SaaS, remote access, and privileged accounts.
3. Revoke sessions, tokens, keys, certificates, delegated grants, recovery methods, and shared secrets known to the departing person.
4. Preserve required service continuity and retained-data decryption before rotating shared keys through [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md).
5. For a role change, remove obsolete rights at the effective change time before adding new rights.
6. The System Owner shall approve any continued need for old rights, with a defined expiry and conflict assessment.
7. Do not retain a departed person's login for handover. Give an authorised successor their own approved identity and rights.
8. Independently verify privileged and high-risk revocations immediately after execution. Record actual disablement times and failed actions.
9. Escalate failed revocation immediately to the System Owner, IT Manager, and SOC Lead. Isolate the affected access until resolved.
10. Verify HR system and directory status within 24 hours of the effective event. This check does not postpone revocation.

#### Recover Assets and Preserve Records

1. The Line Manager shall reconcile issued devices, media, badges, keys, tokens, documents, and payment instruments with their owners.
2. Collect assets by the relationship end time or record a controlled return arrangement for remote personnel.
3. Record each asset, custodian, actual return, outstanding item, return deadline, and protective action in [Information and Asset Inventory](information-and-asset-inventory.md).
4. Escalate missing assets immediately to the HR Manager and ISMS Manager. Report suspected loss or disclosure as an event.
5. The IT Asset Manager shall record follow-up within 1 business day and escalate any unresolved return after 5 business days.
6. Transfer business records, service ownership, approvals, and scheduled tasks to an authorised successor. Verify custody before closure.
7. Legal Counsel shall identify legal holds and lawful mailbox delegation before deletion, wiping, or reuse.
8. Do not automatically forward all messages. Limit delegated access by purpose, duration, lawful basis, and recorded approval.
9. Follow [Information Deletion Procedure](information-deletion-procedure.md) and [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md) only after retention and hold checks.
10. Do not assume an erasure request requires immediate deletion. Legal Counsel shall assess applicable grounds and exceptions with DPO advice.

#### Communicate and Close

1. The HR Manager shall explain continuing confidentiality, intellectual property, return, and reporting obligations before the end where practicable.
2. Apply only lawful contract terms and applicable law. This procedure does not create new post-employment duties or fixed NDA periods.
3. Record receipt or attempted delivery of the briefing in [Employment Contractual Agreements](employment-contractual-agreements.md). Refusal to sign does not stop revocation.
4. Use [Post-Termination Information Security Responsibilities](post-termination-information-security-responsibilities.md) to evidence the briefing and necessary follow-up.
5. Reconcile lifecycle events, actual rights, asset status, handover, and unresolved actions monthly. Do not close missing evidence as complete.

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

The HR Manager checks the objective targets monthly using the output records. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and test results of [Access and Identity Security Management](access-and-identity-security-management.md). Its control measures remain authoritative.
The HR Manager owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The HR Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The CEO approves changes. Company targets do not override shorter applicable duties.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Lifecycle notice, access changes, actual times, and independent verification | [Access Rights Records](access-rights-records.md) and [Identity Management Records](identity-management-records.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Assets, custody, returns, and unresolved recovery | [Information and Asset Inventory](information-and-asset-inventory.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Continuing obligations, notice, retention basis, and handover | [Post-Termination Information Security Responsibilities](post-termination-information-security-responsibilities.md) and [Employment Contractual Agreements](employment-contractual-agreements.md) | Per the justified HR schedule under [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.
Use purpose-based retention for personal data. Review deletion dates; a security purpose does not justify indefinite storage.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
