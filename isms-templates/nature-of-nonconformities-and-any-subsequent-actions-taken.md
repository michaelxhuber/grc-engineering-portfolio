# Nature of Nonconformities and any Subsequent Actions Taken

- Type: record
- Requirement: required
- PDCA phase: act
- Artefact ID: ART-AA10614B

This register records the nature of each nonconformity in the Information Security Management System (ISMS) of the organization and each subsequent action.

## Framework mapping

- ISO 27001: 7.5, 10.2
- NIS2: Article 21(2)(f), Article 23
- CIS Controls v8: 18.4, 18.5
- NIST CSF: RS.AN, ID.IM
- NIST RMF: Monitor
- ISO 22301: 10.1
- SOC 2: CC4.2

## Template

### Purpose

This register records the nature of each nonconformity in the Information Security Management System (ISMS) of the organization and each subsequent action. It is the documented information that ISO/IEC 27001:2022 clause 10.2 f) requires. [Results of any Corrective Action](results-of-any-corrective-action.md) holds the results of each corrective action (clause 10.2 g). This register follows the steps in [Corrective Action Procedure](corrective-action-procedure.md) and gives evidence for audit and management review.

In ISO/IEC 27001:2022, clause 10.2 covers nonconformity and corrective action, and clause 10.1 covers continual improvement.

### Scope

This register applies to each nonconformity in the ISMS scope of the organization. A nonconformity can come from internal audit, external audit, a security incident, a control test, supplier assurance, a complaint, or management review. It can be a failure to meet ISO/IEC 27001:2022, an internal policy, a legal requirement, or an ISMS objective.

An Observation or an Opportunity for Improvement does not go into this register. The ISMS Manager logs it in the improvement log, as given in [Corrective Action Procedure](corrective-action-procedure.md) Phase 8. An Observation that becomes a nonconformity gets a new entry in this register.

A missed target or an uncollectible metric in [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md) is not a nonconformity by itself. It goes into this register only when the Chief Information Security Officer (CISO) refers it as a nonconformity.

### Ownership and Responsibilities

The ISMS Manager is the Record Owner of this register. The CISO approves it.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Record the nonconformity | Person who identifies it (all staff) | ISMS Manager | Process Owner | Action Owner |
| Confirm the class and assign the Action Owner | ISMS Manager | CISO | Process Owner | Action Owner |
| Record the correction and the action on the consequences | Action Owner | Process Owner | ISMS Manager | Top Management (for a Major nonconformity) |
| Record the root cause, the similar nonconformities, and the risk ID | Action Owner | Process Owner | ISMS Manager; Risk Owner | None |
| Record the corrective action and its status | Action Owner | Process Owner | ISMS Manager | None |
| Record the verification result | Internal ISMS Auditor (internal audit findings); ISMS Manager (other sources) | CISO | Process Owner | Action Owner |
| Close the entry and record the ISMS change | ISMS Manager | CISO | Process Owner; Risk Owner | Top Management |

The Process Owner owns the process in which the nonconformity occurs. For an internal audit finding, the Process Owner is the auditee. If the ISMS Manager is the Action Owner of a nonconformity from a source other than internal audit, the CISO verifies. The verifier is never the Action Owner.

### Root Cause Analysis Methods

[Corrective Action Procedure](corrective-action-procedure.md) step 3.2 requires a defined method for the root cause. Use one of these methods and name it in the entry.

#### 5-Why Method

Ask "why?" up to five times. Each answer is the basis of the next question. Stop when you find the cause that the organisation can remove.

**Example (NC-2026-001, phishing):**
1. Why did the employee click the phishing link? The employee did not recognise it as phishing.
2. Why did the employee not recognise it? The employee had not completed the mandatory awareness training.
3. Why had the employee not completed the training? Onboarding did not schedule a training assignment.
4. Why did onboarding not schedule an assignment? The HR system had no automatic training assignment.
5. Why did the HR system have no automatic assignment? Nobody set up this step when the HR system was introduced. **Root cause: the onboarding process does not include the training assignment.**

