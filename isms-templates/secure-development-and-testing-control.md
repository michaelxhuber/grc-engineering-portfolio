# Secure Development and Testing Control

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-EBAAF566

Ensure new systems, upgrades, and new versions undergo defined security testing during development and at acceptance — so that security functions, secure coding outcomes, and secure configuration are verified before production acceptance.

## Framework mapping

- ISO 27002: 8.29
- NIS2: Article 21(2)(e)
- SOC 2: CC8.1

## Template

### Control Objective

Ensure new systems, upgrades, and new versions undergo defined security testing during development and at acceptance — so that security functions, secure coding outcomes, and secure configuration are verified before production acceptance.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | System Owner of each application in development. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Development and QA teams; security testers |
| Nature | Detective (security testing) with preventive acceptance gating; automated and manual (hybrid) |
| Trigger / frequency | During development (continuous testing) and at acceptance for each new system, upgrade, or version; methodology review at a defined frequency |
| Coverage | New information systems, upgrades, and new versions of in-scope software, including security functions and configuration |
| Required mechanism | Defined security test plans, automated security testing in development, acceptance security testing against requirements, pass/fail acceptance criteria, results-driven gating |
| Key dependencies | [Secure Development Policy](secure-development-policy.md), [Application Security Control](application-security-control.md) (requirements), [Secure Coding Control](secure-coding-control.md) (build-time testing), [Environment Segregation Control](environment-segregation-control.md), [Test Information Security Management](test-information-security-management.md) (test data), [Change and Configuration Management Policy](change-and-configuration-management-policy.md) (acceptance) |

### Control Operation

1. Define security test plans derived from the security requirements and threat model for each system/release, scaled to risk.
2. Perform security testing during development: automated SAST/DAST/SCA in the pipeline plus targeted manual testing for higher-risk functions.
3. Perform acceptance security testing before production: verify security functions operate, secure configuration is applied, and prior findings are resolved.
4. Apply defined pass/fail acceptance criteria; do not accept into production with unresolved critical/high security findings absent an approved exception.
5. Test in appropriately separated environments with protected test data per [Environment Segregation Control](environment-segregation-control.md) and [Test Information Security Management](test-information-security-management.md).
6. Record test scope, results, findings, and dispositions; retain as release evidence.
7. Review the testing methodology and tooling against emerging vulnerability types at a defined frequency.

### Evidence

- Security test plans per system/release tied to requirements.
- Development-phase automated and manual test results.
- Acceptance security test results with pass/fail against criteria.
- Acceptance decisions and exception approvals.
- Finding dispositions and remediation evidence.

### Test Procedure

1. Sample releases/upgrades and verify a security test plan existed, derived from requirements/threat model.
2. Confirm development-phase security testing was performed (pipeline evidence) and higher-risk areas received targeted testing.
3. Verify acceptance security testing occurred with documented pass/fail criteria before production.
4. Confirm no sampled release was accepted with unresolved critical/high findings without an approved exception.
5. Verify testing used separated environments and protected test data.
6. Trace findings to disposition and remediation.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | New information systems, upgrades, and new versions of in-scope software, including security functions and configuration |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (During development (continuous testing) and at acceptance for each new system, upgrade, or version; methodology review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled releases had risk-scaled security test plans tied to requirements.
- Development and acceptance security testing were both performed and documented.
- Acceptance enforced pass/fail criteria; no critical/high accepted without approved exception.
- Testing used separated environments and protected test data.
- Findings were dispositioned and remediated.

### Exceptions and Remediation

Accepting a release with an open high finding requires a documented, time-limited exception with compensating controls, owner, approval, and remediation date; accepting a system with an unverified security function or an untested critical change into production is never acceptable. Where acceptance testing is abbreviated for a low-risk change, the risk-based tailoring shall be documented and approved. Security defects found in production that acceptance testing should have caught shall trigger root-cause analysis of the test coverage gap.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
