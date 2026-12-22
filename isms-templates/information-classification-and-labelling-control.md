# Information Classification and Labelling Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-B16550CE

Ensure information is classified by sensitivity and labeled accordingly — so that protection (access, handling, encryption, retention) is driven consistently by classification across its lifecycle.

## Framework mapping

- ISO 27002: 5.12, 5.13
- NIST RMF: Categorize
- SOC 2: C1.1

## Template

### Control Objective

Ensure information is classified by sensitivity and labeled accordingly — so that protection (access, handling, encryption, retention) is driven consistently by classification across its lifecycle. Classification is the hinge most other information controls depend on.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. Asset Owners classify their information. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Asset Owners (classification and review of their information); all staff (labelling, with tooling support from labelling and classification tools) |
| Nature | Preventive (classification at creation, labeling) and detective (classification verification); hybrid |
| Trigger / frequency | At information creation/receipt and on reclassification; verification at a defined frequency |
| Coverage | Information in all forms (digital documents, emails, structured data, physical records) within the ISMS scope |
| Required mechanism | Defined classification scheme, owner-driven classification, labeling (visual marks, metadata, watermarks), and handling rules tied to each level |
| Key dependencies | [Documents and Records Policy](documents-and-records-policy.md), [Information Labelling Procedure](information-labelling-procedure.md), [Information Handling Procedure](information-handling-procedure.md), [Sensitive Information Access Management](sensitive-information-access-management.md) (access by classification), [Data Masking Control](data-masking-control.md), labeling/classification tooling |

### Control Operation

1. Maintain a classification scheme (e.g., Public, Internal, Confidential, and any higher tier) with clear criteria for each level.
2. Require Asset Owners to classify information at creation/receipt based on sensitivity, value, and legal/regulatory requirements.
3. Label information consistent with its classification — visual marks (headers/footers), metadata, and watermarking for digital; physical labels for hardcopy and media.
4. Tie handling rules (access, sharing, encryption, storage, transmission, retention, disposal) to each classification level per the [Information Handling Procedure](information-handling-procedure.md).
5. Support classification with tooling (sensitivity labels, auto-classification) where feasible to improve consistency.
6. Reclassify information when its sensitivity changes; handle inherited classification for derived/aggregated data.
7. Verify classification and labeling accuracy periodically; correct misclassification and address process gaps.

### Evidence

- Classification scheme with level criteria.
- Sampled information showing classification and labeling.
- Classification decision records/metadata for sampled items.
- Handling rules mapped to classification levels.
- Verification results and reclassification records.

### Test Procedure

1. Verify the classification scheme exists with clear criteria and handling rules per level.
2. Sample information across departments/forms and assess whether classification and labeling are correct and consistent with content.
3. Verify digital labeling (metadata/marks) and physical labeling for sampled items.
4. Confirm handling rules are applied consistent with classification (cross-check with access and encryption controls).
5. Trace misclassification findings to correction and process improvement.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Information in all forms (digital documents, emails, structured data, physical records) within the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At information creation/receipt and on reclassification; verification at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- A clear classification scheme with per-level handling rules exists.
- Sampled information is correctly classified and labeled.
- Digital and physical labeling are applied per scheme.
- Handling follows classification (access, encryption, retention).
- Misclassification is corrected and gaps addressed.

### Exceptions and Remediation

Legacy or bulk information pending classification requires a documented backlog with a default protective treatment (treat as Confidential until classified) and a remediation plan — leaving sensitive information unclassified and therefore unprotected is the core risk this control prevents. Persistent misclassification (over- or under-classification) shall drive scheme clarification and awareness. Discovery of highly sensitive information mishandled due to missing classification shall be treated as a potential incident.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
