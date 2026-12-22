# Business Impact Analysis (BIA)

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-C683CC55

This record holds the Business Impact Analysis (BIA) results for the organization.

## Framework mapping

- ISO 22301: 8.2.2
- ISO 27002: 5.29, 5.30
- NIS2: Article 21(2)(c)
- NIST RMF: Categorize
- SOC 2: CC3.2, CC9.1

## Template

### Purpose

This record holds the Business Impact Analysis (BIA) results for the organization. It records the impacts of disruption over time, the recovery objectives, the dependencies, and the approved business priorities. The [Business Impact Analysis Procedure](business-impact-analysis-procedure.md) defines the method. This record supports ISO 22301:2019 clause 8.2.2.

### Scope

This record covers all activities, locations, supporting resources, and external dependencies within the approved business continuity management system (BCMS) boundary. Use the ISMS interfaces in [Scope of the ISMS](scope-of-the-isms.md) to identify security dependencies. Do not assume that the BCMS scope and the ISMS scope are identical.

The BIA outputs set the recovery time objectives (RTOs), recovery point objectives (RPOs), maximum tolerable periods of disruption (MTPDs), and minimum business continuity objectives (MBCOs). [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md), [ICT Continuity Plans](ict-continuity-plans.md), [Backup Plans](backup-plans.md), and the [Business Continuity Exercise Programme](business-continuity-exercise-programme.md) use these outputs.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) and the Data Protection Officer (DPO) are the canonical role abbreviations in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| Business Continuity Manager | Record Owner. Plans and facilitates the BIA, keeps this record, and authorises corrections. |
| Process Owner | Supplies the impacts, minimum service level, and objectives for each activity. Each activity row has one Process Owner. |
| Business Function Head | Validates the business assumptions and impacts of the activities in the function. |
| System Owner | Validates the dependencies and the recovery feasibility of the systems that support an activity. |
| Top Management | Approves the impact criteria, the business recovery priorities, the resources, and each exclusion from the BIA scope. |
| CISO | Approves this record template and template changes. Gives advice on security dependencies. |

Approval of this record template is separate from Top Management approval of business priorities.

### Impact Criteria

Top Management approves the time horizons, impact dimensions, and unacceptable-impact criteria before scoring.

**Time horizons:** 2 hours, 8 hours, 24 hours, 1 week, and 1 month. Add an earlier or intermediate horizon where a safety, legal, service, or peak-period need would otherwise be hidden.

**Impact dimensions:**

1. **Personal safety**: risk of harm to employees, customers, or the public.
2. **Operational effectiveness**: the degree to which the activity can continue to deliver its outputs.
3. **Legal and regulatory compliance**: risk of contract violations, fines, or regulatory sanctions.
4. **Reputational harm**: internal and external damage to the standing of the organization.
5. **Financial impact**: direct and indirect financial losses as a percentage of monthly revenue.

Score each dimension separately at each horizon. Do not average away an unacceptable impact.

#### BIA Impact Scale

This BIA impact scale is separate from the risk scale. A BIA impact rating is not a likelihood × impact risk score. It does not set risk acceptance authority. See [Risk Assessment Criteria](risk-assessment-criteria.md) for the risk scale.

| BIA Impact Rating | Score | Definition |
|---|---|---|
| Negligible | 1 | The disruption is tolerable. Normal operations are not materially affected. |
| Low | 2 | Minor operational disruption that normal business processes can manage. |
| Medium | 3 | Significant disruption to operations, with some service degradation to customers or staff. |
| High | 4 | Serious disruption. Regulatory, financial, or reputational harm is likely. |
| Critical | 5 | Catastrophic disruption. The survival or legal standing of the organization is threatened. |

#### Unacceptable Impact

Critical 5 is the design threshold for unacceptable impact. Record any earlier binding limit, for example a legal deadline or a safety limit. Use the earliest applicable limit to set the MTPD.

The BIA does not activate the BCP. Activation follows [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md). Activation is assessed when a disruption threatens an approved RTO, RPO, MBCO, safety requirement, or binding obligation. Do not wait until a Critical 5 impact occurs.

### Priority Tier Definitions

| Priority Tier | RTO | Description |
|---|---|---|
| Tier 1 | ≤ 4 hours | Essential for continued operations. Immediate recovery is necessary. |
| Tier 2 | ≤ 24 hours | Significant impact if unavailable for more than one business day. |
| Tier 3 | ≤ 72 hours | The disruption is manageable for up to three business days. |
| Tier 4 | > 72 hours | Can be deferred without significant operational impact. |

Set the tier from the earliest unacceptable-impact time, the minimum service level, and the dependency sequence. Record the reason for each tie-break. The RPO of each activity comes from its tolerable data loss. The RPO does not set the tier.

### BIA Register

The rows below are examples. They are not company facts. Before approval, validate each owner, activity, dependency, impact, and objective with the Process Owner, the Business Function Head, and the System Owner.

