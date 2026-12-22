# Business Continuity Exercise Programme

- Type: control
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-753A8C24

Validate through regular, scenario-based exercising that the organization's business continuity strategies, plans, and teams actually work under realistic conditions — building competence and confidence and surfacing gaps before a real disruption does.

## Framework mapping

- ISO 22301: 8.5
- SOC 2: A1.3

## Template

### Control Objective

Validate through regular, scenario-based exercising that the organization's business continuity strategies, plans, and teams actually work under realistic conditions — building competence and confidence and surfacing gaps before a real disruption does.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Business Continuity Manager |
| Operator | BC coordinators, Document Owners of the continuity plans, response teams; facilitators independent of the team being exercised where feasible |
| Nature | Detective (validates capability) and corrective (drives improvement); manual, scenario-driven |
| Trigger / frequency | Per the approved multi-year exercise schedule; additionally after material organizational, system, or strategy changes; every critical plan exercised at least annually |
| Coverage | All plans of the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) family, response team structures, warning and communication procedures, ICT recovery, and key supplier dependencies |
| Required mechanism | Approved exercise programme with escalating exercise types (walkthrough → tabletop → simulation → full failover), defined aims and success criteria per exercise, formal debrief and report, tracked corrective actions |
| Key dependencies | [Business Continuity Policy](business-continuity-policy.md), current BIA results ([Business Impact Analysis (BIA)](business-impact-analysis-bia.md)), [Response Team Structure Management](response-team-structure-management.md), [Warning and Communication Procedures](warning-and-communication-procedures.md), [ICT Continuity Readiness Control](ict-continuity-readiness-control.md) |

### Control Operation

1. Maintain a multi-year exercise programme that escalates realism over time and covers every critical plan, team, and dependency on a defined cycle.
2. Define each exercise in advance: scenario, scope, aims, objectives, participants, success criteria, and safety/abort conditions for live tests.
3. Use scenarios consistent with the current risk assessment and BIA (e.g., site loss, ICT outage, supplier failure, personnel unavailability, cyber disruption).
4. Conduct the exercise with attendance recorded; facilitators observe performance against the plan and the defined criteria.
5. Hold a structured debrief; produce a formal post-exercise report with outcomes, gaps, recommendations, and assigned corrective actions with due dates.
6. Track corrective actions to closure; update plans, strategies, and training based on findings ([Business Continuity Plan Documentation and Maintenance](business-continuity-plan-documentation-and-maintenance.md)).
7. Re-exercise material failures after remediation rather than waiting for the next cycle.
8. Report exercise results and overdue actions to management review.

### Evidence

- Approved exercise programme and schedule with coverage mapping to plans and teams.
- Pre-exercise definitions (scenario, aims, criteria) and attendance records.
- Post-exercise reports in [Business Continuity Plan (BCP) Test Records](business-continuity-plan-bcp-test-records.md) with outcomes and actions.
- Corrective-action tracking with closure evidence and plan updates.
- Re-exercise records for previously failed objectives.
- Management reporting of programme status.

### Test Procedure

1. Verify the programme covers all critical plans and teams within the defined cycle and reflects organizational changes.
2. Sample completed exercises: confirm pre-defined aims and criteria, appropriate scenario, attendance, and a formal report.
3. Assess whether sampled exercise objectives genuinely test the strategy (realism, scope) rather than rehearse a foregone conclusion.
4. Trace sampled findings to corrective actions, closure evidence, and resulting plan or strategy updates.
5. Verify failed objectives were re-exercised after remediation.
6. Check the schedule was met; investigate cancelled or deferred exercises and their approval.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All plans of the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) family, response team structures, warning and communication procedures, ICT recovery, and key supplier dependencies |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Per the approved multi-year exercise schedule; additionally after material organizational, system, or strategy changes; every critical plan exercised at least annually) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Every critical plan and team was exercised within its cycle; deferrals are approved, documented exceptions.
- Sampled exercises have defined objectives, realistic scenarios, and formal reports.
- Corrective actions from sampled exercises are tracked and closed on time, with plan updates where required.
- Material failed objectives show successful re-exercise after remediation.
- Exercise results reach management review, including overdue actions.

### Exceptions and Remediation

Deferring an exercise (operational freeze, resource conflict) requires documented approval by the Business Continuity Manager, a new date within a defined maximum deferral, and shall not cause a critical plan to exceed its maximum exercise interval. Repeated deferral of the same plan's exercise, or a live exercise abort, shall be escalated to Top Management. An exercise that demonstrates a strategy cannot meet its recovery objectives shall trigger a strategy review ([Business Continuity Strategy Review](business-continuity-strategy-review.md)), not merely a plan edit.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
