# Utility Protection and Resilience

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-890772E4

Protect information processing facilities from disruption caused by failure of supporting utilities — power, telecommunications, cooling, water — so that utility loss does not become information unavailability.

## Framework mapping

- ISO 27002: 7.11
- SOC 2: A1.2

## Template

### Control Objective

Protect information processing facilities from disruption caused by failure of supporting utilities — power, telecommunications, cooling, water — so that utility loss does not become information unavailability.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Facilities Manager (Physical Security Policy). The IT Operations Manager is consulted on IT load. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Facilities Manager; landlord/colocation provider where applicable |
| Nature | Preventive (resilient supply, maintenance) and detective (monitoring, inspection); hybrid |
| Trigger / frequency | Continuous monitoring; maintenance and inspection per manufacturer and defined schedule; failover testing of standby utilities at a documented frequency |
| Coverage | Power (mains, UPS, generators), cooling/HVAC, telecommunications feeds, water where used for cooling, and emergency systems (lighting, cut-offs) for in-scope facilities |
| Required mechanism | Utility equipment inventory, preventive maintenance to specification, condition and capacity monitoring, standby/redundant supply where availability requires, tested transfer, emergency provisions |
| Key dependencies | [Redundancy for Information Processing Facilities](redundancy-for-information-processing-facilities.md), [Physical Security Policy](physical-security-policy.md), BIA availability targets, supplier/landlord agreements, monitoring/alerting |

### Control Operation

1. Maintain an inventory of utility support equipment with capacity ratings, dependencies, and the facilities each serves.
2. Provide standby or redundant supply (UPS plus generator for power, redundant cooling, diverse telecom feeds) sized to the facility's availability requirement and runtime needs.
3. Maintain and inspect utility equipment to manufacturer specification on a defined schedule; keep consumables (fuel, batteries, coolant) within required levels.
4. Monitor utility condition, capacity, and environmental parameters; alert on out-of-range conditions and impending failures.
5. Test automatic transfer (mains-to-generator, UPS hold-up, cooling failover) on a documented schedule under representative load.
6. Maintain emergency provisions: emergency lighting, clearly located power/water cut-offs, and contact paths to utility providers.
7. Verify provider/landlord obligations for shared utilities contractually and review their resilience evidence.
8. Feed failures, near-misses, and capacity trends into maintenance, capacity planning, and continuity reviews.

### Evidence

- Utility equipment inventory with capacity and service mapping.
- Maintenance and inspection records against schedule and specification.
- Monitoring data, alerts, and resolution records.
- Transfer/failover test results under load.
- Consumable level records (fuel, battery health, coolant).
- Provider/landlord resilience evidence and agreements.

### Test Procedure

1. Reconcile critical facilities against the utility inventory and their availability requirements; identify utilities without standby where the requirement demands it.
2. Review maintenance and inspection records for a sample against schedule and manufacturer specification.
3. Inspect monitoring configuration and sample alerts traced to resolution.
4. Witness or review the latest transfer test (generator start and load assumption, UPS runtime, cooling failover); verify it met the required hold-up and capacity.
5. Verify consumable readiness (fuel contracts/levels, battery test results, coolant).
6. For shared/colocated facilities, inspect provider resilience attestations and contractual commitments.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Power (mains, UPS, generators), cooling/HVAC, telecommunications feeds, water where used for cooling, and emergency systems (lighting, cut-offs) for in-scope facilities |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous monitoring; maintenance and inspection per manufacturer and defined schedule; failover testing of standby utilities at a documented frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Critical facilities have standby/redundant utilities sized to their availability requirement, or a documented risk acceptance.
- Maintenance and inspection occurred on schedule for the sample, to specification.
- Transfer tests demonstrate successful switchover under representative load within required timings.
- Consumables and battery health meet required thresholds.
- Provider obligations for shared utilities are contractually anchored and evidenced.

### Exceptions and Remediation

Facilities where full utility redundancy is unjustified require documented risk acceptance under [Risk Acceptance Criteria](risk-acceptance-criteria.md) and a continuity workaround (e.g., relocation plan) via [ICT Continuity Readiness Control](ict-continuity-readiness-control.md). Deferred maintenance on utility equipment serving critical facilities, a failed transfer test, or depleted consumables are control failures: remediate within the service level for the facility's criticality, run an interim manual readiness check, and escalate material or unresolved cases to the Facilities Owner and Business Continuity Manager.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
