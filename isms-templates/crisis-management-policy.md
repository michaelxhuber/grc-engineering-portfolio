# Crisis Management Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-DF0566DB

This policy sets how the organization declares, manages, communicates, and closes a crisis.

## Framework mapping

- ISO 22301: 8.1, 8.4.2, 8.4.3
- NIS2: Article 21(2)(c)
- SOC 2: CC7.4, CC7.5, CC9.1

## Template

### Introduction

This policy sets how the organization declares, manages, communicates, and closes a crisis. A crisis is a severe disruption or threat that needs decisions by Top Management. It can harm people, the operations, the finances, the legal position, or the reputation of the organization. Crisis management is part of the business continuity management system (BCMS) and builds on the [Incident Management Policy](incident-management-policy.md) and the [Business Continuity Policy](business-continuity-policy.md).

### Objective

The objective of this policy is to make sure that the organization declares a crisis quickly and decides and communicates clearly during the crisis. The organization also learns from each crisis.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Response Team Structure Management](response-team-structure-management.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all crises that affect the organization, its personnel, its sites, or its interested parties. A crisis can start from an information security incident, a business disruption, or an external event.

### Policy Requirements

#### Planning and Control

1. Crisis management shall be planned, implemented, and controlled as part of the BCMS.
2. Changes to the crisis arrangements shall be planned and controlled. Their consequences shall be reviewed.
3. External services for crisis management, for example communication support, shall be controlled through their agreements, as given in the [Supplier Management Policy](supplier-management-policy.md).

#### Crisis Management Team

1. The organization shall have a Crisis Management Team (CMT). The CEO chairs the CMT. When the CEO is not available, the CFO chairs it.
2. The CMT consists of the CEO, the CFO, the COO, and the Chief Information Security Officer (CISO). It also includes the IT Director, the Business Continuity Manager, Legal Counsel, and the HR Manager. The Data Protection Officer (DPO) and the Facilities Manager join when the crisis affects their area.
3. The members, their deputies, and their contact details shall be defined and kept current, as given in [Response Team Structure Management](response-team-structure-management.md).

#### Declaration and Escalation

1. The Incident Manager or the Business Continuity Manager shall escalate an event to Top Management when it meets the activation criteria in the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md).
2. Top Management declares a crisis. Each member of Top Management can declare it.
3. The CMT shall be notified within the time in the Monitoring Specification of [Response Team Structure Management](response-team-structure-management.md).
4. The business continuity plans are activated as given in the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md).

#### Crisis Communication

1. Communication during a crisis shall follow the [Warning and Communication Procedures](warning-and-communication-procedures.md) and the [Communication Procedure and Plan](communication-procedure-and-plan.md).
2. During a crisis, only the CEO or a spokesperson that the CEO names shall make public statements. This rule takes priority over the media rule in the [Incident Management Policy](incident-management-policy.md) for the duration of the crisis.
3. Legal Counsel shall approve each external message before it is released. The DPO shall be consulted when the message concerns personal data.
4. The HR Manager shall make sure that personnel get regular internal updates and that their safety is checked.
5. Notifications to authorities, customers, and other interested parties shall meet the legal and contractual deadlines, as given in the [Incident Management Policy](incident-management-policy.md).

#### Stand-Down and Lessons Learned

1. Top Management declares the end of the crisis.
2. The CMT shall review each crisis after its end. The review covers the decisions, the communication, and the response times.
3. The actions from the review shall be tracked to closure within the time in the Monitoring Specification of [Response Team Structure Management](response-team-structure-management.md).
4. Decisions and communications during the crisis shall be recorded.

#### Exercises and Training

1. The crisis arrangements shall be exercised at least once each year. The exercise shall cover activation, communication, and stand-down, as given in the [Business Continuity Exercise Programme](business-continuity-exercise-programme.md).
2. Exercises shall include scenarios with external parties, for example authorities and law enforcement.
3. CMT members shall be trained for their roles.

#### Roles & Responsibilities

| Role | Responsibilities |
|---|---|
| Top Management | Declare and end a crisis. Take the strategic decisions. |
| CEO | Chair the CMT. Make or delegate public statements. |
| CISO | Approve this policy. Lead the information security response in the CMT. |
| ISMS Manager | Own and maintain this policy (Document Owner). |
| Business Continuity Manager | Prepare the crisis arrangements. Coordinate the business continuity response. Run the crisis exercises. |
| Incident Manager | Escalate information security incidents that meet the crisis criteria. |
| Legal Counsel | Approve external messages. Advise on legal duties. |
| HR Manager | Care for the safety of personnel and the internal updates. |

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An exception shall not delay a notification that law or contract requires.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually, with the Business Continuity Manager. The ISMS Manager also reviews it after each crisis and after each exercise with material findings. The CISO approves it.

The implementing control [Response Team Structure Management](response-team-structure-management.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
