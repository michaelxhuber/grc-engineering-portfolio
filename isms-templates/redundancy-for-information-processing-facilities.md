# Redundancy for Information Processing Facilities

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-8F332673

Ensure information processing facilities have redundancy sufficient to meet availability requirements — and that redundant components actually take over when needed, at the same security level as the primary systems.

## Framework mapping

- ISO 27002: 8.14
- NIS2: Article 21(2)(c)
- SOC 2: CC9.1, A1.2

## Template

### Control Objective

Ensure information processing facilities have redundancy sufficient to meet availability requirements — and that redundant components actually take over when needed, at the same security level as the primary systems.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager; Facilities Manager (data-centre facilities); System Owners of cloud services |
| Nature | Preventive (redundant architecture) and detective (failover testing, health monitoring); hybrid |
| Trigger / frequency | Architecture decisions at design and change; failover testing per the exercise cycle for critical components; continuous health monitoring of redundant pairs |
| Coverage | Critical processing facilities per the BIA: compute, storage, network paths, power and cooling (with [Utility Protection and Resilience](utility-protection-and-resilience.md)), data centers / availability zones, and load-balanced service tiers |
| Required mechanism | Availability requirements per service from the BIA, documented redundancy architecture (N+1 or better where required, geographic separation where justified), automated or proceduralized failover, equivalence of security configuration on redundant components |
| Key dependencies | [Business Impact Analysis (BIA)](business-impact-analysis-bia.md) availability targets, [ICT Continuity Readiness Control](ict-continuity-readiness-control.md) (recovery beyond redundancy), [Hardening Policy](hardening-policy.md) baselines on all nodes, capacity management, monitoring |

### Control Operation

1. Derive availability requirements per facility/service from the BIA and record the redundancy decision (level, pattern, geographic separation) against each.
2. Implement redundancy without single points of failure for components whose loss would breach the availability requirement; document residual SPOFs as accepted risks.
3. Keep redundant components at the same security baseline, patch level, and configuration of record as primaries; include them in vulnerability and configuration management.
4. Monitor the health and synchronization of redundant pairs (replication lag, standby readiness); alert on degraded redundancy.
5. Test failover per the exercise cycle — automated failover verified by controlled fault injection where safe, manual failover by procedure walkthrough or live exercise.
6. After any real failover, review effectiveness and restore full redundancy within the defined service level.
7. Reassess redundancy decisions on architecture change, capacity growth, or BIA revision.

### Evidence

- Redundancy register: service, availability target, pattern, residual SPOFs with risk acceptance.
- Architecture documentation showing redundant paths and separation.
- Configuration parity evidence between primary and redundant components.
- Health/synchronization monitoring and degraded-redundancy alerts with resolution.
- Failover test records with achieved switchover behaviour.
- Post-failover reviews and redundancy-restoration records.

### Test Procedure

1. Reconcile BIA-critical services against the redundancy register; investigate services without a documented decision.
2. Inspect architecture and configuration for a sample: verify the claimed redundancy exists and security configuration parity holds.
3. Review degraded-redundancy alerts from the period and trace restoration timeliness.
4. Witness or review failover tests for sampled critical components; verify behaviour and timing meet the availability requirement.
5. For real failovers in the period, inspect the post-event review and time-to-full-redundancy.
6. Probe for undocumented SPOFs on sampled critical paths (shared dependencies, single network paths, one-of utilities).

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Critical processing facilities per the BIA: compute, storage, network paths, power and cooling (with [Utility Protection and Resilience](utility-protection-and-resilience.md)), data centers / availability zones, and load-balanced service tiers |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Architecture decisions at design and change; failover testing per the exercise cycle for critical components; continuous health monitoring of redundant pairs) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Every BIA-critical service has a documented, implemented redundancy decision; residual SPOFs carry explicit risk acceptance.
- Redundant components match primary security baselines in every sampled case.
- Failover tests within the cycle succeeded or produced owned remediation; witnessed failover meets the availability target.
- Degraded redundancy was alerted and restored within service levels.
- No undocumented SPOF found on sampled critical paths.

### Exceptions and Remediation

Services where full redundancy is economically or technically unjustified require documented risk acceptance under [Risk Acceptance Criteria](risk-acceptance-criteria.md), an interim continuity workaround via [ICT Continuity Readiness Control](ict-continuity-readiness-control.md), and review at each BIA cycle. Running production on the redundant leg with the primary unrepaired beyond the service level, or letting redundant components drift from the security baseline, is not an acceptable standing state — both shall be remediated within defined service levels and material cases escalated to the IT Operations Manager.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
