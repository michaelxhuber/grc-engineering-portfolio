# Incident Management Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-83B6A9B5

This policy sets how the organization prepares for, reports, assesses, responds to, and learns from information security incidents.

## Framework mapping

- ISO 27002: 5.24, 5.25, 5.26, 5.27, 5.28, 6.8
- ISO 22301: 8.3.5, 8.4, 8.4.1, 8.4.2, 8.4.2.1, 8.4.2.2, 8.4.2.3, 8.4.2.4, 8.4.3, 8.4.3.1, 8.4.3.2, 8.4.4, 8.4.4.1, 8.4.4.2, 8.4.4.3
- NIST CSF: RS
- NIS2: Article 21(2)(b), Article 23
- PCI DSS: 12.10
- GDPR: Article 32, Article 33, Article 34
- SOC 2: CC7.3, CC7.4, CC7.5

## Template

### Introduction

This policy sets how the organization prepares for, reports, assesses, responds to, and learns from information security incidents. It also sets the response structure, the warning and communication, and the business continuity plans for a disruptive incident. The procedures and controls that this policy names give the steps, the deadlines, and the records.

### Objective

The objective of this policy is to make sure that the organization handles each information security incident consistently and contains it quickly. The organization also makes each required notification on time and learns from each incident.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Incident Management Control](incident-management-control.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all information security events and incidents in the scope of the information security management system (ISMS). This includes incidents at suppliers and cloud providers that affect the organization, and incidents that disrupt prioritized activities. It applies to all personnel, contractors, and suppliers.

### Policy Requirements

#### Definitions

- **Information security event**: an occurrence that shows a possible breach of information security or a failure of controls.
- **Information security incident**: one or more related information security events that can harm the assets of the organization or compromise its operations.
- **Personal data breach**: a breach as defined in GDPR Article 4(12).
- **Incident severity**: the P1 to P4 scale in the [Information Security Incident Response Procedure](information-security-incident-response-procedure.md). Incident severity is a separate scale from the risk levels in [Risk Assessment Criteria](risk-assessment-criteria.md).

#### Planning and Preparation

1. The organization shall keep the [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) and the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md) current and ready for use. Together they define the roles, the severity classification, the handling steps, the escalation, the communication, and the evidence.
2. The Incident Manager shall coordinate the incident response. The response teams, their deputies, and their authority shall be defined as given in [Response Team Structure Management](response-team-structure-management.md).
3. Responders shall be trained for their roles.
4. The incident response procedures shall be tested at least every 12 months. Tests shall include scenarios that need coordination with external parties, such as authorities, suppliers, and law enforcement.

#### Event Reporting

1. All personnel, contractors, and suppliers shall report each observed or suspected information security event as quickly as possible, through the channels in the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).
2. The reporting channels shall be known to all personnel and available at all times.
3. Personnel shall not try to test or prove a suspected weakness.

#### Assessment and Decision

1. Each reported event shall be assessed. The assessment decides whether the event is an information security incident.
2. Each incident shall get a severity from P1 to P4, as given in the [Information Security Incident Response Procedure](information-security-incident-response-procedure.md).
3. Each event and each incident shall be recorded in [Information Security Incident Reports](information-security-incident-reports.md).

#### Response and Escalation

1. Each incident shall get an initial response within the response time for its severity in the [Information Security Incident Response Procedure](information-security-incident-response-procedure.md).
2. Each incident shall then be contained, eradicated, and recovered through the phases of that procedure. The severity sets the priority of these phases.
3. The Incident Manager shall escalate each P1 and P2 incident to the Chief Information Security Officer (CISO), as the procedure requires.
4. When an incident threatens a prioritized activity, the Incident Manager shall escalate it to the Business Continuity Manager. A crisis shall be managed as given in the [Crisis Management Policy](crisis-management-policy.md).
5. Only persons that the CISO authorised shall answer media enquiries about an incident.
6. Contact with law enforcement shall be made only after the CISO and Legal Counsel authorised it.

#### Notification and Information Sharing

