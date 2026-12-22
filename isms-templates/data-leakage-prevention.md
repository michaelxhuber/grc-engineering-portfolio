# Data Leakage Prevention

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-46A0D9FF

Detect and prevent unauthorized disclosure or exfiltration of sensitive information across endpoints, network, email, and cloud channels — so sensitive data does not leave the organization through unauthorized paths, whether by malice or mistake.

## Framework mapping

- ISO 27002: 8.12
- SOC 2: CC6.7, C1.1

## Template

### Control Objective

Detect and prevent unauthorized disclosure or exfiltration of sensitive information across endpoints, network, email, and cloud channels — so sensitive data does not leave the organization through unauthorized paths, whether by malice or mistake.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | SOC Lead. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | SOC team, coordinated by the SOC Lead (DLP rules and alert triage); IT Operations Manager (endpoint, email, and gateway enforcement points) |
| Nature | Preventive (blocking) and detective (monitoring, alerting); automated with human triage |
| Trigger / frequency | Continuous DLP enforcement and monitoring; policy and coverage review at a defined frequency |
| Coverage | Egress channels for sensitive information: endpoints (copy/USB/print), email, web/cloud uploads, and (by reference) backups, scaled to data classification |
| Required mechanism | Sensitive-data identification (classification/patterns), DLP policies across channels, blocking or alerting per policy, incident routing, tuning |
| Key dependencies | [Hardening Policy](hardening-policy.md) and [Access Management Policy](access-management-policy.md) (governing), [Information Classification and Labelling Control](information-classification-and-labelling-control.md) (what is sensitive), [Web Filtering Control](web-filtering-control.md), [Anomalous Activity Monitoring Control](anomalous-activity-monitoring-control.md), [Incident Management Policy](incident-management-policy.md) |

### Control Operation

1. Identify sensitive data to protect using classification labels and content patterns (e.g., PII, secrets, regulated data).
2. Deploy DLP across the relevant egress channels — endpoint (copy/paste, USB, print), email, and web/cloud upload — scaled to classification.
3. Configure DLP policies to block, quarantine, or alert per data sensitivity and channel risk; restrict high-risk actions (mass export, upload to unsanctioned services).
4. Route DLP alerts to the SOC team for triage; confirmed exfiltration is handled per the [Incident Management Policy](incident-management-policy.md).
5. Protect sensitive data in backups (encryption, access control) consistent with the [Backup Policy](backup-policy.md).
6. Tune policies to balance protection and false positives; changes are controlled and recorded.
7. Reinforce user awareness of data-handling obligations; review DLP coverage and policy at a defined frequency.

### Evidence

- DLP coverage map across channels and the sensitive-data definitions used.
- DLP policy configuration (block/quarantine/alert) and change history.
- Alert records with triage and incident escalation.
- Backup protection evidence for sensitive data.
- Coverage/policy review records.

### Test Procedure

1. Verify DLP coverage across endpoint, email, and web/cloud channels for sensitive data.
2. Trigger (authorised) test exfiltration attempts of representative sensitive data per channel; verify block/alert per policy.
3. Sample real DLP alerts and trace triage and any incident escalation.
4. Confirm sensitive data in backups is encrypted and access-controlled.
5. Review tuning changes for control and the last coverage/policy review.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Egress channels for sensitive information: endpoints (copy/USB/print), email, web/cloud uploads, and (by reference) backups, scaled to data classification |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous DLP enforcement and monitoring; policy and coverage review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- DLP covers the relevant egress channels for sensitive data.
- Test exfiltration attempts are blocked or alerted per policy in each channel.
- Real alerts receive attributable triage; confirmed exfiltration is handled as an incident.
- Sensitive backups are protected.
- Coverage and policy are reviewed on cycle.

### Exceptions and Remediation

A legitimate bulk export or transfer (e.g., an authorized data-sharing agreement) requires a documented, time-limited DLP exception with approval, scope, and monitoring. Disabling DLP on a channel handling sensitive data without compensating controls is never acceptable. Confirmed data exfiltration shall trigger the incident process including exposure and regulatory-notification assessment; high false-positive rates that drive users to circumvent controls shall be tuned, not ignored.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
