# Outsourced Development Oversight

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-0DFB2A86

Ensure outsourced and externally contracted system development meets the organization's information security requirements — so that security is not lost when development happens outside the organization's direct control.

## Framework mapping

- ISO 27002: 8.30
- NIS2: Article 21(2)(d), Article 21(3)
- SOC 2: CC8.1, CC9.2

## Template

### Control Objective

Ensure outsourced and externally contracted system development meets the organization's information security requirements — so that security is not lost when development happens outside the organization's direct control.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | System Owner of each outsourced application. The ISMS Manager assesses the supplier ([Supplier Management Policy](supplier-management-policy.md)). The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | System Owner (supplier relationship and acceptance); ISMS Manager (supplier assessment and security testing advice) |
| Nature | Preventive (contractual requirements, acceptance gates) and detective (supplier oversight, testing); hybrid |
| Trigger / frequency | At engagement and per deliverable/release; supplier oversight at a defined frequency |
| Coverage | Outsourced or externally contracted development of systems, applications, and components for the organization |
| Required mechanism | Contractual security and development requirements, threat models and secure-development expectations shared with the supplier, security acceptance testing of deliverables, IP/escrow/code-ownership terms, and supplier oversight |
| Key dependencies | [Secure Development Policy](secure-development-policy.md), [Supplier Management Policy](supplier-management-policy.md) / [Supplier Security Control](supplier-security-control.md), [Application Security Control](application-security-control.md) / [Secure Development and Testing Control](secure-development-and-testing-control.md) (acceptance), [Intellectual Property Rights Control](intellectual-property-rights-control.md), [Source Code Access Management](source-code-access-management.md) |

### Control Operation

1. Embed information security and secure-development requirements in development contracts (secure coding, testing, vulnerability handling, evidence obligations).
2. Provide the supplier with relevant security requirements and threat models; agree secure-development expectations.
3. Address IP, code ownership, source-code access/escrow, and licensing in the agreement per [Intellectual Property Rights Control](intellectual-property-rights-control.md).
4. Apply security acceptance testing to delivered software before production per [Application Security Control](application-security-control.md) / [Secure Development and Testing Control](secure-development-and-testing-control.md) — do not accept on supplier assertion alone.
5. Obtain supplier assurance evidence (security/privacy assurance reports, test results) and the right to audit/review processes.
6. Oversee the supplier's development security at a defined frequency; track findings to remediation.
7. Manage supplier exit: transfer of code, knowledge, and revocation of access per [Source Code Access Management](source-code-access-management.md).

### Evidence

- Development contracts with security/development requirements.
- Threat models/requirements provided to the supplier.
- IP, code-ownership, and escrow terms.
- Security acceptance test results for deliverables.
- Supplier assurance evidence and oversight/audit records.

### Test Procedure

1. Sample outsourced development engagements and verify contracts include the required security and development obligations.
2. Confirm security requirements/threat models were provided to suppliers.
3. Verify deliverables underwent the organization-side security acceptance testing before production (not supplier assertion only).
4. Confirm IP/ownership/escrow terms are in place.
5. Review supplier oversight/assurance evidence and trace findings to remediation.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Outsourced or externally contracted development of systems, applications, and components for the organization |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At engagement and per deliverable/release; supplier oversight at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled engagements have contractual security/development requirements.
- Suppliers received security requirements/threat models.
- Deliverables were security-acceptance-tested before production.
- IP/ownership/escrow are addressed.
- Supplier oversight occurred and findings were remediated.

### Exceptions and Remediation

Accepting a deliverable with an open security finding requires a documented, time-limited exception with compensating controls and a remediation date — accepting outsourced code into production with no independent security testing on the organization's side is never acceptable. A supplier unable to meet secure-development obligations shall be risk-treated via [Supplier Management Policy](supplier-management-policy.md), up to remediation or replacement. Source-code access shall be revoked promptly on engagement end per [Source Code Access Management](source-code-access-management.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
