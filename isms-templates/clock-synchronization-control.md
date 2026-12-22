# Clock Synchronization Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-E328C310

Keep the clocks of all information processing systems synchronized to approved reference time sources so that logs, evidence, certificates, and transactions are accurately time-stamped and correlatable across systems — a precondition for incident investigation and log integrity.

## Framework mapping

- ISO 27002: 8.17
- PCI DSS: 10.6
- SOC 2: CC2.1, CC7.2

## Template

### Control Objective

Keep the clocks of all information processing systems synchronized to approved reference time sources so that logs, evidence, certificates, and transactions are accurately time-stamped and correlatable across systems — a precondition for incident investigation and log integrity.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager (IT Security Policy; Logging and Monitoring Policy). The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager |
| Nature | Preventive; automated synchronization with automated drift detection |
| Trigger / frequency | Continuous synchronization; drift monitoring continuous; configuration review at a documented risk-based frequency |
| Coverage | Servers, network devices, security appliances, hypervisors, endpoints, OT where applicable, and cloud workloads in the ISMS scope |
| Required mechanism | Defined organizational reference time and approved sources (e.g., redundant NTP/PTP), hierarchical distribution, restricted time-change rights, drift alerting |
| Key dependencies | [IT Security Policy](it-security-policy.md) time-source designation, network architecture, [Logging Management](logging-management.md) (correlated timestamps), monitoring platform |

### Control Operation

1. Designate the organizational reference time (time zone handling included) and at least two approved, reliable external or internal sources.
2. Distribute time hierarchically (internal time servers sync externally; systems sync internally); avoid systems syncing to arbitrary internet sources.
3. Enforce synchronization client configuration through build baselines and configuration management; cloud workloads use the approved provider time service.
4. Restrict the right to change system time or time configuration to authorised administrators and log such changes.
5. Monitor drift against the reference; alert when deviation exceeds the defined tolerance and correct promptly.
6. Review time architecture and tolerances after material network, platform, or provider changes.

### Evidence

- Documented reference time, approved sources, and tolerance thresholds.
- Baseline and configuration-management settings enforcing synchronization.
- Drift monitoring output and alerts with resolution records.
- Logs of authorised time-configuration changes.
- Periodic configuration review results.

### Test Procedure

1. Verify the documented time architecture (sources, hierarchy, tolerance) is current and approved.
2. Sample systems across platforms (server, network, endpoint, cloud, virtualized) and compare live synchronization configuration and current offset against the approved architecture.
3. Inspect drift alerts from the period and trace sampled alerts to timely correction.
4. Attempt (authorised) a time change without administrative rights on a sampled system; verify denial and logging.
5. Cross-check timestamps of one event recorded by multiple systems (e.g., an authentication traversing several components) for consistency within tolerance.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Servers, network devices, security appliances, hypervisors, endpoints, OT where applicable, and cloud workloads in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous synchronization; drift monitoring continuous; configuration review at a documented risk-based frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- All sampled systems synchronize to the approved hierarchy with offsets within tolerance.
- No system in the sample accepts unauthorised time changes; authorised changes are logged.
- Drift alerts are generated and resolved within service levels.
- Cross-system timestamps of the same event correlate within the defined tolerance.

### Exceptions and Remediation

Isolated or legacy systems unable to synchronize require a documented exception with the achievable accuracy, compensating measures for evidence correlation (e.g., recorded offset), owner, approval, and expiry. Unexplained or repeated drift on systems that produce security-relevant logs shall be treated as a potential integrity issue: investigate, correct, and assess the affected log window before relying on its evidence.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
