# Corrective Action Procedure

- Type: procedure
- Requirement: required
- PDCA phase: act
- Artefact ID: ART-D51CC2FB

This procedure defines how the organization reacts to a nonconformity in the Information Security Management System (ISMS).

## Framework mapping

- ISO 27001: 10.1, 10.2
- ISO 22301: 10.1, 10.2
- NIS2: Article 21(2)(f)
- SOC 2: CC4.2

## Template

### Purpose

This procedure defines how the organization reacts to a nonconformity in the Information Security Management System (ISMS). The organization controls and corrects each nonconformity, deals with its consequences, eliminates its cause, and verifies that the action is effective. The procedure also defines how the organization records and acts on opportunities for continual improvement. It implements [Information Security Policy](information-security-policy.md). It gives the executable steps for the tracking of corrective and improvement actions in [ISMS Review and Monitoring](isms-review-and-monitoring.md).

In ISO/IEC 27001:2022, clause 10.2 covers nonconformity and corrective action, and clause 10.1 covers continual improvement. ISO 22301:2019 uses the opposite numbers for the same two topics. This procedure keeps reactive correction (Phases 1 to 7) separate from proactive improvement (Phase 8).

### Objective

- Log 100% of nonconformities in the register within 5 business days of identification.
- Complete the cause analysis and the corrective-action plan within 20 business days for a Major nonconformity. The limit for a Minor nonconformity is 40 business days. Each limit starts on the date of the register entry.
- Verify the effectiveness of each corrective action before closure. The target is zero recurrence of the same root cause within 12 months of closure.
- Log 100% of Observations and Opportunities for Improvement in the improvement log within 5 business days of receipt.

**Measure of achievement.** This procedure meets its objective in a period when these three conditions are true:

- 100% of executions produce every applicable output in Outputs & Records. The record of an execution states why an output does not apply.
- At least 95% of executions complete within the timescales in Procedure.
- No execution is missing its evidence.

The ISMS Manager records each shortfall as a deviation. The ISMS Manager raises a recurring shortfall as a nonconformity under this procedure.

### Scope

This procedure covers nonconformities in the entire ISMS. A nonconformity can come from internal audit, external audit, a security incident, a control test, supplier assurance, a complaint, or management review. This procedure also covers the four audit finding classes and the improvement opportunities that are raised against the ISMS.

A missed target or an uncollectible metric in [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md) is not a nonconformity by itself. The Chief Information Security Officer (CISO) decides whether such a result needs action under this procedure. A result that the CISO refers enters this procedure as a nonconformity or as an improvement, as the CISO decides.

### Roles & Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Log the nonconformity | Person who identifies it (all staff) | ISMS Manager | Process Owner | Action Owner |
| Confirm the class and assign the Action Owner | ISMS Manager | CISO | Process Owner | Action Owner |
| Control and correct the nonconformity and deal with its consequences | Action Owner | Process Owner | ISMS Manager | Top Management (for a Major nonconformity) |
| Determine the cause and similar nonconformities | Action Owner | Process Owner | ISMS Manager; Risk Owner | None |
| Approve and resource the corrective action | Process Owner | ISMS Manager | Risk Owner | Top Management |
| Implement the corrective action | Action Owner | Process Owner | ISMS Manager | None |
| Verify effectiveness | Internal ISMS Auditor (internal audit findings); ISMS Manager (other sources) | CISO | Process Owner | Action Owner |
| Close the register entry and update the ISMS | ISMS Manager | CISO | Process Owner; Risk Owner | Top Management |
| Prepare a decision not to remediate | ISMS Manager | Signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level | Process Owner | CISO |
| Log and decide improvement opportunities | ISMS Manager (log); Process Owner (decide) | ISMS Manager | Control Owner; Process Owner | Top Management |
| Implement and verify improvement actions | Action Owner (implement); Internal ISMS Auditor (verify internal audit items); ISMS Manager (verify other items) | CISO | Process Owner; Control Owner | Top Management |

[Roles and Responsibilities](roles-and-responsibilities.md) defines each role. The Process Owner owns the process in which the nonconformity occurs. For an internal audit finding, the Process Owner is the auditee.

### Prerequisites & Inputs

- Nonconformity sources: [Audit Reports](audit-reports.md), [Information Security Incident Reports](information-security-incident-reports.md), control test results from [ISMS Review and Monitoring](isms-review-and-monitoring.md), and results that the CISO refers from [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md).
- The nonconformity register [Nature of Nonconformities and any Subsequent Actions Taken](nature-of-nonconformities-and-any-subsequent-actions-taken.md) and the ISMS action tracker.
- The current risk assessment in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and the [Information Security Objectives](information-security-objectives.md). Each nonconformity and each improvement is related to the risk or objective that it affects.
- [Risk Acceptance Criteria](risk-acceptance-criteria.md), for a decision not to remediate.

### Procedure

#### Finding Classes and Time Limits

This procedure owns the response times for corrective action. Other ISMS artefacts link to these times and do not set their own.

