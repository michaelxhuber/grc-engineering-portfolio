# Information Backup Verification

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-3AD06D7B

Ensure backups of information, software, and systems are taken on schedule, protected, and — critically — proven restorable through testing, so that data can actually be recovered after loss, corruption, or ransomware.

## Framework mapping

- ISO 27002: 8.13
- NIS2: Article 21(2)(c)
- NIST CSF: PR.DS-11
- CIS Controls v8: 11
- GDPR: Article 32
- SOC 2: CC7.5, A1.2, A1.3

## Template

### Control Objective

Ensure backups of information, software, and systems are taken on schedule, protected, and — critically — proven restorable through testing, so that data can actually be recovered after loss, corruption, or ransomware. An untested backup is a hope, not a control.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (backups, backup plans, and restore tests); System Owners (backup plan confirmation and restore acceptance) |
| Nature | Preventive (backups) and detective (success monitoring, restore testing); automated with managed testing |
| Trigger / frequency | Backups per schedule; success monitoring continuous; restore testing at a defined frequency per system criticality |
| Coverage | Critical information, software, and system configurations per the [Backup Policy](backup-policy.md), including cloud and SaaS data where applicable |
| Required mechanism | Scheduled backups meeting RPO, protected backup storage (encryption, access control, immutability/offline copy against ransomware), success monitoring, and periodic restore testing |
| Key dependencies | [Backup Policy](backup-policy.md), [Backup Plans](backup-plans.md) / [Backup Policy](backup-policy.md), [Results of Backup Tests](results-of-backup-tests.md) (record), [ICT Continuity Readiness Control](ict-continuity-readiness-control.md) (recovery), [Cryptography Management and Key Control](cryptography-management-and-key-control.md) (backup encryption), [Redundancy for Information Processing Facilities](redundancy-for-information-processing-facilities.md) |

### Control Operation

1. Perform backups per the schedule and scope in the [Backup Policy](backup-policy.md), meeting defined recovery point objectives (RPO) per system.
2. Protect backups: encrypt at rest, restrict access, and maintain an immutable or offline copy resistant to ransomware and insider deletion (3-2-1 principle).
3. Monitor backup success/failure; investigate and remediate failures within service levels; alert on missed backups.
4. Test restoration at a defined frequency per system criticality — verify data integrity and that recovery meets the required RTO/RPO, not just that the job ran.
5. Record backup and restore-test results in [Results of Backup Tests](results-of-backup-tests.md).
6. Align backup retention with retention and legal-hold requirements; protect backup encryption keys for the retention period.
7. Feed restore-test failures into remediation and into [ICT Continuity Readiness Control](ict-continuity-readiness-control.md).

### Evidence

- Backup schedule and success/failure monitoring records.
- Backup protection configuration (encryption, access, immutability/offline copy).
- Restore-test records with integrity and RTO/RPO verification ([Results of Backup Tests](results-of-backup-tests.md)).
- Failure investigations and remediation.
- Retention/key-management alignment.

### Test Procedure

1. Verify backups run per schedule and meet defined RPO for sampled critical systems.
2. Confirm backup protection: encryption, restricted access, and an immutable/offline copy.
3. Review backup success monitoring; trace sampled failures to remediation.
4. Inspect restore-test records and, where feasible, witness a restore — verify data integrity and RTO/RPO achievement, not just job completion.
5. Confirm retention alignment and backup-key management.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Critical information, software, and system configurations per the [Backup Policy](backup-policy.md), including cloud and SaaS data where applicable |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Backups per schedule; success monitoring continuous; restore testing at a defined frequency per system criticality) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled critical systems are backed up on schedule meeting RPO.
- Backups are encrypted, access-controlled, and include an immutable/offline copy.
- Backup failures are detected and remediated within service levels.
- Restore tests prove recoverable data meeting RTO/RPO.
- Retention and backup keys are managed for the required period.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Backup job success | Backup system job report | At least 99% of scheduled jobs succeed per month; every failure resolved or escalated within 2 working days |
| Restore testing | Documented restore test results against RTO and RPO | 100% of critical systems restore-tested within 12 months; at least 95% of tests meet their RTO and RPO |
| Backup integrity and isolation | Verification of checksums and immutable or offline copy status | 100% of critical backup sets verified and held in at least one isolated copy |

**Measured:** Monthly, with restore testing at least annually. **Evaluated by:** IT Operations Manager, verified by the ISMS Manager.

Thresholds implement the monitoring requirement of [Backup Policy](backup-policy.md).

### Exceptions and Remediation

A system temporarily outside backup coverage (new onboarding, technical limitation) requires a documented exception with interim protection and a remediation date — a critical system with no tested restore path is never an acceptable standing state. A failed restore test is a serious finding: remediate and re-test before relying on the backup, and assess continuity impact via [ICT Continuity Readiness Control](ict-continuity-readiness-control.md). Absence of an immutable/offline copy for ransomware resilience shall be treated as a high-priority gap.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
