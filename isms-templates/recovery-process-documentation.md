# Recovery Process Documentation

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-755F45B3

Ensure documented processes exist to restore and return business activities to normal (business-as-usual) after a disruption — so recovery is deliberate and complete, not an improvised, indefinite "temporary" state.

## Framework mapping

- ISO 22301: 8.4.5
- SOC 2: CC7.5, CC9.1

## Template

### Control Objective

Ensure documented processes exist to restore and return business activities to normal (business-as-usual) after a disruption — so recovery is deliberate and complete, not an improvised, indefinite "temporary" state.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Business Continuity Manager |
| Operator | Recovery teams, activity/process owners |
| Nature | Preventive (documented recovery processes) and detective (post-disruption review); manual |
| Trigger / frequency | Recovery processes maintained continuously; invoked on disruption recovery; reviewed after disruptions and at a defined frequency |
| Coverage | Recovery and resumption processes for prioritized activities returning from continuity mode to normal operations |
| Required mechanism | Documented recovery/resumption processes, criteria for declaring recovery, validation that normal operations are restored securely, and post-disruption review |
| Key dependencies | [Business Continuity Policy](business-continuity-policy.md), [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md), [ICT Continuity Readiness Control](ict-continuity-readiness-control.md) (technical recovery), [Information Security Continuity Control](information-security-continuity-control.md) (security on return), [Backup Policy](backup-policy.md) |

### Control Operation

1. Maintain documented processes for restoring and resuming prioritized activities from continuity/recovery mode back to normal operations.
2. Define criteria for declaring recovery complete (services restored, data integrity confirmed, security baseline re-established).
3. Validate on return to normal that temporary measures and compensating controls invoked during the disruption are stood down and the security baseline is restored ([Information Security Continuity Control](information-security-continuity-control.md)).
4. Confirm data integrity and completeness on recovery (reconciliation after restore from backup).
5. Record actions, decisions, and timelines during recovery.
6. Conduct post-disruption review comparing actual restoration timelines against documented expectations and assessing recovery effectiveness.
7. Update recovery processes from review findings.

### Evidence

- Documented recovery/resumption processes with declaration criteria.
- Disruption records with recovery documentation and timelines.
- Validation that temporary measures were stood down and baselines restored.
- Data-integrity/reconciliation evidence on recovery.
- Post-disruption reviews and resulting updates.

### Test Procedure

1. Verify documented recovery processes exist, are current, and include recovery-complete criteria.
2. For disruptions in the period, confirm recovery documentation exists and the documented process was followed.
3. Verify temporary measures were stood down and the security baseline restored on return to normal.
4. Confirm data integrity was validated on recovery for sampled cases.
5. Review post-disruption reviews comparing actual vs. expected restoration timelines and trace findings to process updates.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Recovery and resumption processes for prioritized activities returning from continuity mode to normal operations |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Recovery processes maintained continuously; invoked on disruption recovery; reviewed after disruptions and at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Documented recovery processes with completion criteria exist and are current.
- Disruptions have recovery documentation showing the process was followed.
- Temporary measures were stood down and baselines restored on recovery.
- Data integrity was validated on recovery.
- Post-disruption reviews drove process improvement.

### Exceptions and Remediation

A prolonged recovery where full normalization is delayed requires documented interim operating status with risk acceptance and a target return-to-normal date — leaving "temporary" disruption measures (relaxed controls, workarounds) in place indefinitely is the failure this control prevents. Recovery that does not restore the security baseline shall be treated as an open security risk via [Information Security Continuity Control](information-security-continuity-control.md). Restoration timelines materially exceeding expectations shall trigger a [Business Continuity Strategy Review](business-continuity-strategy-review.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
