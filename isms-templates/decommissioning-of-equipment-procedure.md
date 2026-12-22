# Decommissioning of Equipment Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-AA27E53A

This procedure implements ISO/IEC 27002 7.14 (secure disposal or re-use of equipment) for the organization.

## Framework mapping

- ISO 27002: 7.14, 8.10, 5.9, 7.10, 5.12
- CIS Controls v8: 3.5
- NIS2: Article 21(2)(i)
- NIST CSF: PR.DS
- SOC 2: CC6.5, C1.2

## Template

### Purpose

This procedure implements ISO/IEC 27002 7.14 (secure disposal or re-use of equipment) for the organization. It sets how the organization takes equipment out of service, removes information from its storage, verifies the result, and destroys, reuses, or releases the equipment. Each storage-bearing device that leaves service goes through this procedure, as [Secure Equipment Disposal and Reuse Control](secure-equipment-disposal-and-reuse-control.md) requires.

### Objective

- Sanitise or destroy the storage of 100% of decommissioned devices before the device is reused or leaves the organization.
- Get a certificate for 100% of sanitisations and destructions: an internal certificate or a certificate of destruction.
- Verify 100% of sanitisations independently of the person who did them.
- Record each device in [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) within 5 business days after its sanitisation or destruction.
- Close the asset record of each decommissioned device in [Information and Asset Inventory](information-and-asset-inventory.md).

**Measure of achievement.** This procedure meets its objective in a period when these three conditions are true:

- 100% of executions produce every applicable output in Outputs & Records. The record of an execution states why an output does not apply.
- At least 95% of executions complete within the timescales in Procedure.
- No execution is missing its evidence.

The IT Operations Manager records each shortfall as a deviation. The IT Operations Manager raises a recurring shortfall as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure applies to all equipment of the organization that has storage, wherever it is: servers, storage systems, workstations, laptops, smartphones, tablets, network devices, and printers or copiers with disks. It applies when equipment is destroyed, reused inside the organization, sold, donated, returned at the end of a lease, or sent for repair. It also applies to virtual machines and cloud volumes that are taken out of service.

Removable storage media, such as USB drives, external disks, memory cards, and backup tapes, follow the [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md) procedure. The deletion of information from systems that stay in service follows the [Information Deletion Procedure](information-deletion-procedure.md).

### Roles & Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Request the decommissioning | Asset Owner | Asset Owner | IT Asset Manager | IT Operations Manager |
| Approve the disposal | Asset Owner | Asset Owner | IT Operations Manager; ISMS Manager (Restricted information) | IT Asset Manager |
| Check retention periods and legal holds | Asset Owner | Asset Owner | Legal Counsel; Compliance Officer | IT Operations Manager |
| Select the method and sanitise | IT Operations Manager | IT Operations Manager | ISMS Manager | Asset Owner |
| Verify the sanitisation | Verifier (independent of the executor) | ISMS Manager | IT Operations Manager | Asset Owner |
| Hand over to the destruction service and keep the certificate | IT Operations Manager | IT Operations Manager | Facilities Manager | ISMS Manager |
| Record the result and close the asset record | IT Asset Manager | IT Operations Manager | ISMS Manager | Asset Owner |

[Roles and Responsibilities](roles-and-responsibilities.md) defines each role. The IT Operations Manager is the Process Owner and the Document Owner of this procedure. The verifier is a second person whom the IT Operations Manager names, or an automated verification report. The verifier is never the person who did the sanitisation. For Confidential and Restricted information, the ISMS Manager or a person whom the ISMS Manager names verifies.

### Prerequisites & Inputs

- The decommissioning request in the IT service management system.
- The asset record in [Information and Asset Inventory](information-and-asset-inventory.md) and the configuration item record from the [Configuration Management Procedure](configuration-management-procedure.md).
- The classification levels in the [Information Labelling Procedure](information-labelling-procedure.md).
- The retention periods in [Documents and Records Policy](documents-and-records-policy.md) and any legal hold that Legal Counsel confirms.
- The contract with the destruction service, as given in [Supplier Management Policy](supplier-management-policy.md).

