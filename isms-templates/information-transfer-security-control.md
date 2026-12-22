# Information Transfer Security Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-AEE93EAA

Ensure information transferred within the organization and to external parties is protected in transit, authorized, and traceable — across electronic, physical, and verbal channels — so information is not exposed or intercepted while moving.

## Framework mapping

- ISO 27002: 5.14
- NIS2: Article 21(2)(j)
- PCI DSS: 4.2
- SOC 2: CC2.3, CC6.7

## Template

### Control Objective

Ensure information transferred within the organization and to external parties is protected in transit, authorized, and traceable — across electronic, physical, and verbal channels — so information is not exposed or intercepted while moving.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (transfer mechanisms); all staff (use of approved transfer methods); supplier relationship owners (transfer agreements with external parties) |
| Nature | Preventive (encryption, agreements, rules) and detective (transfer monitoring); hybrid |
| Trigger / frequency | Per transfer (enforced continuously); transfer agreements at engagement; rules/coverage review at a defined frequency |
| Coverage | Electronic transfer (email, file transfer, APIs, messaging), physical media transfer, and verbal communication of sensitive information, internally and externally |
| Required mechanism | Approved transfer methods with encryption in transit, recipient authentication, transfer agreements with external parties, handling rules by classification, and traceability |
| Key dependencies | [Communication Security Policy](communication-security-policy.md), [Information Classification and Labelling Control](information-classification-and-labelling-control.md) (what needs protection), [Cryptography Management and Key Control](cryptography-management-and-key-control.md) (encryption), [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md), [Data Leakage Prevention](data-leakage-prevention.md) |

### Control Operation

1. Define approved transfer methods per classification and require encryption in transit for sensitive information (TLS, encrypted file transfer/email, encrypted physical media).
2. Authenticate recipients appropriately before transferring sensitive information; verify external recipient identity for high-sensitivity transfers.
3. Establish transfer agreements with external parties covering protection, handling, and acceptable use of transferred information ([Register of Agreements with External Parties](register-of-agreements-with-external-parties.md)).
4. Apply handling rules by classification for electronic, physical, and verbal transfers (including discretion for verbal communication of sensitive information).
5. Protect physical media in transit (encryption, trusted courier, tracking) per [Storage Media Lifecycle Management](storage-media-lifecycle-management.md) / [Off-Premises Asset Security Control](off-premises-asset-security-control.md).
6. Maintain traceability of sensitive transfers (logs, transfer records) and monitor for policy-violating transfers via [Data Leakage Prevention](data-leakage-prevention.md).
7. Review transfer methods, agreements, and rules at a defined frequency.

### Evidence

- Approved transfer methods and encryption configuration.
- Transfer/data-sharing agreements with external parties.
- Transfer logs/records for sensitive information.
- Physical-media transfer protection and tracking.
- DLP monitoring of transfers and incident handling.

### Test Procedure

1. Verify approved transfer methods exist per classification and enforce encryption in transit for sensitive data.
2. Sample sensitive transfers and confirm encryption, recipient authentication, and traceability.
3. Confirm external transfers are covered by transfer/data-sharing agreements.
4. Verify physical-media transfers were protected and tracked.
5. Review DLP/monitoring for policy-violating transfers and their handling.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Electronic transfer (email, file transfer, APIs, messaging), physical media transfer, and verbal communication of sensitive information, internally and externally |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Per transfer (enforced continuously); transfer agreements at engagement; rules/coverage review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sensitive transfers use approved, encrypted methods with recipient authentication.
- Sampled transfers are traceable.
- External transfers are governed by agreements.
- Physical-media transfers are protected and tracked.
- Policy-violating transfers are detected and handled.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Encrypted transfer coverage | Sample external transfers of Confidential and Restricted information | At least 99% use an approved encrypted channel; every exception is documented and time-limited |
| Approved-channel compliance | Data-loss prevention and gateway alerts | No more than 2 substantiated violations per quarter, each investigated within 5 working days |
| Transfer agreements | Review agreements covering recurring external transfers | 100% of recurring external transfers are covered by a current agreement or contractual clause |

**Measured:** Quarterly. **Evaluated by:** ISMS Manager, reported to the CISO.

Thresholds implement the monitoring requirement of [Communication Security Policy](communication-security-policy.md).

### Exceptions and Remediation

A legacy interface that cannot encrypt in transit requires a documented exception with compensating controls (network isolation, restricted data, accelerated migration), owner, approval, and expiry. Unencrypted transfer of sensitive information over untrusted networks, or to unauthenticated recipients, is never acceptable. A transfer to the wrong recipient or over an unauthorized channel shall be treated as a potential data incident via the [Incident Management Policy](incident-management-policy.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
