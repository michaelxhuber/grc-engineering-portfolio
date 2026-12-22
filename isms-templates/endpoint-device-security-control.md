# Endpoint Device Security Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-B7499B4C

Ensure every user endpoint device (laptop, desktop, smartphone, tablet) that stores or accesses the organization information is registered, securely configured, encrypted, patched, and maintained — so a lost, stolen, or compromised device does not expose information or provide a path into the organization systems.

## Framework mapping

- ISO 27002: 7.13, 8.1
- NIS2: Article 21(2)(i)
- SOC 2: CC6.6, CC6.7, CC6.8

## Template

### Control Objective

Ensure every user endpoint device (laptop, desktop, smartphone, tablet) that stores or accesses the organization information is registered, securely configured, encrypted, patched, and maintained — so a lost, stolen, or compromised device does not expose information or provide a path into the organization systems.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager (IT Security Policy). The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager via the endpoint management platform (MDM/UEM); IT Asset Manager (device register) |
| Nature | Preventive (enforced baseline) and detective (compliance reporting); automated with manual follow-up |
| Trigger / frequency | Enrolment at provisioning; continuous compliance evaluation; baseline review at a documented risk-based frequency |
| Coverage | Corporate-owned and approved personally-owned (BYOD) endpoints accessing the organization information, per the [IT Security Policy](it-security-policy.md) |
| Required mechanism | Mandatory enrolment in endpoint management, enforced configuration baseline (encryption, screen lock, firewall, patching, malware protection), conditional access for non-compliant devices, maintenance and repair handling |
| Key dependencies | [IT Security Policy](it-security-policy.md) and [Hardening Policy](hardening-policy.md) baselines, [Asset Inventory Management](asset-inventory-management.md), identity platform (conditional access), [Malware Protection Control](malware-protection-control.md), patch management |

### Control Operation

1. Register every endpoint to a user and an asset record at provisioning; unmanaged devices shall not access the organization information beyond explicitly approved low-risk services.
2. Enforce the configuration baseline through the endpoint management platform: full-disk encryption, screen lock, host firewall, restricted administrative rights, approved software sources, malware protection, and automatic security updates.
3. Evaluate compliance continuously; block or restrict access for non-compliant devices via conditional access until remediated.
4. Apply security patches within the service levels defined by patch and vulnerability management; track exceptions per device.
5. Control maintenance and repair: only authorised personnel or vendors, with information protected (encryption intact or storage removed) during servicing off-site.
6. On loss, theft, or compromise: remote-lock or wipe, revoke sessions and credentials from the device, and record the event per the [Incident Management Policy](incident-management-policy.md).
7. For BYOD, separate the organization data in a managed profile or container; enforce removal of the organization data on offboarding or de-enrolment.
8. Report fleet compliance (encryption, patch level, enrolment coverage) to the control owner at a defined cadence.

### Evidence

- Endpoint management enrolment inventory reconciled to the asset register and HR population.
- Enforced baseline policy export and change history.
- Per-device compliance status, conditional-access block events, and remediation records.
- Patch compliance reports against service levels.
- Loss/theft events with lock/wipe and credential-revocation evidence.
- Maintenance and repair records for sampled devices.

### Test Procedure

1. Reconcile the active workforce and asset register against endpoint enrolment; investigate unmanaged or duplicate devices.
2. Sample devices across platforms and ownership models; verify live configuration matches the baseline (encryption, lock, firewall, admin rights, update source).
3. Attempt (authorised) access to a representative service from a non-compliant or unenrolled device; verify conditional access blocks it.
4. Inspect patch compliance for the sample against service levels and trace overdue devices to action.
5. Sample loss/theft events and verify lock/wipe timeliness and credential revocation.
6. Review BYOD records for container enforcement and data removal at offboarding.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Corporate-owned and approved personally-owned (BYOD) endpoints accessing the organization information, per the [IT Security Policy](it-security-policy.md) |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Enrolment at provisioning; continuous compliance evaluation; baseline review at a documented risk-based frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Enrolment coverage matches the authorised population; unmanaged access is limited to approved low-risk services.
- All sampled devices conform to the baseline or are blocked pending remediation.
- Patch service levels are met for the sampled fleet, with exceptions documented and time-limited.
- Sampled loss/theft events show lock/wipe and revocation within the incident service level.
- BYOD data separation and offboarding removal are verifiable for the sample.

### Exceptions and Remediation

Devices that cannot meet the baseline (lab equipment, special-purpose hardware, legacy OS) require a documented exception with restricted network and data scope, compensating controls, owner, approval, and expiry. Unencrypted access to confidential information from an unmanaged personal device is never an acceptable exception. Non-compliant devices shall be restored or restricted within the defined service level; recurring non-compliance for the same device or user escalates to the IT Operations Owner and the user's manager.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
