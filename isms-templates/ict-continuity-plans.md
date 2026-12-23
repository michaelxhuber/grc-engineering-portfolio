# ICT Continuity Plans

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-B9A14697

This record holds the ICT continuity plans of the organization.

## Framework mapping

- ISO 27002: 5.30, 8.13
- CIS Controls v8: 11.1
- NIST CSF: RC.RP-01, ID.IM-04
- ISO 22301: 8.4.5, 8.5
- SOC 2: CC7.5, CC9.1, A1.2

## Template

### Purpose

This record holds the ICT continuity plans of the organization. The plans recover critical ICT services within the recovery time objectives (RTOs) and recovery point objectives (RPOs) of the [Business Impact Analysis (BIA)](business-impact-analysis-bia.md). They support [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md). [ICT Continuity Readiness Control](ict-continuity-readiness-control.md) is the implementing control. This record supports ISO/IEC 27002:2022 5.30 and ISO 22301:2019 clause 8.4.

### Scope

All ICT services that support an activity in the BIA. Test the plans at least every 12 months. Update them after each significant change, exercise, or activation.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) and the Data Protection Officer (DPO) are the canonical role abbreviations in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| IT Manager | Record Owner. Keeps these plans, activates them, coordinates ICT recovery, and authorises corrections. |
| IT Operations Manager | Executes the recovery steps and the restore tests. |
| System Owner | Verifies restoration, data integrity, the data-loss interval, and security before the system returns to service. |
| Business Continuity Manager | Supplies the RTO and RPO from the BIA. Assesses BCP activation. |
| CEO | Decides BCP activation and stand-down, or an authorised substitute does, as given in [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md). |
| Incident Manager | Coordinates the security incident response when the disruption is a security incident. |
| CISO | Keeps confidentiality, integrity, access control, and logging during recovery. Approves this record template and template changes. |

Each duty has a named primary and an available substitute with documented authority. Substitutes do not need a prolonged absence before they act.

### ICT Recovery Priorities

The rows below are examples. They are not company facts. Trace each RTO and RPO to the BIA. The RPO of a service is not longer than the RPO of any linked activity. The RTO of a service leaves time within each linked activity RTO for the rest of the recovery sequence. Check each recovery strategy against [Backup Plans](backup-plans.md) and [Results of Backup Tests](results-of-backup-tests.md).

| ICT Service | BIA Activity | System Owner | RTO | RPO | Recovery Strategy | Recovery Lead | Dependencies (recovery order) | Recovery Evidence |
|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] Directory services | BIA-01 | IT Manager | 2 h | 4 h | Restore the 4-hourly system state backup to a standby domain controller. The cloud directory stays available through replication. | IT Operations Manager | Network, DNS, DHCP | Not yet tested |
| [EXAMPLE] ERP system | BIA-02, BIA-04, BIA-05 | System Owner (ERP) | 4 h | 1 h | Restore the last full, incremental, and 15-minute transaction log backups to a warm standby server. | IT Operations Manager | Network, directory services, database server | BKP-TEST-2026-001 (Pass) |
| [EXAMPLE] Email (cloud) | BIA-03 | System Owner (Email) | 2 h | 1 h | Provider geo-redundancy. Restore lost data from the independent cloud backup. | IT Operations Manager | Internet, directory services | Provider report only; own restore test not yet done |
| [EXAMPLE] VPN access | BIA-01 | IT Manager | 1 h | N/A: no data recovery need | Fail over to the secondary VPN concentrator. | IT Operations Manager | Internet, directory services | Not yet tested |
| [EXAMPLE] SCADA / OT systems | BIA-09 | System Owner (OT) | 8 h | 24 h | Restore the configuration from the offline backup (every 24 hours and after each approved change). The OT vendor recommissions the system. | System Owner (OT) with the OT vendor | OT network, power | Not yet tested |

A supplier statement alone does not prove recovery capability. Record "Not yet tested" until a test or disruption record shows the RTO and RPO were met.

### Activation Criteria

Assess activation when a disruption threatens an approved RTO, RPO, or minimum business continuity objective (MBCO). Activate before the RTO is exceeded. Do not wait for the failure to occur. Activate this plan when any of these conditions is present:

