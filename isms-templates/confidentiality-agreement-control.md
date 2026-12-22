# Confidentiality Agreement Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-4D21E076

Ensure employees, contractors, and relevant third parties are bound by current, enforceable confidentiality/non-disclosure agreements before being given access to the organization information — so confidentiality obligations are legally established, not assumed.

## Framework mapping

- ISO 27002: 6.6
- NIS2: Article 21(2)(i)
- SOC 2: CC1.1, CC2.3, C1.1

## Template

### Control Objective

Ensure employees, contractors, and relevant third parties are bound by current, enforceable confidentiality/non-disclosure agreements before being given access to the organization information — so confidentiality obligations are legally established, not assumed.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | HR Manager (Human Resources Security Policy). Legal Counsel maintains the template. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | HR Manager (workforce); System Owner or Process Owner of the supplier relationship (third parties); Legal Counsel (template) |
| Nature | Preventive (signed agreement before access) and detective (coverage verification); hybrid |
| Trigger / frequency | At onboarding/engagement before access; on template change (re-sign where material); coverage review at a defined frequency |
| Coverage | Employees, contractors, and third parties with access to the organization confidential information |
| Required mechanism | Current NDA/confidentiality template approved by Legal Counsel, signature captured before access, coverage tracking against the access population, template review |
| Key dependencies | [Human Resources Security Policy](human-resources-security-policy.md), [Non-disclosure Agreement (NDA)](non-disclosure-agreement-nda.md) (record), [Employment Contractual Agreements](employment-contractual-agreements.md), [Supplier Management Policy](supplier-management-policy.md) (third parties), [Access Management Policy](access-management-policy.md) (access gating) |

### Control Operation

1. Maintain a current confidentiality/NDA template approved by Legal Counsel covering the scope, duration (including post-termination survival), and handling obligations appropriate to the organization information.
2. Require a signed confidentiality agreement before granting access to confidential information — for employees (typically within the employment contract), contractors, and third parties.
3. Track confidentiality-agreement coverage against the population with access; flag access holders without a current signed agreement.
4. Re-sign or supplement agreements when the template changes materially or obligations change.
5. Retain signed agreements as records ([Non-disclosure Agreement (NDA)](non-disclosure-agreement-nda.md)) per retention requirements.
6. Review the template at a defined frequency and on legal/regulatory change.
7. Escalate access holders lacking a current agreement for remediation or access removal.

### Evidence

- Current confidentiality/NDA template approved by Legal Counsel, with review history.
- Signed agreements per individual/third party ([Non-disclosure Agreement (NDA)](non-disclosure-agreement-nda.md)).
- Coverage report: access population vs. signed agreements.
- Re-sign records following material template change.
- Template review records.

### Test Procedure

1. Verify the confidentiality template is current and approved by Legal Counsel.
2. Sample individuals and third parties with confidential-information access and confirm a current signed agreement predating access.
3. Reconcile the access population against signed-agreement coverage; investigate gaps.
4. Confirm material template changes triggered re-signing where required.
5. Verify the template was reviewed within its cycle.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Employees, contractors, and third parties with access to the organization confidential information |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At onboarding/engagement before access; on template change (re-sign where material); coverage review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- A current confidentiality template approved by Legal Counsel is in use.
- Every sampled access holder has a signed agreement predating access.
- Coverage reconciliation shows no unaddressed access holder without an agreement.
- Material template changes drove re-signing.
- The template is reviewed on cycle.

### Exceptions and Remediation

Emergency access granted before signature (rare, urgent) requires documented approval and signature within a defined short window, with access removed if not signed. Standing access to confidential information without a signed confidentiality agreement is never an acceptable state. A discovered coverage gap shall be closed by obtaining signature or removing access within the defined service level; suspected breaches of confidentiality obligations are handled via the [Incident Management Policy](incident-management-policy.md) and [Disciplinary Process Control](disciplinary-process-control.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
