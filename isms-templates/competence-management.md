# Competence Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-850367A0

Ensure personnel with business continuity responsibilities have, and maintain, the competence (education, training, experience) to perform their roles — so that plans are executed by capable people, not just assigned to names.

## Framework mapping

- ISO 22301: 7.2
- SOC 2: CC1.4

## Template

### Control Objective

Ensure personnel with business continuity responsibilities have, and maintain, the competence (education, training, experience) to perform their roles — so that plans are executed by capable people, not just assigned to names.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Business Continuity Manager (Business Continuity Policy). The HR Manager keeps the competence records. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Line Managers; HR Manager (training and competence records); Document Owners of the continuity plans |
| Nature | Preventive (competence requirements, training) and detective (competence evaluation); manual |
| Trigger / frequency | At role assignment; competence reviewed at a defined interval and after role changes, exercise findings, and significant BCMS change |
| Coverage | All roles in the BCMS: response and recovery team members, Document Owners of the continuity plans, coordinators, and decision-makers with continuity authority |
| Required mechanism | Documented competence requirements per role, records of education/training/experience, gap analysis, training and mentoring actions, evaluation of action effectiveness |
| Key dependencies | [Business Continuity Policy](business-continuity-policy.md), [Awareness Management Policy](awareness-management-policy.md), [Business Continuity Exercise Programme](business-continuity-exercise-programme.md) (competence demonstrated in exercises), [Evidence of Competence](evidence-of-competence.md) records, HR records |

### Control Operation

1. Define competence requirements for each business continuity role (knowledge, skills, training, experience).
2. Maintain records of each role-holder's education, training, and experience against their role's requirements.
3. Perform gap analysis between required and actual competence; where gaps exist, take action (training, mentoring, reassignment) and record it.
4. Evaluate the effectiveness of competence actions — not just that training occurred, but that capability resulted, evidenced where possible through exercise performance.
5. Maintain deputies/successors for critical continuity roles so capability is not single-threaded.
6. Re-assess competence after role changes, exercise findings indicating capability gaps, and significant BCMS changes.
7. Report competence coverage and critical gaps to the Business Continuity Manager and management review.

### Evidence

- Documented competence requirements per BC role.
- Competence records (education, training, experience) in [Evidence of Competence](evidence-of-competence.md).
- Gap analyses and the actions taken to close them.
- Effectiveness evaluations of training/mentoring, including exercise-based evidence.
- Deputy/succession coverage for critical roles.
- Competence reporting to management review.

### Test Procedure

1. Verify competence requirements are documented for the sampled BC roles.
2. Compare sampled role-holders' actual qualifications against requirements; identify undocumented gaps.
3. For identified gaps, trace the action taken and its effectiveness evaluation.
4. Cross-check exercise performance records against claimed competence for sampled roles.
5. Verify critical roles have identified, competent deputies.
6. Confirm competence status and gaps reached management review.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All roles in the BCMS: response and recovery team members, Document Owners of the continuity plans, coordinators, and decision-makers with continuity authority |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At role assignment; competence reviewed at a defined interval and after role changes, exercise findings, and significant BCMS change) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Every sampled BC role has documented competence requirements.
- Sampled role-holders meet requirements, or gaps have owned, evaluated remediation.
- Competence-action effectiveness is evaluated, not just attendance recorded.
- Critical roles have competent deputies.
- Competence coverage and gaps are visible to management review.

### Exceptions and Remediation

A newly assigned role-holder not yet fully trained requires a documented development plan with a completion date and interim cover by a competent deputy. A critical continuity role with no competent holder or deputy is never an acceptable standing state — close it through training, hiring, or reassignment within a defined service level. Exercise-demonstrated competence failures shall trigger targeted retraining and re-evaluation before the role is relied upon in the next exercise or activation.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
