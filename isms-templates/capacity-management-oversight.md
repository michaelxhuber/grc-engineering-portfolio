# Capacity Management Oversight

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-DA838315

Ensure information processing capacity (compute, storage, network, and supporting human resources) is monitored, tuned, and projected to meet current and future demand — so capacity shortfalls do not cause availability incidents or insecure workarounds.

## Framework mapping

- ISO 27002: 8.6
- SOC 2: A1.1

## Template

### Control Objective

Ensure information processing capacity (compute, storage, network, and supporting human resources) is monitored, tuned, and projected to meet current and future demand — so capacity shortfalls do not cause availability incidents or insecure workarounds.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager (Process Owner of the [Capacity Management Procedure](capacity-management-procedure.md)). The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (capacity and performance monitoring); System Owners (capacity requirements and thresholds) |
| Nature | Detective (monitoring) and preventive (projection, provisioning); automated monitoring with managed planning |
| Trigger / frequency | Continuous utilization monitoring; capacity review and projection at a defined frequency; on significant demand change |
| Coverage | Compute, storage, network, key application capacity, and supporting resources (including cloud), scaled to criticality |
| Required mechanism | Utilization monitoring with thresholds, capacity plan with projections, tuning/optimization, provisioning ahead of demand, and management engagement on capacity decisions |
| Key dependencies | [Cloud Services Policy](cloud-services-policy.md) (governing), [Capacity Management Procedure](capacity-management-procedure.md), [Capacity Requirements](capacity-requirements.md) (record), monitoring platform, [ICT Continuity Readiness Control](ict-continuity-readiness-control.md) (capacity for recovery) |

### Control Operation

1. Monitor utilization of compute, storage, network, and key application capacity against defined thresholds; alert before exhaustion.
2. Maintain a capacity plan with demand projections informed by business growth, seasonality, and planned changes.
3. Tune and optimize to use existing capacity efficiently before adding resources.
4. Provision additional capacity (or scale cloud resources) ahead of projected demand, with lead times accounted for.
5. Engage management on capacity decisions, costs, and risks at a defined cadence.
6. Account for capacity needed for resilience and recovery ([ICT Continuity Readiness Control](ict-continuity-readiness-control.md)), not just steady-state.
7. Review projections against actuals to improve forecasting accuracy.

### Evidence

- Utilization monitoring data and threshold alerts.
- Capacity plan with projections ([Capacity Requirements](capacity-requirements.md)).
- Tuning/optimization records.
- Provisioning/scaling decisions and lead-time handling.
- Management engagement records on capacity.

### Test Procedure

1. Verify utilization monitoring with thresholds covers compute, storage, network, and key applications.
2. Review the capacity plan for current projections aligned to business demand.
3. Sample threshold alerts and trace to tuning or provisioning action before exhaustion.
4. Confirm management engagement on capacity at the defined cadence.
5. Compare prior projections to actuals to assess forecasting accuracy.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Compute, storage, network, key application capacity, and supporting resources (including cloud), scaled to criticality |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous utilization monitoring; capacity review and projection at a defined frequency; on significant demand change) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Utilization is monitored with pre-exhaustion alerting across the covered resources.
- A current capacity plan with realistic projections exists.
- Threshold breaches drove timely tuning or provisioning.
- Management is engaged on capacity decisions.
- Forecasting accuracy is reviewed and improving.

### Exceptions and Remediation

A capacity constraint pending procurement or budget requires documented risk acceptance with interim mitigation (tuning, load shedding, prioritization) and a remediation date — running a critical service near exhaustion without a plan is never acceptable, as it drives both outages and insecure workarounds. Capacity-driven availability incidents shall feed root-cause back into thresholds and projections; chronic under-forecasting shall improve the forecasting method.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
