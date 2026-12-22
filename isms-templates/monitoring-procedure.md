# Monitoring Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-96CD5C37

This procedure implements Logging and Monitoring Policy for the organization.

## Framework mapping

- ISO 27002: 8.15, 8.16, 8.17, 5.25
- NIS2: Article 21(2)(b)
- CIS Controls v8: 8.3, 8.5
- NIST CSF: DE.CM-01, DE.CM, DE.AE-02
- NIST RMF: Monitor
- ISO 27001: 9.1
- SOC 2: CC7.2, CC7.3

## Template

### Purpose

This procedure implements [Logging and Monitoring Policy](logging-and-monitoring-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Record a source owner, purpose, retention period, and collection status for 100% of in-scope log sources.
- Triage at least 95% of alerts within the response targets in the incident response procedure.
- Test 100% of critical detection rules at least quarterly.
- Review 100% of known collection gaps daily until closure or valid risk acceptance.

The SOC Lead records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers security logs, networks, endpoints, applications, cloud services, privileged activity, and supplier interfaces in the ISMS scope.
Monitoring of personnel must have a lawful purpose, proportionate scope, and approved safeguards.

### Roles & Responsibilities

The SOC Lead is the Process Owner and the Document Owner of this procedure. The Chief Information Security Officer (CISO) approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Define coverage and detection rules | SOC Lead | CISO | System Owner; Data Protection Officer (DPO); Legal Counsel | IT Manager |
| Configure sources and time synchronisation | IT Operations Manager | System Owner | SOC Lead | ISMS Manager |
| Triage, correlate, and escalate | SOC Lead | Incident Manager | System Owner | CISO |
| Protect log access and retention | IT Operations Manager | System Owner | DPO; Legal Counsel | SOC Lead |
| Review effectiveness and coverage | SOC Lead | CISO | ISMS Manager | Top Management |

### Prerequisites & Inputs

- The requirements in [Logging and Monitoring Policy](logging-and-monitoring-policy.md).
- In-scope systems and classification in [Information and Asset Inventory](information-and-asset-inventory.md).
- Source and retention rules under [Logging Management](logging-management.md) and [Documents and Records Policy](documents-and-records-policy.md).
- Incident targets under [Information Security Incident Response Procedure](information-security-incident-response-procedure.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Define Lawful Coverage

1. The SOC Lead shall maintain a source register reconciled monthly with [Information and Asset Inventory](information-and-asset-inventory.md).
2. Record each source, owner, purpose, event types, transport, clock source, collection interval, retention period, and health checks.
3. Include network devices, servers, identity services, endpoints, databases, applications, remote access, security tools, and cloud services.
4. The Data Protection Officer (DPO) advises on personal data. Legal Counsel shall confirm lawful scope and required staff-representation participation.
5. Complete applicable consultation or co-determination before personnel monitoring starts. Do not use monitoring to bypass employment-law safeguards.
6. The Chief Information Security Officer (CISO) approves the security scope. The controller remains accountable for lawful processing.
7. Do not collect secret material or unnecessary personal data. Restrict investigation queries to their authorised purpose.

#### Collect, Synchronise, and Protect

1. The IT Operations Manager shall configure approved central collection, authenticated encrypted transport, and protected append-only log storage.
2. Collect authentication outcomes, privilege changes, administrative actions, configuration changes, security detections, network events, and service failures as appropriate.
3. Include time, source, identity, action, target, and result. Preserve source timestamps and record the normalised time zone.
4. Synchronise log sources with approved time services. Alert when clock deviation exceeds 1 second and investigate the integrity effect.
5. Monitor source heartbeats, ingestion delay, dropped records, storage space, and integrity checks continuously.
6. Record and alert on collection gaps. Review outstanding gaps daily and preserve local logs pending recovery.
7. Restrict log access by least privilege. Log and review administrative access monthly through [Access Rights Review Procedure](access-rights-review-procedure.md).
8. Use approved encryption and integrity protection under [Cryptography Management and Key Control](cryptography-management-and-key-control.md). Test retrieval and integrity monthly.
9. Record each log category's justified retention and automatic expiry under [Documents and Records Policy](documents-and-records-policy.md). Do not retain logs indefinitely by default.
10. Legal Counsel shall confirm legal minima and holds. The System Owner shall enforce restricted storage and approved deletion when retention ends.
11. Apply [Information Deletion Procedure](information-deletion-procedure.md) after holds end. Record deletion evidence and any inaccessible supplier copies.

#### Detect, Correlate, and Respond

1. The SOC Lead shall maintain rules for credential attacks, lateral movement, malware, data exposure, privilege abuse, and policy violations.
2. Correlate alerts across sources and use asset criticality, threat context, and confidence to assess impact.
3. Assess each alert as a genuine incident, a false positive, or authorised benign activity. Record the rationale and evidence.
4. Use the P1 to P4 scale and response targets in [Information Security Incident Response Procedure](information-security-incident-response-procedure.md). Alert scores are not risk levels.
5. Escalate P1 immediately to the Incident Manager and CISO. Investigate High within 1 hour and Medium within 4 hours.
6. Review Low alerts within 1 business day. Confirmed incidents enter [Information Security Incident Reports](information-security-incident-reports.md).
7. Notify the SOC Lead's on-call responder for more than 5 High alerts of the same type within 1 hour.
8. Escalate an alert untriaged for 30 minutes outside business hours to the Incident Manager.
9. Inform the DPO and Legal Counsel without delay for suspected personal data breaches. Follow the incident procedure for legal notifications.

#### Test and Improve

1. Review alerts and gaps daily, detection trends weekly, and monitoring coverage and effectiveness monthly.
2. Test critical detection rules at least quarterly with safe representative events. Record expected results, actual results, and missed detections.
3. Review rules after material system or threat changes. Route rule changes through [Change Control Procedure](change-control-procedure.md).
4. Record coverage, triage timeliness, false positives, missed detections, source gaps, evaluator, and corrective actions in each monthly review.
5. Compare rules and coverage against changing risks. Send changed exposures for reassessment under [Risk Assessment Criteria](risk-assessment-criteria.md).
6. Report results to the CISO monthly and to Top Management through [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md).
7. Record planned monitoring interruptions with manual coverage and a restoration test. Accept continuing exposure through the risk acceptance rules.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
Record the scope, compensating controls, Risk Owner, expiry, and treatment plan before knowingly continuing an accepted exposure.
Operational authorisation does not replace residual risk acceptance. Acceptance does not waive law or extend statutory deadlines.
Report suspected compromise immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The SOC Lead checks the objective targets monthly using the output records. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and tests of [Anomalous Activity Monitoring Control](anomalous-activity-monitoring-control.md). Its control measures remain authoritative.
The SOC Lead owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The SOC Lead shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The CISO approves changes. Company targets and review intervals do not replace legal requirements.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Source register, coverage reconciliation, collection health, and retention decisions | Controlled monitoring source register linked from [System Access Logs](system-access-logs.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Logs, integrity checks, access, and deletion evidence | [System Access Logs](system-access-logs.md) and protected source log stores | Per the approved category schedule under [Documents and Records Policy](documents-and-records-policy.md) |
| Rule tests, triage, reviews, and findings | [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md) and linked detection records | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Incident hand-off and preserved evidence | [Information Security Incident Reports](information-security-incident-reports.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect records against unauthorised access and alteration. Apply legal holds before record disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
