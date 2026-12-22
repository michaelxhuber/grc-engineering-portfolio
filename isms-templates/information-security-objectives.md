# Information Security Objectives

- Type: record
- Requirement: required
- PDCA phase: plan
- Artefact ID: ART-CBCEE02F

This record holds the information security objectives of the organization.

## Framework mapping

- ISO 27001: 6.2, 9.1, 9.3, 6.1.3, 7.4
- NIS2: Article 21(1)
- NIST CSF: GV.RM-01, ID.IM-01
- NIST RMF: Prepare
- SOC 2: CC3.1, CC4.1

## Template

### Purpose

This record holds the information security objectives of the organization. It is the documented information that ISO/IEC 27001:2022 6.2 requires. The Chief Information Security Officer (CISO) is accountable for this record. The ISMS Manager prepares this record and the CISO approves it, as the rule for ISMS registers and records in [Roles and Responsibilities](roles-and-responsibilities.md) requires.

Each objective comes from the [Information Security Policy](information-security-policy.md), the results of risk assessment and risk treatment, or an applicable requirement. Top Management establishes the objectives in the ISMS Steering Committee.

### Scope

This record covers the objectives for the relevant functions and levels in the [Scope of the ISMS](scope-of-the-isms.md). It covers the plan to achieve each objective, its measure, and its status (ISO/IEC 27001:2022 6.2).

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Propose and update the objectives | ISMS Manager | CISO | Risk Owners; Process Owners | Top Management |
| Establish the objectives | Top Management | Top Management | CISO; ISMS Manager | Action Owners |
| Do the planned actions for an objective | Action Owner | CISO | ISMS Manager | None |
| Measure the progress of an objective each quarter | Action Owner | CISO | ISMS Manager | None |
| Prepare the quarterly objectives report | ISMS Manager | CISO | Action Owners | ISMS Steering Committee |
| Report the objectives to Top Management | CISO | CISO | ISMS Manager | ISMS Steering Committee |
| Communicate the objectives | ISMS Manager | CISO | Action Owners | Relevant functions |
| Maintain and approve this record | ISMS Manager | CISO | None | None |

### Objective Rules

Each objective shall meet these rules (ISO/IEC 27001:2022 6.2):

1. It is consistent with the [Information Security Policy](information-security-policy.md).
2. It has a measure and a target. When a numerical measure is not practicable, the Action Owner records the reason and the evaluation method.
3. It names its source: a policy requirement, a Risk ID and RS ID, or an applicable requirement.
4. It states the planned actions, the resources, one Action Owner, a due date, and how the results are evaluated.
5. It is monitored, communicated, and updated as this record states.

An objective that comes from risk treatment uses the Risk ID and the RS ID from the [Risk Treatment Plan](risk-treatment-plan.md) (ISO/IEC 27001:2022 6.1.3). An objective does not accept a risk. The [Risk Acceptance Criteria](risk-acceptance-criteria.md) give the acceptance authority. Use only the risk levels Low, Medium, High, and Critical.

### Information Security Objectives

