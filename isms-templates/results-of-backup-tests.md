# Results of Backup Tests

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-050861B3

This record logs the results of all backup and restore tests on the organization systems.

## Framework mapping

- ISO 27002: 8.13, 5.29
- ISO 27001: 8.1
- NIST CSF: PR.DS-11
- ISO 22301: 8.5, 9.1
- SOC 2: CC7.5, A1.3

## Template

### Purpose

This record logs the results of all backup and restore tests on the organization systems. It gives evidence that backup data can be recovered, that the recovery time objective (RTO) and the recovery point objective (RPO) are met, and that issues are tracked to resolution. The [Backup Policy](backup-policy.md) sets the requirements. [Information Backup Verification](information-backup-verification.md) is the implementing control. This record supports ISO/IEC 27002:2022 8.13.

### Scope

This record covers all systems and datasets in the ISMS scope of the organization that have a plan in [Backup Plans](backup-plans.md). This includes on-premises servers, cloud workloads, databases, and SaaS data exports.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) is the canonical role abbreviation in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| IT Operations Manager | Record Owner. Owns the test schedule, runs the restore tests, records each result, and authorises corrections. |
| System Owner | Confirms that the restored information is complete and correct. Accepts or rejects the restore result. |
| ISMS Manager | Verifies the evidence of backup and restore testing. |
| Verifier | A named person independent of the tester. Verifies the result against the targets. |
| CISO | Approves this record template and template changes. |

### Backup Restore Test Log

The rows below are examples. They are not company facts.

| Test ID | Test Date | System / Dataset | Recovery Point Used | Simulated Loss Point | Test Type | Tester | RTO Target / Achieved | RPO Target / Achieved | Data Integrity Confirmed | Result | Issues Found | Corrective Action and Re-test | System Owner Acceptance | Verified By | Next Test Due |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] BKP-TEST-2026-001 | 2026-01-15 | ERP database | 2026-01-15 08:45 (log backup) | 2026-01-15 08:59 | Full Restore | IT Operations engineer (named) | 4 h / 3 h 22 min | 1 h / 14 min | Yes | Pass | None | N/A | Accepted, 2026-01-15 | ISMS Manager | 2026-07-15 |
| [EXAMPLE] BKP-TEST-2026-002 | 2026-01-20 | File server, document share | 2026-01-19 22:30 | 2026-01-20 18:30 | Partial Restore (selected files) | IT Operations engineer (named) | 4 h / 1 h 45 min | 24 h / 20 h | No: 3 restored files were corrupt. The corruption existed at the source before the backup. | Fail | Corrupt source files were backed up without detection | CA-2026-014: source files restored from the prior recovery point; integrity alert added. Re-test BKP-TEST-2026-006. | Rejected, 2026-01-20 | ISMS Manager | 2026-02-20 (re-test) |
| [EXAMPLE] BKP-TEST-2026-003 | 2026-02-10 | DR environment, application tier | 2026-02-10 03:00 | 2026-02-10 07:30 | DR Failover | IT Manager and IT Operations engineer (named) | 8 h / 11 h 15 min | 4 h / 4 h 30 min | Yes | Fail | RTO and RPO missed. The DR runbook had outdated server IP addresses and no DNS cutover steps. | CA-2026-021: DR runbook updated (DRP-2026-v2). Re-test BKP-TEST-2026-004. | Rejected, 2026-02-10 | ISMS Manager | 2026-03-10 (re-test) |
| [EXAMPLE] BKP-TEST-2026-004 | 2026-03-10 | DR environment, application tier | 2026-03-10 03:00 | 2026-03-10 06:55 | DR Failover (re-test of BKP-TEST-2026-003) | IT Manager and IT Operations engineer (named) | 8 h / 7 h 40 min | 4 h / 3 h 55 min | Yes | Pass | Minor: a high DNS TTL added 12 minutes to the cutover | DNS TTL reduced to 300 s on critical records | Accepted, 2026-03-10 | ISMS Manager | 2026-09-10 |
| [EXAMPLE] BKP-TEST-2026-005 | 2026-03-25 | Customer data warehouse (cloud) | 2026-03-24 01:00 | 2026-03-25 00:00 | Partial Restore (single table) | IT Operations engineer (named) | 1 h / 48 min | 24 h / 23 h | Yes | Pass | None | N/A | Accepted, 2026-03-25 | ISMS Manager | 2026-09-25 |

