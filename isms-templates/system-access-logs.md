# System Access Logs

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-31A3D273

This record is the inventory of log sources of the organization.

## Framework mapping

- ISO 27002: 8.15, 8.16
- ISO 27001: 9.1
- CIS Controls v8: 8
- NIST CSF: DE.CM-01
- PCI DSS: 10.2, 10.3, 10.4
- GDPR: Article 32
- SOC 2: CC2.1, CC7.2

## Template

### Purpose

This record is the inventory of log sources of the organization. For each source it records the owner, purpose, event types, retention, and monitoring. It also sets the minimum logging and retention for each logging class, as the [Logging and Monitoring Policy](logging-and-monitoring-policy.md) requires. The [Monitoring Procedure](monitoring-procedure.md) sets the process. [Logging Management](logging-management.md) is the implementing control. This record supports ISO/IEC 27002:2022 8.15.

### Scope

All information systems, network devices, cloud platforms, and applications within the ISMS boundary of the organization, and all log types relevant to security monitoring and incident investigation.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) and the Data Protection Officer (DPO) are the canonical role abbreviations in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| IT Operations Manager | Record Owner. Runs the central log platform, configures sources, protects log access and retention, and authorises corrections. |
| System Owner | Owns each log source. Confirms its completeness and enforces deletion when its retention ends. |
| SOC Lead | Defines the detection rules and reviews them each quarter. |
| DPO and Legal Counsel | The DPO advises on personal data in logs. Legal Counsel confirms legal minima and holds. |
| CISO | Approves this record template and template changes. |

### Logging Classes

The logging class combines two separate inputs: the information classification of the system (Public, Internal, Confidential, Restricted) and its service criticality (the BIA priority tier in [Business Impact Analysis (BIA)](business-impact-analysis-bia.md)). A logging class is not a risk level. Use the higher class that either input gives.

| Logging Class | Criteria | Minimum Event Types | Retention: Total (Immediately Available) | Central Log Platform | Alert Coverage |
|---|---|---|---|---|---|
| L1 | Restricted information, or a Tier 1 activity, or in PCI DSS scope | Authentication, authorisation, privileged access, data access, configuration change, start and stop, administrative actions | 12 months (first 3 months) | Mandatory | All alert categories below |
| L2 | Confidential information, or a Tier 2 activity | Authentication, authorisation, configuration change, privileged access, errors | 12 months (first 3 months) | Mandatory | Authentication failures, privilege escalation, anomalous access |
| L3 | Internal information, Tier 3 or Tier 4 | Authentication, authorisation, significant configuration changes | 6 months (first 1 month) | Recommended | Authentication failures |
| L4 | Public information, no prioritised activity | Application errors and access | 90 days | Optional | Manual review on incident |

Retention is the total period, not an additional archive period. These periods agree with the 12 months for security logs in the [Privacy Policy](privacy-policy.md) and the 12 months, with 3 months immediately available, that the [Logging and Monitoring Policy](logging-and-monitoring-policy.md) requires for PCI DSS systems. A longer period for a log category needs a documented purpose, a legal or contractual basis confirmed by Legal Counsel, and DPO advice. Record it in the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). A legal hold suspends deletion. Delete logs when their retention ends, as given in the [Information Deletion Procedure](information-deletion-procedure.md).

### Log Inventory

The rows below are examples. They are not company facts.

