# Sanitization and Destruction Logs

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-6844B5DC

This record logs each sanitisation and destruction of the organization storage media and information-bearing equipment.

## Framework mapping

- ISO 27002: 7.14, 8.10
- SOC 2: CC6.5, C1.2

## Template

### Purpose

This record logs each sanitisation and destruction of the organization storage media and information-bearing equipment. It gives evidence that information was made irrecoverable before a device was reused, released, or destroyed. The [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md) and [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md) set the methods. This record supports ISO/IEC 27002:2022 7.14 and 8.10.

### Scope

All storage media and equipment with storage that the organization owns or leases: hard disks, solid-state drives, USB drives, backup tapes, optical media, mobile devices, and printers or copiers with disks. It applies whether the organization or a contracted destruction service does the work.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) is the canonical role abbreviation in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| IT Operations Manager | Record Owner. Selects the method, sanitises or hands over for destruction, issues internal certificates, and authorises corrections. |
| IT Asset Manager | Records each device in this log within 5 business days. |
| Verifier | A person independent of the executor, or an automated verification report. For Confidential and Restricted information, the ISMS Manager or a person whom the ISMS Manager names. |
| Asset Owner | Approves the disposal and checks retention and legal holds with Legal Counsel. |
| CISO | Approves this record template and template changes. |

### Sanitisation and Destruction Log

The rows below are examples. They are not company facts. The classification is the highest classification that the device ever stored. If it is not known, treat the device as Confidential.

| Log ID | Date | Asset / Media ID and Serial | Asset Type | Classification | Method (Clear / Purge / Destroy) | Technique and Standard | Executor | Verifier and Result | Certificate No. | Disposition | Destruction Service and Chain of Custody | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] SDL-2026-001 | 2026-01-20 | AST-LAP-0312, S/N {serial} | Laptop HDD (500 GB) | Confidential | Purge | Cryptographic erase; the disk was encrypted for its whole life and no key copy exists; NIST SP 800-88 | IT Operations engineer | ISMS Manager: read-back sample, pass | CERT-SDL-2026-001 | Reuse inside the organization | N/A | Media health check passed |
| [EXAMPLE] SDL-2026-002 | 2026-01-25 | AST-SSD-0099, S/N {serial} | SSD (256 GB NVMe) | Confidential | Purge | NVMe secure erase command; NIST SP 800-88 | IT Operations engineer | ISMS Manager: verification tool report, pass | CERT-SDL-2026-002 | Reuse inside the organization | N/A | Tool log attached |
| [EXAMPLE] SDL-2026-003 | 2026-02-10 | TAPE-2019-001 to TAPE-2019-048 (serial list attached) | LTO-8 backup tapes | Confidential (includes personal data) | Destroy | Shredding to DIN 66399 T-4 | Destruction service under contract | Certificate checked against the handover list within 5 business days | CERT-SDL-2026-003 | Destroyed | Secure Shred Ltd; handover record HO-2026-004 to certificate | Linked deletion job DEL-2026-005 |
| [EXAMPLE] SDL-2026-004 | 2026-02-28 | AST-MOB-0155, S/N {serial} | Smartphone | Internal (includes employee personal data) | Purge | Cryptographic erase by MDM wipe and factory reset of an encrypted device | IT Operations engineer | Named verifier: MDM wipe confirmation MDM-2026-0228-02 | CERT-SDL-2026-004 | Reuse inside the organization | N/A | None |
| [EXAMPLE] SDL-2026-005 | 2026-03-15 | PRN-STORE-007, S/N {serial} | Printer internal HDD | Internal | Destroy | HDD removed and shredded to DIN 66399 H-4 | IT Operations engineer | Named verifier: shredder log, pass | CERT-SDL-2026-005 | Destroyed; printer recycled without storage | Internal shredder | None |
| [EXAMPLE] SDL-2026-006 | 2026-03-28 | DR-SRV-HDD-001 to DR-SRV-HDD-012 (serial list attached) | Server HDDs (12 × 4 TB), DR site decommission | Restricted | Destroy | Shredding to DIN 66399 H-5 on the organization premises | Destruction service under contract | ISMS Manager present; certificate checked against the handover list | CERT-SDL-2026-006 | Destroyed | Secure Shred Ltd; handover record HO-2026-007 | Degaussing alone is not sufficient |

### Method Rules

The method table in [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md) is authoritative:

- **Clear**: only for Public and Internal information on magnetic disks.
- **Purge**: for Public and Internal information on solid-state storage, and for Confidential information on any storage. Cryptographic erase is valid only when the device was encrypted for its whole life and no copy of the key exists.
- **Destroy**: for Restricted information, and for any device where Clear or Purge fails or is not possible. Destruction meets at least DIN 66399 security level 4 for the media class, and level 5 for Restricted information.
- A failed or unverified sanitisation leads to destruction, whatever disposition was planned.
- Paper follows the levels in [Information Handling Procedure](information-handling-procedure.md).

### Completion Instructions

- **Log ID**: Format `SDL-[YEAR]-[SEQ]`. A batch of identical media can be one entry with all asset IDs and serial numbers.
- **Certificate No.**: Every sanitisation or destruction event must produce a certificate. Internal certificates use the ISMS certificate template. A destruction certificate lists each serial number.
- **Chain of custody**: Record the handover from the organization to the destruction service, and the certificate check within 5 business days after receipt.
- **Update frequency**: Each event is logged within 5 business days of completion.

### Retention and Protection

Store this log, the certificates, and the handover records in the approved ISMS repository. Give access only to the IT Operations Manager, the IT Asset Manager, the ISMS Manager, the CISO, and auditors on request. Retain them according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Legal Counsel confirms the period that disposal evidence must be kept. Apply legal holds before disposal.

### Corrections

Do not overwrite an entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the IT Operations Manager.

### Exceptions

A device that does not work and cannot be read is destroyed; the certificate of destruction replaces the verification record. Any other deviation needs a documented exception. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