### Procedure

#### Sanitisation Methods

The method depends on the highest classification of information that the device ever stored. If that classification is not known, the device is treated as Confidential.

| Method | Description | Minimum for | Permitted disposition |
|---|---|---|---|
| Clear | Overwrite all addressable storage with a fixed pattern, as given in NIST SP 800-88. Not effective on solid-state storage. | Public and Internal, on magnetic disks only | Reuse inside the organization, sale, donation, lease return |
| Purge | Cryptographic erase, or the secure erase command of the device, as given in NIST SP 800-88. Cryptographic erase is valid only if the device was encrypted for its whole life and no copy of the key exists. | Public and Internal on solid-state storage; Confidential on any storage | Reuse inside the organization, sale, donation, lease return |
| Destroy | Shred, disintegrate, or melt the storage. Degaussing alone is not sufficient. | Restricted; any device where Clear or Purge fails or is not possible | None. The storage is destroyed. |

Physical destruction meets at least security level 4 of DIN 66399 for the media class, for example H-4 for hard disks and E-4 for solid-state storage. Storage with Restricted information is destroyed to at least security level 5.

The organization cannot destroy the physical storage of a cloud provider. For a cloud volume or a virtual machine, cryptographic erase with a key that the organization manages, together with the deletion evidence of the provider, meets the Destroy requirement. A cloud volume with Restricted information and without a key that the organization manages needs an approved exception. See Exceptions and Escalation. Steps 3.4 to 3.7 protect retained data that uses the same key.

#### Phase 1: Request and Approve

1.1 The Asset Owner submits a decommissioning request in the IT service management system. The request states the asset ID, the device, the serial number, the reason, and the intended disposition.

1.2 The Asset Owner approves the disposal, as the [Asset Management Policy](asset-management-policy.md) requires. For a device that stored Restricted information, the ISMS Manager is consulted before the approval.

1.3 The IT Operations Manager takes the device out of service within 5 business days after the approval. The device is kept in a locked holding area until its sanitisation is verified or it is destroyed.

#### Phase 2: Identify the Information

2.1 The IT Operations Manager identifies the information on the device from the asset record, the configuration item record, and the Asset Owner. The IT Operations Manager records the highest classification in the request.

2.2 The Asset Owner checks whether a retention period applies to the information. If one applies, the Asset Owner makes sure that the information is archived as given in [Documents and Records Policy](documents-and-records-policy.md) before the sanitisation.

2.3 The Asset Owner asks Legal Counsel whether a legal hold, an investigation, a litigation, a regulatory request, or an incident preservation requirement applies to the device or its information. If one applies, the device is not sanitised or destroyed. A legal hold suspends the disposal, as the [Documents and Records Policy](documents-and-records-policy.md) requires. The device stays in the locked holding area until Legal Counsel confirms in writing that the hold has ended, or that the planned disposal preserves what the hold requires.

2.4 Information that is still needed is copied to an approved system before the sanitisation.

#### Phase 3: Sanitise

3.1 The IT Operations Manager selects the method from the table above. A stronger method is always permitted.

3.2 Only approved tools are used. The record of each sanitisation states the tool and its version, the date, the executor, the device serial number, and the result (pass or fail).

3.3 A virtual machine or cloud volume is deleted as given in the [Information Deletion Procedure](information-deletion-procedure.md). The System Owner gets the evidence of deletion from the provider, as given in [Information Deletion Verification](information-deletion-verification.md).

3.4 For Confidential and Restricted information, the System Owner checks the other uses of the key that the organization manages for the volume before the key is destroyed. The check uses the key inventory of [Cryptography Management and Key Control](cryptography-management-and-key-control.md), which lists the systems and data that each key protects. The check covers other volumes, snapshots, backups, and archives.

