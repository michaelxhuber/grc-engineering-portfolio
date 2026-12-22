# Test Information Security Management

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-7F8CA165

Ensure test information is selected, protected, and managed so that using realistic test data does not expose operational information — especially personal or sensitive data — in lower-assurance development and test environments.

## Framework mapping

- ISO 27002: 8.33
- SOC 2: CC8.1

## Template

### Control Objective

Ensure test information is selected, protected, and managed so that using realistic test data does not expose operational information — especially personal or sensitive data — in lower-assurance development and test environments.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | System Owner of each application under test. The Data Protection Officer (DPO) advises on personal data in tests. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Development and test teams (test data use); Asset Owners (approval to copy their information to tests); ISMS Manager (security requirements for test environments) |
| Nature | Preventive (masking, access control) and detective (authorization and log review); hybrid |
| Trigger / frequency | Whenever test data is provisioned or refreshed; access and usage review at a defined frequency |
| Coverage | Test data in development, test, and staging environments, including any operational data copied for testing |
| Required mechanism | Preference for synthetic data; authorized, masked/anonymized use of operational data; access controls equivalent to source classification; logging and deletion after use |
| Key dependencies | [Secure Development Policy](secure-development-policy.md), [Environment Segregation Control](environment-segregation-control.md), [Information Classification and Labelling Control](information-classification-and-labelling-control.md), [Protection of PII Procedure](protection-of-pii-procedure.md), [Information Deletion Procedure](information-deletion-procedure.md), Asset Owners |

### Control Operation

1. Prefer synthetic or fully anonymized test data; use operational data only when testing genuinely requires it.
2. Require data-owner authorization before copying operational information into a test environment; record the authorization, scope, and purpose.
3. Mask, anonymize, or pseudonymize sensitive and personal data before or during the copy so that production secrets and identifiable data are not exposed.
4. Apply access controls to test data equivalent to the classification of the source operational data; restrict who can access realistic test datasets.
5. Log the copying, use, and deletion of operational information in test environments.
6. Delete or securely dispose of operational test data when the testing purpose ends, per [Information Deletion Procedure](information-deletion-procedure.md).
7. Review test-data authorizations, masking effectiveness, and access at a defined frequency; investigate unmasked or unauthorized operational data in lower environments.

### Evidence

- Authorizations for operational data copied to test environments.
- Masking/anonymization configuration and verification results.
- Access controls on test datasets matching source classification.
- Logs of copy, use, and deletion of operational test data.
- Deletion records after test completion.
- Review records and investigations of unauthorized test data.

### Test Procedure

1. Sample test environments and determine whether operational data is present; for each instance, verify data-owner authorization.
2. Verify masking/anonymization effectiveness on sampled datasets (sensitive fields not recoverable).
3. Confirm test-data access controls match the source classification.
4. Inspect logs for copy/use/deletion of operational test data.
5. Verify deletion of operational test data after testing concluded for sampled cases.
6. Investigate any unmasked production/personal data found in lower environments.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Test data in development, test, and staging environments, including any operational data copied for testing |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Whenever test data is provisioned or refreshed; access and usage review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Operational data in sampled test environments is authorized and masked/anonymized.
- Masking is effective; sensitive/personal fields are not recoverable.
- Test-data access matches source classification.
- Copy, use, and deletion are logged; data is deleted after the test purpose ends.
- No unauthorized or unmasked operational data persists in lower environments.

### Exceptions and Remediation

Testing that genuinely requires unmasked production data (e.g., reproducing a data-specific defect) requires a documented, time-limited exception with data-owner approval, equivalent-to-production access controls, enhanced logging, and prompt deletion. Standing use of unmasked personal or sensitive production data in development is never an acceptable exception and carries privacy/GDPR exposure. Discovery of unmasked operational data in a lower environment shall be treated as a potential data incident: contain, assess exposure, delete, and remediate the provisioning gap.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