| Objective ID and Outcome | Source | Measure and Formula | Baseline | Target and Due Date | Planned Actions and Resources | Action Owner | Measured | Status |
|---|---|---|---|---|---|---|---|---|
| [OBJ-##: measurable outcome] | [Policy requirement, Risk ID and RS ID, or requirement] | [Metric, numerator, denominator, exclusions, data source] | [Value, date] | [Target, date] | [Actions, budget, people, dependencies] | [Role] | [Frequency] | [On track / At risk / Off track / Complete] |
| Example OBJ-01: All administrator accounts use multi-factor authentication. | Risk ID [R-###]; RS-01; [Risk Treatment Plan](risk-treatment-plan.md) | (Administrator accounts with multi-factor authentication enforced ÷ all administrator accounts) × 100. Source: identity platform report. | [Value, date] | 100% by [date] | Enforce multi-factor authentication (A.8.5). Identity platform licence; IT Operations Manager time. | IT Manager | Each quarter | [Status] |
| Example OBJ-02: At least 95% of internet-facing systems have no security patch past its CVSS remediation deadline. | Risk ID [R-###]; RS-09; [Risk Treatment Plan](risk-treatment-plan.md) | (Internet-facing systems in the asset inventory with no overdue patch ÷ all of these systems) × 100. A system that the monthly vulnerability scan did not cover counts as overdue. Source: asset inventory; monthly vulnerability scan. | [Value, date] | At least 95% at each quarterly measurement by [date] | Monthly scans and maintenance windows (A.8.8). Scanner licence. | IT Operations Manager | Each quarter | [Status] |
| Example OBJ-03: Staff in scope complete the annual security awareness training. | [Information Security Policy](information-security-policy.md); ISO/IEC 27001:2022 7.3 | (Staff in scope who completed the training in the last 12 months ÷ staff in scope) × 100. Source: learning management system. | [Value, date] | At least 95% by [date] | Annual training and reminders. Training platform; HR time. | HR Manager | Each quarter | [Status] |

The rows labelled Example are not objectives of the organization. Their targets and metrics are examples. Delete them on instantiation. Use N/A with a reason where a field does not apply.

### Monitoring and Evaluation

The ISMS Manager records each objective measure in the KPI Dashboard of [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md). [ISMS Review and Monitoring](isms-review-and-monitoring.md) defines the monitoring framework (ISO/IEC 27001:2022 9.1). Do not repeat the measures in a second place.

| 9.1 item | Rule for objectives |
|---|---|
| What is measured | The measure of each objective in the register above |
| Method | The formula and the data source in the register |
| When measured | Each quarter, by the Action Owner |
| Who analyses | The ISMS Manager |
| Who evaluates | The CISO, who reports the results to Top Management in the ISMS Steering Committee |
| When analysed and evaluated | Analysed by the ISMS Manager and evaluated by the CISO each quarter, before the ISMS Steering Committee meeting. |

### Review Cadence

[Roles & Responsibilities](roles-and-responsibilities.md) defines the ISMS Steering Committee and its meetings. The [Management Review Procedure](management-review-procedure.md) gives the agenda and the outputs of the management review. The management review meetings together cover all clause 9.3 inputs. One input is the fulfilment of the information security objectives (ISO/IEC 27001:2022 9.3.2 d) 4)).

The ISMS Manager prepares the review, and the CISO reviews the relevance and the targets of the objectives, before each management review and after a material change to requirements, risks, scope, or business direction. The ISMS Manager records management review decisions in [Results of Management Reviews](results-of-management-reviews.md) and updates this record for each decision that changes an objective.

### Communication

The ISMS Manager communicates the objectives through the [Communication Plan](communication-plan.md) (ISO/IEC 27001:2022 7.4).

| 7.4 item | Rule for objectives |
|---|---|
| What | The approved objectives, their targets, and their status |
| When | After approval, after each change, and after each quarterly report |
| With whom | Action Owners and the relevant functions in scope |
| How | The channels in the [Communication Plan](communication-plan.md). Until the Communication Plan has a row for the objectives, use the ISMS Steering Committee minutes and the ISMS page on the intranet. |

### Retention and Protection

Store this record in the approved ISMS repository with access appropriate to its classification. Keep superseded versions as evidence of changes. Retain them under the records retention rules of the organization and the applicable legal, regulatory, and contractual obligations.

### Exceptions

When an objective cannot be achieved by its due date, the Action Owner tells the ISMS Manager before that date. Top Management decides each change to a target or a due date, and each removal of an objective, in the ISMS Steering Committee. The ISMS Manager records the decision and the reason in this record. The CISO approves the record.

A missed target is a performance result. The CISO decides whether it needs action under the [Corrective Action Procedure](corrective-action-procedure.md).

### Review and Approval

Each review in Review Cadence judges whether the objectives are still effective and can be improved. Each review records at least one improvement judgement.

| Role | Duty | Name | Date | Signature |
|---|---|---|---|---|
| ISMS Manager | Prepares the record | | {Today's Date} | |
| CISO | Approves the record | | {Today's Date} | |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
