# Data Masking Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-62F72A65

Ensure sensitive data — especially PII — is masked, pseudonymized, or anonymized wherever full values are not required, in line with policy and law (e.g., GDPR data minimisation) — so exposure of sensitive data is limited to those who genuinely need the real values.

## Framework mapping

- ISO 27002: 8.11
- SOC 2: C1.1

## Template

### Control Objective

Ensure sensitive data — especially PII — is masked, pseudonymized, or anonymized wherever full values are not required, in line with policy and law (e.g., GDPR data minimisation) — so exposure of sensitive data is limited to those who genuinely need the real values.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The Data Protection Officer (DPO) advises on personal data. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | System Owners (masking in their applications and databases); IT Operations Manager (platform and database tooling) |
| Nature | Preventive (masking/anonymization) and detective (coverage verification); hybrid |
| Trigger / frequency | At system/data design and change; coverage verification at a defined frequency |
| Coverage | Systems and datasets holding sensitive data (PII, financial, health, secrets) where full values are not universally required — including display, non-production, analytics, and logs |
| Required mechanism | Masking/pseudonymization/anonymization techniques applied per data sensitivity and use case, driven by policy, with access to unmasked values restricted and justified |
| Key dependencies | [Privacy Policy](privacy-policy.md) / [Protection of PII Procedure](protection-of-pii-procedure.md), [Information Classification and Labelling Control](information-classification-and-labelling-control.md), [Access Management Policy](access-management-policy.md) (unmasked access), [Test Information Security Management](test-information-security-management.md) (non-prod), [Cryptography Management and Key Control](cryptography-management-and-key-control.md) (pseudonymization keys) |

### Control Operation

1. Identify where sensitive data appears and where full values are not required (display to non-privileged users, non-production environments, analytics, logs).
2. Apply the appropriate technique per use case: masking (partial display), pseudonymization (reversible with protected mapping), or anonymization (irreversible) consistent with policy and legal basis.
3. Restrict access to unmasked/real values to roles with justified need via the [Access Management Policy](access-management-policy.md); log access to unmasked sensitive data where warranted.
4. Protect pseudonymization keys/mappings per [Cryptography Management and Key Control](cryptography-management-and-key-control.md) so re-identification is controlled.
5. Apply masking in non-production environments per [Test Information Security Management](test-information-security-management.md).
6. Verify masking is effective (real values not recoverable from masked output) and covers the identified scope.
7. Review coverage and techniques on data/system change and at a defined frequency.

### Evidence

- Inventory of sensitive data locations and masking/anonymization decisions per use case.
- Masking/pseudonymization configuration and effectiveness verification.
- Access controls and logs for unmasked-value access.
- Pseudonymization key/mapping protection evidence.
- Coverage review records.

### Test Procedure

1. Identify sensitive datasets and confirm masking/anonymization decisions exist per use case.
2. Verify masking effectiveness on sampled outputs (real values not recoverable).
3. Confirm unmasked-value access is restricted to justified roles and logged where warranted.
4. Verify pseudonymization keys/mappings are protected.
5. Confirm non-production environments use masked data; review the last coverage review.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Systems and datasets holding sensitive data (PII, financial, health, secrets) where full values are not universally required — including display, non-production, analytics, and logs |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At system/data design and change; coverage verification at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sensitive data is masked/anonymized where full values are not required.
- Masking is effective; real values are not recoverable from sampled masked output.
- Unmasked access is restricted, justified, and logged where warranted.
- Pseudonymization keys/mappings are protected.
- Coverage is current and reviewed on cycle.

### Exceptions and Remediation

A use case genuinely requiring unmasked values (e.g., a support function verifying identity) requires documented justification, restricted access, and logging — broad unmasked exposure of PII without need is never acceptable and carries privacy/GDPR exposure. Ineffective masking (recoverable values) is a control failure requiring immediate correction. Unmasked sensitive data found in non-production or logs shall be treated as a potential data incident via the [Incident Management Policy](incident-management-policy.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
