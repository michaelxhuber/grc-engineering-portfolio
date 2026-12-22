# Security Event Reporting Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-780A39FD

Ensure personnel report observed or suspected information security events promptly through known channels — so that potential incidents reach the response process quickly, when early action matters most.

## Framework mapping

- ISO 27002: 6.8
- NIS2: Article 21(2)(b)
- SOC 2: CC2.2, CC7.3

## Template

### Control Objective

Ensure personnel report observed or suspected information security events promptly through known channels — so that potential incidents reach the response process quickly, when early action matters most.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Incident Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | All staff (reporters); SOC team, coordinated by the SOC Lead, and the service desk (intake) |
| Nature | Detective (event intake) and preventive (early reporting reduces impact); hybrid |
| Trigger / frequency | On any observed or suspected security event; channel availability continuous; awareness reinforced periodically |
| Coverage | All employees, contractors, and relevant third parties, for any suspected information security event in the ISMS scope |
| Required mechanism | Accessible, known reporting channels; defined timeframe and minimal-friction reporting; non-punitive culture for good-faith reporting; routing into incident management; acknowledgment to reporters |
| Key dependencies | [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md), [Incident Management Control](incident-management-control.md) (downstream handling), [Awareness Management Policy](awareness-management-policy.md) (how/when to report), [Information Security Incident Reports](information-security-incident-reports.md) (record) |

### Control Operation

1. Provide accessible, well-known reporting channels (e.g., service desk, dedicated address/portal, phone) usable by all personnel and relevant third parties.
2. Define what constitutes a reportable event and the timeframe for reporting (promptly/without undue delay), keeping the act of reporting low-friction.
3. Foster a non-punitive culture for good-faith reporting (including near-misses and self-reported mistakes) so fear does not suppress reports.
4. Route reported events into incident management ([Incident Management Control](incident-management-control.md)) for assessment and decision; acknowledge receipt to the reporter.
5. Reinforce how and when to report through the [Awareness Management Policy](awareness-management-policy.md), including examples and channel reminders.
6. Record reported events ([Information Security Incident Reports](information-security-incident-reports.md)) and monitor reporting volume and timeliness as health indicators.
7. Provide feedback loops so reporters see that reports are acted upon (sustaining reporting behaviour).

### Evidence

- Documented, communicated reporting channels and timeframe.
- Reported-event records with timestamps ([Information Security Incident Reports](information-security-incident-reports.md)).
- Routing evidence from report to incident assessment.
- Awareness materials covering reporting.
- Reporting metrics (volume, timeliness, channel use).

### Test Procedure

1. Verify reporting channels exist, are communicated, and are accessible to all personnel.
2. Submit (authorised) a test report and verify intake, acknowledgment, and routing into incident management.
3. Sample reported events and confirm timely reporting and routing to assessment.
4. Review awareness materials for clear reporting guidance.
5. Assess reporting metrics for health (e.g., near-misses reported, not just major incidents) and a non-punitive posture.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All employees, contractors, and relevant third parties, for any suspected information security event in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On any observed or suspected security event; channel availability continuous; awareness reinforced periodically) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Reporting channels are known, accessible, and functional.
- A test report is received, acknowledged, and routed correctly.
- Sampled events were reported promptly and routed to assessment.
- Awareness materials clearly explain how and when to report.
- Reporting metrics indicate a healthy, non-punitive reporting culture.

### Exceptions and Remediation

No exception removes the obligation to provide a reporting channel and route events to assessment. A channel outage requires an immediate alternative so reporting is never blocked. Evidence that reporting is suppressed (punitive responses, unreachable channels, ignored reports) is a control failure requiring cultural and process correction — under-reporting is itself the risk this control exists to prevent. Late or non-reporting of a material event that a reporter was aware of is handled via [Disciplinary Process Control](disciplinary-process-control.md) only where the failure was wilful, not for good-faith mistakes.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