- A critical ICT service is forecast to stay unavailable beyond its RTO, or data loss is forecast to exceed its RPO.
- Ransomware or a significant data loss is confirmed.
- The primary data centre is destroyed or cannot be accessed.
- Loss of primary internet connectivity for more than 30 minutes, or sooner when an RTO is threatened.
- The CEO or an authorised substitute activates the BCP.

**Escalation levels:**

- **Level 1 — Service incident:** One system fails and its RTO is not threatened. The IT Operations Manager acts under the runbook and informs the IT Manager.
- **Level 2 — ICT continuity event:** Several critical services are affected, or an RTO or RPO is threatened. The IT Manager activates this plan and coordinates ICT recovery. The IT Manager escalates to the Business Continuity Manager for the BCP activation assessment.
- **Level 3 — Disaster:** The primary data centre is unavailable, or the BCP is activated. The CEO or an authorised substitute decides BCP activation as given in [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md). The IT Manager coordinates ICT recovery under the BCP.

At any level, report a suspected security incident through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md). The Incident Manager then coordinates the security incident response. Preserve evidence and backups before destructive action. An activation does not waive [Change Control Procedure](change-control-procedure.md) or residual risk acceptance.

### Emergency Communication Tree

| Role | Name | Substitute | Primary Contact | Secondary Contact | Notified By |
|---|---|---|---|---|---|
| CEO | {Name} | {Name} | {Phone} | {Email} | Business Continuity Manager |
| Business Continuity Manager | {Name} | {Name} | {Phone} | {Email} | IT Manager |
| CISO | {Name} | {Name} | {Phone} | {Email} | IT Manager or Incident Manager |
| Incident Manager | {Name} | {Name} | {Phone} | {Email} | IT Manager |
| IT Manager | {Name} | {Name} | {Phone} | {Email} | IT Operations Manager |
| IT Operations Manager | {Name} | {Name} | {Phone} | {Email} | IT Manager |
| System Owner (OT) | {Name} | {Name} | {Phone} | {Email} | IT Manager |
| DPO | {Name} | {Name} | {Phone} | {Email} | Incident Manager, when personal data can be affected |
| External IT forensics | {Vendor Name} | N/A | {Phone} | {Email} | Incident Manager |

Record each notification time and acknowledgement. When a person does not acknowledge, contact the substitute at once.

### Test Schedule

| Test Type | Scope | Minimum Frequency | Responsible | Last Tested | Next Due |
|---|---|---|---|---|---|
| Full failover test | Failover of the primary data centre to the recovery infrastructure | Every 12 months | IT Manager | {Date} | {Date} |
| Restore test | Restore of critical systems from production backups, at the frequency in [Results of Backup Tests](results-of-backup-tests.md) | Every 6 months for Tier 1 systems | IT Operations Manager | {Date} | {Date} |
| Tabletop exercise | Scenario walkthrough, for example ransomware or data centre loss | Every quarter | IT Manager with the Incident Manager | {Date} | {Date} |

Record restore results in [Results of Backup Tests](results-of-backup-tests.md). Record exercises in [Business Continuity Plan (BCP) Test Records](business-continuity-plan-bcp-test-records.md). A tabletop exercise does not prove an RTO or RPO. A missed RTO or RPO leads to a corrective action under the [Corrective Action Procedure](corrective-action-procedure.md) and a re-test.

### Retention and Protection

Store these plans and their test reports in the approved ISMS repository. Give access on a need-to-know basis to Top Management, the CISO, the IT Director, the IT Manager, the IT Operations Manager, the Business Continuity Manager, and auditors on request. Keep a protected copy that is available when the primary ICT is unavailable. Retain the plans, superseded versions, and test reports according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Do not retain superseded versions indefinitely without a documented reason. Apply legal holds before disposal.

### Corrections

Do not overwrite an approved entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the IT Manager.

### Exceptions

An ICT service without a tested recovery path, or with a strategy that cannot meet its RTO or RPO, is an exception. Document it with interim measures, an owner, and a remediation date. Escalate infeasible objectives through [Business Continuity Strategy Review](business-continuity-strategy-review.md). The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
