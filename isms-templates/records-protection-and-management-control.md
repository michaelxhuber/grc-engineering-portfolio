# Records Protection and Management Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-DF15A6DF

Ensure records are protected from loss, destruction, falsification, unauthorized access, and unauthorized release throughout their lifecycle, and retained per legal, regulatory, and business requirements — preserving their authenticity, reliability, integrity, and usability.

## Framework mapping

- ISO 27002: 5.33
- SOC 2: CC2.1, C1.1, C1.2

## Template

### Control Objective

Ensure records are protected from loss, destruction, falsification, unauthorized access, and unauthorized release throughout their lifecycle, and retained per legal, regulatory, and business requirements — preserving their authenticity, reliability, integrity, and usability.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Record Owners (required fields, protection, retention, and disposal of each record type); IT Operations Manager (storage systems and archives) |
| Nature | Preventive (protection, retention controls) and detective (integrity and access review); hybrid |
| Trigger / frequency | Across the record lifecycle (creation, storage, access, disposal); retention/integrity review at a defined frequency |
| Coverage | Organizational records requiring protection (legal, financial, HR, contractual, ISMS records) in digital and physical form |
| Required mechanism | Retention schedule, access controls and integrity protection, long-term readability/format management for electronic records, controlled disposal, and management of cryptographic keys for encrypted archives |
| Key dependencies | [Documents and Records Policy](documents-and-records-policy.md), retention schedule, [Information Classification and Labelling Control](information-classification-and-labelling-control.md), [Storage Media Lifecycle Management](storage-media-lifecycle-management.md) (media), [Cryptography Management and Key Control](cryptography-management-and-key-control.md) (encrypted archives), [Information Deletion Verification](information-deletion-verification.md) (disposal) |

### Control Operation

1. Maintain a retention schedule mapping record categories to retention periods derived from legal, regulatory, and business requirements.
2. Protect records against loss, destruction, falsification, and unauthorized access/release using access controls, integrity protection, and backups appropriate to classification.
3. Ensure electronic records remain readable and accessible over their retention period — manage format obsolescence and migrate where needed, preserving integrity.
4. Manage cryptographic keys and programs for encrypted archives for the full retention period so encrypted records remain recoverable.
5. Control disposal at end of retention via [Information Deletion Verification](information-deletion-verification.md) / [Storage Media Lifecycle Management](storage-media-lifecycle-management.md), with records of disposal.
6. Apply legal holds that suspend disposal when litigation or investigation requires.
7. Review retention adherence, record integrity, and access at a defined frequency.

### Evidence

- Retention schedule by record category.
- Access controls and integrity-protection configuration for record stores.
- Format-migration/readability evidence for long-term electronic records.
- Key management for encrypted archives.
- Disposal records and legal-hold records.

### Test Procedure

1. Verify the retention schedule exists and reflects legal/regulatory/business requirements.
2. Sample records and confirm protection (access control, integrity, backup) appropriate to classification.
3. For long-retention electronic records, verify readability/format management and recoverability.
4. Confirm encrypted-archive keys are managed for the retention period.
5. Verify disposal at end of retention was controlled and recorded, and that legal holds suspend disposal where applicable.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Organizational records requiring protection (legal, financial, HR, contractual, ISMS records) in digital and physical form |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Across the record lifecycle (creation, storage, access, disposal); retention/integrity review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- A retention schedule grounded in legal/regulatory/business requirements exists.
- Sampled records are protected against loss, falsification, and unauthorized access/release.
- Long-term electronic records remain readable and recoverable.
- Encrypted archives remain recoverable (keys managed).
- Disposal is controlled, recorded, and suspended under legal hold.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Review currency | Document register report on review dates | No more than 2% of controlled documents overdue for review, and zero overdue policies |
| Metadata completeness | Automated check of owner, approver, version and effective date | At least 99% of controlled documents carry every mandatory field |
| Retention and disposal | Compare executed disposals against the retention schedule | At least 98% of scheduled disposals executed within 30 days of their due date, with evidence retained |

**Measured:** Quarterly. **Evaluated by:** ISMS Manager, reported to the CISO.

Thresholds implement the monitoring requirement of [Documents and Records Policy](documents-and-records-policy.md).

### Exceptions and Remediation

Records retained beyond schedule under a legal hold require documented justification and a disposal date once the hold lifts; records that cannot meet integrity or readability requirements (degrading media, obsolete format) require a remediation/migration plan — losing the recoverability of a record required for a legal or regulatory period is never acceptable. Detected falsification or unauthorized release of records shall be handled via the [Incident Management Policy](incident-management-policy.md). Premature or unrecorded disposal of a retained record is a control failure requiring root-cause remediation.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
