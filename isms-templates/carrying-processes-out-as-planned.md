# Carrying Processes Out as Planned

- Type: record
- Requirement: required
- PDCA phase: do
- Artefact ID: ART-D8A74DBD

This record shows that the ISMS processes of the organization are carried out as planned.

## Framework mapping

- ISO 27001: 8.1, 6.1, 6.2, 7.5, 9.1
- NIS2: Article 21(1)
- NIST RMF: Implement
- SOC 2: CC4.1, CC5.3

## Template

### Purpose

This record shows that the ISMS processes of the organization are carried out as planned. ISO/IEC 27001:2022 8.1 requires documented information to the extent necessary to have confidence in this. The Chief Information Security Officer (CISO) is accountable for this record. The ISMS Manager prepares this record and the CISO approves it, as the rule for ISMS registers and records in [Roles and Responsibilities](roles-and-responsibilities.md) requires.

The record covers the processes that meet the information security requirements and the processes that do the actions from ISO/IEC 27001:2022 6.1 and 6.2. These are risk assessment, risk treatment, and the work to achieve the [Information Security Objectives](information-security-objectives.md).

### Scope

This record covers the ISMS processes in the [Scope of the ISMS](scope-of-the-isms.md). It includes technical, organisational, and personnel processes. It also includes externally provided processes, products, and services that are relevant to the ISMS.

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain the process execution checklist | ISMS Manager | CISO | Process Owners | None |
| Carry out each process on schedule and keep its evidence | Process Owner | Process Owner | ISMS Manager | CISO |
| Update the status and the evidence reference of a process | Process Owner | ISMS Manager | None | None |
| Escalate an Overdue process | ISMS Manager | CISO | Process Owner; Line Manager of the Process Owner | ISMS Steering Committee |
| Approve a Suspended status or a new scheduled date (a schedule change, not a risk acceptance) | CISO | CISO | ISMS Manager; Process Owner | Risk Owner of each affected risk |
| Review the completeness and effectiveness of the checklist | ISMS Manager | CISO | Process Owners | Internal ISMS Auditor |
| Prepare and approve this record | ISMS Manager | CISO | None | None |

The Process Owner column of the checklist names the canonical role that holds the Process Owner assignment for each process.

### Operational Planning and Control Requirements

The organization shall meet these requirements for each process in the checklist:

1. **Defined process**: A procedure, a control, or a plan shall define the process. The checklist names this governing artefact (ISO/IEC 27001:2022 8.1).
2. **Acceptance criteria**: Each process shall have criteria that show that it was carried out as planned. The checklist states these criteria (ISO/IEC 27001:2022 8.1). The criteria shall keep two results separate: the process was carried out, and the control result met its threshold. A corrective action does not change a failed result into a met threshold.
3. **Process control**: The Process Owner shall carry out the process in accordance with its criteria (ISO/IEC 27001:2022 8.1).
4. **Actions from planning**: The checklist shall include the risk assessment, the risk treatment, the actions that address opportunities, and the work on the information security objectives (ISO/IEC 27001:2022 6.1.1, 6.2, 8.2, and 8.3). An approved plan or a measured objective is not evidence that the planned actions were done. The checklist shall check each planned action against its target date.
5. **Change control**: Planned changes shall follow the [Change Control Procedure](change-control-procedure.md). The consequences of unintended changes shall be reviewed, and action shall be taken to mitigate adverse effects (ISO/IEC 27001:2022 8.1).
6. **Externally provided processes**: Each relevant process, product, or service from an external provider shall be controlled. The table of externally provided processes records this control (ISO/IEC 27001:2022 8.1).
7. **Evidence**: Each execution shall have documented information that identifies the evidence. The evidence shall be stored and controlled as Retention and Protection states (ISO/IEC 27001:2022 7.5).

### Process Execution Checklist

The planned frequency and the acceptance criteria come from the governing artefact where that artefact states them. When the governing artefact changes, the ISMS Manager updates the row.

Where a row states "Carried out" and "Threshold", "Carried out" is the execution criterion and "Threshold" is the control result. An occurrence can meet "Carried out" and fail "Threshold". Each occurrence keeps both results in the occurrence log.

