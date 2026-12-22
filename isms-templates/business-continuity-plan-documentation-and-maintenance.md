# Business Continuity Plan Documentation and Maintenance

- Type: control
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-74DE2C8B

Ensure business continuity plans are documented to a usable standard, kept current, and maintained so response teams have clear, accessible, correct guidance to follow during a disruption — when there is no time to work it out.

## Framework mapping

- ISO 22301: 8.4.4, 8.4.4.1, 8.4.4.2, 8.4.4.3
- SOC 2: CC7.5, CC9.1

## Template

### Control Objective

Ensure business continuity plans are documented to a usable standard, kept current, and maintained so response teams have clear, accessible, correct guidance to follow during a disruption — when there is no time to work it out.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Business Continuity Manager |
| Operator | Document Owners of the continuity plans; response team leads |
| Nature | Preventive (documented, accessible plans) and corrective (maintenance from feedback); manual |
| Trigger / frequency | Plans reviewed at planned intervals (at least annually); updated after exercises, incidents, activations, and significant organizational or contact changes |
| Coverage | All business continuity plans in the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) family: response, recovery, and team-specific plans |
| Required mechanism | Standard plan content (purpose, scope, roles, activation criteria, response and recovery steps, resources, contacts, communication), version control, controlled accessible distribution including offline access, feedback-driven maintenance |
| Key dependencies | [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md), [Response Team Structure Management](response-team-structure-management.md), [Warning and Communication Procedures](warning-and-communication-procedures.md), [Documents and Records Policy](documents-and-records-policy.md), [Business Continuity Exercise Programme](business-continuity-exercise-programme.md) |

### Control Operation

1. Document each plan to the standard content set: purpose and scope, activation criteria and authority, roles and responsibilities, response and recovery procedures, required resources, internal and external contacts, and communication steps (per 8.4.4).
2. Assign each plan an owner responsible for its accuracy and maintenance.
3. Maintain version control and a defined review cycle; record reviewer, date, and changes.
4. Distribute plans to all who need them with controlled access, including an offline/out-of-band copy usable when primary systems are down.
5. Update plans after exercises, incidents, activations, and significant changes (structure, sites, systems, key personnel, contacts).
6. Verify response personnel know their roles and can access the current plan; confirm contact data currency on a defined cycle.
7. Capture feedback from drills and real activations and incorporate resulting improvements with traceability.

### Evidence

- Current plans meeting the standard content set, under version control.
- Document Owner assignments and review records (reviewer, date, changes).
- Distribution and access records, including offline copies.
- Contact-data currency checks.
- Activation/exercise feedback and the resulting plan updates.

### Test Procedure

1. Sample plans and verify they contain all required 8.4.4 elements and are executable by someone other than the author.
2. Confirm each sampled plan has an owner and was reviewed within its cycle, with change records.
3. Verify accessible distribution, including a usable offline copy, and that the version in hand matches the controlled master.
4. Check contact lists in sampled plans for currency against authoritative sources.
5. Trace feedback from a recent exercise or incident into specific plan updates.
6. Sample response personnel for awareness of their role and ability to reach the current plan.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All business continuity plans in the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) family: response, recovery, and team-specific plans |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Plans reviewed at planned intervals (at least annually); updated after exercises, incidents, activations, and significant organizational or contact changes) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled plans contain all required elements and are usable by non-authors.
- Every sampled plan is owned, version-controlled, and reviewed within its cycle.
- Plans are accessible including offline; in-use copies match the controlled master.
- Contact data is current within the defined cycle.
- Exercise/incident feedback is demonstrably incorporated.

### Exceptions and Remediation

A plan pending update during a major reorganization may carry a documented interim note identifying the affected sections, with a committed completion date; a critical plan shall not exceed its maximum review interval. Plans that are inaccessible during a disruption (only stored on systems that the disruption takes down) or that contain stale activation contacts are control failures requiring immediate remediation. Recurring inability to execute a plan in exercises shall escalate to the Business Continuity Manager and may trigger a [Business Continuity Strategy Review](business-continuity-strategy-review.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
