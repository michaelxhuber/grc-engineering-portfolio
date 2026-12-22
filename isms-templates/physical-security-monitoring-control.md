# Physical Security Monitoring Control

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-016E71B7

Continuously monitor premises to detect unauthorized physical access and suspicious behaviour through surveillance and alarms, so that intrusions are detected, recorded, and responded to — and the evidence is available afterward.

## Framework mapping

- ISO 27002: 7.4
- SOC 2: CC6.4, CC7.2

## Template

### Control Objective

Continuously monitor premises to detect unauthorized physical access and suspicious behaviour through surveillance and alarms, so that intrusions are detected, recorded, and responded to — and the evidence is available afterward.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Facilities Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Facilities Manager (video surveillance, alarms, and guarding); monitoring service provider where used |
| Nature | Detective (surveillance, alarms) with corrective response; hybrid |
| Trigger / frequency | Continuous monitoring; alarm response on activation; system test/maintenance on a defined schedule; footage retention per policy and law |
| Coverage | External doors, accessible windows, perimeters, and sensitive internal areas (server rooms, data centers, secure areas) of in-scope facilities |
| Required mechanism | Surveillance (CCTV) and intrusion detection (motion, contact, glass-break) covering critical points, monitored alarms with defined response, tamper/health monitoring, retained footage, lawful operation |
| Key dependencies | [Physical Security Policy](physical-security-policy.md), [Physical Entry Security Control](physical-entry-security-control.md), [Secure Area Access and Activity Control](secure-area-access-and-activity-control.md), [Physical Monitoring System Logs](physical-monitoring-system-logs.md), legal/privacy requirements (e.g., GDPR for CCTV) |

### Control Operation

1. Provide surveillance and intrusion detection covering external entry points, accessible windows, perimeters, and sensitive internal areas per a coverage design.
2. Monitor alarms (staffed or by service provider) with a defined response procedure and response-time targets.
3. Monitor system health and tamper status; alert on camera/sensor failure or interference and remediate within service levels.
4. Retain footage and alarm records for the defined retention period; protect their integrity and restrict access.
5. Operate surveillance lawfully: signage, privacy/data-protection compliance, retention limits, and restricted, logged access to recordings.
6. Investigate alarms and suspicious behaviour; correlate with [Physical Entry Security Control](physical-entry-security-control.md) access logs; escalate confirmed intrusions as security incidents.
7. Test and maintain surveillance and alarm systems on a defined schedule; record results.

### Evidence

- Coverage design mapping cameras/sensors to critical points.
- Alarm activation and response records with timings.
- System health/tamper alerts and maintenance/test records.
- Footage retention configuration and access logs to recordings.
- Privacy compliance evidence (signage, DPIA/retention where required).
- Intrusion investigations and incident escalations.

### Test Procedure

1. Compare the coverage design against the facility layout; verify critical points (external doors, accessible windows, sensitive areas) are covered, and spot-check live camera/sensor function.
2. Trigger an authorised test alarm and verify detection, monitoring receipt, and response within target.
3. Review health/tamper alerts and maintenance/test records against schedule.
4. Verify footage retention meets policy and that access to recordings is restricted and logged.
5. Check privacy compliance (signage, retention limits, lawful access).
6. Sample alarm/suspicious-behaviour events and trace investigation and any incident escalation.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | External doors, accessible windows, perimeters, and sensitive internal areas (server rooms, data centers, secure areas) of in-scope facilities |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous monitoring; alarm response on activation; system test/maintenance on a defined schedule; footage retention per policy and law) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Surveillance and detection cover all critical points per design; sampled devices function.
- Test alarms are detected and responded to within target times.
- System health is monitored; failures were remediated within service levels.
- Footage is retained per policy with integrity and access controls; operation is lawful.
- Alarms and suspicious behaviour were investigated, with confirmed intrusions escalated as incidents.

### Exceptions and Remediation

A surveillance or detection gap (camera outage, area pending installation) requires a documented exception with compensating measures (guard patrol, temporary sensors), owner, approval, and a remediation date. Disabling monitoring of a sensitive area without compensating coverage, or retaining footage in breach of privacy law, are never acceptable. Detected intrusion shall trigger the incident process including assessment of what was accessed; repeated false alarms or blind spots shall drive design or configuration correction.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
