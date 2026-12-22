# Reporting Information Security Events Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-EC796AB8

This procedure implements Incident Management Policy for the organization.

## Framework mapping

- ISO 27002: 6.8, 5.24, 5.26
- GDPR: Article 33, Article 34
- NIS2: Article 23
- SOC 2: CC2.2, CC2.3, CC7.3

## Template

### Purpose

This procedure implements [Incident Management Policy](incident-management-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Acknowledge 100% of identified reports within 1 hour of receipt, at all times.
- Log and route 100% of suspected events for assessment under the incident response severity targets.
- Send a progress update to identified reporters within 24 hours of receipt.
- Test reporting channels and the on-call route at least quarterly.

The Incident Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers reports from personnel, contractors, suppliers, and external sources across the ISMS scope.
It also covers the whistleblower route for reports of a suspected fraud or a suspected breach of the standards of conduct (step 12 of "Receive, Triage, and Hand Over").
The SOC Lead and the Incident Manager handle information security events. The Compliance Officer handles whistleblower cases. If a report contains both, each route handles its part.
The whistleblower channel keeps its cases in a restricted record, separate from incident records.
A suspicion is sufficient to report. A reporter does not need to prove an incident or decide whether it is legally notifiable.

### Roles & Responsibilities

The Incident Manager is the Process Owner and the Document Owner of this procedure. The Chief Information Security Officer (CISO) approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Report suspected events | Reporter (any person who observes an event) | Incident Manager | Line Manager | SOC Lead |
| Receive, acknowledge, and record | SOC Lead | Incident Manager | IT Operations Manager | Reporter |
| Triage and hand over | SOC Lead | Incident Manager | System Owner | CISO |
| Give feedback and test channels | SOC Lead | Incident Manager | ISMS Manager | Reporter |
| Receive and assess whistleblower reports | Compliance Officer (Vertrauensanwalt in a conflict case) | Compliance Officer | Legal Counsel (not in a conflict case) | Reporter |

### Prerequisites & Inputs

- The requirements in [Incident Management Policy](incident-management-policy.md).
- An observation, alert, supplier notification, or suspected weakness.
- Current channels and the on-call rota kept by the Incident Manager.
- The severity targets and notification route in [Information Security Incident Response Procedure](information-security-incident-response-procedure.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Report Without Delay

1. Report suspected loss, exposure, malware, suspicious messages, unauthorised access, physical intrusion, or unexplained system changes immediately.
2. Do not test, exploit, or attempt to prove a suspected weakness. Do not change or delete possible evidence.
3. Give the observation time, affected service, facts, contact details where safe, and actions already taken.
4. Do not include passwords, private keys, or unnecessary personal data. Preserve suspicious material through the approved channel.
5. Good-faith reports do not lead to retaliation. Do not treat an incorrect good-faith report as misconduct.

#### Use an Available Channel

| Channel | Use and coverage |
|---|---|
| Internal service portal, Security Event category | Intake available 24/7; routes to the SOC Lead's on-call responder |
| `[contact removed]` | Monitored at all times through the on-call route |
| Security hotline `+XX XXX XXX XXXX` | Urgent reports at all times; replace and test the placeholder before use |
| Restricted anonymous intranet form | Submit without a name; receive a private case reference where supported |
| Whistleblower channel `{Whistleblower channel contact}` | Suspected fraud and Standards of Conduct reports only (step 12 of "Receive, Triage, and Hand Over"); the Compliance Officer receives them. Fallback: the external ombudsperson (Vertrauensanwalt) `{Vertrauensanwalt contact}` |

1. If the portal or email is affected, use the hotline or another tested independent channel.
2. If no acknowledgement arrives within 1 hour, contact the on-call route again and escalate to the Incident Manager.
3. The Incident Manager shall confirm real contact details, rota coverage, and fallback channels before this template is put into operation.
4. The Chief Information Security Officer (CISO) approves this procedure and receives escalations under the incident response procedure.
5. The Compliance Officer shall replace and test the whistleblower channel contact and its fallback before use.
6. Top Management appoints the Vertrauensanwalt under a written mandate. The mandate states that the Vertrauensanwalt takes no instructions in a case. The Compliance Officer keeps the Vertrauensanwalt appointment record with the mandate, the confidentiality agreement, the contact, and the review date. Review the appointment at least annually.

#### Receive, Triage, and Hand Over

1. The SOC Lead shall record a unique ID, receipt time, source, affected assets, facts, initial evidence, and reporter contact where available.
2. Acknowledge identified reports within 1 hour, including out-of-hours reports. Give the case reference and receiving contact.
3. For anonymous reports, record receipt and make acknowledgement available through the private case channel where supported.
4. Use the severity table and response clocks in [Information Security Incident Response Procedure](information-security-incident-response-procedure.md). Do not create a second severity scale here.
5. Escalate P1 immediately and P2 within 1 hour to the Incident Manager. Start urgent containment under the response procedure.
6. Preserve the original receipt time. Hand-off, reassignment, or reclassification does not restart a deadline.
7. Notify the Data Protection Officer (DPO) without delay for a suspected personal data breach and consult Legal Counsel.
8. Route GDPR authority and individual notices through [Protection of PII Procedure](protection-of-pii-procedure.md) and [Information Security Incident Response Procedure](information-security-incident-response-procedure.md).
9. Route applicable NIS2 significant-incident notices through [Information Security Incident Response Procedure](information-security-incident-response-procedure.md). Do not treat every report as legally notifiable.
10. The reporter's initial report does not replace a required external notification. Preserve the legal awareness times in the incident record.
11. Record whether the event becomes an incident or a false positive and the assessment rationale.
12. A report can be a suspected fraud or a suspected breach of the Standards of Conduct section of the [Human Resources Security Policy](human-resources-security-policy.md). If the report contains no information security event, send it only to the whistleblower channel, not to the SOC. If the report also contains an information security event, apply Scope: each route handles its part. The SOC keeps handling the security part under this procedure. The Compliance Officer runs the whistleblower channel. It is the internal reporting office (interne Meldestelle) under the German Whistleblower Protection Act (Hinweisgeberschutzgesetz, HinSchG). The internal channel does not stop a person from reporting to an external reporting office. The channel tells each person how to make such an external report. Legal Counsel confirms the legal duties of the channel.
    - Legal Counsel decides whether a report falls under HinSchG. A conduct breach alone can be outside HinSchG. The channel handles both kinds of report as company policy.
    - The Compliance Officer acts independently in each case. This includes a case that concerns the CEO or the CFO.
    - A case can concern the Compliance Officer or Legal Counsel, or the Compliance Officer or Legal Counsel can have another conflict of interest. Then the case goes to the external ombudsperson (Vertrauensanwalt), who handles it. The conflicted person gets no access to the case.
    - In such a conflict case, the Vertrauensanwalt takes each decision that this step gives to the Compliance Officer or Legal Counsel. This includes the HinSchG scope decision, the legal basis for a disclosure, and the hand-over to the HR Manager. The Vertrauensanwalt also decides each conflict that involves Legal Counsel. This includes whether the reporting line of Legal Counsel to the CEO is a conflict in a case.
    - A case that involves Top Management also goes to the Vertrauensanwalt. The Compliance Officer sends it there, or the reporter sends it there directly. It does not go only to the Shareholders (Gesellschafterversammlung), because a managing director is a shareholder.
    - The Vertrauensanwalt works under a mandate with a confidentiality agreement. The Vertrauensanwalt gets the case content that the case needs. Information that identifies the reporter goes to the Vertrauensanwalt only with a legal basis, or with the reporter's consent in text form for this disclosure. Get the consent before each separate disclosure. Disclose only the information that is necessary for the purpose.
    - Keep the identity of the reporter confidential. Legal Counsel confirms when law permits or requires disclosure. In a conflict case, the Vertrauensanwalt confirms it.
    - After the assessment, the Compliance Officer sends a conduct case that does not involve Top Management to the HR Manager. In a conflict case, the Vertrauensanwalt sends it. The HR Manager opens a case in the Restricted HR case register of the [Disciplinary Measures Procedure](disciplinary-measures-procedure.md).
    - The hand-over to the HR Manager contains no identity of the reporter and no information that identifies the reporter. The exception is a legal basis that Legal Counsel confirms (in a conflict case, the Vertrauensanwalt), or the reporter's consent in text form for this hand-over. Get the consent before each separate hand-over. Hand over only the information that is necessary for the purpose.
    - Keep the case in the restricted whistleblower case record, separate from incident records. Only the Compliance Officer has access, or the Vertrauensanwalt in a conflict case. If the report came to the SOC, record only the case reference in the incident record.

#### Give Feedback and Test Readiness

1. Update identified reporters within 24 hours of receipt. If assessment continues, give status without claiming the case is closed.
2. Give a closure summary through the restricted case channel. Do not disclose personal or investigation details to unrelated persons.
3. Do not publish anonymous case outcomes on the open intranet. Use the private case channel if one exists.
4. Test every reporting channel and its out-of-hours escalation at least quarterly. Record failures and corrective actions.
5. Train personnel in reporting at onboarding and during the annual awareness refresher under [Awareness Management Policy](awareness-management-policy.md).
6. Assess suspected intentional failure to report through [Disciplinary Measures Procedure](disciplinary-measures-procedure.md). Do not impose an automatic sanction.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
Record the scope, compensating controls, Risk Owner, expiry, and treatment plan before knowingly continuing an accepted exposure.
Operational authorisation does not replace residual risk acceptance. Acceptance does not waive law or extend statutory deadlines.
Report suspected compromise immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The Incident Manager checks the objective targets monthly using the output records. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and tests of [Security Event Reporting Control](security-event-reporting-control.md). Its control measures remain authoritative.
The Incident Manager owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The Incident Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The CISO approves changes. Company targets and review intervals do not replace legal requirements.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Reports, acknowledgement times, hand-off, assessment, and restricted feedback | [Information Security Incident Reports](information-security-incident-reports.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Original submitted evidence and custody | [Evidence Related to Information Security Events](evidence-related-to-information-security-events.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Channel tests, rota checks, and corrective actions | Restricted reporting channel test record | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Whistleblower cases, assessments, hand-overs, and closure | Restricted whistleblower case record (access: Compliance Officer, or the Vertrauensanwalt in a conflict case) | {Whistleblower case retention period} per [Documents and Records Policy](documents-and-records-policy.md) |
| Vertrauensanwalt mandate, confidentiality agreement, contact, and review date | Vertrauensanwalt appointment record (Top Management appoints; the Compliance Officer keeps the record) | {Vertrauensanwalt appointment record retention period} per [Documents and Records Policy](documents-and-records-policy.md) |

Protect records against unauthorised access and alteration. Apply legal holds before record disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