| Log Source | System Owner | Purpose | Log Types Collected | Format | Logging Class | Retention: Total (Immediately Available) | Central Platform | Active Alert Rules | Volume (GB/day) | Last Reviewed |
|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] Directory services (on-premises and cloud) | IT Manager | Security monitoring; investigation | Authentication, account and group changes, policy changes, privileged activity | Windows event log via connector | L1 | 12 months (3 months) | Y | 47 | 8.2 | 2026-02-01 |
| [EXAMPLE] Linux servers | System Owner (each server) | Security monitoring | auth.log, syslog, auditd, SSH logins, sudo | Syslog (RFC 5424) | L2 | 12 months (3 months) | Y | 31 | 4.7 | 2026-02-01 |
| [EXAMPLE] Next-generation firewall | IT Manager | Security monitoring; network forensics | Allow and deny events, IPS alerts, URL filtering, VPN authentication | CEF / Syslog | L1 | 12 months (3 months) | Y | 64 | 22.5 | 2026-02-01 |
| [EXAMPLE] Web application firewall | System Owner (customer portal) | Security monitoring | HTTP requests, block and allow decisions, rate limiting, bot detection | CEF / JSON | L1 | 12 months (3 months) | Y | 28 | 11.3 | 2026-02-01 |
| [EXAMPLE] Cloud audit logs (AWS and Azure) | System Owner (cloud platform) | Security monitoring; investigation | Management API calls, IAM changes, sign-ins, MFA results, Conditional Access, storage data access | JSON | L1 | 12 months (3 months) | Y | 80 | 10.9 | 2026-02-01 |
| [EXAMPLE] ERP application | System Owner (ERP) | Security monitoring; access review | Logins, privilege use, access to financial records, configuration changes | Application export | L1 | 12 months (3 months) | Y | 15 | 1.2 | 2026-02-01 |
| [EXAMPLE] Endpoint detection and response | SOC Lead | Threat detection | Process execution, network connections, file changes, detections | CEF | L2 | 12 months (3 months) | Y | 83 | 18.6 | 2026-02-01 |
| [EXAMPLE] DNS filtering | IT Manager | Threat detection | DNS queries, blocked domains, category overrides | Syslog / API | L3 | 6 months (1 month) | Y | 19 | 7.4 | 2026-02-01 |
| [EXAMPLE] Physical access control system | Facilities Manager | Physical security | Badge events, door status, alarms | Proprietary export | Per [Physical Monitoring System Logs](physical-monitoring-system-logs.md) | Per [Physical Monitoring System Logs](physical-monitoring-system-logs.md) | N (manual review) | N/A | < 0.1 | 2026-02-01 |

Business records in a system, for example accounting records in the ERP, follow their own legal retention. That retention does not extend the retention of the access logs.

### Alert Rule Categories

The SOC reviews these categories each quarter. Each category has at least the minimum number of active rules.

| Alert Category | Description | Minimum Rules | Typical Logic |
|---|---|---|---|
| Authentication failures | Brute force or credential stuffing | 8 | More than 5 failures in 5 minutes from one source; more than 10 failures in 10 minutes across accounts from one IP |
| Privilege escalation | Use of admin tools or changes to privileged groups | 6 | sudo or runas outside a change window; new member of a privileged group; service account used interactively |
| Data exfiltration indicators | Unusual volume or destination of outbound data | 7 | Transfer above the threshold to a non-approved destination; upload to a non-approved cloud service; large export from ERP or CRM |
| Anomalous access times | Access outside normal hours by standard users | 4 | Authentication to an L1 system between 22:00 and 06:00 by a non-approved account |
| Malware and threat indicators | EDR detections, threat-feed matches, command-and-control traffic | 12 | Any EDR detection; DNS query to a threat-feed domain; connection to a known malicious IP |
| Configuration changes | Unexpected changes to security configuration | 5 | Firewall rule change outside a change window; Group Policy change; security group opened to 0.0.0.0/0 |
| Account lifecycle anomalies | Account changes outside the HR-driven process | 4 | New privileged account; account enabled after long dormancy; password reset without a ticket |

### Completion Instructions

- **Purpose**: State why the source is logged. Logging personal data needs a purpose; the DPO advises.
- **Central Platform**: All L1 and L2 sources must be on the central log platform. Report a gap as a risk to the CISO.
- **Immediately Available**: Searchable on the central platform without a restore.
- **Update frequency**: Update within 10 business days of a new source or a source change. Review the full inventory each quarter. The SOC Lead and the IT Operations Manager verify retention compliance each quarter.

### Retention and Protection

Retain this inventory and its superseded versions according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Protect log stores from alteration and unauthorised access. Apply legal holds before disposal.

### Corrections

Do not overwrite an entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the IT Operations Manager.

### Exceptions

A source that cannot meet its logging class needs a documented exception with compensating monitoring, an owner, and an expiry. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
