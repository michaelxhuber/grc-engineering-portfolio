# BCMS Awareness Training

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-8A284C54

Ensure personnel are aware of the business continuity policy, their role in it, and the consequences of not conforming — so that when a disruption occurs, people know what is expected of them.

## Framework mapping

- ISO 22301: 7.3
- SOC 2: CC1.4, CC2.2

## Template

### Control Objective

Ensure personnel are aware of the business continuity policy, their role in it, and the consequences of not conforming — so that when a disruption occurs, people know what is expected of them.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Business Continuity Manager (Business Continuity Policy). The HR Manager keeps the training records. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Business Continuity Manager (content and BC coordinators); HR Manager (training delivery and records); Line Managers |
| Nature | Preventive (awareness reduces response failure); manual with tooling support |
| Trigger / frequency | At onboarding and on role change; refresher at a defined frequency; reinforced after exercises and incidents |
| Coverage | All employees and relevant contractors, with role-specific depth for response-team members |
| Required mechanism | BC awareness training and communication, role-specific content for responders, acknowledgment, and effectiveness checks |
| Key dependencies | [Business Continuity Policy](business-continuity-policy.md), [Awareness Management Policy](awareness-management-policy.md), [Competence Management](competence-management.md) (responder competence vs. general awareness), [Business Continuity Exercise Programme](business-continuity-exercise-programme.md) |

### Control Operation

1. Provide business continuity awareness covering the BC policy, the importance of continuity, individual roles before/during/after disruption, and the consequences of non-conformance.
2. Deliver awareness at onboarding and on role change, with refreshers at a defined frequency.
3. Provide role-specific content for response-team members beyond general awareness (handing deeper capability to [Competence Management](competence-management.md)).
4. Communicate BC information regularly through multiple channels (not a one-off).
5. Capture acknowledgment of the BC policy and roles where required.
6. Check understanding (assessments/quizzes or exercise participation) and address gaps.
7. Reinforce awareness after exercises and real incidents using lessons learned.

### Evidence

- BC awareness materials and delivery records (attendance/completion).
- Communications about BC policy and roles.
- Acknowledgments and understanding-check results.
- Refresher cadence records.
- Reinforcement tied to exercise/incident lessons.

### Test Procedure

1. Verify BC awareness content covers policy, roles before/during/after disruption, and consequences of non-conformance.
2. Sample personnel (including recent joiners) and confirm completion and acknowledgment.
3. Confirm responders received role-specific content beyond general awareness.
4. Review understanding-check results and gap follow-up.
5. Confirm refreshers occurred on cadence and reinforcement followed exercises/incidents.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All employees and relevant contractors, with role-specific depth for response-team members |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At onboarding and on role change; refresher at a defined frequency; reinforced after exercises and incidents) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Awareness content covers the required topics including non-conformance consequences.
- Sampled personnel completed awareness and acknowledged where required.
- Responders received role-specific awareness.
- Understanding checks show adequate comprehension; gaps were addressed.
- Refreshers and reinforcement occurred on cadence.

### Exceptions and Remediation

A new joiner not yet trained requires completion within a defined onboarding window; an incomplete-training population is a documented gap with a remediation date — leaving response-relevant staff unaware of their continuity roles is the failure this control prevents. Low comprehension or completion shall drive targeted re-delivery. Awareness alone is not competence: where exercises reveal responders cannot perform, route to [Competence Management](competence-management.md), not just more awareness.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
