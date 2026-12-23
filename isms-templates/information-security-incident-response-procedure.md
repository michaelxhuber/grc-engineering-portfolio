# Information Security Incident Response Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-1875C267

This procedure implements Incident Management Policy for the organization.

## Framework mapping

- ISO 27002: 5.24, 5.25, 5.26, 5.27, 5.28
- NIS2: Article 21(2)(b), Article 23
- NIST CSF: RS.MI-01, RC.RP-01, RS.MA-01
- PCI DSS: 12.10
- GDPR: Article 32, Article 33, Article 34
- SOC 2: CC7.3, CC7.4, CC7.5

## Template

### Purpose

This procedure implements [Incident Management Policy](incident-management-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Classify and start the response to at least 95% of incidents within their severity target.
- Notify the Chief Information Security Officer (CISO) of 100% of P1 incidents within 1 hour of classification.
- Complete 100% of P1 and P2 post-incident reviews within 10 working days of closure.
- Meet 100% of applicable legal and contractual notification deadlines.
- Exercise the response at least every 12 months with separate exercise evidence.

The Incident Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers security events and incidents across the ISMS scope, including suppliers, cloud services, physical events, and disruptive incidents.
A personal data breach and a significant NIS2 incident have separate legal triggers. Severity alone does not determine reportability.

### Roles & Responsibilities

The Incident Manager is the Process Owner and the Document Owner of this procedure. The Chief Information Security Officer (CISO) approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Detect, assess, and classify | SOC Lead | Incident Manager | System Owner | CISO |
| Coordinate response and evidence | Incident Manager | CISO | IT Operations Manager; Legal Counsel | Top Management |
| Decide legal notification duties | Legal Counsel | CISO | Data Protection Officer (DPO); Compliance Officer | Incident Manager |
| Restore and accept service | IT Operations Manager | System Owner | Incident Manager; Business Continuity Manager | CISO |
| Run review and corrective actions | ISMS Manager | Incident Manager | System Owner | CISO |

### Prerequisites & Inputs

- The requirements in [Incident Management Policy](incident-management-policy.md).
- Event intake under [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md) and detection under [Monitoring Procedure](monitoring-procedure.md).
- Named responders, deputies, and contacts under [Response Team Structure Management](response-team-structure-management.md).
- Recovery priorities under [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) and [Backup Policy](backup-policy.md).
- Personal data breach requirements under [Protection of PII Procedure](protection-of-pii-procedure.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Prepare and Classify

The Chief Information Security Officer (CISO) is accountable for incident management. The Data Protection Officer (DPO) advises independently on personal data breaches.

1. The Incident Manager shall maintain an on-call rota, tested contact channels, response tools, playbooks, and supplier contacts.
2. The SOC Lead shall log each report with a unique ID, receipt time, source, affected assets, and preserved initial evidence.
3. The SOC Lead shall decide whether the event is an incident and record the severity rationale.
4. Use the highest applicable severity below. Initial response starts from receipt of the report or detection alert, whichever is earlier.
5. Reassess severity as facts change. Reclassification does not restart an existing response or legal notification clock.

| Priority | Severity label | Incident criteria | Initial response target | Escalation |
|---|---|---|---|---|
| P1 | Critical | Active attack, confirmed exfiltration, ransomware, or critical service outage | Within 15 minutes | Incident Manager and CISO immediately; Top Management within 1 hour |
| P2 | High | Credible compromise, privileged account compromise, or major service disruption | Within 1 hour | Incident Manager within 1 hour; CISO within 2 hours |
| P3 | Medium | Suspected limited compromise or policy violation with possible data exposure | Within 4 hours | SOC Lead and assigned System Owner |
| P4 | Low | Anomaly without evidence of compromise or material service impact | Within 1 business day | SOC Lead |

Incident severity is separate from the risk levels in [Risk Assessment Criteria](risk-assessment-criteria.md). It does not set risk acceptance authority.

#### Contain, Preserve, and Eradicate

1. The Incident Manager shall coordinate isolation, credential revocation, traffic blocking, and protection of unaffected services.
2. Capture volatile evidence before changes where practical. Do not delay urgent containment when delay would increase harm.
3. Record any evidence that urgent action prevents collecting. Preserve originals, access history, hashes, times, and chain of custody.
4. Follow [Evidence Related to Information Security Events](evidence-related-to-information-security-events.md). Legal Counsel shall advise on holds and lawful collection.
5. Record each containment action, actor, time, authority, affected service, and result in [Information Security Incident Reports](information-security-incident-reports.md).
6. Assess related systems and lateral movement. Remove malware, exploitable paths, unauthorised accounts, and the root cause.
7. Replace compromised credentials through [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md) and [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md).
8. Preserve decryption capability for lawfully retained data during key replacement. Do not destroy shared retained-data keys blindly.
9. Route emergency technical changes through [Change Control Procedure](change-control-procedure.md). Record deferred eradication and compensating controls.
10. Escalate threats to prioritized activities to the Business Continuity Manager. Use the activation authority in [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md).

#### Recover and Verify

1. Restore from verified clean backups or a trusted rebuild. Test security, integrity, dependencies, and service functions before release.
2. The System Owner shall approve service restoration in writing after the Incident Manager confirms security checks.
3. Keep enhanced monitoring for at least 48 hours after restoration. Extend it when residual indicators or the assessment require it.
4. Record restoration evidence, outstanding actions, accepted risks, affected parties, and closure rationale.

#### Assess Legal Duties and Communicate

1. Legal Counsel shall assess legal, regulatory, and contractual duties for every incident, regardless of severity.
2. Record each applicable jurisdiction, recipient, threshold, awareness time, deadline, decision, and proof of submission separately.
3. Inform the DPO without delay when a personal data breach is suspected. Do not wait for a complete investigation.
4. Under GDPR, use awareness of a personal data breach as the Article 33 trigger, not awareness of any security event.
5. Notify the authority without undue delay and, where feasible, within 72 hours, unless a risk to individuals is unlikely.
6. Record all personal data breaches and the reasons for non-notification. Give reasons for delays beyond 72 hours.
7. Supply available information first and missing details in phases without undue further delay.
8. Notify individuals without undue delay when likely high risk applies. Document any applicable Article 34 exception and its legal assessment.
9. As processor, notify the controller without undue delay after awareness. Follow [Protection of PII Procedure](protection-of-pii-procedure.md) for the complete GDPR duties.
10. Apply NIS2 Article 23 only where the organization and the incident fall within applicable law. Legal Counsel shall confirm national requirements.
11. A significant NIS2 incident causes or can cause severe operational disruption or financial loss to the entity.
12. It can alternatively affect others through considerable material or non-material damage. Apply relevant implementing thresholds where applicable.
13. Start the NIS2 clock on awareness of a significant incident. Do not delay it until formal classification or full root-cause analysis.
14. Submit an early warning without undue delay and within 24 hours. State suspected malicious cause and possible cross-border effects.
15. Submit the incident notification without undue delay and within 72 hours of awareness. Include severity, impact, and available compromise indicators.
16. For applicable trust service incidents, use the shorter 24-hour incident notification deadline.
17. Give an intermediate status report when the CSIRT or competent authority requests it.
18. Submit the final report within one month after the incident notification, not one month after closure.
19. If the incident remains ongoing then, submit a progress report. Submit the final report within one month after handling ends.
20. The final report shall cover severity, impact, likely cause, mitigation, and applicable cross-border effects.
21. Notify service recipients likely affected by a significant incident without undue delay. Share protective measures for significant cyber threats where required.
22. The Incident Manager shall coordinate submissions with Legal Counsel. The CISO authorises external disclosures without delaying a mandatory deadline.
23. Use [Authority Contact Control](authority-contact-control.md) for authority contacts. Only CISO-authorised persons answer media enquiries.
24. Obtain CISO and Legal Counsel authorisation for law enforcement contact, while meeting any mandatory legal reporting duty.

#### Learn and Exercise

1. The ISMS Manager shall complete P1 and P2 reviews within 10 working days of closure, as [Incident Management Control](incident-management-control.md) requires.
2. Review P3 and P4 trends monthly. Record root causes, timeline, effectiveness, lessons, Action Owners, and due dates.
3. Track findings through [Corrective Action Procedure](corrective-action-procedure.md) and reassess changed risks. Confirm actions are effective before closing them.
4. The Incident Manager shall exercise the response at least every 12 months, including suppliers, authorities, and law enforcement scenarios.
5. Label exercises clearly and keep their evidence separate. Test escalation through agreed exercise channels without sending false live notifications.
6. If a real incident occurs during an exercise, stop the simulation and activate the live response.
7. Record responder training and competence before duties are assigned. Include account-data incident scenarios where PCI DSS applies.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
Record the scope, compensating controls, Risk Owner, expiry, and treatment plan before knowingly continuing an accepted exposure.
Operational authorisation does not replace residual risk acceptance. Acceptance does not waive law or extend statutory deadlines.
Report suspected compromise immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The Incident Manager checks the objective targets monthly using the output records. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and tests of [Incident Management Control](incident-management-control.md). Its control measures remain authoritative.
The Incident Manager owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The Incident Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The CISO approves changes. Company targets and review intervals do not replace legal requirements.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Intake, classification, actions, clocks, decisions, notifications, restoration, and closure | [Information Security Incident Reports](information-security-incident-reports.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Originals, hashes, custody, legal holds, and collection limitations | [Evidence Related to Information Security Events](evidence-related-to-information-security-events.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Reviews, lessons, and verified corrective actions | [Information Security Incident Reports](information-security-incident-reports.md) with linked corrective actions | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exercises, training, and improvement decisions | Separate exercise and competence records linked from [Information Security Incident Reports](information-security-incident-reports.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect records against unauthorised access and alteration. Apply legal holds before record disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
