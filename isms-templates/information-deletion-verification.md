# Information Deletion Verification

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-DF3CBC24

Ensure information is deleted securely and verifiably when no longer required — across systems, devices, media, and cloud/third-party services — so that retained-beyond-need or improperly deleted data does not create exposure or breach retention obligations.

## Framework mapping

- ISO 27002: 8.10
- SOC 2: CC6.5, C1.2

## Template

### Control Objective

Ensure information is deleted securely and verifiably when no longer required — across systems, devices, media, and cloud/third-party services — so that retained-beyond-need or improperly deleted data does not create exposure or breach retention obligations.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. Asset Owners decide what is deleted. The Data Protection Officer (DPO) advises on personal data. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (deletion on platforms, databases, and cloud services); System Owners (deletion in their applications); suppliers (deletion evidence under their agreements) |
| Nature | Preventive (deletion on schedule) and detective (deletion verification); hybrid |
| Trigger / frequency | On retention-period expiry, deletion requests (incl. data-subject erasure), and decommissioning; verification per deletion event; schedule review at a defined frequency |
| Coverage | Sensitive and personal information across systems, devices, storage media, backups, and cloud/third-party services |
| Required mechanism | Deletion driven by the retention schedule and lawful requests, approved deletion methods per medium (overwrite, cryptographic erase, physical destruction), verification, and third-party deletion evidence |
| Key dependencies | [Documents and Records Policy](documents-and-records-policy.md) / retention schedule, [Information Deletion Procedure](information-deletion-procedure.md), [Cloud Services Policy](cloud-services-policy.md) (governing), [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md), [Protection of PII Procedure](protection-of-pii-procedure.md) (erasure requests), [Results of Deletion](results-of-deletion.md) (record) |

### Control Operation

1. Drive deletion from the retention schedule and from lawful deletion/erasure requests (including GDPR data-subject erasure); confirm no overriding legal hold before deleting.
2. Use approved deletion methods per medium and sensitivity: secure overwrite, cryptographic erasure, or physical destruction.
3. Address all copies — production, replicas, backups (per backup retention), and cached/derived data — within defined timelines.
4. Obtain and validate deletion evidence from cloud and third-party providers per contractual commitments.
5. Verify deletion occurred (sampling, tooling, or attestation) and record it in [Results of Deletion](results-of-deletion.md).
6. Handle conflicts between deletion requests and retention/legal-hold obligations through a defined decision process with Legal Counsel and the DPO.
7. Review the deletion process and schedule adherence at a defined frequency.

### Evidence

- Retention schedule and deletion triggers/requests.
- Deletion method records per medium ([Results of Deletion](results-of-deletion.md)).
- Backup/replica deletion handling within timelines.
- Third-party/cloud deletion attestations.
- Verification records and legal-hold checks.

### Test Procedure

1. Sample data past its retention period or subject to a deletion request and verify deletion occurred (or a documented legal hold applies).
2. Confirm the deletion method matched the medium and sensitivity.
3. Verify copies (backups, replicas) were addressed within defined timelines.
4. For cloud/third-party data, validate deletion evidence against contractual commitments.
5. Confirm deletions were recorded and legal-hold checks performed.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Sensitive and personal information across systems, devices, storage media, backups, and cloud/third-party services |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On retention-period expiry, deletion requests (incl. data-subject erasure), and decommissioning; verification per deletion event; schedule review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled expired/requested data is deleted or under documented legal hold.
- Deletion methods match medium and sensitivity.
- All copies including backups were addressed within timelines.
- Third-party/cloud deletion is evidenced.
- Deletions are recorded with legal-hold verification.

### Exceptions and Remediation

Data retained beyond its schedule under a legal hold or technical constraint (e.g., immutable backup retention) requires a documented exception with justification, scope, and a deletion date once the constraint lifts — indefinite retention "just in case" is never acceptable, especially for personal data. Failure to action a lawful erasure request within statutory timelines is a compliance failure handled with the DPO. Discovery of data that should have been deleted shall trigger deletion and review of the schedule-enforcement gap.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