A re-test gets a new test ID. The failed result stays recorded as Fail after the corrective action.

### Test Frequency by BIA Priority Tier

The priority tiers are in the [Business Impact Analysis (BIA)](business-impact-analysis-bia.md). Each critical system is restore-tested at least every 12 months, as the [Backup Policy](backup-policy.md) requires. Systems with a short RTO are tested more often.

| BIA Priority Tier | Test Type | Minimum Frequency | Notes |
|---|---|---|---|
| Tier 1 (RTO ≤ 4 hours) | Full restore or DR failover | Every 6 months | DR failover at least once every 12 months. Full restore between failovers. |
| Tier 2 (RTO ≤ 24 hours) | Full restore | Every 12 months | Partial restore of key datasets each quarter. |
| Tier 3 (RTO ≤ 72 hours) | Partial restore | Every 12 months | Full restore after a major platform change. |
| Tier 4 (RTO > 72 hours) | Job completion and integrity check; restore test | Integrity check each quarter; restore test every 12 months | Automated integrity alerts are sufficient for the quarterly check. |

### Completion Instructions

- **Test Type**: Use one of these terms. Full Restore: complete system rebuild from backup. Partial Restore: selected files or tables. DR Failover: failover to the DR environment and validation of the service. Integrity Check: automated backup validation without a live restore. An integrity check does not prove the RTO.
- **RTO Target / Achieved**: The target is the system RTO in [Backup Plans](backup-plans.md). The achieved value is the technical restore duration, from the start of the restore to the restored and validated system. It does not prove the activity RTO in the [Business Impact Analysis (BIA)](business-impact-analysis-bia.md). That RTO also includes detection, decision, mobilisation, dependency recovery, and business resumption. Exercises in [Business Continuity Plan (BCP) Test Records](business-continuity-plan-bcp-test-records.md) measure it.
- **Simulated Loss Point**: The date and time at which the test assumes the data loss occurred.
- **RPO Achieved**: The time between the recovery point used and the simulated loss point.
- **Test evidence**: Link the test report. It records the simulated loss point, the restore start, the restore end, the validation end, and the System Owner acceptance time, each with the time zone.
- **Data Integrity Confirmed**: Yes only when the System Owner confirms that the restored information is complete and correct.
- **Result**: Pass only when the RTO target is met, the RPO target is met, the data integrity is confirmed, and the System Owner accepts the result. Fail when a target is missed, data corruption is found, or the test is aborted. There is no tolerance band.
- **Issues Found**: Record all issues. Track minor issues to resolution even when they do not cause a failure.
- **Corrective Action and Re-test**: A failed test leads to a corrective action under the [Corrective Action Procedure](corrective-action-procedure.md) and a re-test before the backup is relied on. Assess the continuity impact through [ICT Continuity Readiness Control](ict-continuity-readiness-control.md).
- **Verified By**: A named person independent of the tester verifies the result.
- **Update frequency**: Record each result within 5 business days of test completion.

### Retention and Protection

Store this record, the test reports, and the supporting logs in the approved ISMS repository. Give access to authorised roles only. Retain them according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Retain failed test records and their remediation evidence for the full period, whatever the resolution status. Apply legal holds before disposal.

### Corrections

Do not overwrite a recorded result. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the IT Operations Manager. A correction does not change a Fail to a Pass. Only a new passed test does.

### Exceptions

A system that misses its test due date, or that has no passed test, is a deviation. Record it with an owner and a target date, and report it to the ISMS Manager. A critical system with no tested restore path is never an acceptable standing state. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept any residual risk.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
