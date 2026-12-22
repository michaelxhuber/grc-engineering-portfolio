# Management Reports

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-347D0825

This record is the quarterly ISMS management report of the organization.

## Framework mapping

- ISO 27001: 9.1, 9.3
- ISO 27002: 5.36
- NIST RMF: Authorize
- NIST CSF: GV.RM-01
- SOC 2: CC2.1, CC4.1, CC4.2

## Template

### Purpose

This record is the quarterly ISMS management report of the organization. It presents KPI performance, incident trends, risk status, audit status, and open actions to Top Management in the ISMS Steering Committee. It supports ISO/IEC 27001:2022 clauses 9.1 and 9.3.

[Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md) owns the measures, the RAG rules, the monthly KPI report, and the quarterly evaluation. This report uses those results. It does not define a second KPI method or a second monthly report.

### Scope

All systems, processes, and organisational units within the ISMS boundary of the organization, as given in [Scope of the ISMS](scope-of-the-isms.md).

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) is the canonical role abbreviation in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| ISMS Manager | Record Owner. Prepares the report from the approved monitoring results and authorises corrections. |
| CISO | Evaluates the results, approves the report before distribution, and reports to Top Management in the ISMS Steering Committee. |
| Top Management | Receives the report in the ISMS Steering Committee and takes the decisions. |

### Report Metadata

| Field | Value |
|---|---|
| Report Period | [EXAMPLE] Q1 2026 (January to March 2026) |
| Prepared By | [EXAMPLE] ISMS Manager |
| Preparation Date | [EXAMPLE] 2026-04-10 |
| Approved By (CISO) and Date | [EXAMPLE] CISO, 2026-04-14 |
| Distribution | [EXAMPLE] Top Management (CEO and CFO), ISMS Steering Committee members |
| ISMS Steering Committee Meeting | [EXAMPLE] 2026-04-21; management review meeting: Yes / No |
| Report Version | [EXAMPLE] v1.0 |
| Next Report Due | [EXAMPLE] Before the Q2 2026 ISMS Steering Committee meeting |

### KPI Dashboard

Copy each value and RAG status from [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md). Do not set a different status in this report. The RAG rules are in that record: Amber is a gap of at most 0.10 times the target; Red is a larger gap or three consecutive worse results.

| Metric | Target | Actual | Trend vs Previous Period | Consecutive Worse Periods | RAG Status |
|---|---|---|---|---|---|
| [EXAMPLE] Critical vulnerabilities remediated within the procedure deadline (24 hours) | 100% | 94% | Better | 0 | Amber |
| [EXAMPLE] Security awareness training completion | 95% of all staff | 97% | Same | 0 | Green |
| [EXAMPLE] Mean time to detect security incidents | < 4 hours | 2.8 hours | Better | 0 | Green |
| [EXAMPLE] Mean time to respond to security incidents | < 8 hours | 11.2 hours | Worse | 1 | Red |
| [EXAMPLE] Patch compliance, critical systems, within the procedure deadlines | 98% | 95% | Same | 0 | Amber |
| [EXAMPLE] Phishing simulation click rate | ≤ 5% | 8% | Worse | 1 | Red |
| [EXAMPLE] Access reviews completed on schedule | 100% | 100% | Same | 0 | Green |
| [EXAMPLE] Supplier security reviews completed on time | 100% of reviews due | 80% | Worse | 2 | Red |

Example arithmetic: 94% against 100% is a gap of 6, at most 10, so Amber. 95% against 98% is a gap of 3, at most 9.8, so Amber. 11.2 hours against 8 hours is a gap of 3.2, more than 0.8, so Red. 8% against 5% is a gap of 3, more than 0.5, so Red. 80% against 100% is a gap of 20, more than 10, so Red.

Each Red status needs a written explanation and a named Action Owner in the executive summary. The CISO decides the action, as given in [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md).

### Incidents Summary

Use the severity labels of [Information Security Incident Reports](information-security-incident-reports.md). The table lists selected incidents. The period totals count all incidents. The complete list is in [Information Security Incident Reports](information-security-incident-reports.md).

| Incident ID | Date | Severity | Category | Status | Resolution | Lessons Applied |
|---|---|---|---|---|---|---|
| [EXAMPLE] INC-2026-042 | 2026-02-14 | P2 High | Phishing and credential compromise | Closed | Password reset; MFA enforced; user retrained | Phishing simulation frequency increased |
| [EXAMPLE] INC-2026-055 | 2026-03-03 | P3 Medium | Unauthorised access attempt | Closed | Account locked; source IP blocked | Alert threshold lowered |
| [EXAMPLE] INC-2026-061 | 2026-03-22 | P3 Medium | Policy violation: USB use with possible data exposure | Open | Under investigation | Pending DLP rule update |

