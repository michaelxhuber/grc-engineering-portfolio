# Response Team Structure Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-320314BC

Ensure a defined, competent, and resourced team structure exists to respond to disruptions — with identified teams, roles, alternates, and procedures — so that when a disruption hits, who does what is already settled.

## Framework mapping

- ISO 22301: 8.4.2, 8.4.2.1, 8.4.2.2, 8.4.2.3, 8.4.2.4
- SOC 2: CC1.3, CC7.4

## Template

### Control Objective

Ensure a defined, competent, and resourced team structure exists to respond to disruptions — with identified teams, roles, alternates, and procedures — so that when a disruption hits, who does what is already settled.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Business Continuity Manager. The Incident Manager maintains the security incident response team. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Response team leads and members; HR Manager (competence records); Business Continuity Manager (team structure and alternates) |
| Nature | Preventive (defined, trained structure) and detective (readiness verification via exercise); manual |
| Trigger / frequency | Structure maintained continuously; reviewed on organizational change; readiness verified through the exercise programme |
| Coverage | Incident and disruption response teams across the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) and [Incident Management Policy](incident-management-policy.md) families |
| Required mechanism | Documented team structure with roles, responsibilities, and alternates; response procedures (activation, operation, coordination, communication); competence and training; contact information |
| Key dependencies | [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md), [Incident Management Policy](incident-management-policy.md), [Competence Management](competence-management.md), [Warning and Communication Procedures](warning-and-communication-procedures.md), [Communication Procedure and Plan](communication-procedure-and-plan.md), [Organizational Chart](organizational-chart.md) |

### Control Operation

1. Define response team(s) with identified members, clear roles and responsibilities, and named alternates for every key role (no single points of failure).
2. Document response procedures covering activation, operation, coordination across teams, and communication (8.4.2.4).
3. Ensure team members and alternates are competent for their roles via [Competence Management](competence-management.md); maintain training records.
4. Maintain current contact and activation information for team members and the parties they coordinate with.
5. Define authority and decision-making within the structure (who can activate, escalate, stand down).
6. Verify readiness through the [Business Continuity Exercise Programme](business-continuity-exercise-programme.md); exercises test the structure, not just the plan.
7. Review and update the structure on organizational change, personnel movement, exercise findings, and after real activations.

### Evidence

- Documented team structure with roles, responsibilities, and alternates.
- Response procedures (activation, operation, coordination, communication).
- Training records and competence assessments for team members/alternates.
- Current contact/activation information.
- Exercise and real-activation records exercising the structure.

### Test Procedure

1. Verify the team structure identifies all teams, members, and alternates for key roles.
2. Compare documented roles/responsibilities against the 8.4.2 requirements and confirm procedures cover activation, operation, coordination, and communication.
3. Verify team members and alternates have required training and competence.
4. Confirm contact/activation information is current.
5. Review exercise and real-activation records to confirm the structure functioned and findings were actioned.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Incident and disruption response teams across the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) and [Incident Management Policy](incident-management-policy.md) families |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Structure maintained continuously; reviewed on organizational change; readiness verified through the exercise programme) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- All response teams and alternates are identified; no key role lacks an alternate.
- Roles, responsibilities, and procedures meet the 8.4.2 requirements.
- Members and alternates are trained and competent.
- Contact/activation data is current.
- Exercises/activations demonstrate the structure works, with findings actioned.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Exercise programme | Crisis exercise records | At least one crisis exercise per year covering activation, communication and stand-down |
| Activation timeliness | Activation and notification timestamps from exercises and real events | Crisis team notified within 60 minutes in at least 95% of activations |
| Post-crisis actions | Action tracker review | At least 90% of post-crisis actions closed within 60 days; none reopened without a documented cause |

**Measured:** Annually, and after every activation. **Evaluated by:** Business Continuity Manager, reported to Top Management.

Thresholds implement the monitoring requirement of [Crisis Management Policy](crisis-management-policy.md).

### Exceptions and Remediation

A temporary gap (a key role or alternate vacated) requires interim coverage assignment and a backfill plan within a defined period — leaving a key response role with no competent holder or alternate is never an acceptable standing state. Exercise- or activation-revealed structural weaknesses (unclear authority, missing coordination) shall be remediated before the next cycle. Stale contact/activation data is a readiness failure requiring prompt correction.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
