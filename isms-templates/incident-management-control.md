# Incident Management Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-486EC9EB

Ensure information security incidents are managed through a defined lifecycle — preparation, detection and reporting, assessment and decision, response, learning, and evidence collection — so incidents are handled consistently, contained quickly, and turned into improvement.

## Framework mapping

- ISO 27002: 5.24, 5.25, 5.26, 5.27, 5.28
- NIS2: Article 21(2)(b), Article 23
- NIST CSF: RS.MA
- CIS Controls v8: 17
- PCI DSS: 12.10
- GDPR: Article 32, Article 33, Article 34
- SOC 2: CC7.3, CC7.4, CC7.5

## Template

### Control Objective

Ensure information security incidents are managed through a defined lifecycle — preparation, detection and reporting, assessment and decision, response, learning, and evidence collection — so incidents are handled consistently, contained quickly, and turned into improvement.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Incident Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Incident Manager (coordination, classification, escalation, and incident records); SOC team, coordinated by the SOC Lead (detection, triage, and containment); IT Operations Manager, Legal Counsel, HR Manager, and the communication roles in [Communication Plan](communication-plan.md) (support by duty) |
| Nature | Corrective (response) and detective (detection, post-incident review); hybrid |
| Trigger / frequency | On every reported security event/incident; readiness (plan, training) maintained continuously; programme review at a defined frequency |
| Coverage | Information security events and incidents across the ISMS scope, including those escalating to business continuity |
| Required mechanism | Incident response plan with roles and severity-based handling, detection-to-closure workflow, severity/SLA model, forensically sound evidence collection, post-incident review and learning |
| Key dependencies | [Incident Management Policy](incident-management-policy.md), [Security Event Reporting Control](security-event-reporting-control.md) (intake), [Anomalous Activity Monitoring Control](anomalous-activity-monitoring-control.md) (detection), [Response Team Structure Management](response-team-structure-management.md), [Evidence Related to Information Security Events](evidence-related-to-information-security-events.md), [Authority Contact Control](authority-contact-control.md) (notification) |

### Control Operation

1. Maintain an incident response plan defining roles, severity classification, handling steps, escalation, and communication, kept current and exercised.
2. Receive events from [Security Event Reporting Control](security-event-reporting-control.md) and detection sources; assess and decide whether each is an incident, and classify severity.
3. Respond per severity: contain, eradicate, recover, with defined service levels; escalate to business continuity ([Business Continuity Plan (BCP)](business-continuity-plan-bcp.md)) where impact warrants.
4. Collect and preserve evidence in a forensically sound, legally admissible manner per [Evidence Related to Information Security Events](evidence-related-to-information-security-events.md).
5. Coordinate notifications to authorities and affected parties within obligations via [Authority Contact Control](authority-contact-control.md).
6. Conduct post-incident review for significant incidents: root cause, lessons learned, and corrective actions feeding back into controls.
7. Maintain incident-responder training and competence; report incident metrics and trends to management via [ISMS Review and Monitoring](isms-review-and-monitoring.md).

### Evidence

- Current incident response plan and exercise records.
- Incident records: detection, classification, response actions, timeline, closure.
- Evidence-collection records with chain of custody.
- Authority/affected-party notification records where applicable.
- Post-incident reviews with corrective actions and closure.
- Responder training records and incident metrics.

### Test Procedure

1. Verify the incident response plan exists, is current, and was exercised.
2. Sample incidents and trace each through detection → classification → response → closure against the plan and service levels.
3. Verify evidence collection followed sound/admissible procedures for sampled incidents.
4. Confirm required authority/affected-party notifications were made within obligations.
5. Verify significant incidents had post-incident reviews with corrective actions tracked to closure.
6. Check responder training currency and that metrics reach management.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Information security events and incidents across the ISMS scope, including those escalating to business continuity |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On every reported security event/incident; readiness (plan, training) maintained continuously; programme review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- The plan is current and exercised; responders are trained.
- Sampled incidents were classified and handled within service levels per the plan.
- Evidence was collected soundly with chain of custody.
- Required notifications were timely.
- Significant incidents produced reviews and closed corrective actions.
- Incident trends reach management review.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Triage timeliness | Incident ticket timestamps against severity service levels | At least 95% of incidents triaged within their severity service level |
| Escalation | P1 notification records | 100% of P1 incidents notified to the CISO within 1 hour of classification |
| Learning | Post-incident review records | 100% of P1 and P2 incidents have a completed review within 10 working days, with actions tracked to closure |
| Regulatory notification | Notification records against the deadlines in the [Information Security Incident Response Procedure](information-security-incident-response-procedure.md), the [Protection of PII Procedure](protection-of-pii-procedure.md), and the contracts | 100% of notifiable incidents notified to each required recipient within its legal or contractual deadline: the competent authority, the supervisory authority, the affected data subjects, and the affected customers |

**Measured:** Quarterly, and after every P1. **Evaluated by:** Incident Manager, reported to the CISO.

Thresholds implement the monitoring requirement of [Incident Management Policy](incident-management-policy.md).

### Exceptions and Remediation

A response step deferred due to operational constraints (e.g., delayed eradication to preserve evidence or availability) requires documented incident-commander decision and risk acceptance within the incident record. Failing to report, classify, or review a material incident is never acceptable. Missed notification timelines are compliance failures handled via [Authority Contact Control](authority-contact-control.md). Recurring incident types or repeated control failures revealed by post-incident review shall drive systemic corrective action, not just per-incident closure.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