| Class | Handling | Time limit |
|---|---|---|
| Major nonconformity | Phases 1 to 7 | Cause analysis and plan within 20 business days of the register entry |
| Minor nonconformity | Phases 1 to 7 | Cause analysis and plan within 40 business days of the register entry |
| Observation | Phase 8. The Process Owner decides whether preventive action is necessary. | Log entry within 5 business days of receipt. Decision within 20 business days of the log entry. |
| Opportunity for Improvement | Phase 8 | Log entry within 5 business days of receipt |

An internal audit finding keeps the class that the [audit report](audit-reports.md) gives it. The ISMS Manager classifies a nonconformity from another source as Major or Minor with the class definitions in [Audit Reports](audit-reports.md). An Observation that becomes a nonconformity enters Phase 1 as a new nonconformity.

The approved plan sets the due date for the implementation. The due date shall be in proportion to the effects of the nonconformity and the level of the affected risk. The due date shall be no later than 90 calendar days after plan approval for a Major nonconformity and 180 calendar days for a Minor nonconformity. Only the CISO can approve a later due date, with a documented reason.

#### Phase 1: Identify and Log
1.1 The person who identifies a nonconformity shall record it in [Nature of Nonconformities and any Subsequent Actions Taken](nature-of-nonconformities-and-any-subsequent-actions-taken.md) within 5 business days.

1.2 The entry shall state the requirement that is not met, the evidence, the source, and the date of identification.

1.3 The ISMS Manager shall confirm the class of the nonconformity. The ISMS Manager shall assign an Action Owner and record the Process Owner.

#### Phase 2: React to the Nonconformity (ISO/IEC 27001 10.2 a)
2.1 The Action Owner shall take action to control and correct the nonconformity.

2.2 The Action Owner shall deal with the consequences of the nonconformity. Examples are restored access, repeated tests, or informed affected parties.

2.3 The Action Owner shall record the correction, the action on the consequences, and the date in the register entry.

#### Phase 3: Evaluate the Need for Action (ISO/IEC 27001 10.2 b)
3.1 The Action Owner shall review the nonconformity and its evidence.

3.2 The Action Owner shall determine the root cause with a defined method, for example 5 Whys or cause-and-effect analysis.

3.3 The Action Owner shall determine whether similar nonconformities exist or could occur in other processes, controls, or locations. The Action Owner shall record the areas that were checked.

3.4 The Action Owner shall record the affected risk ID from [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) in the register entry.

3.5 The Action Owner shall record the result of the evaluation: corrective action is necessary, or no action beyond the correction is necessary. A "no action" result shall state the reason, for example that the correction already eliminated the cause.

3.6 After a "no action" result, Phases 4 and 5 do not apply. The nonconformity goes directly to Phase 6 for verification of the correction and the reason.

#### Phase 4: Plan the Corrective Action
4.1 The Action Owner shall propose a corrective action that eliminates the cause, so that the nonconformity does not recur or occur elsewhere.

4.2 The corrective action shall be appropriate to the effects of the nonconformity.

4.3 The Process Owner shall approve the plan within the time limit for its class. The plan states the Action Owner, the due date, the resources, and the verification method.

4.4 The Process Owner shall consult the Risk Owner when the action changes a risk treatment.

#### Phase 5: Implement (ISO/IEC 27001 10.2 c)
5.1 The Action Owner shall implement the corrective action by the due date.

5.2 The Action Owner shall record the completion and the evidence in the ISMS action tracker.

#### Phase 6: Review Effectiveness (ISO/IEC 27001 10.2 d)
6.1 For an internal audit finding, the Internal ISMS Auditor shall verify the effectiveness of the completed action, as given in [Internal Audit Procedure](internal-audit-procedure.md) Phase 6.

6.2 For a nonconformity from another source, the ISMS Manager shall verify the effectiveness. If the ISMS Manager is the Action Owner, the CISO shall verify.

6.3 The verifier shall not be the Action Owner of the action.

6.4 The verifier shall verify at least 30 calendar days after implementation, or after one full operating cycle of the control if that is longer. The verifier shall confirm with objective evidence that the action eliminated the cause. After a "no action" result, the verifier shall confirm with objective evidence that the correction is complete and that the recorded reason is valid. The verifier shall record the verification basis and the result in [Results of any Corrective Action](results-of-any-corrective-action.md).

6.5 If the action did not eliminate the cause, or if the "no action" reason is not valid, the verifier shall reopen the nonconformity. The Action Owner shall repeat Phases 3 to 5 with a revised plan and a new due date.

6.6 The ISMS Manager shall close the register entry only after a verification with the result "effective".

#### Phase 7: Update the ISMS (ISO/IEC 27001 10.2 e)
7.1 The ISMS Manager shall determine whether the nonconformity or the action needs a change to the ISMS. Examples are a change to a policy, procedure, control, risk assessment, objective, or the [Statement of Applicability (SoA)](statement-of-applicability-soa.md).

7.2 The ISMS Manager shall make each change through document control in [Documents and Records Policy](documents-and-records-policy.md). The `changes` entry of the changed artefact shall reference the nonconformity ID.

