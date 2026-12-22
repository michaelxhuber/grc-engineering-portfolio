# Information and Asset Use Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-0B1F1B26

Ensure information and associated assets are used acceptably — per documented rules covering handling, permitted use, and prohibited actions — so that misuse of authorized access does not compromise confidentiality, integrity, or availability.

## Framework mapping

- ISO 27002: 5.10
- SOC 2: C1.1

## Template

### Control Objective

Ensure information and associated assets are used acceptably — per documented rules covering handling, permitted use, and prohibited actions — so that misuse of authorized access does not compromise confidentiality, integrity, or availability.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. Asset Owners set the handling rules for their assets. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | All staff (use within the rules); HR Manager (acknowledgement records); SOC team, coordinated by the SOC Lead (monitoring) |
| Nature | Preventive (rules, acknowledgment) and detective (monitoring, violation handling); hybrid |
| Trigger / frequency | Acceptable-use rules acknowledged at onboarding and on change; monitoring continuous; awareness reinforced periodically |
| Coverage | All users of the organization information and associated assets (employees, contractors, third parties) |
| Required mechanism | Documented acceptable-use rules per asset/information type and classification, user acknowledgment, monitoring proportionate to risk and privacy law, violation handling |
| Key dependencies | [Asset Management Policy](asset-management-policy.md), [Information Classification and Labelling Control](information-classification-and-labelling-control.md) (handling by classification), [Awareness Management Policy](awareness-management-policy.md) (communicating rules), [Disciplinary Process Control](disciplinary-process-control.md), [Web Filtering Control](web-filtering-control.md) / [Data Leakage Prevention](data-leakage-prevention.md) (technical enforcement) |

### Control Operation

1. Maintain acceptable-use rules covering permitted use, handling by classification, and prohibited actions for information and associated assets (including endpoints, removable media, email, internet, and cloud services).
2. Communicate the rules and obtain user acknowledgment at onboarding and on material change, per [Awareness Management Policy](awareness-management-policy.md).
3. Apply handling rules consistent with information classification ([Information Classification and Labelling Control](information-classification-and-labelling-control.md)).
4. Enforce rules technically where feasible (web filtering, DLP, endpoint controls) and monitor for non-compliant use proportionate to risk and applicable privacy law.
5. Handle violations consistently via [Disciplinary Process Control](disciplinary-process-control.md); record incidents.
6. Reinforce acceptable use through periodic awareness, especially for high-risk behaviours.
7. Review the rules at a defined frequency and on new technology or threat change.

### Evidence

- Documented acceptable-use rules with review history.
- User acknowledgment records.
- Monitoring/technical-enforcement evidence (within privacy constraints).
- Violation records and disciplinary linkage.
- Awareness reinforcement records.

### Test Procedure

1. Verify acceptable-use rules exist, are current, and cover the relevant asset/information types and classifications.
2. Sample users (including recent joiners) and confirm acknowledgment.
3. Verify technical enforcement and monitoring operate within privacy constraints for sampled controls.
4. Sample violations and confirm consistent handling via the disciplinary process.
5. Confirm awareness reinforcement occurred and rules were reviewed within the cycle.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All users of the organization information and associated assets (employees, contractors, third parties) |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Acceptable-use rules acknowledged at onboarding and on change; monitoring continuous; awareness reinforced periodically) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Acceptable-use rules are current and classification-aware.
- Sampled users acknowledged the rules.
- Monitoring/enforcement operates lawfully and proportionately.
- Violations were handled consistently.
- Rules are reinforced and reviewed on cycle.

### Exceptions and Remediation

A business-justified deviation (e.g., a role needing access to otherwise-restricted categories) requires a documented exception with approval, scope, and expiry via the relevant technical control. Monitoring that breaches privacy/employment-law limits is never acceptable and must be corrected. Patterns of violation traceable to unclear rules or missing awareness shall drive rule clarification and targeted training rather than discipline alone.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
