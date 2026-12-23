# Capacity Management Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-CD640D5A

This procedure implements Cloud Services Policy for the organization.

## Framework mapping

- ISO 27002: 8.6, 8.16, 5.30, 5.29, 5.37
- NIS2: Article 21(2)(e)
- NIST CSF: DE.CM-01, PR.IR-04
- SOC 2: A1.1

## Template

### Purpose

This procedure implements [Cloud Services Policy](cloud-services-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Monitor 100% of critical resource groups with an owner, threshold, and response action.
- Review 100% of critical capacity forecasts monthly and maintain a quarterly 12-month capacity plan.
- Assign an action to 100% of Critical capacity alerts within 15 minutes.
- Verify 100% of capacity changes against service and recovery requirements before closure.

The IT Operations Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers compute, memory, storage, network, databases, cloud quotas, licences, and supporting staffing in the ISMS scope.
It includes ordinary demand, seasonal peaks, failures, continuity operations, and recovery capacity.

### Roles & Responsibilities

The IT Operations Manager is the Process Owner and the Document Owner of this procedure. The IT Director approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Set baselines and thresholds | IT Operations Manager | System Owner | Business Continuity Manager | IT Manager |
| Analyse demand and plan capacity | IT Operations Manager | IT Manager | Process Owner; System Owner | Chief Information Security Officer (CISO) |
| Approve technical capacity changes | IT Manager | IT Manager | System Owner; Change Manager | IT Operations Manager |
| Approve funding within authority | IT Manager | CFO | System Owner | CISO |
| Monitor and report capacity | IT Operations Manager | System Owner | SOC Lead | IT Manager |

### Prerequisites & Inputs

- The requirements in [Cloud Services Policy](cloud-services-policy.md).
- Assets and System Owners in [Information and Asset Inventory](information-and-asset-inventory.md).
- Demand, recovery targets, and constraints in [Capacity Requirements](capacity-requirements.md) and [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md).
- Technical changes under [Change Control Procedure](change-control-procedure.md) and SOPs under [Information Processing Facilities Operating Procedures](information-processing-facilities-operating-procedures.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Baseline and Set Thresholds

The Chief Information Security Officer (CISO) receives reports on security and availability exposure.

1. The IT Operations Manager shall record each resource, System Owner, service target, measurement source, and capacity limit.
2. Establish an initial baseline over at least 30 consecutive days. Record known peaks and limitations before relying on it.
3. Monitor utilisation continuously. Include quotas, rate limits, queue depth, response time, free storage, and recovery headroom where relevant.
4. The System Owner shall approve thresholds from service needs. The defaults below apply until a justified alternative is approved.

| Resource | Warning capacity threshold | Critical capacity threshold |
|---|---|---|
| CPU | 75% for 15 minutes | 90% for 5 minutes |
| RAM | 80% for 5 minutes | 95% for 5 minutes |
| Storage used | 75% | 90% |
| Network bandwidth | 70% for 15 minutes | 85% for 5 minutes |
| Database connections | 70% of pool for 5 minutes | 90% of pool for 5 minutes |

Apply the highest threshold reached. A Critical threshold takes precedence over Warning.

Capacity ratings are separate from risk levels. A Critical capacity alert does not set a Critical risk acceptance authority.

#### Respond and Plan

1. Route alerts to the IT Operations Manager and System Owner. Assign Critical actions within 15 minutes and Warning actions within 1 business day.
2. Investigate process load, leaks, quota errors, failed scaling, and unexpected traffic. Correlate suspected attacks with [Monitoring Procedure](monitoring-procedure.md).
3. Escalate unexplained spikes or service exhaustion through [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).
4. Scale, optimise, prioritise work, or shed approved non-critical load. Do not delete retained records to free space without authorised retention checks.
5. Analyse growth, peak use, and forecast error monthly. Compare earlier forecasts with actual demand and record improvements.
6. Update the 12-month plan quarterly and after a significant demand change. Record assumptions, cost, constraints, lead times, and Action Owners.
7. Include failover, recovery, backup storage, operator availability, and security during disruption. Consult the Business Continuity Manager.
8. Maintain security controls during capacity shortages and recovery. Do not bypass monitoring or access controls to gain capacity.
9. Begin provisioning when projected demand enters the delivery lead time plus a documented safety margin.
10. Route supplier commitments through [Supplier Management Policy](supplier-management-policy.md). Obtain funding approval from the CFO within the delegated budget process.
11. Implement technical changes through [Change Control Procedure](change-control-procedure.md). Test performance, security, continuity, and rollback before closure.
12. Configure cloud scaling limits, quota alarms, and cost caps. Test scaling and cap failure behaviour before production use.
13. Keep operating and recovery instructions in the relevant SOP under [Information Processing Facilities Operating Procedures](information-processing-facilities-operating-procedures.md).
14. The IT Operations Manager shall report monthly to the IT Manager and quarterly to the CFO and CISO.
15. Review thresholds at least annually and after material workload, architecture, or service-target changes.
16. A temporary threshold change needs System Owner and IT Manager authorisation, monitoring, expiry, and a recovery plan.
17. That authorisation does not accept residual risk. Apply the risk acceptance rules before knowingly continuing an exposure.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
Record the scope, compensating controls, Risk Owner, expiry, and treatment plan before knowingly continuing an accepted exposure.
Operational authorisation does not replace residual risk acceptance. Acceptance does not waive law or extend statutory deadlines.
Report suspected compromise immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The IT Operations Manager checks the objective targets monthly using the output records. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and tests of [Capacity Management Oversight](capacity-management-oversight.md). Its control measures remain authoritative.
The IT Operations Manager owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The IT Operations Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The IT Director approves changes. Company targets and review intervals do not replace legal requirements.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Baselines, thresholds, forecasts, error comparisons, plan, costs, and actions | [Capacity Requirements](capacity-requirements.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Alerts, interventions, approvals, scaling tests, and verification | Capacity service tickets linked from [Capacity Requirements](capacity-requirements.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly and quarterly capacity reports | Controlled reports linked from [Capacity Requirements](capacity-requirements.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect records against unauthorised access and alteration. Apply legal holds before record disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
