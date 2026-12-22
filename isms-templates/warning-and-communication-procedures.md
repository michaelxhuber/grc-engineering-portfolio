# Warning and Communication Procedures

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-8E9A96DF

Ensure communication and warning during a disruption is structured, timely, and accurate with internal and external interested parties — so a disruption is met with coordinated communication rather than confusion and silence.

## Framework mapping

- ISO 22301: 8.4.3, 8.4.3.1, 8.4.3.2
- SOC 2: CC2.2, CC2.3, CC7.4

## Template

### Control Objective

Ensure communication and warning during a disruption is structured, timely, and accurate with internal and external interested parties — so a disruption is met with coordinated communication rather than confusion and silence.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Business Continuity Manager |
| Operator | Response teams, Communications, and designated spokespersons |
| Nature | Preventive (prepared procedures, channels) and detective (exercise verification); manual |
| Trigger / frequency | On disruption activation; procedures maintained continuously; tested through the exercise programme |
| Coverage | Communication with employees, customers, suppliers, authorities, emergency responders, media, and other interested parties during disruptions |
| Required mechanism | Documented communication procedures (what, when, with whom, how), current contact information, means of communication including alternates, media response plan, two-way handling (receiving and responding), logging |
| Key dependencies | [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md), [Communication Procedure and Plan](communication-procedure-and-plan.md), [Response Team Structure Management](response-team-structure-management.md), [Incident Management Policy](incident-management-policy.md), [Authority Contact Control](authority-contact-control.md) (authority notification), [Business Continuity Exercise Programme](business-continuity-exercise-programme.md) |

### Control Operation

1. Maintain communication procedures specifying what is communicated, when, with whom, and how, for internal and external interested parties during disruptions.
2. Maintain current emergency contact information for employees and key stakeholders, with alternate communication means in case primary channels are down.
3. Provide for receiving, documenting, and responding to communications from interested parties, including national/regional risk advisory systems.
4. Maintain a media response plan and designated, trained spokespersons; ensure a consistent communication strategy.
5. Facilitate structured communication and coordination with emergency responders and across multiple responding organizations.
6. Alert interested parties potentially impacted by a disruption in a timely manner.
7. Log communications, decisions, and actions during disruptions; test the procedures through the exercise programme and act on after-action findings.

### Evidence

- Documented communication procedures (what/when/whom/how).
- Current emergency contact lists and alternate channel provisions.
- Media response plan and spokesperson designations/training.
- Communication logs from exercises and real disruptions.
- After-action reports and resulting procedure updates.

### Test Procedure

1. Verify communication procedures cover what, when, with whom, and how, including two-way handling.
2. Confirm emergency contact information is current and alternate channels are provided.
3. Verify a media response plan exists with designated, trained spokespersons.
4. Review logs from a recent exercise/disruption for structured, timely communication with internal and external parties (including responders).
5. Confirm procedures are exercised regularly and after-action findings actioned.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Communication with employees, customers, suppliers, authorities, emergency responders, media, and other interested parties during disruptions |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On disruption activation; procedures maintained continuously; tested through the exercise programme) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Procedures comprehensively cover disruption communication, including two-way handling.
- Contact information is current; alternate channels exist for primary-channel failure.
- A media response plan with trained spokespersons is in place.
- Exercise/disruption logs show timely, structured, coordinated communication.
- Procedures are tested regularly and improved from findings.

### Exceptions and Remediation

A communication channel unavailable during a disruption requires falling back to the documented alternate — having no alternate for a critical channel is a readiness gap to remediate. Authority notifications remain governed by [Authority Contact Control](authority-contact-control.md) timelines and are not discretionary. Ad-hoc, unauthorized external statements during a disruption (bypassing the media response plan) are a control failure; exercise-revealed communication weaknesses shall be remediated before the next cycle.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
