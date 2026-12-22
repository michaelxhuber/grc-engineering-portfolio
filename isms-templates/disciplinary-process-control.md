# Disciplinary Process Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-8B02A859

Ensure a formal, communicated, and consistently applied disciplinary process exists for information security policy violations — so that breaches carry proportionate, fair, and predictable consequences, deterring violations and supporting enforcement.

## Framework mapping

- ISO 27002: 6.4
- NIS2: Article 21(2)(i)
- SOC 2: CC1.1, CC1.5

## Template

### Control Objective

Ensure a formal, communicated, and consistently applied disciplinary process exists for information security policy violations — so that breaches carry proportionate, fair, and predictable consequences, deterring violations and supporting enforcement.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | HR Manager (Human Resources Security Policy). The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | HR Manager; Line Managers; ISMS Manager (as referrer); Legal Counsel (as advisor) |
| Nature | Corrective (consequence for violation) and preventive (deterrence); manual |
| Trigger / frequency | On confirmed information security policy violation; process and consistency review at a defined frequency |
| Coverage | Employees and, by contractual extension, contractors who violate the organization information security policies |
| Required mechanism | Defined, communicated disciplinary process; graduated, proportionate responses considering nature, gravity, intent, and prior training; fair and consistent application; records |
| Key dependencies | [Human Resources Security Policy](human-resources-security-policy.md), [Information Security Policy](information-security-policy.md), [Management Responsibilities Control](management-responsibilities-control.md), [Incident Management Policy](incident-management-policy.md) (violation source), Legal/employment law |

### Control Operation

1. Maintain a formal disciplinary process for information security violations, communicated to personnel so the consequences are known in advance.
2. Initiate the process on a confirmed violation, with the violation established fairly (evidence, opportunity to respond).
3. Graduate the response proportionately to the nature and gravity of the breach, whether it was a first or repeat offence, intent (deliberate vs. accidental), and whether the person was adequately trained.
4. Apply the process consistently across comparable cases and in line with employment law and the organization HR policy.
5. Coordinate with the [Incident Management Policy](incident-management-policy.md) where the violation is also a security incident; preserve evidence appropriately.
6. Record each case: violation, evidence, decision, rationale, and outcome, with appropriate confidentiality.
7. Review process application periodically for consistency and fairness; feed systemic causes (e.g., training gaps) back into awareness and controls.

### Evidence

- Documented, communicated disciplinary process.
- Case records: violation, evidence, decision, graduated rationale, outcome.
- Training status of involved individuals at the time of violation.
- Evidence of consistent application across comparable cases.
- Periodic consistency/fairness review records.

### Test Procedure

1. Verify a formal disciplinary process exists and is communicated to personnel.
2. Sample confirmed violations and confirm the process was initiated per policy.
3. Assess whether responses were graduated by nature, gravity, intent, and training status, and applied fairly.
4. Compare outcomes across comparable cases for consistency.
5. Verify coordination with incident management where applicable and that records are complete and appropriately confidential.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Employees and, by contractual extension, contractors who violate the organization information security policies |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On confirmed information security policy violation; process and consistency review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- A formal disciplinary process exists and is known to personnel.
- Sampled violations triggered the process with fair establishment of facts.
- Responses were proportionate and consistent across comparable cases.
- Records are complete, with rationale, and appropriately confidential.
- Systemic causes were fed back into training/controls.

### Exceptions and Remediation

Where employment law or works-council requirements modify the process, those legal requirements govern and shall be documented — they are not exceptions to be waived. Inconsistent or punitive-without-basis application is a control failure: review and correct. Failure to act on a confirmed material violation is never acceptable and shall be escalated to Top Management and the HR Manager. Patterns of violations traceable to inadequate training or unclear policy shall drive corrective action in [Awareness Management Policy](awareness-management-policy.md) rather than discipline alone.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
