# Business Continuity Plan (BCP)

- Type: procedure
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-9594AE80

This procedure implements Business Continuity Policy for the organization.

## Framework mapping

- ISO 22301: 8.1, 8.3.5, 8.4, 8.4.1, 8.4.2, 8.4.2.1, 8.4.2.2, 8.4.2.3, 8.4.2.4, 8.4.3, 8.4.3.1, 8.4.3.2, 8.4.4, 8.4.4.1, 8.4.4.2, 8.4.4.3
- SOC 2: CC7.5, CC9.1, A1.2

## Template

### Purpose

This procedure implements [Business Continuity Policy](business-continuity-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Assign a decision-maker and an available substitute to 100% of continuity response duties before plan approval.
- Record 100% of activation, recovery, stand-down, and return-to-normal decisions with their authority and time.
- Exercise each prioritised activity and its recovery objectives at least every 12 months.
- Complete a documented review within 10 business days after each exercise or disruption.

The Business Continuity Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This plan covers the approved business continuity management system (BCMS) activities, locations, and dependencies, including workforce, premises, utility, supplier, and ICT disruption.
Populate the approved boundary and service annex before operational use. A placeholder does not establish an available recovery capability.

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The Business Continuity Manager is the Process Owner and the Document Owner of this procedure. The COO approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. Named substitutes need documented authority before they act.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain plan, annexes, and response roster | Business Continuity Manager | Business Continuity Manager | Process Owners; ISMS Manager | Affected personnel |
| Activate, prioritise, fund, and stand down | Business Continuity Manager | CEO | COO; CISO; Business Function Heads | Top Management |
| Coordinate business continuity actions | Business Continuity Manager | COO | Process Owners; Facilities Manager | CEO |
| Execute ICT recovery and verify security | IT Operations Manager | IT Manager | System Owner; CISO | Business Continuity Manager |
| Authorise business resumption | Process Owner | Business Function Head | IT Manager; Business Continuity Manager | CEO |
| Approve external crisis statements | Commercial Director | CEO | Legal Counsel; DPO; CISO | Business Continuity Manager |

### Prerequisites & Inputs

- The requirements in [Business Continuity Policy](business-continuity-policy.md).
- Approved [Business Impact Analysis (BIA)](business-impact-analysis-bia.md), activity recovery priorities, and [Business Continuity Strategy Review](business-continuity-strategy-review.md) decisions.
- Verified resources and recovery instructions in [ICT Continuity Plans](ict-continuity-plans.md) and service-specific annexes.
- Current contacts, substitutes, activation authority, and [Communication Procedure and Plan](communication-procedure-and-plan.md).
- Incident status from [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) and safety or supplier reports.
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Prepare an Executable Plan

1. The Business Continuity Manager shall complete the service and site annexes before approval and keep controlled offline copies.
2. Each annex shall identify scope, Process Owner, recovery time objective (RTO), recovery point objective (RPO), and minimum business continuity objective (MBCO).
Record dependencies, activation criteria, resources, contacts, and ordered recovery actions.
3. Record primary, alternate, and independent remote command arrangements, with access instructions and a fallback when ICT is unavailable.
4. Assign each duty a named primary and immediately available substitute, with contact details and documented delegated authority.
5. The CEO shall approve activation and stand-down authority, including an available substitute. Do not wait for a prolonged absence threshold.
6. Validate alternate sites, remote work, staffing, backup access, supplier capacity, and shared dependencies before claiming readiness.
7. Mark unverified assumptions as unproven, with an owner, due date, interim safeguard, and treatment. Do not report them as available resources.
8. Restrict plan and contact access by role. Test offline access, protected distribution, and unavailable-channel alternatives quarterly.
9. Train response personnel before assignment and all affected personnel at least annually. Record attendance and competence checks.
10. Use [Response Team Structure Management](response-team-structure-management.md) and [Business Continuity Plan Documentation and Maintenance](business-continuity-plan-documentation-and-maintenance.md) as supporting controls, with canonical roles.

#### Assess and Activate

1. Protect life and follow emergency-service instructions first. Do not delay immediate safety or security containment for plan activation approval.
2. The Business Continuity Manager shall assess disruption impact, likely duration, affected activities, dependencies, and time remaining before recovery objectives fail.
3. Trigger activation assessment when disruption threatens an approved RTO, RPO, MBCO, safety requirement, or binding obligation.
4. Activate before unacceptable impact occurs. Do not wait until the BIA impact score reaches Critical 5.
5. The CEO or authorised substitute shall decide activation within 30 minutes after escalation of a qualifying threat.
6. Record activation or non-activation, basis, scope, decision-maker, time, priorities, and next review in the event log.
7. If the decision-maker is unreachable, contact the documented substitute immediately. Escalate unresolved authority to an available Top Management member.
8. Continue pre-authorised safety and containment actions while escalation proceeds. Do not invent authority for new spending or risk acceptance.
9. The Business Continuity Manager shall notify assigned response personnel within 60 minutes of activation and record acknowledgement or alternate contact.
10. Separate strategic decisions by the CEO, continuity coordination by the Business Continuity Manager, and security incident coordination by the Incident Manager.

#### Continue and Recover

1. The Business Continuity Manager shall open the command channel and assign actions, owners, resources, deadlines, and status reporting.
2. Use the annex for unavailable premises, unavailable workforce, unavailable ICT, supplier failure, or regional disruption. Combine scenarios where necessary.
3. Recover dependencies in the approved sequence. Allocate scarce people, utilities, and suppliers against business priorities and minimum service levels.
4. The IT Manager shall coordinate ICT recovery under [ICT Continuity Plans](ict-continuity-plans.md) and preserve evidence and backups before destructive action.
5. The CISO shall maintain required confidentiality, integrity, access control, and logging during recovery under [Information Security Continuity Control](information-security-continuity-control.md).
6. Use approved emergency changes. A continuity activation does not waive [Change Control Procedure](change-control-procedure.md) or residual risk acceptance.
7. The System Owner shall verify restoration, data integrity, data-loss interval, and security before declaring a system ready.
8. The Process Owner shall verify the actual service and capacity against MBCO before business resumption approval.
9. Record actual start, restoration, data-loss point, capacity, results, deviations, and remaining risk. Escalate predicted or actual missed objectives immediately.
10. Provide status updates at least every 60 minutes during active recovery, or at a shorter interval set in the incident action plan.
11. Use [Communication Procedure and Plan](communication-procedure-and-plan.md) for staff, customers, suppliers, authorities, and media. Statutory reporting clocks remain separately controlled.

#### Return to Normal and Improve

1. The Business Continuity Manager shall prepare a controlled return with dependency checks, backlog, staffing, restored protections, and rollback criteria.
2. The Business Function Head shall approve activity resumption after recorded operational and security checks pass.
3. The CEO or authorised substitute shall approve stand-down when remaining recovery work has owners and safe operating conditions are confirmed.
4. Record the decision, time, status, residual issues, retained temporary arrangements, and next review. Notify affected parties through the communication plan.
5. The Business Continuity Manager shall conduct a review within 10 business days after each disruption or exercise.
6. Compare actual RTO, RPO, and MBCO with approved requirements. Record strengths, failures, root causes, actions, owners, and due dates.
7. Exercise each prioritised activity at least every 12 months through [Business Continuity Exercise Programme](business-continuity-exercise-programme.md), including dependency and communication failures.
8. Test recovery results against objectives. A tabletop discussion alone does not demonstrate actual restoration time or data recoverability.
9. Feed findings into [Corrective Action Procedure](corrective-action-procedure.md), BIA, strategies, plans, training, risk reassessment, and management review.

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

The Business Continuity Manager checks the objective targets monthly using the output records. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and test results of [ICT Continuity Readiness Control](ict-continuity-readiness-control.md). Its control measures remain authoritative.
The Business Continuity Manager owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The Business Continuity Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The COO approves changes. Company targets do not override shorter applicable duties.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Current annexes, verified resources, contacts, substitute authority, and controlled copies | Approved BCP and [Business Continuity Plan Documentation and Maintenance](business-continuity-plan-documentation-and-maintenance.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Activation, priorities, action log, communications, recovery checks, and stand-down | Controlled disruption event log and [Information Security Incident Reports](information-security-incident-reports.md) where relevant | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exercises, observed RTO, RPO, MBCO, review, and actions | [Business Continuity Plan (BCP) Test Records](business-continuity-plan-bcp-test-records.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Improvement and resource decisions | [Results of Management Reviews](results-of-management-reviews.md) and linked corrective action | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.
Use purpose-based retention for personal data. Review deletion dates; a security purpose does not justify indefinite storage.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
