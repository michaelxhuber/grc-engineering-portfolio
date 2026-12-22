# BCMS Effectiveness and Maintenance

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-D45CEF73

Ensure the Business Continuity Management System as a whole operates, is governed, monitored, audited, and continually improved — the management-system "spine" that holds context, leadership, planning, support, performance evaluation, and improvement together so the BCMS stays effective over time.

## Framework mapping

- ISO 22301: 4.1, 4.2, 4.2.1, 4.2.2, 4.3, 4.3.2, 4.4, 5.1, 5.2, 5.2.1, 5.2.2, 5.3, 6.1, 6.1.1, 6.1.2, 6.2, 6.2.1, 6.2.2, 6.3, 7.1, 7.4, 7.5, 7.5.1, 7.5.2, 7.5.3, 8.1, 8.2, 8.2.1, 9.1, 9.2, 9.2.1, 9.2.2, 9.3, 9.3.1, 9.3.2, 9.3.3, 10.1, 10.2
- SOC 2: CC4.1, CC9.1

## Template

### Control Objective

Ensure the Business Continuity Management System as a whole operates, is governed, monitored, audited, and continually improved — the management-system "spine" that holds context, leadership, planning, support, performance evaluation, and improvement together so the BCMS stays effective over time.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Business Continuity Manager (Business Continuity Policy). Top Management reviews the BCMS in the management review |
| Operator | Business Continuity Manager (BCMS operation); Internal ISMS Auditor (independent audit); Top Management (management review in the ISMS Steering Committee) |
| Nature | Detective (audit, monitoring) and corrective (management review, improvement); manual governance process |
| Trigger / frequency | Continuous operation; internal audit at planned intervals; management review at least annually and on significant change; objectives and KPIs monitored on a defined cycle |
| Coverage | The full BCMS: context and interested parties, leadership and policy, planning and objectives, support, performance evaluation, and improvement (excludes the operational BIA/strategy/plan mechanics covered by their own controls) |
| Required mechanism | Defined BCMS scope and context, approved policy and roles, measurable objectives, performance monitoring and KPIs, internal audit programme, management review, nonconformity and corrective-action handling |
| Key dependencies | [Business Continuity Policy](business-continuity-policy.md), [Documents and Records Policy](documents-and-records-policy.md), [Competence Management](competence-management.md), [Communication Procedure and Plan](communication-procedure-and-plan.md), [Audit Programme](audit-programme.md), [Results of Management Reviews](results-of-management-reviews.md) |

### Control Operation

1. Maintain the BCMS context: interested parties and their requirements (including legal/regulatory), scope, and their review on change (clauses 4.1–4.4).
2. Sustain leadership: an approved, communicated business continuity policy, assigned roles and authorities, and demonstrable Top Management commitment (5.1–5.3).
3. Maintain planning: business continuity objectives that are measurable and monitored, risk-and-opportunity actions, and controlled planning of changes (6.1–6.3).
4. Provide support: resources, competence ([Competence Management](competence-management.md)), awareness, communication, and documented-information control (7.1–7.5).
5. Operate performance evaluation: monitor and measure BCMS performance and KPIs (9.1), run the internal audit programme (9.2), and conduct management review with defined inputs and outputs (9.3).
6. Drive improvement: manage nonconformities with correction and corrective action addressing root cause, and continual improvement (10.1–10.2).
7. Route audit findings, KPI trends, and review decisions into a tracked improvement backlog with owners and dates.

### Evidence

- Context and interested-party register; current BCMS scope.
- Approved BC policy, role assignments, and Top Management commitment records.
- Business continuity objectives with measurement and monitoring data.
- Internal audit programme, reports, and finding closure ([Audit Programme](audit-programme.md), [Audit Reports](audit-reports.md)).
- Management review records with inputs and outputs ([Results of Management Reviews](results-of-management-reviews.md)).
- Nonconformity and corrective-action records with root-cause analysis.

### Test Procedure

1. Verify the BCMS scope, context, and interested-party requirements are documented and were reviewed within the cycle.
2. Confirm the BC policy is approved, communicated, and roles/authorities assigned; sample staff for awareness of their responsibilities.
3. Inspect business continuity objectives for measurability and monitoring; review KPI data for the period.
4. Review the internal audit programme: independence, coverage of the BCMS, completion against schedule, and finding closure.
5. Inspect management review records for required inputs (audit results, KPIs, status of actions) and documented outputs (decisions, resources, improvements).
6. Sample nonconformities and verify correction, root-cause-based corrective action, and effectiveness check.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | The full BCMS: context and interested parties, leadership and policy, planning and objectives, support, performance evaluation, and improvement (excludes the operational BIA/strategy/plan mechanics covered by their own controls) |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous operation; internal audit at planned intervals; management review at least annually and on significant change; objectives and KPIs monitored on a defined cycle) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- BCMS scope, context, policy, and roles are current, approved, and communicated.
- Objectives are measurable and monitored; KPIs are produced and reviewed.
- Internal audit ran independently to schedule with findings closed.
- Management review occurred with required inputs and produced documented, actioned outputs.
- Nonconformities are corrected with root-cause-based action and verified effectiveness; an improvement backlog is owned and progressing.

### Exceptions and Remediation

A deferred internal audit requires documented approval from the Chief Information Security Officer (CISO) and a revised date in the same calendar year, as the [Internal Audit Procedure](internal-audit-procedure.md) states. A deferred management review requires documented Top Management approval and a revised date within the certification cycle. The BCMS shall not go a full cycle without an internal audit or a management review. Unaddressed nonconformities, objectives without measurement, or a management review without documented outputs are control failures that shall be remediated before the next audit and escalated to Top Management. Systemic or repeat findings shall trigger root-cause analysis at the management-system level, not just artefact-level fixes.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
