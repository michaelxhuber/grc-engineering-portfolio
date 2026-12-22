# Business Continuity Strategy Review

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-6D9EBAF8

Ensure business continuity strategies and solutions remain adequate to continue and recover prioritized activities within their required timeframes and at agreed capacity — validated against current BIA and risk assessment outputs and the organization's risk appetite.

## Framework mapping

- ISO 22301: 8.3, 8.3.1, 8.3.2, 8.3.3, 8.3.4
- SOC 2: CC9.1, A1.2

## Template

### Control Objective

Ensure business continuity strategies and solutions remain adequate to continue and recover prioritized activities within their required timeframes and at agreed capacity — validated against current BIA and risk assessment outputs and the organization's risk appetite.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Business Continuity Manager. Top Management endorses strategy decisions |
| Operator | BC coordinators, activity/process owners, resource owners (people, ICT, facilities, suppliers) |
| Nature | Detective (adequacy review) and corrective (strategy adjustment); manual, cyclical |
| Trigger / frequency | At planned review (at least annually); after BIA or risk-assessment revision, exercise or incident findings, and significant change to activities, resources, or suppliers |
| Coverage | Strategies and solutions for all prioritized activities: protection (reduce likelihood), stabilization/continuity, and recovery — across people, information, ICT, facilities, equipment, and suppliers |
| Required mechanism | Strategy register linked to BIA priorities and timeframes, options analysis (before/during/after disruption), resource-requirement validation, cost/benefit against risk appetite, gap remediation |
| Key dependencies | [Business Impact Analysis (BIA)](business-impact-analysis-bia.md), [Risk Management Policy](risk-management-policy.md) / risk assessment, [ICT Continuity Readiness Control](ict-continuity-readiness-control.md), [Redundancy for Information Processing Facilities](redundancy-for-information-processing-facilities.md), [Supplier Management Policy](supplier-management-policy.md), [Business Continuity Exercise Programme](business-continuity-exercise-programme.md) |

### Control Operation

1. Maintain a strategy register linking each prioritized activity to its continuity and recovery strategy, required timeframe (RTO), and agreed minimum capacity.
2. Review strategies against current BIA and risk-assessment outputs; confirm they still meet recovery timeframes and capacity for each prioritized activity.
3. Ensure strategies address the full disruption lifecycle: measures to reduce likelihood, to stabilize/continue during disruption, and to recover afterward.
4. Validate that required resources (people and competence, information, ICT, infrastructure, equipment, suppliers) are determined and actually available for each strategy.
5. Confirm selected strategies align with the organization's risk appetite and that cost/benefit was considered and approved at the appropriate level.
6. Identify gaps where strategies no longer meet requirements; raise risk-treatment actions with owners and dates.
7. Incorporate exercise and incident evidence on whether strategies actually worked, and revise accordingly.

### Evidence

- Strategy register linked to BIA priorities, RTOs, and capacity.
- Strategy review records comparing strategies to current BIA/RA outputs.
- Resource-requirement validation per strategy.
- Risk-appetite alignment and cost/benefit approval records.
- Gap register with risk-treatment actions and closure.
- Exercise/incident evidence feeding strategy revisions.

### Test Procedure

1. Reconcile prioritized activities from the current BIA against the strategy register; investigate activities without an adequate strategy.
2. Sample strategies and verify they meet the activity's RTO and minimum capacity and cover before/during/after measures.
3. Validate that resources named by sampled strategies are genuinely available (capacity reservations, supplier commitments, trained personnel).
4. Check risk-appetite alignment and that strategy selection was approved at the appropriate authority with cost/benefit basis.
5. Review the gap register and trace sampled gaps to owned, dated remediation.
6. Examine recent exercise/incident findings and verify strategy revisions where the strategy underperformed.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Strategies and solutions for all prioritized activities: protection (reduce likelihood), stabilization/continuity, and recovery — across people, information, ICT, facilities, equipment, and suppliers |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At planned review (at least annually); after BIA or risk-assessment revision, exercise or incident findings, and significant change to activities, resources, or suppliers) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Every prioritized activity has a current strategy meeting its RTO and capacity, covering the full disruption lifecycle.
- Resources required by sampled strategies are validated as available.
- Strategy choices align with risk appetite and carry appropriate-level approval.
- Gaps are owned with dated remediation.
- Exercise/incident evidence is reflected in strategy updates.

### Exceptions and Remediation

A strategy gap that cannot be closed immediately requires documented risk acceptance under [Risk Acceptance Criteria](risk-acceptance-criteria.md), by the authority for the assessed risk level, an interim workaround, and a funded remediation date. A strategy that demonstrably cannot meet a prioritized activity's RTO is never acceptable as a silent residual — either invest to close the gap, formally lower the activity's priority through the BIA, or accept the risk explicitly under [Risk Acceptance Criteria](risk-acceptance-criteria.md). Exercise-proven strategy failures shall be remediated and re-validated before the next exercise cycle.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
