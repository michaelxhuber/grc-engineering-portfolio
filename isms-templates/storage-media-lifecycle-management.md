# Storage Media Lifecycle Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-9F472979

Ensure storage media are managed securely across their whole lifecycle — acquisition, use, transport, storage, and disposal — in line with information classification, so that media do not become a path for information loss or leakage.

## Framework mapping

- ISO 27002: 7.10
- SOC 2: CC6.5, CC6.7

## Template

### Control Objective

Ensure storage media are managed securely across their whole lifecycle — acquisition, use, transport, storage, and disposal — in line with information classification, so that media do not become a path for information loss or leakage.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Asset Manager (media records); media custodians; users handling removable media |
| Nature | Preventive (handling rules, encryption) and detective (register reconciliation, audit); hybrid |
| Trigger / frequency | At acquisition, removal/transport, and disposal; register reconciliation on a defined cycle; long-term media refreshed before degradation |
| Coverage | Removable and fixed storage media holding the organization information: USB devices, external drives, tapes, optical media, and decommissioned internal drives |
| Required mechanism | Media register, classification-based handling and encryption, authorized and logged transport, environmental protection, periodic refresh of long-term media, secure disposal linkage |
| Key dependencies | [Information Classification and Labelling Control](information-classification-and-labelling-control.md), [Cryptography Management and Key Control](cryptography-management-and-key-control.md) (media encryption), [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md), [Secure Equipment Disposal and Reuse Control](secure-equipment-disposal-and-reuse-control.md), [Off-Premises Asset Security Control](off-premises-asset-security-control.md) (transport) |

### Control Operation

1. Maintain a register of managed storage media with classification, custodian, and status; restrict use of unmanaged removable media via endpoint controls where required.
2. Handle media per the classification of the information stored: encrypt removable media holding confidential information per [Cryptography Management and Key Control](cryptography-management-and-key-control.md); label per [Information Classification and Labelling Control](information-classification-and-labelling-control.md).
3. Authorize and log media removal and transport; protect media in transit (physical protection, encryption, trusted courier where warranted) per [Off-Premises Asset Security Control](off-premises-asset-security-control.md).
4. Store media in conditions that protect against environmental degradation and unauthorized access.
5. Refresh long-term retained media before the technology or medium degrades beyond reliable readability, preserving the protection of the data during transfer.
6. Dispose of or sanitize media securely at end of life via [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md) / [Secure Equipment Disposal and Reuse Control](secure-equipment-disposal-and-reuse-control.md), with destruction records.
7. Reconcile the register on a defined cycle; investigate missing or unaccounted media.

### Evidence

- Media register with classification, custodian, and status.
- Encryption and labeling evidence for sampled media.
- Transport authorizations and logs.
- Storage environment and access controls.
- Long-term media refresh records.
- Disposal/sanitization records and register reconciliation results.

### Test Procedure

1. Sample managed media from the register and verify classification-appropriate encryption and labeling.
2. Verify removal/transport of sampled media was authorized and logged, with protection in transit.
3. Inspect media storage conditions and access controls.
4. Review long-term media refresh records against degradation timelines.
5. Trace disposed media to destruction records.
6. Reconcile the register and investigate unaccounted media; verify endpoint restriction of unmanaged media where required.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Removable and fixed storage media holding the organization information: USB devices, external drives, tapes, optical media, and decommissioned internal drives |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At acquisition, removal/transport, and disposal; register reconciliation on a defined cycle; long-term media refreshed before degradation) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled media are registered, classified, and encrypted/labeled per classification.
- Transport of sampled media was authorized, logged, and protected.
- Storage conditions protect against degradation and unauthorized access.
- Long-term media are refreshed before degradation.
- Disposed media have destruction records; the register reconciles with no unexplained loss.

### Exceptions and Remediation

Legacy media that cannot be encrypted require a documented exception with compensating controls (restricted content, physical custody, accelerated migration), owner, approval, and expiry. Unencrypted removable media holding confidential information, or unmanaged media used on sensitive systems, are never acceptable standing states. Media unaccounted for at reconciliation shall be treated as a potential information loss: assess the data, attempt recovery, and escalate to Information Security where confidential data may be exposed.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