| Process | Governing Artefact | Planned Frequency | Acceptance Criteria | Process Owner | Last Executed | Next Due | Evidence Reference | Status |
|---|---|---|---|---|---|---|---|---|
| Information security risk assessment | [Risk Assessment Criteria](risk-assessment-criteria.md) | At least annually, before the management review; when a significant change is proposed or occurs | Each risk in scope has a score, a risk level, and a Risk Owner | ISMS Manager | [Date] | [Date] | [Evidence reference] | [Status] |
| Risk treatment plan review | [Risk Treatment Plan](risk-treatment-plan.md) | At least annually, before the management review; after each reassessment trigger | Carried out: the review is done and recorded. Each risk above the acceptance criteria has a treatment option and an approved treatment plan. The review can be carried out while a planned action is incomplete. Planned actions: each planned action is a separate occurrence in the occurrence log with its original target date. An action that is not complete by its original target date is not carried out. Its occurrence records Carried Out as No. A new target date does not make the original occurrence successful. Record the new target date and the compensating measures of each overdue action. | ISMS Manager | [Date] | [Date] | [Evidence reference] | [Status] |
| Actions to address opportunities | [Risk Treatment Plan](risk-treatment-plan.md) | At least annually, before the management review; after each reassessment trigger | Carried out: the review of the planned actions is done and recorded. The review can be carried out while a planned action is incomplete. Planned actions: each planned action that addresses an opportunity is a separate occurrence in the occurrence log with its original target date. An action that is not complete by its original target date is not carried out. Its occurrence records Carried Out as No. A new target date does not make the original occurrence successful. Record the new target date of each overdue action. | ISMS Manager | [Date] | [Date] | [Evidence reference] | [Status] |
| Information security objectives progress | [Information Security Objectives](information-security-objectives.md) | Each quarter | Carried out: the quarterly review is done and recorded. Each objective has a measured value and a status. The quarterly report goes to the CISO. The review can be carried out while a planned action is incomplete. Planned actions: each planned action is a separate occurrence in the occurrence log with its original target date. An action that is not complete by its original target date is not carried out. Its occurrence records Carried Out as No. A new target date does not make the original occurrence successful. Record the new target date of each overdue action. | ISMS Manager | [Date] | [Date] | [Evidence reference] | [Status] |
| Monitoring and measurement report | [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md) | Monthly KPI report; quarterly dashboard | Each metric has an actual value and a RAG status. Each Red metric is escalated. | ISMS Manager | [Date] | [Date] | [Evidence reference] | [Status] |
| Security patch deployment | [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md) | Continuous, by CVSS remediation deadline | Each patch is deployed within its CVSS remediation deadline, or an approved exception exists | System Owner | [Date] | [Date] | [Evidence reference] | [Status] |
| Internal vulnerability scan | [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md) | Weekly (authenticated internal network scan) | Each scheduled scan is complete. Each finding has a CVSS score and a System Owner. | ISMS Manager | [Date] | [Date] | [Evidence reference] | [Status] |
| Backup restore test | [Results of Backup Tests](results-of-backup-tests.md) | By the minimum frequency for each criticality class | Carried out: each scheduled restore test is done and recorded. Threshold: each restore meets its RTO target and its RPO target, and its data integrity is confirmed. A restore with corrupted data does not meet the threshold. A failed restore stays recorded as a failure. A corrective action does not change the result. | IT Operations Manager | [Date] | [Date] | [Evidence reference] | [Status] |
| Security awareness training | [Information Security Training Control](information-security-training-control.md) | At onboarding and on role change; refresher at least annually | Carried out: the training is assigned and delivered, and the completion export is recorded. Threshold: at least 95% of assigned staff complete the training within 30 days of assignment, and 100% before privileged access is granted. | HR Manager | [Date] | [Date] | [Evidence reference] | [Status] |
| Access rights review | [Access Rights Review Procedure](access-rights-review-procedure.md) | By the risk-based review schedule; privileged access more frequently than ordinary access | Each reviewed entitlement has a decision. Each approved removal is done. | System Owner | [Date] | [Date] | [Evidence reference] | [Status] |
| Physical security perimeter inspection | [Physical Security Perimeter Audit](physical-security-perimeter-audit.md) | By the defined inspection schedule; after changes or incidents | Each inspection is complete. Each defect has an Action Owner and a due date. | Facilities Manager | [Date] | [Date] | [Evidence reference] | [Status] |
| Supplier security assessment | [Supplier Security Control](supplier-security-control.md) | At onboarding and contract renewal; critical suppliers at least every 12 months | Each critical supplier has an assessment that is not older than 12 months | Process Owner | [Date] | [Date] | [Evidence reference] | [Status] |
| Internal ISMS audit | [Audit Programme](audit-programme.md) | Per the audit calendar; internal audits in each year of the 3-year cycle; each applicable Annex A control at least once in each cycle | Each planned audit has a report. Each nonconformity goes to the [Corrective Action Procedure](corrective-action-procedure.md). | Internal ISMS Auditor | [Date] | [Date] | [Evidence reference] | [Status] |
| Management review | [Management Review Procedure](management-review-procedure.md) | In 2 of the 4 quarterly ISMS Steering Committee meetings | The 2 meetings together cover all clause 9.3 inputs. The decisions are in [Results of Management Reviews](results-of-management-reviews.md). | ISMS Manager prepares; Top Management reviews | [Date] | [Date] | [Evidence reference] | [Status] |
| Business continuity plan exercise | [Business Continuity Exercise Programme](business-continuity-exercise-programme.md) | Per the exercise schedule; each critical plan at least annually | Each exercise has a test record. Each gap has an Action Owner. | Business Continuity Manager | [Date] | [Date] | [Evidence reference] | [Status] |
| Information Security Policy review | [Information Security Policy](information-security-policy.md) | At least annually; after significant changes | The review is recorded with its decisions, and approval is recorded where a change occurs | ISMS Manager | [Date] | [Date] | [Evidence reference] | [Status] |
| Incident response exercise | [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) | At least annually | The exercise is labelled as an exercise and has a separate test record. Each lesson has an Action Owner. | Incident Manager | [Date] | [Date] | [Evidence reference] | [Status] |
| Cryptographic key rotation | [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md) | By the Key Rotation Schedule; at once on confirmed or suspected compromise | No key is used past its maximum validity | IT Operations Manager | [Date] | [Date] | [Evidence reference] | [Status] |

