# Environment Segregation Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-EE035AE5

Ensure development, test, and production environments are separated so that development activity, test data, and unreviewed code cannot reach or disrupt production, and production data is not exposed in lower environments.

## Framework mapping

- ISO 27002: 8.31
- NIS2: Article 21(2)(e)
- SOC 2: CC8.1

## Template

### Control Objective

Ensure development, test, and production environments are separated so that development activity, test data, and unreviewed code cannot reach or disrupt production, and production data is not exposed in lower environments.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (environments and access separation); development teams |
| Nature | Preventive (separation, access control) and detective (configuration and change review); hybrid |
| Trigger / frequency | At environment provisioning and change; promotion gating per deployment; configuration and access review at a defined frequency |
| Coverage | Development, test/staging, and production environments (on-prem and cloud) for in-scope applications and platforms |
| Required mechanism | Separated environments (network/account/project boundaries), differentiated access, controlled promotion via change management, production-data protection in lower environments |
| Key dependencies | [Secure Development Policy](secure-development-policy.md), [Change and Configuration Management Policy](change-and-configuration-management-policy.md), [Access Management Policy](access-management-policy.md), [Test Information Security Management](test-information-security-management.md) (test data), [Network Segregation Control](network-segregation-control.md) |

### Control Operation

1. Maintain separate development, test/staging, and production environments via distinct network segments, cloud accounts/projects, or equivalent boundaries.
2. Differentiate access: production access is least-privilege and separate from development access; development tools, compilers, and source are not present on production unless operationally required and controlled.
3. Promote changes only through controlled pipelines/change management — code reaches production only after the required testing and approvals, never directly from development.
4. Protect production data in lower environments: prohibit unmasked production data in development/test, or apply equivalent controls per [Test Information Security Management](test-information-security-management.md).
5. Prevent test/development activity from targeting production systems.
6. Review environment configuration and cross-environment access at a defined frequency; alert on configuration drift that weakens separation.
7. Investigate unauthorized cross-environment access or direct-to-production changes as security events.

### Evidence

- Environment inventory with boundary definitions (network/account/project).
- Access control lists per environment showing differentiation.
- Promotion/deployment pipeline configuration and change records.
- Production-data handling controls in lower environments.
- Configuration/access review records and drift alerts.

### Test Procedure

1. Verify environment boundaries for a sample of applications (network/account/project separation).
2. Compare access across environments; confirm production access is segregated and least-privilege, and dev tools are absent/controlled on production.
3. Sample deployments and confirm each reached production through the controlled pipeline with required testing/approval — none direct from development.
4. Check lower environments for unmasked production data; verify masking or equivalent controls.
5. Review drift alerts and trace any separation-weakening change to correction.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Development, test/staging, and production environments (on-prem and cloud) for in-scope applications and platforms |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At environment provisioning and change; promotion gating per deployment; configuration and access review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled environments are separated by enforced boundaries.
- Production access is segregated and least-privilege; development tooling is not exposed on production.
- All sampled production changes came through the controlled pipeline with required gates.
- No unmasked production data found in lower environments without equivalent controls.
- Separation-weakening drift was detected and corrected.

### Exceptions and Remediation

A temporary lowered boundary (e.g., production-like data needed for a defect investigation) requires a documented, time-limited exception with masking or compensating access controls, owner, and approval. Direct developer access to modify production outside change management, or unmasked production data sitting in development, are never acceptable standing states. Detected direct-to-production changes shall be handled as security/change-management violations with root-cause remediation of the pipeline gap.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
