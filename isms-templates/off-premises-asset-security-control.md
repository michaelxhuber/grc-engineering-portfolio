# Off-Premises Asset Security Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-AE10A034

Protect assets used or stored outside the organization premises — laptops, mobile devices, removable media, and approved BYOD — against loss, theft, unauthorized access, and environmental damage, with their off-premises use authorized and accounted for.

## Framework mapping

- ISO 27002: 7.9
- NIS2: Article 21(2)(i)
- SOC 2: CC6.7

## Template

### Control Objective

Protect assets used or stored outside the organization premises — laptops, mobile devices, removable media, and approved BYOD — against loss, theft, unauthorized access, and environmental damage, with their off-premises use authorized and accounted for.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Asset Manager (records of assets that leave the premises); IT Operations Manager (endpoint management); users and custodians (care of the assets) |
| Nature | Preventive (authorization, encryption, tracking) and detective (custody reconciliation); hybrid |
| Trigger / frequency | At asset issue and removal from premises; custody reconciliation on a defined cycle; on loss/theft, immediate response |
| Coverage | Portable computing devices, mobile devices, removable media, and other assets authorized for off-premises use, including approved BYOD per the [IT Security Policy](it-security-policy.md) |
| Required mechanism | Authorization to remove assets, asset-register tracking, encryption, remote location/lock/wipe where supported, handling guidance for travel/public spaces, custody records |
| Key dependencies | [Asset Inventory Management](asset-inventory-management.md), [Endpoint Device Security Control](endpoint-device-security-control.md) (device baseline), [Remote Work Security Control](remote-work-security-control.md), [Storage Media Lifecycle Management](storage-media-lifecycle-management.md) (removable media), [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) |

### Control Operation

1. Authorize off-premises use of assets explicitly; record the authorization, holder, and (for removable media or one-off equipment removal) the removal event.
2. Track off-premises-capable assets in the asset register with current custodian.
3. Protect data on off-premises assets by encryption (full-disk for devices, encrypted removable media) per [Endpoint Device Security Control](endpoint-device-security-control.md) and [Storage Media Lifecycle Management](storage-media-lifecycle-management.md).
4. Enable, where supported, location tracking and remote lock/wipe for managed mobile assets.
5. Provide handling guidance: do not leave assets unattended in public or in vehicles, protect against environmental damage per manufacturer guidance, maintain custody during travel.
6. Reconcile custody on a defined cycle; investigate assets unaccounted for.
7. On loss or theft: trigger remote lock/wipe, revoke device credentials and sessions, and record per the [Information Security Incident Response Procedure](information-security-incident-response-procedure.md); assess data exposure.

### Evidence

- Off-premises use authorizations and removal records.
- Asset register entries with current custodian for portable assets.
- Encryption status and remote-management capability per device.
- Custody reconciliation results.
- Loss/theft records with wipe, revocation, and exposure assessment.

### Test Procedure

1. Sample off-premises assets and verify each has authorization and a current asset-register custodian.
2. Verify encryption and (where supported) remote lock/wipe capability on the sample.
3. Review the latest custody reconciliation and trace unaccounted assets to resolution.
4. Sample removal records for removable media/equipment and confirm authorization.
5. Sample loss/theft events and verify wipe, credential revocation, and exposure assessment timeliness.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Portable computing devices, mobile devices, removable media, and other assets authorized for off-premises use, including approved BYOD per the [IT Security Policy](it-security-policy.md) |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At asset issue and removal from premises; custody reconciliation on a defined cycle; on loss/theft, immediate response) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled off-premises assets are authorized and accounted for in the register.
- Encryption is enforced and remote management is functional where supported.
- Custody reconciliation is current; unaccounted assets are investigated.
- Loss/theft events show timely wipe, revocation, and exposure assessment.
- Removable-media/equipment removals are authorized and logged.

### Exceptions and Remediation

Assets that cannot support encryption or remote wipe (specialized equipment) require a documented exception with compensating controls (restricted data, physical custody requirements, manual tracking), owner, approval, and expiry. Taking unencrypted confidential information off-premises on a personal or unmanaged device is never an acceptable exception. An off-premises asset unaccounted for at reconciliation shall be treated as a potential loss: attempt recovery/wipe, assess exposure, and escalate to Information Security if confidential data may be involved.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
