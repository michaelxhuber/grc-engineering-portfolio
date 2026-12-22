# Results of Deletion

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-52E66B87

This record logs each deletion of information from the organization systems and storage.

## Framework mapping

- ISO 27002: 8.10, 7.14
- GDPR: Article 17
- SOC 2: CC6.5, C1.2

## Template

### Purpose

This record logs each deletion of information from the organization systems and storage. It gives evidence that the deletion was authorised, executed, independently verified, and complete, or records what remains. The [Information Deletion Procedure](information-deletion-procedure.md) sets the process. This record supports ISO/IEC 27002:2022 8.10.

### Scope

All deletion jobs within the ISMS boundary of the organization: servers, workstations, databases, cloud storage, processor copies, backups, and paper. Triggers include the end of a retention period, an erasure request under GDPR Article 17, contract termination, and the end of a project. Sanitisation or destruction of a device or medium is recorded in [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) and linked here.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) and the Data Protection Officer (DPO) are the canonical role abbreviations in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| IT Operations Manager | Record Owner. Executes and records each deletion job and authorises corrections. |
| Asset Owner | Approves the need for deletion and records the lawful basis and the retention expiry. |
| Legal Counsel | Confirms retention duties and legal holds before deletion. Releases a hold in writing. |
| System Owner | Identifies all copies and is accountable for the execution on the system. |
| Verifier | A person independent of the executor, named by the ISMS Manager. Verifies each job before closure. |
| DPO | Advises on deletion of personal data. The DPO does not co-own this record. |
| CISO | Approves this record template and template changes. |

### Data Deletion Log

The rows below are examples. They are not company facts. A retention period in an example is not a legal period.

| Deletion ID | Trigger and Request Ref | Approved By (Asset Owner) | Legal Hold Check | Dataset / System | Classification | Copies and Locations | Method | Executor and Date | Verifier and Method | Retained Copies (owner, expiry) | Status | Evidence Ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] DEL-2026-001 | Retention expiry per schedule RS-HR-03 | HR Manager | No hold; Legal Counsel, 2026-01-20 | Archived HR records of leavers (database export) | Confidential | Archive database; 2 backup sets | Cryptographic erase of the archive volume after the key dependency check (KCHK-2026-004) | IT Operations engineer, 2026-01-31 | Named verifier: key destruction log and read attempt | Backup set B-2025-12, IT Operations Manager, expires 2026-03-31 | Partial: backup copy remains | CERT-2026-001 |
| [EXAMPLE] DEL-2026-002 | Contract termination, customer deletion clause | Commercial Director | No hold; Legal Counsel, 2026-02-10 | Customer dataset, Project X (cloud object storage) | Confidential (personal data) | Object storage; provider snapshots; processor copy | Application deletion through the provider API; key deleted after the key dependency check (KCHK-2026-006) | IT Operations engineer, 2026-02-14 | Named verifier: provider deletion confirmation and key deletion audit log | Provider backups: System Owner (cloud storage); restricted from use; expire 2026-03-15 per contract | Partial until provider backup expiry | CERT-2026-002 |
| [EXAMPLE] DEL-2026-003 | Project closure: test data no longer required | System Owner (ERP) | No hold; Legal Counsel, 2026-02-25 | UAT database, copy of production | Confidential (copy of production data) | Test server volume | Database dropped; test volume cryptographically erased | IT Operations engineer, 2026-02-28 | Named verifier: access attempt and tool report | None | Complete | CERT-2026-003 |
| [EXAMPLE] DEL-2026-004 | GDPR Article 17 erasure request DSR-2026-021 | Asset Owner (CRM) after DPO advice | No hold; Legal Counsel, 2026-03-06 | Data of one data subject (reference only) in CRM, email, and billing | Confidential (personal data) | CRM; mailbox; billing database; backups | Application deletion in each system; deletion list applied on restore | IT Operations Manager, 2026-03-10 | Named verifier: cross-system search and reconciliation | Backups: IT Operations Manager; restricted; expire 2026-04-10. Billing records: CFO; restricted to the legal duty; retention per schedule RS-FIN-02 | Partial: lawful retention and backup expiry recorded | CERT-2026-004 |
| [EXAMPLE] DEL-2026-005 | Backup retention expiry per schedule | IT Operations Manager | No hold; Legal Counsel, 2026-02-05 | 48 LTO-8 backup tapes from 2019 | Confidential | Offsite vault | Destroy: media destruction recorded in SDL-2026-003 | Destruction service, 2026-02-10 | Certificate checked against the handover list | None | Complete | CERT-SDL-2026-003 |

### Completion Instructions

- **Deletion ID**: Format `DEL-[YEAR]-[SEQ]`.
- **Method**: Use approved application deletion for active systems. For media, use the methods of [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md) or [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md). Ordinary file deletion is not sanitisation. Do not use overwrite for flash storage.
- **Keys**: Do not destroy a shared key before the dependency check in [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md). Preserve decryption for retained backups and archives.
- **Retained Copies**: Record why a copy cannot be deleted now, its owner, restrictions, and expiry. Do not mark the job Complete while copies or keys remain.
- **Verifier**: Independent of the executor. A hash comparison alone does not prove deletion. Record the scope and limitations.
- **Evidence Ref**: The internal or contractor certificate, or the tool and provider evidence.
- **Personal data**: Do not record the deleted personal data in this log. Use a reference only.
- **Update frequency**: Record each job within 5 business days after execution.

### Retention and Protection

Store this log and its evidence in the approved ISMS repository. Give access only to the IT Operations Manager, the ISMS Manager, the DPO, the CISO, and auditors on request. Retain the evidence according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Legal Counsel confirms the period that deletion evidence must be kept, for example for limitation periods or regulatory enquiries. Apply legal holds before disposal.

### Corrections

Do not overwrite an entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the IT Operations Manager.

### Exceptions

A deletion that cannot be completed by its due date needs a documented exception with the affected population, compensating controls, Risk Owner, expiry, and treatment plan. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk. Acceptance does not waive a GDPR duty or a statutory deadline.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