#### Cause-and-Effect Diagram (Ishikawa)

Examine each category of possible causes:
- **People:** training level, awareness, human error, behaviour.
- **Process:** missing controls, unclear responsibilities, missing automation, weak procedures.
- **Technology:** incorrect configuration, missing tools, old systems, integration gaps.
- **Policy:** missing, old, or incomplete policies and procedures.
- **Environment:** physical conditions, external factors, third-party dependencies.
- **Measurement:** missing verification, drift that nobody detected.

### Nonconformity Register

Each entry has one NC ID in the two tables below. The fields agree with [Corrective Action Procedure](corrective-action-procedure.md) Phases 1 to 7.

The rows are examples. They show the register on 2026-03-16. The Risk ID column in the examples shows the scenario ID from [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md) only. An instantiated register records the risk ID from [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md).

#### Nature and Response

| NC ID | Identified | Logged | Source | Class | Clause or control | Requirement not met and evidence | Correction and action on the consequences |
|---|---|---|---|---|---|---|---|
| NC-2025-001 (Example) | 2025-03-14 | 2025-03-17 | Internal audit | Minor nonconformity | A.8.2, A.8.5 | Administrator accounts must use MFA. Audit sample: 3 administrator accounts without MFA. | MFA activated on the 3 accounts on 2025-03-14. Sign-in logs of the 3 accounts reviewed. No misuse found. |
| NC-2025-002 (Example) | 2025-06-10 | 2025-06-12 | Internal audit | Major nonconformity | A.8.13 | Backups must have a restore test. Operations records: no restore test for 14 months. | Restore test done and recorded on 2025-06-13. The restore was complete. |
| NC-2025-003 (Example) | 2025-09-19 | 2025-09-23 | Internal audit | Minor nonconformity | A.5.19, A.5.20 | Supplier contracts must include information security requirements. Audit sample: 4 contracts without these clauses. | The 4 suppliers were told about the requirements in writing on 2025-09-25. The live contracts did not change. |
| NC-2026-001 (Example) | 2026-01-08 | 2026-01-09 | Security incident | Major nonconformity | A.6.3, A.5.17 | New employees must complete awareness training. Incident report: a phishing email led to the compromise of the credentials of one employee who had not done the training. | Password reset, sessions ended, and account monitoring started on 2026-01-08. The employee completed the training on 2026-01-12. |
| NC-2026-002 (Example) | 2026-03-02 | 2026-03-04 | Internal audit | Minor nonconformity | A.7.2, A.7.4 | The server room access log must be kept. Audit sample: no log entries for 3 months. | Log entries started again on 2026-03-02. Badge system data for the 3 months checked. No unauthorised entry found. |
| NC-2026-003 (Example) | 2026-03-02 | 2026-03-04 | Internal audit | Minor nonconformity | A.8.8 | The patch policy must set remediation times for each CVSS severity band. Policy review: no time for CVSS 4.0 to 6.9. | Open CVSS 4.0 to 6.9 findings listed and given a priority on 2026-03-05. |

#### Cause, Action, and Closure

