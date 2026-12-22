# Results of Monitoring and Measurement

- Type: record
- Requirement: required
- PDCA phase: check
- Artefact ID: ART-E25D5ED8

This record holds the results of monitoring and measurement of the information security management system (ISMS) of the organization.

## Framework mapping

- ISO 27001: 9.1, 6.2, 9.3.2, 10.1
- NIS2: Article 21(4), Article 21(2)(f)
- NIST CSF: ID.IM
- NIST RMF: Monitor
- SOC 2: CC2.1, CC4.1

## Template

### Purpose

This record holds the results of monitoring and measurement of the information security management system (ISMS) of the organization. It is the documented information of the results that ISO/IEC 27001:2022 9.1 requires. The ISMS Manager prepares this record. The Chief Information Security Officer (CISO) approves it.

[ISMS Review and Monitoring](isms-review-and-monitoring.md) defines the monitoring framework. This record stores the results.

### Scope

This record covers the measure of each information security objective and each control and process measure in the [Scope of the ISMS](scope-of-the-isms.md). The Action Owner or the Control Owner of each metric measures it and checks that the value is plausible.

### Ownership and Responsibilities

| Task | ISMS Manager | CISO | Action Owner or Control Owner | IT Operations Manager | HR Manager | Data Protection Officer (DPO) |
|---|---|---|---|---|---|---|
| Measure each metric at its interval and check plausibility | C | A | R | C | C | — |
| Record each measure in the KPI Dashboard | R | A | C | — | — | — |
| Check that a metric that uses personal data uses only the necessary data | R | A | C | — | — | C |
| Analyse the results and set the RAG status each quarter | R | A | C | I | I | — |
| Evaluate performance and ISMS effectiveness each quarter | C | R, A | I | I | I | — |
| Decide the action for a Red result or an Off track objective | C | R, A | C | C | C | — |
| Report the results to Top Management in the ISMS Steering Committee | C | R, A | — | — | — | — |
| Prepare the monthly KPI report | R | A | I | I | I | — |
| Present this record at the 2 management-review meetings | R | A | I | — | — | — |
| Approve this record before each management-review meeting | C | R, A | — | — | — | — |

*(R = Responsible, A = Accountable, C = Consulted, I = Informed)*

Action Owner and Control Owner are assignment labels. The canonical role is the role named on the objective in [Information Security Objectives](information-security-objectives.md) or on the control. The IT Operations Manager is consulted for data from IT systems. The HR Manager is consulted for data from the human resources system. The DPO is consulted when a metric uses personal data.

### Measurement Methodology

The organization shall apply these rules (ISO/IEC 27001:2022 9.1):

1. **What is monitored and measured:** The organization shall measure each objective in [Information Security Objectives](information-security-objectives.md) and each control and process measure that [ISMS Review and Monitoring](isms-review-and-monitoring.md) defines.
2. **Methods:** Each metric shall have a documented formula, its exclusions, and an authoritative data source. The methods shall give comparable and reproducible results.
3. **When monitoring is performed:** The Action Owner shall measure each objective each quarter. The Control Owner shall measure each control and process metric at the frequency in its definition. Collection may be monthly.
4. **Who monitors:** The Action Owner shall monitor each objective measure. The Control Owner shall monitor each control and process measure.
5. **When the results are analysed and evaluated:** The results shall be analysed and evaluated each quarter, before the ISMS Steering Committee meeting.
6. **Who analyses:** The ISMS Manager shall analyse the results.
7. **Who evaluates:** The CISO shall evaluate the results. The CISO reports the results to Top Management in the ISMS Steering Committee.
8. **What the evaluation covers:** The evaluation shall cover the information security performance and the effectiveness of the ISMS.
9. **Documented information:** The organization shall retain this record as documented information of the results.

The ISMS Manager records each objective measure in the KPI Dashboard below. Do not copy the objective register into this record. This record does not set a target. Each target comes from [Information Security Objectives](information-security-objectives.md) (ISO/IEC 27001:2022 6.2) or from the definition of the measure.

### RAG Status Definitions

The gap is the shortfall. It is zero or positive. It uses the unit of the metric.

When a higher result is better, the gap is the target minus the result when the result is below the target. The gap is zero when the result meets or exceeds the target.

When a lower result is better, the gap is the result minus the target when the result is above the target. The gap is zero when the result is at or below the target.

| RAG | Criterion | Objective status |
|---|---|---|
| Green | The gap is zero. The trend rule can still make the status Red. | On track |
| Amber | The gap is greater than zero and at most 0.10 times the target value. | At risk |
| Red | The gap is greater than 0.10 times the target value, or the result moves in the worse direction for three consecutive periods. | Off track |

Apply the Red criteria first, then Amber, then Green. The numeric Red rule applies only when the result misses the target. The trend rule is separate. It can make a met target Red. Three consecutive periods means that each of the last three results is worse than the result before it. When the target value is zero, 0.10 times the target is zero, so each miss is Red. A result that meets a zero target has a gap of zero.

