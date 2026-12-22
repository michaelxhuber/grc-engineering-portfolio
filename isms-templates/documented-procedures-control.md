# Documented Procedures Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-B2475470

Ensure information processing activities are governed by documented operating procedures that are current, available to those who need them, and actually followed — so that operations are repeatable, secure, and not dependent on individual memory.

## Framework mapping

- ISO 27002: 5.37
- NIS2: Article 21(2)(a), Article 21(2)(c), Article 21(2)(e)
- ISO 27001: 7.5
- SOC 2: CC5.3

## Template

### Control Objective

Ensure information processing activities are governed by documented operating procedures that are current, available to those who need them, and actually followed — so that operations are repeatable, secure, and not dependent on individual memory.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The ISMS Manager is consulted. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Process Owners (procedures for their processes); IT Operations Manager (SOP register and versions) |
| Nature | Preventive (documented procedures) and detective (conformance verification); hybrid |
| Trigger / frequency | Procedures created/updated on process change; review at a defined frequency; conformance verified periodically |
| Coverage | Operating procedures for information processing activities in the ISMS scope (operations, backup, monitoring, incident handling, change, error/failure handling) |
| Required mechanism | Documented operating procedures under version control, availability to relevant personnel, periodic review/authorization, and verification that practice matches procedure |
| Key dependencies | [Documents and Records Policy](documents-and-records-policy.md) (document control), [Information Processing Facilities Operating Procedures](information-processing-facilities-operating-procedures.md), [Monitoring Procedure](monitoring-procedure.md), relevant operational records (backup logs, configuration logs) |

### Control Operation

1. Maintain documented operating procedures for information processing activities, including handling of errors and system failures.
2. Keep procedures under version control and available to the personnel who need them, including when primary systems are unavailable.
3. Review and authorize procedures at a defined frequency and on process change; record reviewer and date.
4. Verify that actual practice conforms to the documented procedures (observation, record review, sampling).
5. Update procedures promptly when processes change so documentation does not drift from reality.
6. Ensure error- and failure-handling responses follow the documented procedures.
7. Address conformance gaps through correction (fix the practice) or update (fix the procedure) as appropriate.

### Evidence

- Inventory of documented operating procedures with versions and owners.
- Review/authorization records.
- Operational records evidencing procedure execution (e.g., backup logs, monitoring records).
- Conformance verification results.
- Update history aligned to process changes.

### Test Procedure

1. Verify key information processing activities have current, authorized documented procedures.
2. Sample procedures and confirm review within the cycle and availability to relevant staff.
3. Observe or review records for sampled activities and confirm practice matches the documented procedure.
4. Examine an error/failure incident and confirm the response followed the documented procedure.
5. Confirm procedures were updated after recent process changes.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Operating procedures for information processing activities in the ISMS scope (operations, backup, monitoring, incident handling, change, error/failure handling) |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Procedures created/updated on process change; review at a defined frequency; conformance verified periodically) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Key activities have current, authorized, available procedures.
- Sampled procedures were reviewed on cycle and are accessible.
- Practice conforms to documented procedures for the sample.
- Error/failure responses followed procedure.
- Procedures track process changes without drift.

### Exceptions and Remediation

A new or changed process operating ahead of finalized documentation requires an interim documented note and a completion date — operating a critical activity with no documented procedure is not an acceptable standing state. Where practice diverges from procedure, decide deliberately whether to correct the practice or update the procedure, under document control — silent divergence is the failure mode this control exists to prevent. Procedures unavailable during an outage (stored only on the affected system) shall be remediated with offline availability.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
