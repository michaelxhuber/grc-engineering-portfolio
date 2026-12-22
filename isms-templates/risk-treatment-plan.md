# Risk Treatment Plan

- Type: record
- Requirement: required
- PDCA phase: plan
- Artefact ID: ART-EED88DB5

This plan records how the organization treats each information security risk.

## Framework mapping

- ISO 27001: 6.1.1, 6.1.3, 8.3, 5.3, 9.1
- NIS2: Article 21(2)(a), Article 21(1)
- NIST CSF: ID.RA-06, ID.RA-05, GV.RM-02, DE.CM, RS.MA-01
- NIST RMF: Select
- SOC 2: CC5.1, CC9.1

## Template

### Purpose

This plan records how the organization treats each information security risk. It is the risk treatment plan that ISO/IEC 27001:2022 6.1.3 e requires. It gives the treatment option, the actions and controls, the owners, the target dates, and the target residual risk for each risk.

This plan also plans the actions that address the opportunities of the ISMS (ISO/IEC 27001:2022 6.1.1 d and e). It is the only artefact that plans these actions.

The risks come from the [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md). The [Risk Management Policy](risk-management-policy.md) sets the requirements for treatment. The [Risk Assessment Criteria](risk-assessment-criteria.md) give the scores and risk levels. The [Risk Acceptance Criteria](risk-acceptance-criteria.md) give the acceptance authority. [Roles and Responsibilities](roles-and-responsibilities.md) defines the roles.

### Scope

This plan covers each risk in the risk register with the decision Treat, Avoid, or Share. It also covers every Retain (Accept) decision. For a Retain row, write N/A in Actions and Controls ([Risk Acceptance Criteria](risk-acceptance-criteria.md); ISO/IEC 27001:2022 6.1.3 f). The risks are in the [Scope of the ISMS](scope-of-the-isms.md).

This plan also covers each opportunity that the ISMS Manager records in the section Opportunity Actions.

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Select the treatment option and the controls | Risk Owner | Risk Owner | ISMS Manager; Control Owners; System Owners | Chief Information Security Officer (CISO) |
| Compare the controls with Annex A and update the Statement of Applicability | ISMS Manager | CISO | Control Owners | Risk Owners |
| Approve the treatment plan for a risk | Risk Owner | Risk Owner | ISMS Manager | CISO |
| Implement a treatment action | Action Owner | Risk Owner | Control Owners | ISMS Manager |
| Monitor and report treatment progress | ISMS Manager | CISO | Action Owners | Top Management |
| Plan an action to address an opportunity | ISMS Manager | CISO | Process Owners | Top Management |
| Implement an opportunity action | Action Owner | CISO | Process Owners | ISMS Manager |
| Maintain and approve this plan | ISMS Manager | CISO | None | None |

The Risk Owner approves the treatment plan and accepts the residual risk for each risk (ISO/IEC 27001:2022 6.1.3 f). The last row applies the rule for ISMS registers and records in [Roles and Responsibilities](roles-and-responsibilities.md).

### Treatment Options

The Decision column of the [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) uses the same four options. The Typical Use (guidance) column is guidance only.

| Option | Decision | Description | Typical Use (guidance) |
|---|---|---|---|
| **Modify** | Treat | Add or improve controls to reduce the likelihood or the impact. | Medium, High, or Critical risk where the cost is proportionate |
| **Avoid** | Avoid | Stop or change the activity that causes the risk. | Critical or High risk where controls cannot reduce it enough |
| **Share** | Share | Give defined consequences to an insurer or a supplier. Accountability stays with the organization. | Medium or High risk where a third party adds capability |
| **Retain** | Accept | Accept the residual risk with no further action. | Risk within the authority of the [Risk Acceptance Criteria](risk-acceptance-criteria.md) |

### Risk Treatment Register

Record one row for each treated risk. The Risk ID and the RS ID are the same as in the [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md). Each control reference is an Annex A control in the [Statement of Applicability (SoA)](statement-of-applicability-soa.md), or another named control. Record a necessary control outside Annex A in the section Necessary Controls Outside Annex A of the [Statement of Applicability (SoA)](statement-of-applicability-soa.md).