These boundary cases are rule examples. They are not results of the organization.

- A higher result is better. The target is 100. A result of 90 has gap 10 and is Amber. A result of 89 has gap 11 and is Red. A result of 110 has gap 0 and is Green, unless the trend rule makes it Red.
- A lower result is better. The target is 4. A result of 4.4 has gap 0.4 and is Amber. A result of 4.5 has gap 0.5 and is Red. A result of 2 has gap 0 and is Green, unless the trend rule makes it Red.

A metric with no numeric target does not use the 0.10 rule. The CISO sets its status with the evaluation method in the objective or in the definition of the measure, and records the reason.

The objective status words come from [Information Security Objectives](information-security-objectives.md). Complete means that the objective met its target by its due date. Off track has the same escalation as Red.

### KPI Dashboard

| Metric ID and Purpose | Objective or Control | Formula and Method | Source | Target and Threshold | Period | Actual | Trend | Data Quality and Confidence | Action Owner or Control Owner | RAG | Objective Status | Decision or Action |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Metric ID and the decision it supports] | [Objective ID or control ID] | [Calculation and exclusions] | [Authoritative data source] | [Target from the objective or the measure definition] | [Measurement period] | [Value for the period] | [Better / Same / Worse than the previous period] | [High / Medium / Low and limitation] | [Canonical role] | [Green / Amber / Red] | [On track / At risk / Off track / Complete, or N/A] | [Decision or action] |

### Reporting Cadence

| Report Type | Interval | Recipients | Responsible |
|---|---|---|---|
| Monthly KPI report (collected values only, not an evaluation) | Monthly | CISO; Action Owners; Control Owners | ISMS Manager |
| Quarterly analysis and evaluation | Quarterly, before the ISMS Steering Committee meeting | Top Management (ISMS Steering Committee) | ISMS Manager analyses; CISO evaluates and reports |
| Input to the management review (ISO/IEC 27001:2022 9.3.2) | At the 2 ISMS Steering Committee meetings that hold the management review | Top Management (ISMS Steering Committee) | ISMS Manager presents; CISO approves the record before each meeting |
| Ad hoc report (Red result or Off track objective) | When the result occurs | CISO | ISMS Manager |

### Input to the Clause 9.3 Review

The ISO/IEC 27001:2022 9.3 management review takes place in 2 of the 4 quarterly ISMS Steering Committee meetings. The 2 meetings together cover all 9.3 inputs. This record is a 9.3.2 input: the monitoring and measurement results and the fulfilment of the information security objectives, as given in 9.3.2 d) 2) and 9.3.2 d) 4). The ISMS Manager presents this record at those 2 meetings. The [Management Review Procedure](management-review-procedure.md) gives the agenda and the outputs.

### Evaluation and Improvement

A Red result or an Off track objective is an improvement input (ISO/IEC 27001:2022 10.1). The CISO decides the action.

A missed target is a performance result. The CISO decides whether it needs action under the [Corrective Action Procedure](corrective-action-procedure.md). A missed target is not a nonconformity by itself.

Each quarterly evaluation shall record at least one improvement judgement. Record the judgement also when no nonconformity is raised.

| Quarter | Performance Conclusion | ISMS Effectiveness Conclusion | Improvement Judgement | Evaluated By |
|---|---|---|---|---|
| [Quarter] | [Conclusion on information security performance] | [Conclusion on the effectiveness of the ISMS] | [At least one improvement judgement] | [CISO] |

### Deviation Tracker

| Metric | Deviation and Risk | CISO Decision | Action Owner | Due Date | Status | Effectiveness Check |
|---|---|---|---|---|---|---|
| [Metric ID] | [Gap, trend, and consequence] | [Action under the Corrective Action Procedure, other improvement action, or no action with the reason] | [Canonical role] | [Due date] | [Open / Closed] | [How and when the effectiveness is verified] |

### Completion Instructions

Complete each applicable field. Write N/A and the reason where a field does not apply. The ISMS Manager prepares the record. The CISO approves it.

### Retention and Protection

Store the record in the approved ISMS repository with access appropriate to its classification. Keep superseded versions as evidence of changes. Retain the record under the records retention rules of the organization and the applicable legal, regulatory, and contractual obligations. [Documents and Records Policy](documents-and-records-policy.md) gives the document control rules (ISO/IEC 27001:2022 7.5.3).

### Exceptions

A metric may be uncollectible for a defined period, for example during a tool outage or an organisational change. The ISMS Manager records the reason and the estimated resumption date. The ISMS Manager marks the affected period in each report. That period is not a nonconformity by itself. The CISO evaluates whether the gap needs action under the [Corrective Action Procedure](corrective-action-procedure.md). This note does not accept residual risk.

### Review and Approval

The ISMS Manager updates this record each quarter. The CISO approves the record before each of the 2 management-review meetings.

| Role | Duty | Name | Date | Signature |
|---|---|---|---|---|
| ISMS Manager | Prepares the record | | {Today's Date} | |
| CISO | Approves the record | | {Today's Date} | |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