7.3 The ISMS Manager shall give the Risk Owner the result of the corrective action, so that the Risk Owner can reassess the affected risk.

#### Phase 8: Continual Improvement (ISO/IEC 27001 10.1)
8.1 The ISMS action tracker is a controlled ISMS record. The ISMS Manager is its Record Owner, and [Documents and Records Policy](documents-and-records-policy.md) applies to it. The ISMS Manager shall keep an improvement log in the ISMS action tracker. The log records each Observation, each Opportunity for Improvement, and each other improvement proposal where no nonconformity exists.

8.2 The ISMS Manager shall log each item within 5 business days of receipt. Each entry states the source, the description, the affected risk or objective, and the Process Owner.

8.3 For each Observation, the Process Owner shall decide within 20 business days of the log entry whether preventive action is necessary. The Process Owner shall record the decision and the reason.

8.4 The ISMS Manager shall route each material improvement through [Management Review Procedure](management-review-procedure.md) for priority and resources.

8.5 For each Opportunity for Improvement and each other improvement proposal, the Process Owner shall decide whether to implement it. The Process Owner shall record the decision and the reason. For a material improvement, the Process Owner shall decide after the routing in 8.4. An improvement that addresses an opportunity of the ISMS as a whole goes to the CISO. If the CISO decides to plan an action for it, the action goes into the section Opportunity Actions of the [Risk Treatment Plan](risk-treatment-plan.md) before implementation. The improvement log entry refers to its Opportunity ID.

8.6 For each Observation that needs preventive action and each improvement that the Process Owner approves, the ISMS Manager shall record an Action Owner and a due date in the ISMS action tracker.

8.7 The Action Owner shall implement the action by the due date. The Action Owner shall record the completion and the evidence in the ISMS action tracker.

8.8 For an Observation or an Opportunity for Improvement from an internal audit, the Internal ISMS Auditor shall verify the effectiveness of the completed action, as given in [Internal Audit Procedure](internal-audit-procedure.md) Phase 6. For an improvement action from another source, the ISMS Manager shall verify the effectiveness with objective evidence. If the ISMS Manager is the Action Owner of the improvement action, the CISO shall verify it. The verifier shall record the verification basis and the result in the ISMS action tracker.

8.9 The ISMS Manager shall close the improvement log entry only after a verification with the result "effective", or after a decision that no action is necessary.

8.10 The ISMS Manager shall relate each improvement to the risks or objectives that it affects. Thus each improvement feeds the next planning cycle.

8.11 The ISMS Manager shall report the trends in nonconformities, corrective actions, and improvements into [Management Review Procedure](management-review-procedure.md). Top Management uses this input to judge the suitability, adequacy, and effectiveness of the ISMS.

#### Decision Not to Remediate
A decision not to remediate leaves a nonconformity uncorrected or leaves its cause in place. This decision is a risk-acceptance decision.

1. The ISMS Manager shall prepare the request and record it against the affected risk.
2. The required signers are the signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level of the residual risk. This procedure adds no signer.
3. The acceptance conditions, the maximum period, and the expiry rules in [Risk Acceptance Criteria](risk-acceptance-criteria.md) apply.
4. The ISMS Manager shall record the decision in [Results of Risk Treatment Process](results-of-risk-treatment-process.md) and the acceptance reference in the register entry.

#### Exceptions and Escalation
The ISMS Manager shall escalate an overdue plan or an overdue action to the CISO. The ISMS Manager shall also escalate an action that is not effective after its second verification.

The CISO shall report each unresolved escalation to Top Management in the ISMS Steering Committee.

#### Review
The ISMS Manager owns this procedure. The CISO approves it.
The ISMS Manager shall review this procedure annually. The ISMS Manager shall also review it after the recurrence of a nonconformity that was closed before.

The review shall evaluate the effectiveness of this procedure with three measures:

- On-time logging rate. The target is 100%.
- Plan timeliness against the time limits for each class. The target is at least 95%.
- Recurrence rate. The target is zero recurrence of the same root cause within 12 months of closure.

The ISMS Manager shall measure these values in each review cycle. The ISMS Manager shall report them into [Management Review Procedure](management-review-procedure.md).

Each review shall ask whether this procedure is still effective. Each review shall also ask whether this procedure can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle. This rule applies also when no nonconformity exists.

### Outputs & Records

These records are the documented information that ISO/IEC 27001 10.2 requires. They give evidence of the nature of each nonconformity, the subsequent actions, and the results of each corrective action.

| Output | Record artefact | Retention |
|---|---|---|
| Nonconformity register entries: nature, correction, cause, similar nonconformities, and actions | [Nature of Nonconformities and any Subsequent Actions Taken](nature-of-nonconformities-and-any-subsequent-actions-taken.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Corrective action results and effectiveness verification | [Results of any Corrective Action](results-of-any-corrective-action.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Decisions not to remediate | [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Improvement log entries, decisions, actions, and effectiveness verification | ISMS action tracker | Per [Documents and Records Policy](documents-and-records-policy.md) |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
