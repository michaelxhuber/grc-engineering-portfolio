# Physical Monitoring System Logs

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-5CB4B0B3

This record is the event log of the physical security monitoring systems of the organization: CCTV, electronic access control, intruder alarms, and integrated environmental sensors.

## Framework mapping

- ISO 27002: 7.4, 7.1, 8.15
- NIST CSF: PR.AA-06
- SOC 2: CC6.4, CC7.2

## Template

### Purpose

This record is the event log of the physical security monitoring systems of the organization: CCTV, electronic access control, intruder alarms, and integrated environmental sensors. It records events, operator actions, and escalation decisions. [Physical Security Monitoring Control](physical-security-monitoring-control.md) and [Physical Entry Security Control](physical-entry-security-control.md) are the implementing controls. This record supports ISO/IEC 27002:2022 7.4.

### Scope

All physical locations within the ISMS boundary of the organization, including offices, server rooms, data centres, and co-location facilities.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) and the Data Protection Officer (DPO) are the canonical role abbreviations in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| Facilities Manager | Record Owner. Runs the video surveillance, alarms, and guarding. Reviews the log and authorises corrections. |
| SOC Lead | Makes sure that the SOC reviews the automated alerts and escalates security events. |
| ISMS Manager | Does the quarterly completeness and retention review with the Facilities Manager. |
| DPO | Advises on the lawful operation of video surveillance and on retention. |
| CISO | Receives escalations for secure areas. Approves this record template and template changes. |

### Physical Security Event Log

The rows below are examples. They are not company facts.

| Entry ID | Date / Time (time zone) | Location | Event Type | System | Event Description | Operator | Action Taken | Escalated To | Closed (within 2 working days) | Retention Until |
|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] PMSL-2026-0421 | 2026-03-15 08:47 CET | Server Room A, Floor 3 | Access Granted | Access control | Authorised badge entry by an IT administrator | Automated log | None required | None | N/A | {Date from schedule} |
| [EXAMPLE] PMSL-2026-0422 | 2026-03-15 22:15 CET | Main entrance | Tailgate Alert | Access control | Tailgate detection after business hours | Security guard (service provider) | Guard checked the area. Two authorised staff passed close together. No unauthorised person found. | None | Yes, 2026-03-16 | {Date from schedule} |
| [EXAMPLE] PMSL-2026-0430 | 2026-03-18 02:33 CET | Data centre, Cage 4 | Intruder Alarm | Alarm system | Motion sensor triggered outside the maintenance window | SOC (automated alert) | Facilities Manager on call notified; CCTV reviewed; HVAC movement confirmed; no intrusion | Facilities Manager; CISO (informed) | Yes, 2026-03-18 | {Date from schedule} |
| [EXAMPLE] PMSL-2026-0451 | 2026-03-22 14:05 CET | Reception | Visitor Event | Access control | Visitor signed out without returning the badge | Reception | Badge deactivated within 10 minutes; badge returned the next day | Facilities Manager | Yes, 2026-03-23 | {Date from schedule} |
| [EXAMPLE] PMSL-2026-0467 | 2026-03-29 09:12 CEST | Car park, Camera 7 | CCTV Fault | CCTV | Camera 7 offline; no coverage of the south car park exit | Facilities Manager | IT ticket TKT-4492; camera restored 2026-03-29 11:30 | Facilities Manager | Yes, 2026-03-29 | {Date from schedule} |

### Review Frequency

| Review Type | Frequency | Performed By | Immediate Review Trigger |
|---|---|---|---|
| Automated alert review | Continuous | SOC | Any alarm; more than 3 access denials in 1 hour at one door; camera fault |
| Daily log review | Each business day (next business day for out-of-hours entries) | Facilities Manager | All escalated entries of the prior 24 hours |
| Weekly manual review | Weekly | Facilities Manager | Anomalous events not escalated; camera and sensor health; badge issue and return |
| Quarterly review | Each quarter | ISMS Manager and Facilities Manager | Log completeness, retention, and system health |

Investigate and close each alarm and door-forced event within 2 working days, as given in [Physical Entry Security Control](physical-entry-security-control.md).

### Alert Thresholds

| Alert Category | Threshold | Automated Action | Manual Escalation |
|---|---|---|---|
| Out-of-hours access to a secure area | Any access to a server room or data centre between 20:00 and 06:00 on weekdays, or at any time at weekends | Log and notify the SOC | The SOC reviews the CCTV within 15 minutes |
| Repeated access denial | 3 or more failed badge reads at one door within 60 minutes | Log and notify the security guard | The guard checks the door at once. Treat a suspected forced entry or card misuse as a security event. |
| CCTV camera offline | Any camera offline for more than 15 minutes | Automated IT ticket | Notify the Facilities Manager. Use a guard patrol as a compensating measure for a secure area. |
| Intruder alarm | Any activation outside a scheduled maintenance window | Notify the security guard and the SOC | Notify the Facilities Manager and the CISO for a server room or data centre |
| Tailgating | Two or more persons pass on one authorised badge entry | Log and alert the guard station | Investigate in a secure area |

Report a suspected security event through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

### Completion Instructions

- **Entry ID**: Format `PMSL-[YEAR]-[SEQ]`. A system export can use its native log ID with a cross-reference.
- **Event Type**: Access Granted, Access Denied, Intruder Alarm, CCTV Fault, Visitor Event, Environmental Alert, or Tailgate Alert.
- **Retention Until**: Calculate the date from the retention table below at the time of entry.
- **Owner**: Facilities Manager owns this log. The CISO receives escalations for secure areas.
- **Update frequency**: Log events in real time, or within 2 hours of detection. A late entry needs the reason and Facilities Manager approval.

### Retention and Protection

Operate video surveillance lawfully, with signage and restricted, logged access to recordings, as given in [Physical Security Monitoring Control](physical-security-monitoring-control.md) and the [Privacy Policy](privacy-policy.md).

| Data | Retention | Basis |
|---|---|---|
| CCTV footage, general areas | 30 days | [Privacy Policy](privacy-policy.md) |
| CCTV footage and access control data for sensitive areas of the cardholder data environment | At least 3 months, where PCI DSS requirement 9.2.1.1 applies and the law permits it | PCI DSS 9.2.1.1; the DPO advises and Legal Counsel confirms the legal basis |
| Footage or logs of a security event under investigation | Until the investigation and any legal hold end | Legal hold under [Documents and Records Policy](documents-and-records-policy.md) |
| Other access control and alarm logs, and this event log | Per the approved retention schedule | [Documents and Records Policy](documents-and-records-policy.md) |

Store log exports in the approved ISMS repository. Give access only to the Facilities Manager, the ISMS Manager, the CISO, and auditors on request. Do not keep footage longer than its period without a documented reason.

### Corrections

Do not overwrite an entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the Facilities Manager.

### Exceptions

A monitoring gap, for example a camera outage, needs a documented exception with compensating measures, an owner, approval, and a remediation date, as given in [Physical Security Monitoring Control](physical-security-monitoring-control.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
