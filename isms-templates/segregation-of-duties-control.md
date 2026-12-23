# Segregation of Duties Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-B243B62D

Prevent one identity from holding or exercising incompatible authority that could enable fraud, error, unauthorised change, concealment, or unreviewed control override.

## Framework mapping

- ISO 27002: 5.3
- NIS2: Article 21(2)(i)
- SOC 2: CC1.3, CC3.3, CC5.1, CC6.3

## Template

### Control Objective

Prevent one identity from holding or exercising incompatible authority that could enable fraud, error, unauthorised change, concealment, or unreviewed control override.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Process Owner of each critical process. The ISMS Manager maintains the conflict matrix across processes. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | System Owners (application roles, conflict rules, and the preventive conflict check before provisioning, kept separate from approval under [Access Management Policy](access-management-policy.md)); Control Owners of the compensating controls |
| Nature | Preventive and detective; automated where supported, otherwise hybrid |
| Trigger / frequency | Role design, access request, role change, entitlement change, and periodic review |
| Coverage | Critical business processes, administrative functions, security operations, production changes, financial transactions, and approval workflows |
| Required mechanism | Conflict matrix, preventive request check, cumulative-access analysis, exception approval, compensating control, and recertification |
| Key dependencies | Process and role design, entitlement catalogue, IAM, application configuration, transaction monitoring, and access reviews |

### Control Operation

1. Process Owners define incompatible activities and roles, including cross-system combinations.
2. Record conflict rules in [Access Control Rules](access-control-rules.md) with risk, prohibited combination, and acceptable compensating controls.
3. Evaluate each new or changed assignment against direct, inherited, temporary, and existing access before provisioning.
4. Block conflicting access automatically where feasible. Otherwise require risk acceptance by all signers for its risk level under [Risk Acceptance Criteria](risk-acceptance-criteria.md), an expiry, and a named Control Owner for the compensating control. No signer may hold the conflict that the signer accepts.
5. Monitor transactions or administrative activity where a conflict is accepted.
6. Reassess conflicts during access reviews, role redesign, organizational change, system migration, and incident investigation.
7. Remove unnecessary conflicts and verify remediation.

### Evidence

- Process maps, role definitions, and approved conflict matrix.
- Preventive rule configuration and access-request conflict results.
- Exception, risk acceptance, expiry, and compensating-control evidence.
- Transaction, approval, change, and monitoring records for accepted conflicts.
- Access-review decisions and remediation verification.

### Test Procedure

1. Assess whether critical processes and cross-system conflicts are represented in the conflict matrix.
2. Reperform the conflict check for a sample of new, changed, privileged, and exceptional assignments.
3. Test whether preventive rules block selected prohibited combinations.
4. Review accepted conflicts for independent approval, expiry, compensating-control execution, and monitoring.
5. Analyse entitlement data for unrecorded conflicts and trace findings to remediation.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Critical business processes, administrative functions, security operations, production changes, financial transactions, and approval workflows |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Role design, access request, role change, entitlement change, and periodic review) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Material incompatible activities are defined and mapped to implemented entitlements.
- Sampled access decisions include a complete cumulative conflict check.
- Prohibited combinations are blocked or covered by approved, operating, time-limited compensating controls.
- Unapproved or expired conflicts are promptly contained and remediated.
- No individual can initiate, approve, execute, and conceal a material transaction or control change without independent oversight.

### Exceptions and Remediation

Small teams or technical limitations may require compensating controls such as independent transaction review, dual approval, enhanced logging, or post-event reconciliation. Each exception requires risk acceptance by all signers for its risk level under [Risk Acceptance Criteria](risk-acceptance-criteria.md), a Control Owner for the compensating control, evidence, an expiry within the maximum period for that risk level, and periodic reassessment.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