Period totals: [EXAMPLE] P1 Critical: 0 | P2 High: 1 | P3 Medium: 3 | P4 Low: 7 | Events closed as non-incidents: 12.

### Risk Posture Summary

Use the risk levels of [Risk Assessment Criteria](risk-assessment-criteria.md).

| Risk Category | Open Risks | Critical | High | Medium | Low | Change vs Prior Period |
|---|---|---|---|---|---|---|
| [EXAMPLE] Cyber and technical | 14 | 1 | 3 | 7 | 3 | 2 new, 1 closed |
| [EXAMPLE] Third party and supply chain | 6 | 0 | 2 | 3 | 1 | No change |
| [EXAMPLE] Physical security | 3 | 0 | 0 | 2 | 1 | 1 closed |
| [EXAMPLE] Compliance and legal | 4 | 0 | 1 | 2 | 1 | 1 new (regulatory change) |

Top risk this period: [EXAMPLE] Response time for P2 incidents exceeds the target (Risk ID R-0047). Treatment: SOC staffing review in progress.

### Audit Status

Use the finding classes of [Audit Reports](audit-reports.md).

| Audit | Type | Planned Date | Actual Date | Findings | Status | Corrective Actions Due |
|---|---|---|---|---|---|---|
| [EXAMPLE] ISO/IEC 27001 internal audit, clause 9 | Internal | 2026-02-01 | 2026-02-08 | 0 major nonconformities, 1 minor nonconformity, 2 observations | In progress | 2026-05-08 |
| [EXAMPLE] External penetration test | Technical | 2026-01-15 | 2026-01-20 | 3 High, 5 Medium (CVSS) | Remediation ongoing | Per procedure deadlines |
| [EXAMPLE] ISO/IEC 27001 surveillance audit | External (certification body) | 2026-06-10 | Not yet done | None yet | Planned | None yet |

### Open Actions Tracker

| Action ID | Source | Description | Action Owner | Priority | Due Date | Status | % Complete |
|---|---|---|---|---|---|---|---|
| [EXAMPLE] ACT-2026-018 | Penetration test | Remediate the SQL injection vulnerability in the customer portal | System Owner (customer portal) | Critical | 2026-04-20 | In progress | 70% |
| [EXAMPLE] ACT-2026-019 | Internal audit minor nonconformity | Add response time targets to the incident response procedure | Incident Manager | High | 2026-05-08 | Not started | 0% |
| [EXAMPLE] ACT-2026-021 | KPI Red status | Increase phishing simulation frequency to monthly | ISMS Manager | Medium | 2026-04-30 | In progress | 50% |

### Executive Summary

**Overall evaluation (CISO):** [EXAMPLE] Five of eight KPIs are off target. Two are Amber: critical vulnerability remediation and patch compliance. Three are Red: incident response time, phishing click rate, and supplier security reviews.

**Key achievements:** [EXAMPLE] Security awareness training reached 97% completion. No P1 incidents occurred. New SOC correlation rules reduced false positives by 30%.

**Red results and actions:** [EXAMPLE] Response time for incidents was 11.2 hours against an 8-hour target; the CISO started a SOC staffing review, due end of April 2026 (Action Owner: SOC Lead). The phishing click rate was 8% against 5%; monthly simulations start in May 2026 (ACT-2026-021). Supplier security reviews were 80% on time; overdue reviews are due by 2026-05-15 (Action Owner: ISMS Manager).

**Decisions requested from Top Management:** [EXAMPLE] Approve the SOC staffing proposal.

**Upcoming activity:** [EXAMPLE] ISO/IEC 27001 surveillance audit in June 2026. Annual business continuity exercise in May 2026.

### Completion Instructions

- **Cadence**: Prepare one report each quarter, before the ISMS Steering Committee meeting. In the 2 management review meetings each year, the report is a management review input.
- **KPI Dashboard**: Copy the values and RAG status from the approved quarterly evaluation in [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md).
- **Incidents Summary**: Give the period totals for all incidents. List at least every P1 and P2 incident and every open incident. Link to the complete incident records.
- **Distribution**: Classify the report as Confidential. Do not distribute it outside the defined list without CISO approval.

### Retention and Protection

Store the report in the approved ISMS repository. Attach each report presented to the ISMS Steering Committee to its minutes. Retain it for at least as long as the minutes, which is at least 6 years, as given in ISMS Roles and Terminology. A longer period in the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md) has priority. Apply legal holds before disposal.

### Corrections

Do not change a distributed report without a trace. Issue a new version with the prior value, the corrected value, the reason, the date, and CISO approval.

### Exceptions

A late or incomplete report is a deviation. Record it with the reason, an owner, and a new date, and report it to the CISO.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
