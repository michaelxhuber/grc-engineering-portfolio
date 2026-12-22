# Provisioning and Revocation of Access Rights Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-6A64B6F1

This procedure implements Access Management Policy for the organization.

## Framework mapping

- ISO 27002: 5.15, 5.16, 5.18, 6.5, 8.2
- CIS Controls v8: 6
- PCI DSS: 7.2, 8.2
- SOC 2: CC6.2, CC6.3

## Template

### Purpose

This procedure implements [Access Management Policy](access-management-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Record owner approval before 100% of ordinary grants and changes.
- Disable 100% of leaver access by the authorised relationship end time.
- Verify 100% of privileged, conflicting, emergency, and manual grants independently before closure.
- Reconcile 100% of active accounts monthly against authorised identities and rights.

The IT Operations Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers workforce, supplier, customer, privileged, workload, service, API, emergency, and physical access across the ISMS scope.

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The IT Operations Manager is the Process Owner and the Document Owner of this procedure. The IT Director approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. The ISMS Manager names a verifier independent of the executor.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Supply workforce lifecycle events | HR Manager | HR Manager | Line Manager | IT Operations Manager |
| Confirm need and request access | Line Manager | System Owner | Asset Owner | IT Operations Manager |
| Approve privilege and conflicts | System Owner | System Owner | ISMS Manager; CISO | Line Manager |
| Implement and record changes | IT Operations Manager | System Owner | Facilities Manager | User |
| Verify changes | Verifier | System Owner | ISMS Manager | IT Manager |

### Prerequisites & Inputs

- The requirements in [Access Management Policy](access-management-policy.md).
- A valid identity in [Identity Management Records](identity-management-records.md) and an authoritative lifecycle event.
- Entitlement rules in [Access Control Rules](access-control-rules.md), purpose, scope, start time, end time, and required assurance.
- Credential issuance under [Authentication Information Allocation and Management Process](authentication-information-allocation-and-management-process.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Request and Approve

1. The HR Manager shall supply workforce start, change, and end events with effective times.
2. For suppliers, customers, and non-person identities, the System Owner shall supply an authorised sponsor and end or review date.
3. The Line Manager shall confirm business need. The System Owner shall approve specific entitlements before ordinary provisioning.
4. The Asset Owner shall confirm access to sensitive information. Assess cumulative rights and segregation-of-duties conflicts.
5. The ISMS Manager shall review privileged and conflicting access. Risk acceptance follows Exceptions and Escalation.
6. Reject incomplete requests and self-approval. Do not clone another user's entitlements.
7. Give temporary and supplier access an expiry. Assign each non-person identity a named System Owner and technical custodian.

#### Provision and Change

1. The IT Operations Manager shall provision only approved rights. Do not activate access before its approved start time.
2. Use unique identities, approved authentication, managed groups, logging, and appropriate privileged-access restrictions.
3. Configure automatic expiry where supported. Otherwise assign a revocation action with an owner and due time.
4. Record the request, approvals, actual rights, implementer, time, target system, and expiry in [Access Rights Records](access-rights-records.md).
5. A verifier independent of the executor shall check privileged, conflicting, emergency, and manually provisioned rights against approval.
6. Separate approval from implementation for every grant. If infeasible, require independent post-provisioning review for that grant.
7. Complete ordinary approved requests within 5 business days, unless the request specifies a later start.
8. Before a mover receives new rights, remove old rights at the effective change time unless the System Owner approves continued need.
9. Record any temporary overlap, its expiry, conflict assessment, and acceptance where required.

#### Suspend and Revoke

1. Disable involuntary or high-risk departure access at the time the HR Manager and Line Manager direct.
2. Disable suspected compromise access immediately when notified. Do not wait for an ordinary ticket queue.
3. Disable other leaver access no later than the authorised relationship end time, including remote and physical access.
4. Revoke accounts, roles, groups, active sessions, tokens, certificates, keys, delegated grants, and recovery methods as applicable.
5. Coordinate physical credentials with the Facilities Manager. Coordinate compromise response with the SOC Lead.
6. Reassign data, service ownership, scheduled tasks, repositories, and approvals without keeping the former user's access active.
7. Check shared credentials and replace exposed secrets. Preserve retained-data decryption under [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md).
8. Independently verify privileged and high-risk revocations immediately after execution. Record actual disablement times and any failure.
9. Escalate failed revocation immediately to the System Owner, IT Manager, and SOC Lead. Apply isolation until access is removed.

#### Emergency Access and Reconciliation

1. The System Owner or IT Manager shall authorise emergency access where delay would cause unacceptable harm.
2. Limit emergency access to the minimum scope and a maximum of 4 hours. Log actions and notify the SOC Lead.
3. Remove emergency access after use. Review actions and approvals within one business day. Record unauthorised use as a violation.
4. Emergency authorisation is not residual risk acceptance. Apply the acceptance rules to any continuing control exception.
5. Reconcile authoritative identities, approved rights, and live accounts monthly. Check privileged and emergency accounts weekly.
6. Investigate orphaned, dormant, expired, duplicate, shared, and out-of-band accounts. Route review decisions through [Access Rights Review Procedure](access-rights-review-procedure.md).

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
The request shall state the affected population, compensating controls, Risk Owner, expiry, and treatment plan.
Acceptance does not waive applicable law or extend a statutory deadline. Expired acceptance needs a new decision.
Report suspected compromise or disclosure immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The IT Operations Manager checks the objective targets monthly using the outputs below. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and test results of [Access and Identity Security Management](access-and-identity-security-management.md). Its control measures remain authoritative.
The IT Operations Manager owns this procedure and reviews it at least annually, after material incidents, and after relevant legal or technical changes.
The IT Operations Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The IT Director approves changes. These company review intervals are not statutory intervals.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Events, requests, approvals, provisioned rights, disablement times, and verification | [Access Rights Records](access-rights-records.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Identity ownership and relationship changes | [Identity Management Records](identity-management-records.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Emergency use, reconciliation, exceptions, and remediation | Linked service tickets in [Access Rights Records](access-rights-records.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, review, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
