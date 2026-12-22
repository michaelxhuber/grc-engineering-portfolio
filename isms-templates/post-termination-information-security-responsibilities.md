# Post-Termination Information Security Responsibilities

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-A6460C91

Ensure information security responsibilities that remain valid after termination or change of employment are defined, communicated, and enforced — so that obligations like confidentiality and IP protection survive the end of the relationship and offboarding actually removes access and recovers assets.

## Framework mapping

- ISO 27002: 6.5
- NIS2: Article 21(2)(i)
- SOC 2: CC1.1, C1.1

## Template

### Control Objective

Ensure information security responsibilities that remain valid after termination or change of employment are defined, communicated, and enforced — so that obligations like confidentiality and IP protection survive the end of the relationship and offboarding actually removes access and recovers assets.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | HR Manager (Human Resources Security Policy). The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | HR Manager; Line Managers; System Owners and IT Asset Manager (access and asset offboarding); Legal Counsel (enduring obligations) |
| Nature | Preventive (defined surviving obligations, offboarding) and detective (offboarding verification); hybrid |
| Trigger / frequency | On every termination or role change; offboarding completion verified per event; process review at a defined frequency |
| Coverage | Departing and role-changing employees, contractors, and third-party personnel within the ISMS scope |
| Required mechanism | Defined post-employment obligations communicated at exit, offboarding that revokes access and recovers assets, exit acknowledgment, and enforcement of surviving obligations |
| Key dependencies | [Human Resources Security Policy](human-resources-security-policy.md), [Termination or Change of Employment Procedure](termination-or-change-of-employment-procedure.md), [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md) (access removal), [Return of Assets Records](return-of-assets-records.md), [Confidentiality Agreement Control](confidentiality-agreement-control.md) (surviving NDA), [Non-disclosure Agreement (NDA)](non-disclosure-agreement-nda.md) |

### Control Operation

1. Define which information security responsibilities survive termination or role change (confidentiality, IP protection, non-use of the organization information) and their duration, in agreements per [Confidentiality Agreement Control](confidentiality-agreement-control.md).
2. Communicate surviving obligations to the individual at exit or role change (exit interview/briefing) and obtain acknowledgment.
3. Trigger offboarding on the HR leaver/mover event: revoke logical and physical access per [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md), recover assets per [Return of Assets Records](return-of-assets-records.md), and reassign owned data/responsibilities.
4. For role changes, remove access no longer needed for the new role while preserving what remains justified.
5. Verify offboarding completion (access revoked, assets returned) within the defined service level; for high-risk departures, expedite.
6. Retain exit records (acknowledgment, asset return, access revocation) per retention requirements.
7. Enforce surviving obligations where breached, via Legal Counsel and [Disciplinary Process Control](disciplinary-process-control.md) where applicable.

### Evidence

- Defined surviving obligations in agreements and exit materials.
- Exit interview/briefing records with acknowledgment of post-employment duties.
- Access revocation evidence tied to the leaver/mover event.
- [Return of Assets Records](return-of-assets-records.md) for departing personnel.
- Offboarding completion verification within service levels.

### Test Procedure

1. Verify agreements and exit materials define surviving information security obligations and duration.
2. Sample recent leavers and role-changers; confirm exit communication and acknowledgment of surviving obligations.
3. Verify access was revoked and assets recovered within service levels for the sample (cross-check with the access-review and asset-return records).
4. For sampled high-risk departures, confirm expedited offboarding.
5. Confirm enforcement action where surviving obligations were breached.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Departing and role-changing employees, contractors, and third-party personnel within the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On every termination or role change; offboarding completion verified per event; process review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Surviving obligations are defined, communicated at exit, and acknowledged.
- Sampled leavers had access revoked and assets recovered within service levels.
- Role-changers retained only still-justified access.
- High-risk departures were expedited.
- Breaches of surviving obligations were enforced.

### Exceptions and Remediation

A short, justified delay in asset return (e.g., remote leaver shipping equipment) requires documented tracking and interim access revocation so the delay does not leave access open. Active access for a departed individual is never an acceptable standing state — it is a high-priority finding requiring immediate revocation and exposure assessment via the [Incident Management Policy](incident-management-policy.md). Breaches of surviving confidentiality/IP obligations shall be pursued through Legal; recurring offboarding failures shall drive correction of the [Termination or Change of Employment Procedure](termination-or-change-of-employment-procedure.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
