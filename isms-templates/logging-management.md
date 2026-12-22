# Logging Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-E38B68AB

Ensure activities, exceptions, faults, and security-relevant events are logged with sufficient detail, and that log integrity and confidentiality are protected — so that there is a reliable, tamper-resistant record to detect, investigate, and prove what happened.

## Framework mapping

- ISO 27002: 8.15
- NIS2: Article 21(2)(b)
- NIST CSF: PR.PS-04, DE.CM
- CIS Controls v8: 8
- PCI DSS: 10.1, 10.2
- GDPR: Article 32
- SOC 2: CC2.1, CC7.2

## Template

### Control Objective

Ensure activities, exceptions, faults, and security-relevant events are logged with sufficient detail, and that log integrity and confidentiality are protected — so that there is a reliable, tamper-resistant record to detect, investigate, and prove what happened.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager (Logging and Monitoring Policy: runs the central log platform). The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | System Owners (log generation); IT Operations Manager (central log platform); SOC Lead (log review) |
| Nature | Detective (event recording) and preventive (log protection); automated |
| Trigger / frequency | Continuous logging and centralization; log integrity/retention monitored continuously; coverage review at a defined frequency |
| Coverage | Servers, network devices, security tools, applications, databases, and cloud services in scope, logging required event types |
| Required mechanism | Defined logging requirements (event types and fields), centralized tamper-resistant log storage with access control, time synchronization, retention, and review |
| Key dependencies | [Logging and Monitoring Policy](logging-and-monitoring-policy.md), [Anomalous Activity Monitoring Control](anomalous-activity-monitoring-control.md) (uses the logs), [Clock Synchronization Control](clock-synchronization-control.md) (timestamps), [System Access Logs](system-access-logs.md) / [Configuration Logs](configuration-logs.md) (records), retention requirements |

### Control Operation

1. Define logging requirements specifying which events to log (authentication, access, privilege use, changes, errors/faults, security events) and the fields required (user/entity ID, activity, timestamp, source, outcome).
2. Enable logging across in-scope systems per the requirements; reconcile logging coverage against the asset inventory.
3. Centralize logs to tamper-resistant storage with restricted access; protect against modification and deletion (append-only/immutability where feasible).
4. Synchronize time across logging sources via [Clock Synchronization Control](clock-synchronization-control.md) so events correlate.
5. Retain logs per policy and legal/regulatory requirements; protect their confidentiality (logs may contain sensitive data).
6. Review logs (directly and via [Anomalous Activity Monitoring Control](anomalous-activity-monitoring-control.md)); investigate anomalies and gaps.
7. Monitor for logging failures (sources that stop sending) and remediate within service levels.

### Evidence

- Logging requirements (event types/fields).
- Logging coverage reconciled to the asset inventory.
- Central log storage configuration: access control, integrity/immutability, retention.
- Time-synchronization linkage.
- Log-failure alerts and remediation; review/investigation records.

### Test Procedure

1. Verify logging requirements exist and specify required event types and fields.
2. Reconcile logging coverage against the asset inventory; investigate non-logging systems.
3. For a sample of systems, confirm required events are logged with required detail and forwarded centrally.
4. Verify central storage access controls, integrity protection, and retention; test (authorised) that logs cannot be silently altered.
5. Confirm time synchronization and that log-source failures are alerted and remediated.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Servers, network devices, security tools, applications, databases, and cloud services in scope, logging required event types |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous logging and centralization; log integrity/retention monitored continuously; coverage review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Required event types/fields are logged across the in-scope estate.
- Logging coverage matches the asset inventory; gaps are explained.
- Central logs are access-controlled, integrity-protected, and retained per policy.
- Timestamps correlate across sources.
- Logging failures are detected and remediated.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Log source coverage | Reconcile forwarding sources against the in-scope system inventory | At least 98% of in-scope systems forward logs to the central platform |
| Collection continuity | Ingestion gap alerting report | No more than 2 ingestion gaps exceeding 1 hour per quarter, each investigated within 2 working days |
| Alert handling | Alert queue metrics by severity | At least 95% of alerts triaged within their severity service level; zero unreviewed high-severity alerts older than 24 hours |

**Measured:** Monthly. **Evaluated by:** SOC Lead, reported to the CISO.

Thresholds implement the monitoring requirement of [Logging and Monitoring Policy](logging-and-monitoring-policy.md).

### Exceptions and Remediation

A system unable to produce required logs (legacy/appliance) requires a documented exception with compensating monitoring and a remediation/replacement plan. Security-relevant systems not logging, or logs that can be silently altered or deleted, are never acceptable — these undermine every detective and forensic capability that depends on them. Logging-source outages shall be remediated within service levels and the blind-spot window assessed; tampering with logs shall be treated as a security incident.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
