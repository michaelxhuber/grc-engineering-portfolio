# Privileged Access Rights Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-2AEF3F48

Restrict privileged access to authorised, attributable, least-privileged, and time-appropriate use, and detect misuse or persistence of unnecessary administrative authority.

## Framework mapping

- ISO 27002: 8.2
- NIS2: Article 21(2)(e), Article 21(2)(i)
- SOC 2: CC6.1, CC6.3

## Template

### Control Objective

Restrict privileged access to authorised, attributable, least-privileged, and time-appropriate use, and detect misuse or persistence of unnecessary administrative authority.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (privileged inventory, PAM operation, elevation, and revocation); System Owners (approval and recertification of privileged rights on their systems); ISMS Manager (security approval and retrospective review of emergency access) |
| Nature | Preventive and detective; automated or hybrid |
| Trigger / frequency | Each grant, elevation, use, modification, expiry, and revocation; review at a documented enhanced frequency |
| Coverage | Administrative, root, security, cloud, database, network, production, emergency, and control-bypass rights |
| Required mechanism | Separate admin identities, independent approval, MFA, time-bound elevation where feasible, logging, monitoring, and recertification |
| Key dependencies | Entitlement catalogue, IAM, PAM or equivalent controls, authentication, logging, and incident response |

### Control Operation

1. Maintain an inventory of privileged roles, accounts, groups, utilities, and service identities.
2. Require documented need, System Owner approval, ISMS Manager security approval, and segregation-of-duties review before assignment.
3. Use separate standard and privileged identities for administrators.
4. Require MFA and phishing-resistant authentication where supported and proportionate to risk.
5. Minimise standing privilege through just-in-time, just-enough, approval-based, or time-bound elevation for high-risk systems.
6. Restrict privileged access by system, environment, network path, device posture, and permitted task where feasible.
7. Log elevation, authentication, commands or significant actions, configuration changes, and emergency access.
8. Review privileged assignments and activity at an enhanced risk-based frequency and revoke rights when need or ownership ends.

### Evidence

- Privileged role and account inventory.
- Requests, approvals, conflict checks, and expiry settings.
- PAM, IAM, directory, cloud, database, and system configuration exports.
- Elevation, session, command, and administrative activity logs.
- Privileged-access review decisions and revocation evidence.
- Emergency access activation and retrospective review.

### Test Procedure

1. Reconcile privileged accounts and groups from target systems to the approved inventory and assignments.
2. Sample new grants, changes, elevations, emergency uses, and revocations.
3. Verify independent approval, separate identities, authentication strength, scope, duration, and target configuration.
4. Inspect logs for attributable use, unexplained standing access, shared credentials, bypass activity, and activity outside approved windows.
5. Verify review completion and remediation of dormant, orphaned, excessive, or conflicting privilege.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Administrative, root, security, cloud, database, network, production, emergency, and control-bypass rights |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Each grant, elevation, use, modification, expiry, and revocation; review at a documented enhanced frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Every privileged identity and assignment has a valid owner, purpose, approval, and review date.
- Privileged use is attributable and protected by required authentication.
- Target-system privilege matches the approved scope and duration.
- Emergency and exceptional use is logged and retrospectively reviewed.
- Unauthorised, orphaned, shared, dormant, or expired privilege is contained and remediated within the approved risk-based service level.

### Exceptions and Remediation

Legacy or operational constraints require a documented risk assessment, compensating monitoring, named owner, approval, expiry, and migration plan. Anonymous or unlogged privileged use is not an acceptable standing exception.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
