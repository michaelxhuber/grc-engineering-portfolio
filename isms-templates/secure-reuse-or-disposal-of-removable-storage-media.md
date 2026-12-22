# Secure Reuse or Disposal of Removable Storage Media

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-3803F345

This procedure implements Asset Management Policy for the organization.

## Framework mapping

- ISO 27002: 7.10, 7.14, 8.10, 5.12
- NIS2: Article 21(2)(i)
- NIST CSF: ID.AM-05, ID.AM-08, PR.PS-03
- SOC 2: CC6.5, CC6.7, C1.2

## Template

### Purpose

This procedure implements [Asset Management Policy](asset-management-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Verify 100% of media before reuse or release. Destroy 100% of Restricted media.
- Record 100% of sanitisation and destruction events within 5 business days.
- Match 100% of destruction certificates to the media identifiers and chain of custody.

The IT Operations Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers USB devices, external disks, memory cards, tapes, and optical media owned or controlled by the organization.
It covers internal reuse, sale, return, repair, and destruction. Equipment follows [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md).

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The IT Operations Manager is the Process Owner and the Document Owner of this procedure. The IT Director approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. The ISMS Manager names a verifier independent of the executor.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Approve disposition and check retention | Asset Owner | Asset Owner | Legal Counsel; ISMS Manager | IT Asset Manager |
| Select method and execute | IT Operations Manager | IT Operations Manager | System Owner | Asset Owner |
| Verify sanitisation independently | Verifier | ISMS Manager | IT Operations Manager | IT Asset Manager |
| Reconcile certificates and asset status | IT Asset Manager | IT Operations Manager | Facilities Manager | Asset Owner |

### Prerequisites & Inputs

- The requirements in [Asset Management Policy](asset-management-policy.md).
- The asset ID, serial number, custody record, and intended disposition in [Information and Asset Inventory](information-and-asset-inventory.md).
- The highest historical classification under [Information Labelling Procedure](information-labelling-procedure.md).
- Contracted destruction arrangements under [Supplier Management Policy](supplier-management-policy.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Approve and Secure Media

1. The Asset Owner shall approve the disposition and identify retained information before sanitisation.
2. Legal Counsel shall confirm holds and preservation duties. Do not sanitise or destroy held media without written release.
3. Copy required information to an approved location before sanitisation. Verify the copy and its protection.
4. Store pending media in a locked holding area. Record each custody transfer and media identifier.
5. Use the highest classification ever stored. Treat unknown classification as Confidential.

#### Select the Method

Follow the company methods in [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md). These choices are company requirements, not universal NIST mandates.

| Classification and medium | Minimum method | Disposition |
|---|---|---|
| Public or Internal on magnetic disks | Clear with approved overwrite of addressable storage | Reuse or release after verification |
| Public or Internal on solid-state storage; Confidential on supported media | Purge with a validated device command or eligible cryptographic erase | Reuse or release after verification |
| Restricted; failed or unverifiable sanitisation; unsupported media | Destroy | No reuse of storage |
| Optical media | Destroy | No reuse |

Physical destruction shall meet DIN 66399 level 4 for the media class, or level 5 for Restricted information.
Use the applicable media class, such as H for hard disks or E for electronic media. Degaussing alone is insufficient.

1. Do not use overwrite for flash media. Wear levelling can leave inaccessible data outside the overwrite scope.
2. Cryptographic erase needs encryption throughout the media lifecycle and destruction of every relevant key copy.
3. Before cryptographic erase, check all key dependencies under [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md).
4. Do not destroy a key still needed by retained backups, archives, or other systems. Re-encrypt retained dependencies first.
5. If eligible erasure cannot be demonstrated, destroy the medium. Do not describe key deletion alone as physical destruction.

#### Execute and Verify

1. The IT Operations Manager shall record method, tool version, media identifier, executor, time, and result for each medium.
2. A verifier independent of the executor shall verify each Clear or Purge result before reuse or release.
3. For Confidential and Restricted information, the ISMS Manager shall name the verifier.
4. Use read-back checks or a validated verification report suitable for the medium. Record scope, result, and limitations.
5. Quarantine failed media and destroy it. Do not release media after an unverifiable result.
6. Issue an internal certificate for every verified sanitisation in [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md).
7. For destruction, reconcile the provider certificate with every media identifier and the custody log before closure.
8. The IT Asset Manager shall record events within 5 business days and update the asset status.
9. Remove company labels only after custody and verification records are complete. Configure reused media before reassignment.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
The request shall state the affected population, compensating controls, Risk Owner, expiry, and treatment plan.
Acceptance does not waive applicable law or extend a statutory deadline. Expired acceptance needs a new decision.
Report suspected compromise or disclosure immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The IT Operations Manager checks the objective targets monthly using the outputs below. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and test results of [Secure Equipment Disposal and Reuse Control](secure-equipment-disposal-and-reuse-control.md). Its control measures remain authoritative.
The IT Operations Manager owns this procedure and reviews it at least annually, after material incidents, and after relevant legal or technical changes.
The IT Operations Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The IT Director approves changes. These company review intervals are not statutory intervals.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Approval, holds, method, execution, independent verification, and internal certificate | [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) | Per [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) |
| Custody transfers and provider destruction certificates | [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) | Per [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) |
| Reuse or disposal status | [Information and Asset Inventory](information-and-asset-inventory.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, review, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