The Process Owner of the supplier security assessment is not yet assigned to a canonical role. Write the assigned role in the cell when the organization instantiates this record.

An evidence reference shall identify the record by its document ID or system reference. It shall also identify the location in the approved ISMS repository or the source system.

#### Occurrence Log

The checklist keeps only the last execution and the next due date. The occurrence log keeps each occurrence. A weekly process has one occurrence for each week. A continuous process has one occurrence for each item with its own deadline, for example each patch with its CVSS remediation deadline.

| Process | Original Due Date | Completed Date | Carried Out | Threshold Met | Evidence Reference | Status |
|---|---|---|---|---|---|---|
| [Process] | [Date] | [Date or N/A] | [Yes / No] | [Yes / No / N/A] | [Evidence reference] | [Status] |

1. Add one row for each occurrence when it becomes due.
2. Keep the original due date. A new scheduled date does not change the original due date.
3. Record the outcome in Carried Out and Threshold Met. Keep a failed outcome in the row after a corrective action.
4. Record the evidence reference of each occurrence.

#### Externally Provided Processes

| Process, Product, or Service | Provider | Control Method | Process Owner | Last Checked | Evidence Reference | Status |
|---|---|---|---|---|---|---|
| [Process, product, or service] | [Provider] | [Contract requirement, supplier monitoring, certificate, or report] | [Role] | [Date] | [Evidence reference] | [Status] |

The [Supplier Security Control](supplier-security-control.md) defines the supplier assessment and the supplier monitoring. The organization keeps accountability for an externally provided process, as the [Statement of Applicability (SoA)](statement-of-applicability-soa.md) states for outsourcing.

### Process Execution Status Definitions

| Status | Description |
|---|---|
| Current | The last execution met the acceptance criteria. The next due date is known and is more than 30 days away. |
| Due | The next due date is within 30 days. The Process Owner prepares the execution. |
| Overdue | The due date has passed and the process is not complete, or the last execution did not meet the acceptance criteria. Escalation is necessary. |
| Suspended | The CISO approved a temporary suspension with a documented reason and a new scheduled date. This approval does not accept residual risk. |

### Escalation of Overdue Processes

