# Access Rights Review Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-A5101D09

This procedure implements Access Management Policy for the organization.

## Framework mapping

- ISO 27002: 5.15, 5.16, 5.18, 8.2
- CIS Controls v8: 6
- PCI DSS: 7.2, 8.2
- SOC 2: CC6.2, CC6.3

## Template

### Purpose

This procedure implements [Access Management Policy](access-management-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Review 100% of in-scope entitlements by their campaign deadline.
- Independently verify 100% of review changes before campaign closure.
- Disable 100% of leaver and high-risk unauthorised access immediately upon discovery.

The System Owner records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers human and non-person identities, direct and inherited rights, privileged access, suppliers, physical access, and emergency access.

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The System Owner is the Process Owner and the Document Owner of this procedure. The IT Director approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. The ISMS Manager names a verifier independent of the executor.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Plan and reconcile the review | IT Operations Manager | System Owner | ISMS Manager; HR Manager | Asset Owner |
| Confirm current business need | Line Manager | System Owner | Asset Owner | User |
| Review privilege and conflicts | ISMS Manager | System Owner | CISO; Risk Owner | IT Operations Manager |
| Implement changes | IT Operations Manager | System Owner | Asset Owner | User |
| Verify and close | Verifier | System Owner | ISMS Manager | IT Manager |

### Prerequisites & Inputs

- The requirements in [Access Management Policy](access-management-policy.md).
- Identities from [Identity Management Records](identity-management-records.md) and current workforce or supplier records.
- Direct and inherited entitlements, last use, expiry, ownership, and rules in [Access Control Rules](access-control-rules.md).
- Previous campaigns and open actions in [Review of Access Rights Records](review-of-access-rights-records.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Plan and Reconcile

1. The System Owner shall review all user access at least every six months.
2. Review privileged, emergency, supplier, and non-person access at least quarterly. A shorter assessed interval takes precedence.
3. Start an additional review within 5 business days after material organisational change, migration, incident, or control failure.
4. These company intervals support risk-based review. They do not claim that ISO requires fixed intervals.
5. Set the campaign population, reviewers, extraction date, and decision deadline before the review. Decisions are due within 10 business days.
6. The IT Operations Manager shall reconcile source extracts with live account and entitlement counts before distribution.
7. Include direct rights, inherited groups, dormant accounts, defaults, shared accounts, orphaned identities, and expired access.
8. Record missing exports, mapping uncertainty, stale connectors, and excluded accounts as exceptions. Do not claim complete coverage for incomplete data.

#### Obtain Decisions

1. The Line Manager shall confirm the person's relationship and current role. The System Owner confirms each non-person identity's purpose.
2. The System Owner shall decide each entitlement against least privilege, need-to-know, classification, and segregation of duties.
3. The Asset Owner shall confirm sensitive information scope. The ISMS Manager shall review privileged rights and conflicts.
4. Use an independent System Owner or the IT Manager to decide the System Owner's own access.
5. No person shall certify their own privileged access. Do not use the Internal ISMS Auditor as an operational approver.
6. Record retain, modify, revoke, suspend, or a time-limited exception for each entitlement.
7. Record rationale for privileged, conflicting, supplier, emergency, exceptional, and non-person access.
8. Silence and bulk approval without review do not count as recertification.
9. Escalate overdue decisions to the IT Manager on the next business day. Restrict unresolved high-risk access pending decision.

#### Remediate and Close

1. Disable leaver and high-risk unauthorised access immediately. Inform the SOC Lead and record an event where appropriate.
2. Complete other approved removals within 5 business days through [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md).
3. Record the live change, executor, timestamp, ticket, and system evidence.
4. A verifier independent of the implementer shall compare every change with the approved decision in the target system.
5. Escalate overdue actions to the System Owner and IT Manager immediately after the deadline. Inform the CISO for material exposure.
6. Close a campaign only after every item has a decision and each action is verified or validly risk-accepted.
7. Record population coverage, decisions, overdue actions, verification, limitations, sign-off, and improvements in [Review of Access Rights Records](review-of-access-rights-records.md).

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
The request shall state the affected population, compensating controls, Risk Owner, expiry, and treatment plan.
Acceptance does not waive applicable law or extend a statutory deadline. Expired acceptance needs a new decision.
Report suspected compromise or disclosure immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The System Owner checks the objective targets monthly using the outputs below. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and test results of [Access and Identity Security Management](access-and-identity-security-management.md). Its control measures remain authoritative.
The System Owner owns this procedure and reviews it at least annually, after material incidents, and after relevant legal or technical changes.
The System Owner shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The IT Director approves changes. These company review intervals are not statutory intervals.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Campaign scope, reconciled extracts, reviewer decisions, rationale, and sign-off | [Review of Access Rights Records](review-of-access-rights-records.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Implemented changes and independent verification | [Access Rights Records](access-rights-records.md) with linked campaign evidence | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, review, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