3.5 If the key protects no other data, the System Owner destroys the key and records the destruction, as [Cryptography Management and Key Control](cryptography-management-and-key-control.md) requires.

3.6 If retained data still needs the key, the System Owner does not destroy the key. The System Owner re-encrypts the retained data with a new key and then destroys the old key. If re-encryption is not possible, the System Owner records the key as in use until the last retained data that needs it reaches the end of its retention period. The key is destroyed at that date.

3.7 Until the key is destroyed, a cloud volume with Restricted information does not meet the Destroy requirement. This period needs an approved exception. See Exceptions and Escalation.

#### Phase 4: Verify

4.1 The verifier checks each Clear or Purge result before the device is released. The check is a read-back of samples, a forensic verification tool, or the verification report of the tool.

4.2 The verifier records the result in the IT service management ticket. Only a device with a verified result goes to Phase 5 for reuse or release.

4.3 If a sanitisation fails or cannot be verified, the storage is destroyed. This applies whatever disposition the request planned.

4.4 For each verified sanitisation, the IT Operations Manager issues an internal certificate from the ISMS certificate template, as [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) requires. The certificate states the device, the serial number, the method, the executor, the verifier, and the date.

#### Phase 5: Destroy, Reuse, or Release

5.1 Storage for destruction goes to a destruction service under contract, as given in [Supplier Management Policy](supplier-management-policy.md). A handover record lists the asset IDs and the serial numbers. The chain of custody is recorded from the handover to the certificate.

5.2 The destruction service issues a certificate of destruction that lists each serial number, the date, and the method. The IT Operations Manager checks the certificate against the handover record within 5 business days after receipt.

5.3 Before a device leaves the organization, the IT Operations Manager removes asset tags, the organization labels, and configuration identifiers.

5.4 A device for reuse inside the organization gets a new configuration item record. A device for sale, donation, or lease return is released only after a verified Purge, or a verified Clear where the table permits it.

5.5 Equipment for repair leaves the organization without its storage. A vendor exchange of failed storage is permitted only when the storage was encrypted for its whole life, or the vendor contract requires certified destruction. In all other cases, the organization keeps the failed storage and destroys it.

#### Phase 6: Record and Close

6.1 The IT Asset Manager records each device in [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) within 5 business days after its sanitisation or destruction. The entry states the device, the serial number, the classification, the method, the executor, the verifier, the date, the disposition, and the certificate reference.

6.2 The IT Asset Manager sets the asset record in [Information and Asset Inventory](information-and-asset-inventory.md) to Decommissioned. The IT Asset Manager updates the software licences and the maintenance contracts of the device.

6.3 The IT Operations Manager reports the decommissioned devices of the month to the IT Manager. The ISMS Manager receives a copy.

#### Exceptions and Escalation

A device that does not work and cannot be read is destroyed. The certificate of destruction replaces the verification record. The ticket states the reason.

Each other exception to this procedure shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. Disposal without a sanitisation or destruction record is never permitted.

A device that left the organization with recoverable information is an information security event. The IT Operations Manager reports it at once, as given in the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Review

The IT Operations Manager owns this procedure and reviews it at least annually. The IT Operations Manager also reviews it after a change in storage technology, sanitisation standards, or applicable law. The IT Director approves it.

Each review uses the entries in [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) and the results of the tests of [Secure Equipment Disposal and Reuse Control](secure-equipment-disposal-and-reuse-control.md).

Each review shall judge whether this procedure is still effective and whether it can be improved. The IT Operations Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Decommissioning requests and approvals | IT service management ticket | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Sanitisation, verification, and destruction entries | [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) | Per [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) |
| Internal sanitisation certificates | Stored with the log entry in [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) | Per [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) |
| Handover records and certificates of destruction | Stored with the log entry in [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) | Per [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) |
| Closed asset records | [Information and Asset Inventory](information-and-asset-inventory.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Key dependency checks and key destruction records | Key inventory under [Cryptography Management and Key Control](cryptography-management-and-key-control.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions and their acceptance | Risk register and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