| Risk ID | RS ID | Current Risk | Option and Rationale | Actions and Controls | Action Owner | Resources and Dependencies | Target Date | Evidence and Effectiveness Test | Target Residual Risk | Risk Owner Approval | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [R-###] | [RS-xx] | [L×I = score, level] | [Modify / Avoid / Share / Retain, and why] | [Actions; control references] | [Role] | [Budget, people, suppliers, prerequisites] | [Date] | [Evidence and test method] | [L×I = score, level] | [Role, date] | [Planned / Active / Blocked / Complete] |
| Example | RS-01 | 3×5 = 15, High | Modify. Administrator accounts without multi-factor authentication give the highest exposure. | Enforce multi-factor authentication for all administrator accounts (A.8.5). Review privileged access each quarter (A.8.2). | IT Manager | Identity platform licence; IT Operations Manager time | [Date] | Configuration report; sample test of 10 administrator logins | 1×5 = 5, Medium | [Risk Owner, date] | Planned |
| Example | RS-09 | 4×4 = 16, High | Modify. Exposed systems miss security patches after the CVSS remediation deadline. | Patch exposed systems within the remediation deadline (A.8.8). Scan exposed systems each month (A.8.8). | IT Operations Manager | Maintenance windows; scanner licence | [Date] | Monthly scan report with no overdue patch | 2×4 = 8, Medium | [Risk Owner, date] | Active |
| Example | RS-25 | 1×4 = 4, Low | Retain. Network segregation (A.8.22) and networks security (A.8.20) are Implemented in the SoA and limit lateral movement. More treatment costs more than the expected benefit. | N/A | N/A | N/A | N/A | Firewall rule review report and network segment diagram at each acceptance review | 1×4 = 4, Low | [Risk Owner, date] | Complete |

The rows labelled Example are not treatment decisions. Delete them on instantiation.

#### Opportunity Actions

Record one row for each opportunity that the ISMS addresses (ISO/IEC 27001:2022 6.1.1). The sources are the opportunities for continual improvement from the [Management Review Procedure](management-review-procedure.md), the [External and Internal Issues](external-and-internal-issues.md), the [Requirements of Interested Parties](requirements-of-interested-parties.md), and the Opportunities for Improvement from the [Internal Audit Procedure](internal-audit-procedure.md). An Opportunity for Improvement goes into this section only when the CISO decides to plan an action for it.

| Opportunity ID | Source | Opportunity | Actions | Action Owner | Resources and Dependencies | Target Date | Evaluation of Effectiveness | CISO Approval | Status |
|---|---|---|---|---|---|---|---|---|---|
| [OPP-###] | [Source and reference] | [Expected benefit to the ISMS] | [Actions] | [Role] | [Budget, people, suppliers, prerequisites] | [Date] | [Measure and method] | [CISO, date] | [Planned / Active / Blocked / Complete] |
| Example | Management review, opportunity for continual improvement | Automated evidence collection shortens the preparation of the input pack. | Export the KPI data for the input pack from the monitoring tool. | ISMS Manager | Monitoring tool licence; IT Operations Manager time | [Date] | Preparation time of the next input pack against the last input pack | [CISO, date] | Planned |

The row labelled Example is not an opportunity decision. Delete it on instantiation.

The column rules for Target Date and Status apply to opportunity actions. The CISO approves the row before the actions start. The ISMS Manager evaluates the effectiveness of each completed action with its measure (ISO/IEC 27001:2022 6.1.1 e 2). The ISMS action tracker entry of each opportunity action refers to its Opportunity ID. A process-level improvement that the Process Owner approves under the [Corrective Action Procedure](corrective-action-procedure.md) stays in the improvement log.

#### Column Rules

1. **Risk states.** Use the risk matrix of the [Risk Assessment Criteria](risk-assessment-criteria.md). Use only the risk levels Low (1–4), Medium (5–9), High (10–16), and Critical (17–25).
2. **Actions and Controls.** Compare the selected controls with Annex A (ISO/IEC 27001:2022 6.1.3 c). Confirm that no necessary control is omitted (6.1.3 c). Record each new or changed control in the [Statement of Applicability (SoA)](statement-of-applicability-soa.md) (6.1.3 d). Record the justification and the implementation status of each control in the SoA (6.1.3 d).
3. **Target Date.** Each action has one Action Owner and one target date.
4. **Risk Owner Approval.** The Risk Owner approves the row before the actions start (6.1.3 f).
5. **Status.** Use Planned, Active, Blocked, or Complete for a treatment action. [Results of Risk Treatment Process](results-of-risk-treatment-process.md) uses the same words. These words describe an action. The SoA implementation status words (Implemented, In Progress, Planned, Not Started) describe a control.

### Residual Risk Acceptance

When the actions are complete, the ISMS Manager reassesses the risk and records the verified residual risk. The roles in the table sign the acceptance of the residual risk. The [Risk Acceptance Criteria](risk-acceptance-criteria.md) give the maximum period and the review frequency for each risk level.

| Risk Level | Score | Required Signers |
|---|---|---|
| Low | 1–4 | Risk Owner |
| Medium | 5–9 | Risk Owner **and** Business Function Head |
| High | 10–16 | Risk Owner **and** CISO **and** Accountable Executive |
| Critical | 17–25 | Top Management, recorded in ISMS Steering Committee minutes, **and** Risk Owner. Normally not accepted. |

Each role joined by **and** must sign. A residual risk that is above the target residual risk needs more treatment or acceptance at its actual risk level. Record the results of treatment in the [Results of Risk Treatment Process](results-of-risk-treatment-process.md) (ISO/IEC 27001:2022 8.3).

### Monitoring and Measurement

The ISMS Manager measures and analyses treatment progress each month (ISO/IEC 27001:2022 9.1). The CISO evaluates the results. The CISO reports them to Top Management in the ISMS Steering Committee.

| Measure | Method or Formula | Source | Analysed | Evidence Retained |
|---|---|---|---|---|
| Actions complete by the target date, in percent | (Actions due in the month and complete by their target date ÷ actions due in the month) × 100. N/A when no action is due in the month. | This register | Each month | Monthly measurement report |
| Overdue actions, by risk level | Count of open actions after their target date, for each risk level | This register | Each month | Monthly measurement report |
| Effectiveness tests passed, in percent | (Tests due in the month and passed ÷ tests due in the month) × 100. N/A when no test is due in the month. | Evidence and Effectiveness Test column | Each month | Test evidence and monthly measurement report |
| Opportunity actions complete by the target date, in percent | (Opportunity actions due in the month and complete by their target date ÷ opportunity actions due in the month) × 100. N/A when no opportunity action is due in the month. | Opportunity Actions | Each month | Monthly measurement report |
| Risks with a verified residual risk above the target | Count of risks with a verified residual risk score above the target score | [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Each month and before each management review | Results of Risk Treatment Process |

The ISMS Manager keeps each monthly measurement report in the approved ISMS repository as documented evidence of the results (9.1).

#### Residual Risk Summary

Count each risk once, at its target or verified residual risk level.

| Risk Level | Score | Planned Count | Verified Count | Accepted | Awaiting Acceptance | Above Target |
|---|---|---:|---:|---:|---:|---:|
| Critical | 17–25 | | | | | |
| High | 10–16 | | | | | |
| Medium | 5–9 | | | | | |
| Low | 1–4 | | | | | |

The ISMS Manager gives this summary to the [Management Review Procedure](management-review-procedure.md) (ISO/IEC 27001:2022 9.3.2).

### Completion Instructions

1. Copy the Risk ID, the RS ID, and the current risk from the risk register.
2. Select the option and record the reason.
3. Record each action with its control reference, Action Owner, and target date.
4. Ask the Risk Owner to approve the row.
5. Use N/A with a reason where a field does not apply.
6. Record each opportunity, its actions, its Action Owner, and its target date in Opportunity Actions. Ask the CISO to approve the row.

### Retention and Protection

Store this plan in the approved ISMS repository. Keep superseded versions as results of risk treatment (ISO/IEC 27001:2022 8.3). Retain them according to the records retention requirements of the organization and the applicable legal, regulatory, and contractual obligations.

### Exceptions

When an action cannot be complete by its target date, the Action Owner tells the ISMS Manager before that date. The Risk Owner sets a new target date and records compensating measures.

Until the action is complete, the current risk stays open. Approval of the treatment plan is not risk acceptance. Routine tolerance is the Low risk level (1–4), which the Risk Owner can accept alone ([Risk Acceptance Criteria](risk-acceptance-criteria.md), Acceptance Authority). Exposure above routine tolerance needs acceptance before the exposure starts. The signers for its current risk level in the [Risk Acceptance Criteria](risk-acceptance-criteria.md) sign this acceptance. The acceptance is valid until its expiry or the target date, whichever is first. Each extension needs a new acceptance decision. The CISO cannot approve this exception alone.

Escalate each Critical risk to Top Management at once, as the [Risk Assessment Criteria](risk-assessment-criteria.md) require.

### Review and Approval

The ISMS Manager is the Record Owner of this plan.
The ISMS Manager reviews this plan at least annually, before the management review. The ISMS Manager also reviews it after each reassessment trigger in the [Risk Assessment Criteria](risk-assessment-criteria.md). The CISO approves the plan and each revision.

| Role | Duty | Name | Date | Signature |
|---|---|---|---|---|
| ISMS Manager | Prepares the plan | | {Today's Date} | |
| CISO | Approves the plan | | {Today's Date} | |

This block does not record risk acceptance. The signers that the [Risk Acceptance Criteria](risk-acceptance-criteria.md) require sign each acceptance record.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