| Activity ID | Business Function | Activity | Process Owner | Key Dependencies | First Unacceptable Point | MTPD | RTO | RPO | MBCO | Peak BIA Impact | Priority Tier | Recovery Evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] BIA-01 | IT | Infrastructure availability and monitoring | IT Manager | Servers, network, cloud platform, ISP | 72 h (operations) | 72 h | 4 h | 4 h | Core network and monitoring for Tier 1 services | 5 | Tier 1 | Unproven until a recovery test reference is recorded |
| [EXAMPLE] BIA-02 | Finance | Accounts payable and receivable processing | CFO | ERP, bank interfaces, internet | 5 days (financial, legal) | 5 days | 24 h | 4 h | Payments due within 2 days are processed | 4 | Tier 2 | Unproven |
| [EXAMPLE] BIA-03 | Customer Service | Customer enquiry handling and ticketing | Process Owner (Customer Service) | ITSM platform, email, CRM, telephony | 3 days (reputation, contract) | 3 days | 8 h | 2 h | Priority customer tickets are accepted and answered | 4 | Tier 2 | Unproven |
| [EXAMPLE] BIA-04 | Human Resources | Payroll processing | HR Manager | ERP, payroll provider, banking | 5 days (legal, personnel) | 5 days | 24 h | 4 h | Payroll run on its due date | 4 | Tier 2 | Unproven |
| [EXAMPLE] BIA-05 | Sales | Order management and CRM | Process Owner (Sales) | CRM, ERP, email, customer portal | 7 days (financial) | 7 days | 24 h | 4 h | Orders are accepted and confirmed | 3 | Tier 2 | Unproven |
| [EXAMPLE] BIA-06 | Procurement | Supplier ordering and contract management | Process Owner (Procurement) | ERP, email, supplier portals | 14 days (operations) | 14 days | 48 h | 8 h | Urgent orders for Tier 1 and Tier 2 activities | 3 | Tier 3 | Unproven |
| [EXAMPLE] BIA-07 | Legal and Compliance | Legal and regulatory documentation | Compliance Officer | Document management, email, legal tools | 30 days (legal) | 30 days | 48 h | 24 h | Statutory deadlines are met | 3 | Tier 3 | Unproven |
| [EXAMPLE] BIA-08 | Facilities | Physical access control and building services | Facilities Manager | Access control systems, utilities | 24 h (safety, operations) | 24 h | 4 h | N/A: no data recovery need; access logs are covered by BIA-01 | Controlled entry to occupied sites | 4 | Tier 1 | Unproven |
| [EXAMPLE] BIA-09 | Facilities | Plant and building automation (OT) | Facilities Manager | SCADA / OT systems, OT network, power, OT vendor | 72 h (safety, operations) | 72 h | 12 h | 24 h | Safe manual operation of building plant | 4 | Tier 2 | Unproven |

**Field rules:**

- Record RTO, RPO, MTPD, and capacity in explicit units. State working time or elapsed time and any peak-period conditions.
- The RTO is strictly before the MTPD, with an explicit recovery margin.
- The RPO is the maximum tolerable data loss. It is not a service restoration duration. Record N/A with the reason when an activity has no data recovery need.
- The MBCO is a measurable service or capacity level during recovery.
- Each supporting system has an RPO that is not longer than the RPO of any activity that depends on it. Each supporting system has an RTO that leaves time within the activity RTO for the rest of the recovery sequence. [Backup Plans](backup-plans.md) and [ICT Continuity Plans](ict-continuity-plans.md) link each system to its activities.
- **Recovery Evidence** gives the reference to a test or disruption record that shows the objective was met. An approved objective is a requirement, not tested capability. Record "Unproven" until such evidence exists.

### Dependency and Recovery Feasibility

Record the dependencies of every activity, not only of Tier 1 and Tier 2 activities:

- **Internal ICT**: applications, servers, databases, and networks.
- **External services**: ISPs, cloud providers, SaaS vendors, and payment processors.
- **Personnel**: key roles, skills, and minimum staffing for recovery.
- **Suppliers**: critical suppliers and their subcontractors.
- **Infrastructure**: power, premises, physical access, and facilities.
- **Environmental and regional**: extreme weather exposure, site access constraints, local utility resilience, cloud-region concentration, and supplier geographic concentration.

For each activity, record the end-to-end recovery sequence: detection, decision, mobilisation, dependency recovery, restoration, validation, and business resumption. The complete sequence must fit within the activity RTO. Do not give each dependency the full end-to-end RTO.

Check the backup frequency and the demonstrated restoration against the RPO in [Backup Plans](backup-plans.md) and [Results of Backup Tests](results-of-backup-tests.md). A supplier promise alone does not prove recovery feasibility.

Escalate each single point of failure to the risk register. Escalate each infeasible objective through [Business Continuity Strategy Review](business-continuity-strategy-review.md). Do not relax a binding limit without a decision.

### BIA Approval and Review Log

| BIA Cycle | Type | Activities Assessed / In Scope | Exclusions and Top Management Approval | Feasibility Gaps and Escalation | Top Management Approval of Priorities and Resources | Approval Reference | Next Annual Review | Next Full Repeat |
|---|---|---|---|---|---|---|---|---|
| | Annual review / Full repeat / Change-triggered | | | | Date | ISMS Steering Committee minutes reference | | |

- Review the BIA at least every 12 months and after a material change to services, legal duties, suppliers, technology, or the environment.
- Repeat the full BIA at least every 3 years. An annual review does not replace the full repeat.
- After an exercise or disruption, compare the actual restoration and data loss with the approved objectives. Update invalid assumptions.

### Exceptions

Each exclusion from the BIA scope needs Top Management approval with a documented justification. Review each exclusion at each annual BIA review.

A gap between an approved objective and the demonstrated capability is a risk. Record it in the risk register. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk. Acceptance does not change a legal duty and does not prove recovery capability.

### Retention and Protection

Store this record in the approved ISMS repository. Give access on a need-to-know basis. Retain this record and each superseded approved version according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Apply legal holds before disposal. Record the disposal when it occurs.

### Corrections

Do not overwrite an approved entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the Business Continuity Manager.

### Review

**Record Owner:** Business Continuity Manager.
**Approver of the record template:** CISO.
**Review frequency:** At least every 12 months, after a material change, and after an exercise or disruption that shows an invalid assumption.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
