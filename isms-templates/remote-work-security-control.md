# Remote Work Security Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-41EBCE58

Ensure that working outside the organization premises — home office, mobile, travel — protects information to the same standard as on-site work: managed devices, secured connections, protected home/mobile environments, and informed users.

## Framework mapping

- ISO 27002: 6.7
- NIS2: Article 21(2)(i)
- SOC 2: CC6.6, CC6.7

## Template

### Control Objective

Ensure that working outside the organization premises — home office, mobile, travel — protects information to the same standard as on-site work: managed devices, secured connections, protected home/mobile environments, and informed users.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The HR Manager keeps the remote-work agreements. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (technical controls); Line Managers (working practices); users (environment obligations) |
| Nature | Preventive (technical enforcement, agreements) and detective (compliance monitoring, attestation); hybrid |
| Trigger / frequency | At remote-work authorisation; continuous technical enforcement; periodic attestation and compliance review at a documented frequency |
| Coverage | All personnel authorised to work remotely, their devices, connections, and remote work environments, per the [IT Security Policy](it-security-policy.md) |
| Required mechanism | Remote-work authorisation with security conditions, managed endpoints ([Endpoint Device Security Control](endpoint-device-security-control.md)), encrypted remote access with MFA, environment and conduct obligations, user attestation |
| Key dependencies | [IT Security Policy](it-security-policy.md) remote-work requirements, [Access Management Policy](access-management-policy.md) (remote access authentication), endpoint management, VPN/zero-trust access platform, [Awareness Management Policy](awareness-management-policy.md) training, HR agreements |

### Control Operation

1. Authorise remote work explicitly; the authorisation records the permitted scope (full/partial, locations, data classifications) and the user's acceptance of the security conditions.
2. Permit remote access to the organization information only from managed, baseline-compliant endpoints over encrypted channels with MFA, per the [Access Management Policy](access-management-policy.md).
3. Enforce conditional access: non-compliant or unmanaged devices are blocked or limited to approved low-risk services.
4. Require environment obligations of remote workers: screen privacy in shared spaces, no use of untrusted peripherals or storage, secure home Wi-Fi configuration guidance, lockable storage for sensitive paper where applicable, and clear desk/screen rules per [Clear Desk and Screen Compliance Check](clear-desk-and-screen-compliance-check.md).
5. Prohibit processing of highly sensitive information in uncontrolled public environments unless explicitly authorised with additional safeguards.
6. Train remote workers on these obligations through the awareness programme; collect periodic attestation of compliance.
7. Monitor remote-access patterns for anomalies (unusual locations, impossible travel, unmanaged device attempts) via [Anomalous Activity Monitoring Control](anomalous-activity-monitoring-control.md).
8. Revoke or adjust remote-work authorisation on role change, repeated non-compliance, or incident involvement.

### Evidence

- Remote-work authorisations with accepted security conditions.
- Conditional-access policy configuration and block/grant logs.
- Remote-access logs showing encryption and MFA enforcement.
- Training completion and periodic attestation records for the remote population.
- Anomaly alerts on remote access and their handling.
- Revocations or restrictions following non-compliance.

### Test Procedure

1. Reconcile the remote-working population (HR records, access patterns) against recorded authorisations.
2. Attempt (authorised) remote access from an unmanaged or non-compliant device; verify blocking or restriction.
3. Verify for a sample of remote sessions: managed device, encrypted channel, MFA enforced.
4. Check training and attestation completion for a sample of remote workers against the required cadence.
5. Review remote-access anomaly alerts from the period and trace sampled alerts to resolution.
6. Inspect handling of sampled non-compliance cases: follow-up, restriction, or revocation as defined.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All personnel authorised to work remotely, their devices, connections, and remote work environments, per the [IT Security Policy](it-security-policy.md) |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At remote-work authorisation; continuous technical enforcement; periodic attestation and compliance review at a documented frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Every remote worker in the sample has a current authorisation and accepted conditions.
- Unmanaged or non-compliant devices cannot reach services beyond the approved low-risk set.
- Sampled remote sessions show enforced encryption and MFA without exception.
- Training and attestation coverage meets the defined cadence for the remote population.
- Anomalies and non-compliance cases were handled within service levels, with escalation where repeated.

### Exceptions and Remediation

Temporary access from unmanaged devices (device failure, emergencies) requires a documented, time-limited exception restricted to defined services, with enhanced authentication and logging, owner, and approval. Standing unmanaged-device access to confidential information is never an acceptable exception. Repeated environment or conduct non-compliance by a remote worker shall escalate to the line manager and HR and may suspend the remote-work authorisation; incidents arising from remote work feed corrective actions back into the technical controls and training content.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
