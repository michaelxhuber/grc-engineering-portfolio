# Change Control Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-AEDD4A08

This procedure implements Change and Configuration Management Policy for the organization.

## Framework mapping

- ISO 27002: 8.32, 8.9, 5.37, 8.6, 5.29
- CIS Controls v8: 4.2, 4.1
- NIS2: Article 21(2)(e)
- NIST CSF: PR.PS-01
- ISO 27001: 6.3, 8.1
- SOC 2: CC3.4, CC8.1

## Template

### Purpose

This procedure implements [Change and Configuration Management Policy](change-and-configuration-management-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Record prior authorisation, risk assessment, tests, and rollback criteria for 100% of production changes.
- Review 100% of emergency changes through the CAB within 3 business days of implementation.
- Complete 100% of post-implementation reviews within 5 business days of implementation or rollback.
- Update 100% of affected configuration and operating records before change closure.

The Change Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers changes to production systems, services, networks, cloud resources, security settings, and associated documentation.
Supplier changes use the same process. Changes to the ISMS itself also assess purpose, consequences, resources, and responsibilities.

### Roles & Responsibilities

The Change Manager is the Process Owner and the Document Owner of this procedure. The IT Director approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Request and assess change | System Owner | Change Manager | Process Owner; ISMS Manager | IT Operations Manager |
| Authorise standard catalogue and normal changes | CAB | CAB | System Owner | IT Manager |
| Authorise emergency implementation | Change Manager | Chief Information Security Officer (CISO) or IT Manager (the recorded authoriser) | System Owner; ISMS Manager | CAB |
| Implement and record | IT Operations Manager | System Owner | Change Manager | Process Owner |
| Independently verify tests and service acceptance | Verifier (independent of the implementer) | System Owner | Process Owner; ISMS Manager | Change Manager |
| Review, update records, and close | Change Manager | Change Manager | System Owner; ISMS Manager | IT Manager |

### Prerequisites & Inputs

- The requirements in [Change and Configuration Management Policy](change-and-configuration-management-policy.md).
- The proposed purpose, affected assets, service needs, requester, owner, dependencies, and planned window.
- Baselines and configuration records under [Configuration Management Procedure](configuration-management-procedure.md).
- Operating instructions under [Information Processing Facilities Operating Procedures](information-processing-facilities-operating-procedures.md) and capacity under [Capacity Requirements](capacity-requirements.md).
- The assessment method in [Risk Assessment Criteria](risk-assessment-criteria.md) and any required acceptance under [Risk Acceptance Criteria](risk-acceptance-criteria.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Define the Approval Forum

The Change Advisory Board (CAB) is a forum defined only in this procedure. It is not an additional canonical ISMS forum.
The Chief Information Security Officer (CISO) gives the security approvals stated below. The IT Director approves this procedure.

1. The Change Manager chairs the CAB and records its decisions. The CAB reviews normal changes weekly and can meet for urgent decisions.
2. Its required members are the Change Manager, IT Operations Manager, ISMS Manager, and affected Process Owner.
3. Each required member or an authorised replacement shall participate before a normal change or catalogue entry is approved.
4. Record replacements, their authority, attendance, votes, conditions, and reasons. Every participating required member shall agree to approval.
5. A requester or implementer shall not approve their own change. Replace a conflicted member with an independent System Owner or IT Manager.
6. Record the replacement's equivalent decision authority. If independent approval cannot be obtained, do not approve the change.
7. The ISMS Manager reviews security impact. High and Critical risk changes need CISO security approval before the CAB decision.
8. CAB approval and CISO security approval authorise a change. Neither replaces residual risk acceptance.

#### Classify, Assess, and Plan

| Change type | Conditions | Authorisation and review |
|---|---|---|
| Standard | Routine, repeatable, Low risk, within a tested catalogue entry | CAB catalogue approval; no individual CAB vote within those limits |
| Normal | New change or outside catalogue limits | Full assessment and CAB approval before implementation |
| Emergency | Urgent incident or security threat where normal delay would cause unacceptable harm | Prior CISO or IT Manager authorisation; CAB review within 3 business days |

1. Submit a unique service ticket with purpose, scope, requester, System Owner, business need, window, implementation steps, and communications.
2. Submit normal changes at least 5 business days before the requested window. This lead time does not permit implementation without approval.
3. The Change Manager shall classify each request. Reject incomplete requests rather than using the emergency route for convenience.
4. Assess confidentiality, integrity, availability, privacy, dependencies, capacity, continuity, recovery, supplier impact, and legal duties.
5. Use likelihood 1 to 5 multiplied by impact 1 to 5 under [Risk Assessment Criteria](risk-assessment-criteria.md). Record rationale and residual exposure.
6. The risk bands are Low 1–4, Medium 5–9, High 10–16, and Critical 17–25. Change type is a separate classification.
7. Plan resources, responsibilities, user communication, test cases, success criteria, stop conditions, and rollback before approval.
8. For an ISMS change, record its purpose, consequences, effect on system integrity, resources, and allocation of responsibilities.
9. Test the proposed change in an appropriate controlled environment before production. Record security, functional, and recovery results.
10. High and Critical changes need extended security testing or scanning suitable for their exposure before the CAB vote.
11. Assess secure configurations of end-user devices and network infrastructure where affected. Apply the approved baseline and record approved deviations.
12. For a standard change, record the catalogue ID, assessed limits, test evidence, instructions, and the individual execution ticket.
13. The CAB shall review and reapprove the standard catalogue annually. An expired entry cannot authorise a standard execution.
14. Reclassify a change that exceeds its catalogue limits as Normal or Emergency. Do not inherit approval from a similar change.
15. Obtain required residual risk acceptance before knowingly continuing an exposure. Critical acceptance is exceptional and follows [Risk Acceptance Criteria](risk-acceptance-criteria.md).

#### Implement, Verify, and Roll Back

1. The Change Manager shall confirm authorisation, required acceptance, readiness, backups, communications, and the approved window before implementation.
2. The IT Operations Manager shall verify recovery copies and record backup identifiers before changing affected systems or configurations.
3. Keep security controls effective during disruption. Record compensating controls and continuity arrangements when a change interrupts protection.
4. Implement only the approved scope and steps. Record actor, time, commands or version, result, and deviations in the ticket.
5. A material scope change needs reassessment and new authorisation before further implementation.
6. The System Owner shall name a verifier independent of the implementer. Verify security, function, integrity, capacity, and business-process acceptance.
7. Apply documented stop or rollback criteria immediately when met. The Change Manager coordinates rollback under the approved plan.
8. Do not wait for a future CAB meeting to execute pre-authorised protective rollback. Record the decision and verify the restored baseline.
9. Report unexpected security exposure through [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md). Track failed changes and root causes.
10. Update configuration versions and asset relationships through [Configuration Management Procedure](configuration-management-procedure.md). Update affected SOPs before closure.
11. The Change Manager shall complete a review within 5 business days of implementation or rollback, including failed changes.
12. Record objectives achieved, test results, service acceptance, incidents, residual actions, lessons, and closure approval.

#### Handle Emergencies and Report

1. Record CISO or IT Manager authorisation before an emergency change. State the harm from delay and minimum necessary scope.
2. Preserve available impact, test, rollback, and evidence safeguards. Record unavoidable limitations and interim controls.
3. Complete retrospective documentation and CAB review within 3 business days of implementation.
4. Retrospective review does not make an unauthorised implementation authorised. Record any violation and corrective action.
5. Authorisation to act urgently does not waive risk acceptance or legal obligations. Record any continuing exposure through the acceptance process.
6. Report success, failures, rollback, unauthorised changes, emergency frequency, and overdue reviews monthly to the IT Manager and CISO.
7. Compare actual configurations with approved changes under [Configuration Management Procedure](configuration-management-procedure.md). Investigate unexplained changes.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
Record the scope, compensating controls, Risk Owner, expiry, and treatment plan before knowingly continuing an accepted exposure.
Operational authorisation does not replace residual risk acceptance. Acceptance does not waive law or extend statutory deadlines.
Report suspected compromise immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The Change Manager checks the objective targets monthly using the output records. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and tests of [Change Management Oversight](change-management-oversight.md). Its control measures remain authoritative.
The Change Manager owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The Change Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The IT Director approves changes. Company targets and review intervals do not replace legal requirements.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Request, risk, approvals, tests, rollback, implementation, independent verification, and closure | Controlled change ticket and [Configuration Logs](configuration-logs.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| CAB attendance, conflict replacements, decisions, and catalogue approvals | Controlled CAB decision log linked from [Configuration Logs](configuration-logs.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Baselines, configuration versions, asset links, and updated instructions | Records under [Configuration Management Procedure](configuration-management-procedure.md) and [Information Processing Facilities Operating Procedures](information-processing-facilities-operating-procedures.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect records against unauthorised access and alteration. Apply legal holds before record disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