| NC ID | Root cause (method) | Similar nonconformities checked | Risk ID | Evaluation result | Corrective action | Action Owner | Process Owner | Due | Status | Verification | ISMS change |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NC-2025-001 (Example) | No enforced MFA rule when the ISMS started (5-Why) | All privileged accounts in all tenants. None found. | RS-01 | Corrective action necessary | Conditional Access rule enforces MFA. Monthly MFA compliance report. | IT Manager | IT Director | 2025-04-15 | Closed | CA-2025-001: effective, 2025-04-20, Internal ISMS Auditor | Authentication rules updated. The `changes` entry cites NC-2025-001. |
| NC-2025-002 (Example) | No documented test schedule (cause-and-effect) | Restore tests for all backup sets. None found. | RS-15 | Corrective action necessary | Quarterly restore tests in the operations calendar. Escalation when a test is missed. | IT Operations Manager | IT Director | 2025-07-31 | Closed | CA-2025-002: effective, 2025-10-06, Internal ISMS Auditor | Backup procedure updated. The `changes` entry cites NC-2025-002. |
| NC-2025-003 (Example) | The standard contract template has no security requirements (5-Why) | Contract templates for services and licences. Same gap in the licence template. | RS-05 | Corrective action necessary | Security annex added to all contract templates. Supplier onboarding checks the annex. | Legal Counsel | Commercial Director | 2026-03-31 | In progress | Not yet due | Pending (Phase 7) |
| NC-2026-001 (Example) | The onboarding process does not include the training assignment (5-Why) | Onboarding of contractors and temporary staff. Same gap found. | RS-04 | Corrective action necessary | Automatic training assignment in the HR system for all new starters. Onboarding checklist updated. | IT Manager | HR Manager | 2026-04-30 | In progress | Not yet due | Pending (Phase 7) |
| NC-2026-002 (Example) | Pending | Pending | RS-19 | Pending | Pending | Facilities Manager | COO | Set by the approved plan | Open | Not yet due | Pending (Phase 7) |
| NC-2026-003 (Example) | Pending | Pending | RS-09 | Pending | Pending | IT Operations Manager | IT Director | Set by the approved plan | Open | Not yet due | Pending (Phase 7) |

The Verification column gives the CA ID, the result, the date, and the verifier. [Results of any Corrective Action](results-of-any-corrective-action.md) holds the verification basis and the evidence.

### Status Definitions

| Status | Meaning |
|---|---|
| Open | The entry is logged. The Process Owner has not yet approved the plan. |
| In progress | The Process Owner approved the plan. The corrective action is not yet complete. |
| Awaiting verification | The corrective action is complete, or the entry has a "no action beyond the correction" result. The verification is not yet complete. |
| Reopened | The verification result is "not effective", or the "no action" reason is not valid. The Action Owner repeats Phases 3 to 5 with a revised plan and a new due date. |
| Closed | The verification result is "effective". The ISMS Manager closed the entry. |
| Risk accepted | A decision not to remediate is recorded. The entry gives the acceptance reference. |

### Completion Instructions

1. Complete all fields that apply. Write `N/A` and a reason when a field does not apply.
2. Log each entry within 5 business days of identification.
3. Name the root cause method in the Root cause field.
4. Record each Similar nonconformities checked field with the areas that were checked, also when nothing was found.
5. Identify the preparer and the reviewer of each entry.

### No Action and Decisions Not to Remediate

The register has two different cases. Do not record them in the same way.

1. **No action beyond the correction.** The Action Owner records this evaluation result and its reason, as given in [Corrective Action Procedure](corrective-action-procedure.md) step 3.5. Phases 4 and 5 do not apply. The verifier confirms the correction and the reason in Phase 6. The entry closes only after a verification with the result "effective".
2. **Decision not to remediate.** This decision leaves a nonconformity uncorrected or leaves its cause in place. It is a risk-acceptance decision. It follows the section "Decision Not to Remediate" in [Corrective Action Procedure](corrective-action-procedure.md). The signers and the expiry rules in [Risk Acceptance Criteria](risk-acceptance-criteria.md) apply. The entry gives the acceptance reference from [Results of Risk Treatment Process](results-of-risk-treatment-process.md). The status is Risk accepted.

### Review, Retention, and Protection

The ISMS Manager reviews the open entries at each internal audit cycle and escalates overdue plans and actions, as given in [Corrective Action Procedure](corrective-action-procedure.md). The ISMS Manager reports the trends in nonconformities and corrective actions into [Management Review Procedure](management-review-procedure.md) as the clause 9.3.2 d) 1) input.

Keep all entries, also closed entries and entries with the status Risk accepted. Retain each entry for at least 3 years after its closure, or after the most recent management review that used it, whichever is later. A longer period in [Documents and Records Policy](documents-and-records-policy.md) has priority. Keep this register in the approved ISMS repository. Give access that agrees with its classification.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
