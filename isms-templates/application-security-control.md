# Application Security Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-E8CA39B5

Ensure applications — developed in-house or acquired — have their information security requirements identified, implemented, and verified before release, so that applications do not enter production with unaddressed security gaps.

## Framework mapping

- ISO 27002: 8.26
- NIS2: Article 21(2)(e), Article 21(3)
- NIST CSF: PR.PS-06
- CIS Controls v8: 16
- PCI DSS: 6.2, 6.4
- SOC 2: CC8.1

## Template

### Control Objective

Ensure applications — developed in-house or acquired — have their information security requirements identified, implemented, and verified before release, so that applications do not enter production with unaddressed security gaps.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | System Owner of each application in development or acquisition. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Development teams; ISMS Manager (security requirements and testing advice); System Owner (acquired applications, with supplier assessment under [Supplier Management Policy](supplier-management-policy.md)) |
| Nature | Preventive (requirements gate) and detective (security testing); hybrid |
| Trigger / frequency | At application initiation/acquisition, before release, and on significant change; release-gate per deployment; portfolio review at a defined frequency |
| Coverage | In-house developed and acquired applications, including web, mobile, API, and transactional services handling the organization information |
| Required mechanism | Defined application security requirements (authentication, authorization, input/output handling, transaction protection, logging), requirements traceability, security testing gate before release |
| Key dependencies | [Secure Development Policy](secure-development-policy.md), [Secure Coding Control](secure-coding-control.md), [Secure Development and Testing Control](secure-development-and-testing-control.md), [Secure System Engineering Control](secure-system-engineering-control.md), threat modeling, [Supplier Management Policy](supplier-management-policy.md) (acquired apps) |

### Control Operation

1. Establish baseline application security requirements derived from data classification, exposure (internet-facing vs. internal), transaction risk, and applicable regulation.
2. Identify and document each application's security requirements at initiation or acquisition; for acquired applications, assess vendor security and contractual obligations.
3. Address requirements for authentication, authorization, session management, input validation and output encoding, transaction integrity, error handling, and security logging.
4. Trace requirements through design and into verification (security test cases mapping to requirements).
5. Gate release on security testing results: no release with unresolved critical/high findings unless covered by an approved, time-limited exception.
6. Re-verify security requirements on significant change and at defined portfolio review intervals.
7. Track open application security findings to remediation with risk-based service levels.

### Evidence

- Application inventory with security requirement sets and classification.
- Requirements traceability to design and test cases.
- Security test results (SAST/DAST/IAST, pen test) per application and release.
- Release-gate decisions and exception approvals.
- Vendor security assessments for acquired applications.
- Finding remediation tracking.

### Test Procedure

1. Sample applications released or changed in the period and verify documented security requirements existed at initiation/acquisition.
2. Trace sampled requirements into design and into security test cases (verify coverage, not just existence).
3. Inspect release-gate records: testing performed, findings dispositioned, no critical/high released without approved exception.
4. For sampled acquired applications, verify vendor security assessment and contractual security obligations.
5. Trace open findings to remediation within service levels.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | In-house developed and acquired applications, including web, mobile, API, and transactional services handling the organization information |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At application initiation/acquisition, before release, and on significant change; release-gate per deployment; portfolio review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled applications have classification-appropriate security requirements documented from the start.
- Requirements are traceable into verification; security testing covered them.
- No sampled release carries unresolved critical/high findings without an approved, time-limited exception.
- Acquired applications have vendor security assessment and contractual security terms.
- Open findings are remediated within service levels.

### Exceptions and Remediation

Releasing with an open high finding requires a documented, time-limited exception with risk assessment, compensating controls (e.g., WAF rule, monitoring), owner, approval, and a remediation date — critical findings on internet-facing applications handling sensitive data are never an acceptable release exception. Acquired applications that cannot meet baseline requirements require risk acceptance under [Risk Acceptance Criteria](risk-acceptance-criteria.md) and compensating controls. Findings discovered in production shall feed root-cause back into requirements and the secure development lifecycle.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
