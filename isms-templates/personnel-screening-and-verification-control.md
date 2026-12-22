# Personnel Screening and Verification Control

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-8ACAB9E0

Ensure background verification of personnel is performed before employment or engagement and, for higher-risk roles, periodically thereafter — proportionate to role risk and lawful — so that people in positions of trust are suitably vetted.

## Framework mapping

- ISO 27002: 6.1
- NIS2: Article 21(2)(i)
- SOC 2: CC1.4

## Template

### Control Objective

Ensure background verification of personnel is performed before employment or engagement and, for higher-risk roles, periodically thereafter — proportionate to role risk and lawful — so that people in positions of trust are suitably vetted.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | HR Manager (Human Resources Security Policy). The Chief Information Security Officer (CISO) defines the roles that need deeper screening. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | HR Manager; screening provider; System Owner or Process Owner of the supplier relationship for contractor screening flow-down |
| Nature | Preventive (pre-employment vetting) and detective (periodic re-verification, coverage check); hybrid |
| Trigger / frequency | Before employment/engagement; re-verification for critical roles at a defined frequency; on promotion into a higher-risk role |
| Coverage | Employees, and — via contractual flow-down — contractors and temporary personnel, scaled to role risk and information access |
| Required mechanism | Risk-based screening standard (identity, references, qualifications; enhanced checks for critical roles where lawful), pre-access completion, lawful and proportionate handling, periodic re-verification for sensitive roles |
| Key dependencies | [Human Resources Security Policy](human-resources-security-policy.md), [Background Verification Checks](background-verification-checks.md) (record), [Personnel Screening Procedure](personnel-screening-procedure.md), [Supplier Management Policy](supplier-management-policy.md) (contractor flow-down), data-protection/employment law |

### Control Operation

1. Maintain a risk-based screening standard defining the checks required per role tier (baseline identity/reference/qualification; enhanced checks — e.g., criminal record or credit where lawful and justified — for critical/privileged roles).
2. Complete the required lawful screening before employment or engagement and before access to sensitive information; record completion. Delayed screening delays the engagement or the sensitive access.
3. Conduct screening lawfully and proportionately, in compliance with data-protection and employment law in the applicable jurisdiction. Confirm the lawful basis before collecting data. Do not assume that employment consent is freely given. If consent is the lawful basis, obtain genuine consent and do not make refusal an automatic rejection.
4. Flow down equivalent screening requirements to contractors and temporary staff through supplier agreements; obtain attestation or evidence.
5. Re-verify suitability for critical roles at a defined frequency and on movement into higher-risk roles.
6. Handle adverse screening results through a defined, fair process with risk-based decisions and records.
7. Reconcile screening coverage against the population in scope; investigate gaps.

### Evidence

- Risk-based screening standard mapping role tiers to required checks.
- Completed screening records pre-employment ([Background Verification Checks](background-verification-checks.md)).
- Confirmed lawful-basis documentation and, where consent is the lawful basis, consent records.
- Contractor screening attestations/evidence.
- Re-verification records for critical roles.
- Adverse-result handling records and coverage reconciliation.

### Test Procedure

1. Verify the screening standard exists and scales checks to role risk.
2. Sample recent hires (and contractors). Confirm that the required lawful screening was complete before employment or engagement and before sensitive access. Confirm that the lawful basis was confirmed. Where consent is the lawful basis, confirm that the consent was genuine.
3. Confirm enhanced checks were performed for sampled critical/privileged roles where lawful.
4. Verify contractor screening flow-down and attestation for sampled third-party personnel.
5. Confirm re-verification occurred for sampled critical roles per cycle.
6. Reconcile screening coverage against the in-scope population.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Employees, and — via contractual flow-down — contractors and temporary personnel, scaled to role risk and information access |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Before employment/engagement; re-verification for critical roles at a defined frequency; on promotion into a higher-risk role) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Screening scales to role risk and was completed before engagement and sensitive access for the sample.
- Screening was lawful and proportionate, with a confirmed lawful basis and, where consent is the lawful basis, genuine consent.
- Critical/privileged roles received enhanced and periodic checks where lawful.
- Contractor screening was flowed down and evidenced.
- Coverage reconciliation shows no unscreened person in a role requiring it.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Screening before access | Reconcile onboarding records against screening evidence | 100% of roles with sensitive access screened before access is granted |
| Security terms accepted | Contract and acknowledgement records | 100% of personnel and contractors accept security terms before first access |
| Exit completeness | Reconcile leaver checklists against access revocation and asset return | At least 98% of exit checklists completed within 1 working day of the exit date |

**Measured:** Quarterly. **Evaluated by:** HR Manager, reported to the CISO.

Thresholds implement the monitoring requirement of [Human Resources Security Policy](human-resources-security-policy.md).

### Exceptions and Remediation

Where law prohibits a specific check (jurisdictional limits on criminal/credit checks), the lawful boundary governs. The screening is complete when the lawful checks are done, and compensating measures (closer supervision, limited rights) apply — documented, not treated as a waiver. No exception permits engagement or sensitive access before the required lawful screening is complete; delayed screening delays the engagement or the access. Placing an unscreened person in a critical role is never acceptable; adverse results shall be handled through the defined fair process, with access decisions recorded.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
