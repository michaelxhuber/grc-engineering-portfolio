# Business Impact Analysis Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-91A96869

This procedure implements Business Continuity Policy for the organization.

## Framework mapping

- ISO 22301: 8.2, 8.2.1, 8.2.2
- SOC 2: CC3.2, CC9.1

## Template

### Purpose

This procedure implements [Business Continuity Policy](business-continuity-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Assess 100% of in-scope activities, their time-dependent impacts, resources, and dependencies.
- Give 100% of prioritised activities approved recovery objectives and an identified capacity requirement.
- Review 100% of BIA results at least every 12 months and after material changes.
- Complete a full BIA repeat at least every 3 years.

The Business Continuity Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers all activities, locations, supporting resources, and external dependencies within the approved business continuity management system (BCMS) boundary.
Use the ISMS interfaces in [Scope of the ISMS](scope-of-the-isms.md) to identify security dependencies without assuming the two scopes are identical.

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The Business Continuity Manager is the Process Owner and the Document Owner of this procedure. The COO approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. Named substitutes need documented authority before they act.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Plan and facilitate BIA | Business Continuity Manager | Business Continuity Manager | ISMS Manager | Process Owners |
| Supply and validate activity impacts | Process Owner | Business Function Head | System Owner; Legal Counsel | Business Continuity Manager |
| Validate dependencies and recovery feasibility | System Owner | Business Function Head | IT Manager; Facilities Manager; Supplier | Business Continuity Manager |
| Approve business recovery priorities and resources | Business Continuity Manager | Top Management | Business Function Heads; CISO | Affected Process Owners |
| Maintain approved BIA evidence | Business Continuity Manager | Business Continuity Manager | ISMS Manager | IT Manager |

### Prerequisites & Inputs

- The requirements in [Business Continuity Policy](business-continuity-policy.md).
- The approved BCMS scope, products, services, contracts, and interested-party requirements.
- Current [Business Impact Analysis (BIA)](business-impact-analysis-bia.md), process inventory, recovery evidence, and [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md).
- Resource and supplier dependencies, relevant environmental conditions, and prior exercise or incident findings.
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Prepare Criteria and Evidence

1. The Business Continuity Manager shall define scope, workshops, participants, evidence needs, completion dates, and approval authority before assessment.
2. Identify every in-scope product, service, delivery commitment, and supporting activity. Record exclusions with rationale for Top Management approval.
3. Top Management shall approve the time horizons, impact dimensions, and unacceptable-impact criteria before scoring.
4. Use [Business Impact Analysis (BIA)](business-impact-analysis-bia.md) horizons of 2 hours, 8 hours, 24 hours, 1 week, and 1 month.
5. Add earlier or intermediate horizons where a safety, legal, service, or peak-period need would otherwise be hidden.
6. Use its separate BIA impact scale: Negligible 1, Low 2, Medium 3, High 4, and Critical 5.
7. Critical 5 is the design threshold for unacceptable impact. Record any earlier binding limit and use the earliest applicable limit.
8. BIA impact ratings are not likelihood-times-impact risk scores. They do not set residual risk acceptance authority.
9. Assess safety, operations, legal and regulatory duties, reputation, and financial effects. Record sources, assumptions, and seasonal peaks.
10. Do not copy example register rows as company facts. Validate each owner, activity, dependency, impact, and objective.

#### Assess Impact Over Time

1. The Process Owner shall describe normal outputs, customers, volumes, service windows, and the minimum acceptable service or capacity.
2. Assess each impact dimension at every relevant horizon. Keep each dimension visible; do not average away an unacceptable impact.
3. Record when any dimension first becomes unacceptable, including earlier legal or safety limits.
4. Set the maximum tolerable period of disruption (MTPD) from that earliest unacceptable point, with evidence and uncertainty.
5. Set the recovery time objective (RTO) strictly before the MTPD, with an explicit recovery margin.
6. Set the minimum business continuity objective (MBCO) as a measurable service or capacity level during recovery.
7. Set the recovery point objective (RPO) from the maximum tolerable data loss. RPO is not a service restoration duration.
8. For an activity without data recovery needs, record RPO as not applicable with the reason.
9. Record RTO, RPO, MTPD, and capacity in explicit units, including working or elapsed time and any peak-period conditions.
10. Do not wait until Critical 5 impact occurs to activate continuity measures. Use forecast recovery failure and the BCP activation criteria.

#### Validate Dependencies and Priorities

1. Identify people, skills, premises, utilities, information, ICT, finance, equipment, suppliers, and internal and external dependencies.
2. Record upstream and downstream dependencies for every activity, not only activities already assigned a high priority.
3. Check shared resources, regional concentration, supplier subcontractors, cloud regions, climate-related exposure, and simultaneous disruption.
4. Calculate the end-to-end recovery sequence, including detection, decision, mobilisation, dependency recovery, restoration, validation, and business resumption.
5. The complete sequence shall fit within the activity RTO. Do not assign each dependency the full end-to-end RTO.
6. Check backup frequency and demonstrated restoration against RPO. Supplier promises alone do not prove recovery feasibility.
7. Record resource quantity, availability, lead time, alternate capacity, and evidence for the MBCO at each recovery stage.
8. Prioritise activities from unacceptable-impact times, minimum service, and dependency sequence. Explain tie-breaks and shared-resource conflicts.
9. The Business Function Head shall validate business assumptions. System Owners and suppliers shall validate dependency and recovery assumptions.
10. Record an objective as unproven where recovery evidence is absent. An approved objective is a requirement, not tested capability.

#### Approve, Use, and Review

1. The Business Continuity Manager shall present impacts, priorities, objectives, feasibility gaps, and required resources to Top Management for approval.
2. Escalate infeasible objectives for funded treatment through [Business Continuity Strategy Review](business-continuity-strategy-review.md). Do not silently relax a binding limit.
3. Acceptance of residual risk does not change an obligation or prove recovery capability. Record remaining gaps and treatment separately.
4. Feed approved priorities and dependencies into [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md), [ICT Continuity Plans](ict-continuity-plans.md), and the exercise programme.
5. Review the BIA at least every 12 months and after material service, legal, supplier, technology, or environmental changes.
6. Repeat the full BIA at least every 3 years. An annual currency review does not replace the full repeat.
7. After an exercise or disruption, compare actual restoration and data loss with approved objectives and update invalid assumptions.
8. Route missed objectives and systemic gaps through [Corrective Action Procedure](corrective-action-procedure.md) and risk reassessment.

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
The review uses the evidence and test results of [BCMS Effectiveness and Maintenance](bcms-effectiveness-and-maintenance.md). Its control measures remain authoritative.
The Business Continuity Manager owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The Business Continuity Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The COO approves changes. Company targets do not override shorter applicable duties.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Activity population, horizons, impacts, assumptions, MTPD, RTO, RPO, MBCO, and dependencies | [Business Impact Analysis (BIA)](business-impact-analysis-bia.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Validations, priorities, resources, approval, and feasibility gaps | Approved BIA and [Results of Management Reviews](results-of-management-reviews.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Strategy actions, changed plans, and lessons | [Results of Risk Treatment Process](results-of-risk-treatment-process.md) and linked corrective action | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.
Use purpose-based retention for personal data. Review deletion dates; a security purpose does not justify indefinite storage.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
