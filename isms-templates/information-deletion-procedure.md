# Information Deletion Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-DDC82A10

This procedure implements Asset Management Policy for the organization.

## Framework mapping

- ISO 27002: 5.12, 7.14, 8.10, 5.33, 5.34
- NIST CSF: PR.DS, ID.AM-08
- GDPR: Article 5(1)(e), Article 17
- SOC 2: CC6.5, C1.2

## Template

### Purpose

This procedure implements [Asset Management Policy](asset-management-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Record a retention decision and legal-hold check for 100% of deletion requests before execution.
- Verify 100% of completed deletion jobs and record their evidence within 5 business days.
- Execute 100% of scheduled deletions by the approved due date. Any shorter applicable legal deadline takes precedence.
- Track 100% of retained backup copies to a named owner and final deletion date.

The IT Operations Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers digital and paper information, active systems, replicas, snapshots, archives, and processor-held copies.
Equipment leaving service follows [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md). Removable media follow [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md).

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The IT Operations Manager is the Process Owner and the Document Owner of this procedure. The IT Director approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. The ISMS Manager names a verifier independent of the executor.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Determine need and approve deletion | Asset Owner | Asset Owner | Legal Counsel; DPO | System Owner |
| Execute and record deletion | IT Operations Manager | System Owner | Asset Owner | ISMS Manager |
| Independently verify deletion | Verifier | ISMS Manager | System Owner | Asset Owner |

### Prerequisites & Inputs

- The requirements in [Asset Management Policy](asset-management-policy.md).
- The data inventory in [Information and Asset Inventory](information-and-asset-inventory.md) and classification under [Information Labelling Procedure](information-labelling-procedure.md).
- A request, approved retention expiry, or lawful erasure decision from [Protection of PII Procedure](protection-of-pii-procedure.md).
- Backup retention and restoration rules in [Backup Policy](backup-policy.md).
- The key dependency inventory under [Cryptography Management and Key Control](cryptography-management-and-key-control.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Authorise the Scope

1. The Asset Owner shall identify the data, purpose, locations, recipients, classification, retention requirement, and deletion trigger.
2. Legal Counsel shall confirm applicable retention and legal holds before deletion. A hold suspends deletion of affected information.
3. The Asset Owner shall record the lawful basis and expiry of each retention requirement. Template examples are not legal periods.
4. Legal Counsel shall release a hold in writing before deletion resumes.
5. Treat unlabelled information as Confidential. The classification levels are Public, Internal, Confidential, and Restricted.

#### Select and Execute the Method

1. The System Owner shall identify all copies, including derived data, replicas, caches, processor copies, snapshots, archives, and backups.
2. Use approved application deletion for active systems, followed by verification of access removal and record absence.
3. For media sanitisation, use the classification and media methods in [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md).
4. Do not treat ordinary file deletion as sanitisation of a device. Do not use overwrite for flash storage.
5. Use approved secure containers and contracted destruction for paper. Apply the levels in [Information Handling Procedure](information-handling-procedure.md).
6. Record the tool, version, request ID, affected locations, executor, time, method, result, and failure details.
7. Do not erase a shared key before the dependency checks in [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md).
8. Preserve decryption capability for retained backups and archives. Re-encrypt retained dependencies before the old key is destroyed.

#### Handle Retained Copies

1. The System Owner shall document why a backup cannot be selectively deleted and when its retention ends.
2. Restrict retained copies from ordinary use. Record an owner, access controls, expiry, and final deletion evidence.
3. Reapply the deletion list before restored data returns to service. Test this safeguard during restoration tests.
4. Obtain processor deletion evidence against the contract, including backup expiry and subprocessor copies.
5. Do not mark all copies deleted while retained backups or keys remain. Record partial completion and the remaining action.
6. Refer erasure requests and retention conflicts to [Protection of PII Procedure](protection-of-pii-procedure.md). A backup constraint does not waive GDPR duties.

#### Verify and Close

1. A verifier independent of the executor shall verify each deletion job before closure.
2. Verify active-system absence, processor evidence, media sanitisation results, and each retained-copy action as applicable.
3. A hash comparison alone does not prove deletion. Record the verification method, scope, limitations, time, and verifier.
4. Quarantine failed media or failed jobs. Repeat an approved method or destroy media where verification fails.
5. Record evidence in [Results of Deletion](results-of-deletion.md) within 5 business days after execution. Link certificates where applicable.
6. Update the inventory with the completion status and remaining retention dependencies. Do not erase the historical evidence.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
The request shall state the affected population, compensating controls, Risk Owner, expiry, and treatment plan.
Acceptance does not waive applicable law or extend a statutory deadline. Expired acceptance needs a new decision.
Report suspected compromise or disclosure immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The IT Operations Manager checks the objective targets monthly using the outputs below. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and test results of [Information Deletion Verification](information-deletion-verification.md). Its control measures remain authoritative.
The IT Operations Manager owns this procedure and reviews it at least annually, after material incidents, and after relevant legal or technical changes.
The IT Operations Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The IT Director approves changes. These company review intervals are not statutory intervals.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Scope, approvals, hold checks, method, execution, verification, and retained-copy dates | [Results of Deletion](results-of-deletion.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Media certificates and chain of custody | [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) | Per [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) |
| Updated data status and processor evidence | [Information and Asset Inventory](information-and-asset-inventory.md) and linked service tickets | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, review, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