1. For each P1 and P2 incident, Legal Counsel shall decide whether a legal, regulatory, or contractual duty to notify applies.
2. The Data Protection Officer (DPO) shall be informed without delay of each suspected personal data breach. Personal data breaches shall be notified as given in the [Privacy Policy](privacy-policy.md).
3. Each significant incident under NIS2 Article 23 shall be notified to the competent authority within the deadlines in the [Information Security Incident Response Procedure](information-security-incident-response-procedure.md).
4. Contacts with authorities shall follow [Authority Contact Control](authority-contact-control.md).
5. Where NIS2 Article 23 applies, the organization shall notify without undue delay the recipients of its services that a significant incident is likely to affect.
6. Where a significant cyber threat can affect the recipients of its services, the organization shall tell them without undue delay the measures that they can take. Where appropriate, it shall also inform them of the threat.
7. Other affected customers shall be notified as their contracts require.
8. The organization can share incident information voluntarily with special interest groups and other organisations, as given in [Engagement with Special Interest Groups](engagement-with-special-interest-groups.md). The CISO shall approve each disclosure. The disclosure shall respect confidentiality, privacy, and legal limits.

#### Collection of Evidence

Evidence of incidents shall be identified, collected, and preserved as given in [Evidence Related to Information Security Events](evidence-related-to-information-security-events.md). The evidence shall keep a chain of custody so that it can be used in disciplinary or legal action.

#### Learning from Incidents

1. Each P1 and P2 incident shall have a post-incident review within the time in the Monitoring Specification of [Incident Management Control](incident-management-control.md). The review covers the root cause, the timeline, and the effectiveness of the response.
2. Corrective actions from reviews shall be tracked to closure as given in the [Corrective Action Procedure](corrective-action-procedure.md).
3. Recurring incident types and repeated control failures shall lead to corrective action for the system, not only for the single incident. The risk assessment shall be updated where an incident shows a new or changed risk.
4. The ISMS Manager shall report incident trends to the management review through [ISMS Review and Monitoring](isms-review-and-monitoring.md).

#### Business Continuity Response

1. The business continuity solutions that the organization selected under the [Business Continuity Policy](business-continuity-policy.md) shall be implemented and kept ready, so that they can be activated during a disruption.
2. The organization shall have a response structure with named teams, deputies, authority, and competence, as given in [Response Team Structure Management](response-team-structure-management.md). The structure states the criteria that activate the response.
3. Warning and communication with personnel, interested parties, authorities, and the media shall follow the [Warning and Communication Procedures](warning-and-communication-procedures.md). Communications during a disruption shall be recorded.
4. The [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) shall guide the response to a disruption and the recovery of prioritized activities. It shall state the activation criteria, the roles, the actions, the resources, and the steps to return from temporary measures to normal operations.
5. The plan is activated by the activation authority that the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) states. Top Management is accountable for the activation.
6. The plans shall be reviewed as given in [Business Continuity Plan Documentation and Maintenance](business-continuity-plan-documentation-and-maintenance.md). The Business Continuity Manager shall check the contact details and call lists in the plans at least every six months.
7. The plans shall be exercised as given in the [Business Continuity Exercise Programme](business-continuity-exercise-programme.md).

#### Roles & Responsibilities

| Role | Responsibilities |
|---|---|
| CISO | Approve this policy. Be accountable for incident management. Decide on P1 escalation, media spokespersons, and voluntary disclosures. |
| ISMS Manager | Own and maintain this policy (Document Owner). Run post-incident reviews. Report incident trends to the management review. |
| Incident Manager | Coordinate the response, the classification, the escalation, and the incident records. Keep the incident response procedures ready for use. |
| SOC Lead | Lead the detection, the triage, and the containment of incidents. |
| Business Continuity Manager | Coordinate the continuity actions after the activation of the plan. Keep the response structure and the plans current. |
| DPO | Assess each suspected personal data breach. Advise on the notification. Act as the contact point for the supervisory authority. |
| Legal Counsel | Decide on legal, regulatory, and contractual notification duties. Authorise contact with law enforcement together with the CISO. |
| Top Management | Be accountable for the activation of the business continuity plan. Decide on a crisis, as given in the [Crisis Management Policy](crisis-management-policy.md). |
| All personnel, contractors, and suppliers | Report information security events without delay. |
| Internal ISMS Auditor | Independently test the design and the operating effectiveness of incident management. |

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An exception shall not permit an incident that is not reported, not classified, or not reviewed. An exception shall not delay a notification that law or contract requires.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a P1 incident, an exercise with material findings, or a change to the applicable law. The CISO approves it.

The implementing control [Incident Management Control](incident-management-control.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
