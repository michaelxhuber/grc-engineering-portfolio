# Backup Plans

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-2667A1F5

This record holds the backup plan for each system and dataset in the ISMS scope of the organization.

## Framework mapping

- ISO 27002: 8.13, 5.30, 8.24, 7.10
- CIS Controls v8: 11.2
- NIST CSF: RC.RP-01, PR.DS-01, PR.DS-11
- SOC 2: A1.2

## Template

### Purpose

This record holds the backup plan for each system and dataset in the ISMS scope of the organization. Each plan shows how the backup meets the recovery point objective (RPO) and recovery time objective (RTO) of the system. The [Backup Policy](backup-policy.md) sets the requirements. [Information Backup Verification](information-backup-verification.md) is the implementing control. This record supports ISO/IEC 27002:2022 8.13.

### Scope

All production IT systems, operational technology (OT) systems, databases, configuration data, and business-critical information within the ISMS scope of the organization. This includes on-premises, cloud-hosted, SaaS, and hybrid environments.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) is the canonical role abbreviation in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| IT Operations Manager | Record Owner. Keeps the backup plans, runs the backups and the restore tests, and authorises corrections. |
| System Owner | Confirms the backup plan of the system at least annually and after a significant change. |
| Business Continuity Manager | Supplies the RTO and RPO from the [Business Impact Analysis (BIA)](business-impact-analysis-bia.md). |
| ISMS Manager | Verifies the evidence of backup and restore testing. |
| CISO | Approves this record template and template changes. |

### Backup Strategy Register

The rows below are examples. They are not company facts. Replace them with validated plans.

| System / Dataset | BIA Activity | System Owner | Backup Type | Frequency | RPO | RTO | Backup Retention | Storage Locations | Isolated or Immutable Copy | Encryption and Key Reference | Last Restore Test | System Owner Confirmation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] ERP database | BIA-02, BIA-04, BIA-05 | System Owner (ERP) | Full + incremental + transaction log | Weekly (full), daily (incremental), every 15 minutes (log) | 1 h | 4 h | 90 days | Local NAS; cloud (separate region) | Immutable cloud copy, 35 days | AES-256; key KEY-ERP-BKP | BKP-TEST-2026-001 (Pass) | 2026-01-10 |
| [EXAMPLE] Directory services | BIA-01 | IT Manager | System state | Every 4 hours | 4 h | 2 h | 60 days | Local NAS; offsite vault | Offline copy, weekly | AES-256; key KEY-DIR-BKP | Not yet tested | 2026-01-10 |
| [EXAMPLE] File server | BIA-07 | System Owner (File server) | Full + differential | Weekly (full), daily (differential) | 24 h | 4 h | 60 days | Cloud (separate region) | Immutable cloud copy, 35 days | AES-256; key KEY-FS-BKP | BKP-TEST-2026-002 (Fail); re-test BKP-TEST-2026-006 due 2026-02-20 | 2026-01-12 |
| [EXAMPLE] SCADA configuration | BIA-09 | System Owner (OT) | Configuration snapshot | Every 24 hours and after each approved configuration change | 24 h | 8 h | 12 months | Encrypted offline media; offsite vault | Offline media | AES-256; key KEY-OT-BKP | Not yet tested | 2026-01-15 |

### Completion Instructions

| Column | How to Complete |
|---|---|
| System / Dataset | Name of the system, application, or dataset. |
| BIA Activity | The activity IDs in the [Business Impact Analysis (BIA)](business-impact-analysis-bia.md) that depend on this system. |
| System Owner | The System Owner who confirms this plan. |
| Backup Type | Full, incremental, differential, transaction log, snapshot, system state, or configuration. |
| Frequency | How often the backups run. The interval between recovery points must not be longer than the RPO. |
| RPO / RTO | The values traced to the BIA. The RPO is the maximum tolerable data loss. It is not longer than the RPO of any linked BIA activity. The RTO is the maximum time to restore the system. It leaves time within each linked activity RTO for the rest of the recovery sequence. |
| Backup Retention | How long backup copies are kept. The minimum is 35 days. State a longer period when the system needs it. |
| Storage Locations | The primary and the secondary location. At least one copy is physically separate from the original data. |
| Isolated or Immutable Copy | For each critical backup, the copy that is isolated from the production network or immutable. |
| Encryption and Key Reference | The encryption applied and the key reference under [Cryptography Management and Key Control](cryptography-management-and-key-control.md). The key stays available for as long as the backup is retained. |
| Last Restore Test | The test ID in [Results of Backup Tests](results-of-backup-tests.md). Write "Not yet tested" when no test exists. A plan without a passed test does not prove the RPO or RTO. |
| System Owner Confirmation | The date of the last confirmation by the System Owner. |

**Update frequency:** The System Owner confirms each plan at least annually and after a significant change. Restore test frequencies are in [Results of Backup Tests](results-of-backup-tests.md).

Backup retention does not replace the retention schedules for records and personal data. Personal data in backups is deleted when the backups expire, as given in the [Information Deletion Procedure](information-deletion-procedure.md).

### Retention and Protection

Store this record in the approved ISMS repository. Give access to authorised roles only, as given in [Access Management Policy](access-management-policy.md). Retain this record and its superseded versions according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Apply legal holds before disposal.

### Corrections

Do not overwrite a confirmed entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the IT Operations Manager.

### Exceptions

A system without a backup plan, or with a plan that does not meet its RPO, is an exception. Document it with interim protection, an owner, and a remediation date. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk. An exception does not leave a critical system without a backup that can be restored.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