1. The Process Owner tells the ISMS Manager before the due date when a process cannot be completed on time.
2. The ISMS Manager sets the status to Overdue on the day after the due date.
3. The ISMS Manager escalates the Overdue process to the CISO.
4. The ISMS Manager records each Overdue process as a deviation in the Deviation Tracker of [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md).
5. The ISMS Manager raises a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md) when a process was not carried out as planned.
6. The CISO reports the open Overdue and Suspended processes to Top Management in the ISMS Steering Committee.

### Change Management Linkage

Changes to ISMS processes, systems, and infrastructure shall follow the [Change Control Procedure](change-control-procedure.md). The change request is recorded in the ITSM system. The ISMS Manager reviews each unintended change and each emergency change for its consequences to the ISMS. When an unintended change has an adverse effect on the ISMS, the ISMS Manager records a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

| Change Type | Approval Authority | Documentation | ISMS Linkage |
|---|---|---|---|
| Standard change | Change Advisory Board (CAB), through the approved standard change catalogue | Change ticket | Security impact checklist in the catalogue entry |
| Normal change | CAB | Change ticket and impact assessment | The ISMS Manager is a CAB member and reviews the security impact. High and Critical risk changes need CISO approval before the CAB vote. |
| Emergency change | CISO or IT Manager | Retrospective documentation; CAB review within 3 business days | Post-implementation review of the consequences to the ISMS |

The [Change Control Procedure](change-control-procedure.md) defines the CAB membership and the change classification.

### Monitoring and Measurement

The ISMS Manager records the execution measure in the KPI Dashboard of [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md) (ISO/IEC 27001:2022 9.1).

| 9.1 item | Rule for process execution |
|---|---|
| What is measured | The process execution rate. The number of Overdue processes and Suspended processes. |
| Method | (Occurrences carried out by their original due date in the period ÷ occurrences with an original due date in the period) × 100. Source: the occurrence log. Count each occurrence, not each process. A Suspended occurrence stays in the denominator and does not count as carried out. When no occurrence is due in the period, do not calculate the rate. Record that no process was due. |
| When measured | Monthly, in the monthly KPI report |
| Who analyses | The ISMS Manager |
| Who evaluates | The CISO, each quarter, before the ISMS Steering Committee meeting |
| Threshold | Each Overdue process is a deviation. [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md) stores the execution-rate result. That record does not set the target. This threshold is the definition of the measure. |

### Completion Instructions

1. Replace each bracketed placeholder with the value for the execution. Keep `the organization` and other template placeholders until instantiation.
2. Use `N/A` with a reason where a field does not apply.
3. Update the row when the Process Owner completes an execution. Record the occurrence in the occurrence log.
4. Write the date in the format YYYY-MM-DD.
5. Do not write an evidence reference that does not exist.

### Retention and Protection

Store this record in the approved ISMS repository with access appropriate to its classification. Keep superseded versions as evidence of changes. Retain this record and the referenced evidence under the records retention rules of the organization and the applicable legal, regulatory, and contractual obligations. The [Documents and Records Policy](documents-and-records-policy.md) defines document control and retention (ISO/IEC 27001:2022 7.5.3).

### Exceptions

**Schedule change**: A process that cannot be carried out on schedule shall have written CISO approval, a documented reason, and a new scheduled date. The occurrence keeps its original due date in the occurrence log. CISO approval of the new date is a schedule change. It does not accept residual risk. It does not change the due date of an information security objective. Top Management decides that change, as given in [Information Security Objectives](information-security-objectives.md).

**Residual risk from a delay**: When the delay can cause exposure above routine tolerance, the ISMS Manager records the resulting risk in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) at once. Routine tolerance is the Low risk level (1–4) in [Risk Acceptance Criteria](risk-acceptance-criteria.md). The signers for the risk level in [Risk Acceptance Criteria](risk-acceptance-criteria.md) accept the exposure before the organization knowingly operates with it. The CISO cannot accept this exposure alone. Until the acceptance is recorded, the exposure is not accepted.

A mandatory ISMS process shall not be more than 90 days past its original due date. The 90-day limit does not delay the acceptance decision.

### Review and Approval

The ISMS Manager reviews this record at least annually and before each management review. The Process Owners update the checklist after each execution. Each review judges whether the checklist is complete, whether each process is still effective, and whether the process can be improved. Each review records at least one improvement judgement.

| Role | Duty | Name | Date | Signature |
|---|---|---|---|---|
| ISMS Manager | Prepares the record | | {Today's Date} | |
| CISO | Approves the record | | {Today's Date} | |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
