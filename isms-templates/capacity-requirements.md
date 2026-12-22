# Capacity Requirements

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-9C383335

This register holds the capacity baselines, thresholds, usage, and forecasts of the critical IT resources of the organization.

## Framework mapping

- ISO 27002: 8.6, 8.16
- NIST CSF: DE.CM, PR.PS-06
- SOC 2: A1.1

## Template

### Purpose

This register holds the capacity baselines, thresholds, usage, and forecasts of the critical IT resources of the organization. It lets the organization provision capacity before demand exhausts it. The [Capacity Management Procedure](capacity-management-procedure.md) sets the process. [Capacity Management Oversight](capacity-management-oversight.md) is the implementing control. This record supports ISO/IEC 27002:2022 8.6.

### Scope

All production servers, storage systems, network links, cloud resources and quotas, and database platforms within the ISMS scope of the organization.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) is the canonical role abbreviation in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| IT Operations Manager | Record Owner. Records baselines, usage, and forecasts each month, and authorises corrections. |
| System Owner | Approves the thresholds of the resource and any justified alternative. |
| IT Manager | Approves technical capacity changes and temporary threshold changes with the System Owner. |
| CFO | Approves funding within the delegated budget process. |
| CISO | Receives the quarterly capacity report. Approves this record template and template changes. |

### Capacity Register

The rows below are examples. They are not company facts. The default thresholds are in the [Capacity Management Procedure](capacity-management-procedure.md). Capacity ratings are separate from risk levels.

| Resource | System Owner | Measurement Source | Current (30-day average) | Peak (30 days) | Warning Threshold | Critical Threshold | Threshold Basis | 6-Month Forecast | 12-Month Forecast | Lead Time and Safety Margin | Action, Action Owner, Due Date |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] Production server CPU pool | System Owner (ERP) | Monitoring platform | 45% | 72% | 75% for 15 minutes | 90% for 5 minutes | Procedure default | 55% | 68% | 8 weeks + 4 weeks | Monitor; no action |
| [EXAMPLE] Primary storage (SAN) | IT Manager | Storage array reports | 68% (34 of 50 TB) | 72% | 75% | 90% | Procedure default | 78% | 91% | 12 weeks + 4 weeks | Expand to 80 TB; IT Operations Manager; order by 2026-06-30, because the 6-month forecast passes Warning |
| [EXAMPLE] Internet uplink (upload) | IT Manager | Network monitoring | 55% (165 of 300 Mbit/s) | 88% (5-minute window, 2026-03-04) | 70% for 15 minutes | 85% for 5 minutes | Procedure default | 65% | 78% | 10 weeks + 4 weeks | Critical alert investigated (backup job overlap); upgrade to 500 Mbit/s; IT Operations Manager; due 2026-07-31 |
| [EXAMPLE] Cloud subscription quota (vCores) | System Owner (cloud platform) | Cloud provider quota API | 60% (120 of 200) | 80% (160 of 200) | 80% of quota | 90% of quota | Approved alternative: quota steps need 2 weeks; System Owner and IT Manager, APPR-CAP-2026-02, expires 2027-02-28 | 75% | 93% | 2 weeks + 2 weeks | Request quota increase before the Q3 project; IT Operations Manager; due 2026-06-15 |

### Completion Instructions

| Column | How to Complete |
|---|---|
| Measurement Source | The monitoring tool or provider report. Establish an initial baseline over at least 30 consecutive days. |
| Current / Peak | The 30-day average and the highest value. For a threshold with a time window, state the window that was reached. |
| Warning / Critical Threshold | The procedure defaults, or an approved alternative. A Critical threshold takes precedence over Warning. |
| Threshold Basis | "Procedure default", or the approved alternative with the System Owner approval reference and expiry. A temporary change also needs IT Manager authorisation and a recovery plan. |
| Forecasts | The projected usage from the growth trend and known projects. Compare earlier forecasts with actual demand each month. |
| Lead Time and Safety Margin | Begin provisioning when projected demand enters the lead time plus the safety margin. |
| Action | The scaling, optimisation, procurement, or change, with an Action Owner and a due date. Technical changes follow the [Change Control Procedure](change-control-procedure.md). |

**Update frequency:** Update each month from monitoring exports. Update the 12-month plan each quarter. The IT Operations Manager reports monthly to the IT Manager and quarterly to the CFO and the CISO. Report an unexplained spike or service exhaustion through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md). Consult the Business Continuity Manager on a shortfall that can affect a BIA objective.

### Retention and Protection

Store this register and its monthly snapshots in the approved ISMS repository. Retain them according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md), long enough for trend analysis and audit. Apply legal holds before disposal.

### Corrections

Do not overwrite a recorded value without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the IT Operations Manager.

### Exceptions

A capacity constraint pending procurement or budget needs a documented exception with interim measures, a Risk Owner, and a remediation date. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk. A temporary threshold change does not accept residual risk.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
