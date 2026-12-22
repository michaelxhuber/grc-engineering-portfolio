# Backup Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-FB2249F0

This policy sets how the organization backs up information, software, and system configurations, protects the backups, and recovers from them.

## Framework mapping

- ISO 27002: 8.13
- ISO 22301: 8.1, 8.4.5, 8.5
- SOC 2: CC7.5, CC9.1, A1.2, A1.3

## Template

### Introduction

This policy sets how the organization backs up information, software, and system configurations, protects the backups, and recovers from them. Backups support the recovery objectives of the business impact analysis and the recovery from incidents such as ransomware. This policy does not name products.

### Objective

The objective of this policy is to make sure that the organization can restore its information and systems on time. Each restore meets the recovery time objective (RTO) and the recovery point objective (RPO) of the system.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Information Backup Verification](information-backup-verification.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all information, software, and system configurations of the organization that need to be recovered. It covers servers, endpoints, databases, cloud services, and network devices. It applies to all personnel and service providers that run or depend on backups.

### Policy Requirements

#### Backup Plans

1. The IT Operations Manager shall keep a backup plan for each system in [Backup Plans](backup-plans.md). The plan states the data, the backup type, the frequency, the retention, the storage location, the encryption, the RTO, the RPO, and the responsible person.
2. The backup frequency of each system shall meet its RPO. The RPO comes from the [Business Impact Analysis (BIA)](business-impact-analysis-bia.md).
3. The System Owner shall confirm the backup plan of the system at least annually and after a significant change.

#### Backup Protection

1. Backups shall be stored at a location that is physically separate from the original data.
2. At least one copy of each critical backup shall be isolated from the production network or immutable, so that ransomware cannot change it.
3. Backups shall be encrypted, as given in [Cryptography Management and Key Control](cryptography-management-and-key-control.md).
4. The keys that encrypt a backup shall stay available for as long as the backup is retained. The [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md) shall keep old keys for that period.
5. Access to backups and to backup systems shall be restricted to authorised roles, as given in [Access Management Policy](access-management-policy.md).
6. Backup media and facilities shall be physically protected, as given in the [Physical Security Policy](physical-security-policy.md).

#### Retention

1. Backups shall be retained for at least 35 days. A system can need a longer retention, which its backup plan states.
2. Backup retention does not replace the retention schedules for records. These are in the [Documents and Records Policy](documents-and-records-policy.md) and the [Privacy Policy](privacy-policy.md).
3. Personal data in backups shall be deleted when the backups expire, as given in the [Information Deletion Procedure](information-deletion-procedure.md).

#### Verification and Restore Testing

1. Each backup job shall be monitored. Each failed job shall be resolved or escalated within the time in the Monitoring Specification of [Information Backup Verification](information-backup-verification.md).
2. The integrity of backups shall be verified.
3. Each critical system shall be restore-tested at least every 12 months, against its RTO and RPO. Systems with a short RTO shall be tested more often, as given in [Results of Backup Tests](results-of-backup-tests.md).
4. Each restore test shall be recorded in [Results of Backup Tests](results-of-backup-tests.md). A test that misses its RTO or RPO shall lead to a corrective action.

#### Recovery

1. Recovery from backups shall follow the documented procedures in the [ICT Continuity Plans](ict-continuity-plans.md).
2. After a restore, the System Owner shall confirm that the information is complete and correct before the system goes back into normal operation.
3. Restore tests shall be part of the [Business Continuity Exercise Programme](business-continuity-exercise-programme.md).

#### Roles & Responsibilities

| Role | Responsibilities |
|---|---|
| Chief Information Security Officer (CISO) | Approve this policy. |
| ISMS Manager | Own and maintain this policy (Document Owner). Verify the evidence of backup and restore testing. |
| IT Operations Manager | Run the backups. Keep the backup plans. Run the restore tests. |
| System Owner | Confirm the backup plan and the restore results for the system. |
| Business Continuity Manager | Supply the RTO and RPO from the BIA. Include restore tests in the exercise programme. |

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An exception shall not leave a critical system without a backup that can be restored.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a significant change to the IT infrastructure, the BIA results, or the threats. The CISO approves it.

The implementing control [Information Backup Verification](information-backup-verification.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
