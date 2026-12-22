# Physical Entry Security Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-548F433C

Ensure only authorized people enter secure areas, and that entry through all access points — including main entrances, delivery, and loading areas — is controlled, logged, and supervised, so unauthorized physical access is prevented and accountable.

## Framework mapping

- ISO 27002: 7.2
- SOC 2: CC6.4

## Template

### Control Objective

Ensure only authorized people enter secure areas, and that entry through all access points — including main entrances, delivery, and loading areas — is controlled, logged, and supervised, so unauthorized physical access is prevented and accountable.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Facilities Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Facilities Manager (access control system, reception, visitor handling, and review of physical access rights); Line Managers (authorisation of physical access for their staff, as given in [Physical Security Policy](physical-security-policy.md)) |
| Nature | Preventive (access control at entry) and detective (entry logging, review); hybrid |
| Trigger / frequency | Continuous enforcement; entry-log review on a defined cycle; visitor handling per visit; access-rights review aligned to [Physical Security Perimeter Audit](physical-security-perimeter-audit.md) |
| Coverage | All entry points to controlled facilities and secure areas: main entrances, internal secure-area doors, delivery/loading areas, and emergency exits |
| Required mechanism | Authenticated access control (badge/biometric/PIN), individual attributable entry, visitor registration and escort, delivery/loading separation, entry logging and review |
| Key dependencies | [Physical Security Policy](physical-security-policy.md), [Secure Area Access and Activity Control](secure-area-access-and-activity-control.md), [Physical Security Monitoring Control](physical-security-monitoring-control.md) (surveillance), [Visitor Logs](visitor-logs.md), [Physical Monitoring System Logs](physical-monitoring-system-logs.md), HR/identity for access provisioning |

### Control Operation

1. Control entry to secure areas with authenticated access (badge, biometric, or PIN) granting access only to authorized individuals for their role.
2. Make entry attributable to the individual; prohibit badge sharing and tailgating, with anti-passback or interlocks where risk justifies.
3. Register, identify, authorize, and escort visitors per their access level; record entry/exit times and areas; issue distinguishable visitor credentials.
4. Separate and control delivery/loading areas so external parties cannot reach secure areas; inspect deliveries per [Inspecting Incoming Deliveries Procedure](inspecting-incoming-deliveries-procedure.md).
5. Log entries at controlled points; retain logs per retention requirements; review on a defined cycle for anomalies (odd hours, unauthorized attempts).
6. Provision and revoke physical access rights through an authorized process tied to role and employment/contract status; reconcile against authoritative personnel data.
7. Investigate unauthorized access attempts and anomalies as security events.

### Evidence

- Access-control system configuration and per-area authorization lists.
- Entry logs from controlled points ([Physical Monitoring System Logs](physical-monitoring-system-logs.md)).
- [Visitor Logs](visitor-logs.md) with identity, times, areas, and escort.
- Access provisioning/revocation records reconciled to HR data.
- Entry-log review records and anomaly investigations.
- Delivery/loading area controls and inspection records.

### Test Procedure

1. Review access-control configuration and authorization lists for a sample of secure areas; verify least-privilege alignment to role.
2. Sample entry logs and trace entries to authorized individuals; look for anomalies and shared-credential indicators.
3. Reconcile a sample of physical access rights against current personnel status (leavers promptly revoked).
4. Inspect visitor handling: registration, escort, distinguishable credentials, and accurate logs for sampled visits.
5. Verify delivery/loading separation and that an authorised test entry attempt without credentials is denied and logged.
6. Trace sampled anomalies/unauthorized attempts to investigation.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All entry points to controlled facilities and secure areas: main entrances, internal secure-area doors, delivery/loading areas, and emergency exits |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous enforcement; entry-log review on a defined cycle; visitor handling per visit; access-rights review aligned to [Physical Security Perimeter Audit](physical-security-perimeter-audit.md)) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled secure areas grant entry only to role-authorized individuals, attributable to the person.
- Leavers' and changed-role physical access is revoked within service levels.
- Visitors in the sample were registered, escorted, and logged correctly.
- Delivery/loading areas cannot reach secure areas; unauthorized entry attempts are denied and logged.
- Entry-log reviews occurred on cycle and anomalies were investigated.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Access rights currency | Review of physical access rights per secure area | 100% of secure areas reviewed each quarter; revocations executed within 1 working day of the trigger |
| Alarm and intrusion follow-up | Alarm and door-forced event records | 100% of events investigated and dispositioned within 2 working days |
| Visitor control | Visitor log sample | At least 98% of visitor records complete, with host, purpose, and entry and exit times |

**Measured:** Quarterly. **Evaluated by:** Facilities Manager, reported to the ISMS Manager.

Thresholds implement the monitoring requirement of [Physical Security Policy](physical-security-policy.md).

### Exceptions and Remediation

Temporary propped doors or disabled access control during facilities work require a documented exception with compensating supervision (staffed control, increased surveillance), defined duration, owner, and approval. Unattributable entry to secure areas (shared badges, defeated readers) and unrevoked leaver access are never acceptable standing states. A confirmed unauthorized entry shall be handled as a security incident, including review of what the intruder could access; recurring tailgating shall drive physical or awareness countermeasures.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
