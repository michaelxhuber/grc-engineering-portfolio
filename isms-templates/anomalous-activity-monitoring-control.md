# Anomalous Activity Monitoring Control

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-2163ADB2

Detect anomalous behaviour across networks, systems, applications, and identities early enough to assess and respond before material harm, in line with business, information security, legal, and regulatory requirements.

## Framework mapping

- ISO 27002: 8.16
- NIS2: Article 21(2)(b)
- PCI DSS: 10.4.1, 11.5.1
- SOC 2: CC7.2

## Template

### Control Objective

Detect anomalous behaviour across networks, systems, applications, and identities early enough to assess and respond before material harm, in line with business, information security, legal, and regulatory requirements.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | SOC Lead. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | SOC team, coordinated by the SOC Lead (detection rules, monitoring, and triage); IT Operations Manager (platform and network log sources) |
| Nature | Detective; automated collection and alerting with human triage (hybrid) |
| Trigger / frequency | Continuous monitoring; alert triage within severity-based service levels; baseline, rule, and coverage review at a documented risk-based frequency |
| Coverage | In-scope networks, endpoints, servers, cloud services, applications, identities, and security tooling as defined by the [Logging and Monitoring Policy](logging-and-monitoring-policy.md) |
| Required mechanism | Documented normal-behaviour baselines, detection rules and analytics over collected telemetry, severity-routed alerting, attributable triage, and escalation into incident response |
| Key dependencies | [Logging Management](logging-management.md) telemetry, asset inventory, [Clock Synchronization Control](clock-synchronization-control.md), threat intelligence, SIEM/IDS/EDR platforms, and [Incident Management Policy](incident-management-policy.md) |

### Control Operation

1. Derive the monitoring scope from the asset inventory and information classification; record exclusions as documented exceptions with risk acceptance.
2. Establish and maintain baselines of normal behaviour (traffic patterns, access times and locations, privileged activity, resource consumption) and revalidate them after material system or business change.
3. Operate detection rules and analytics for deviations, including unauthorised access attempts, unusual privileged or service-account use, traffic to or from unexpected destinations, data-exfiltration patterns, malware behaviour, and abnormal resource use.
4. Route alerts by severity to the SOC team with defined triage and response service levels.
5. Tune, suppress, or retire rules only through controlled, attributable change with documented rationale.
6. Escalate confirmed suspicious events as security events in accordance with the [Incident Management Policy](incident-management-policy.md).
7. Record triage decisions, false-positive determinations, and detection changes attributably.
8. Review detection coverage against current threat intelligence, incident findings, and missed detections; feed gaps back into rules and baselines.

### Evidence

- Monitoring coverage matrix reconciled to the asset inventory, including approved exclusions.
- Baseline documentation and revalidation history.
- Detection rule set with tuning, suppression, and approval records.
- Alert records with severity, triage decision, decision-maker, and timestamps.
- Escalations into incident response and post-incident detection improvements.
- Coverage and alert-quality metrics (alert volume, false-positive rate, time-to-triage, detection misses).

### Test Procedure

1. Reconcile the monitored population against the in-scope asset inventory and investigate unexplained gaps.
2. Inspect baselines and high-value detection rules for currency, ownership, and review dates.
3. Sample alerts across severities and periods; trace each to an attributable triage decision, escalation where required, and timeliness against service levels.
4. Reperform or simulate selected detections (test events or authorised exercise telemetry) and verify the alert fires and routes correctly.
5. Review tuning and suppression changes for authorisation, rationale, and impact on required coverage.
6. Compare incidents discovered outside monitoring against the rule set to identify detection misses and verify resulting improvements.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | In-scope networks, endpoints, servers, cloud services, applications, identities, and security tooling as defined by the [Logging and Monitoring Policy](logging-and-monitoring-policy.md) |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous monitoring; alert triage within severity-based service levels; baseline, rule, and coverage review at a documented risk-based frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Monitoring coverage matches the approved scope; every exclusion is a documented, time-limited exception.
- Sampled deviations from baseline generate alerts that receive attributable triage within service levels.
- Simulated detections fire and route correctly.
- Tuning and suppression are controlled and documented and do not silently disable required detection.
- Detection misses are analysed and produce verified coverage, baseline, or rule improvements.

### Exceptions and Remediation

Systems that cannot be monitored require a documented exception with compensating controls (enhanced local logging, restricted exposure, increased review), a named owner, approval, and expiry. Collection outages, rule failures, or degraded coverage shall be treated as control failures: restore within service levels, assess missed-detection impact for the outage window, and escalate material or recurring gaps to the SOC Lead and the CISO.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
