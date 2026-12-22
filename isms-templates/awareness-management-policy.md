# Awareness Management Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-0DB93580

This policy sets how the organization makes all personnel aware of information security and business continuity.

## Framework mapping

- ISO 27001: 7.2, 7.3
- ISO 27002: 6.3
- NIS2: Article 21(2)(g), Article 21(2)(i)
- NIST CSF: PR.AT
- PCI DSS: 12.6
- SOC 2: CC1.4, CC1.5, CC2.2

## Template

### Introduction

This policy sets how the organization makes all personnel aware of information security and business continuity. It sets the content, the frequency, the acknowledgement, and the records of awareness. Role-based training and competence follow [Competence Management](competence-management.md) and the [Information Security Education and Training Programme](information-security-education-and-training-programme.md).

### Objective

The objective of this policy is to make sure that all personnel know the policies that apply to them. They also know how they contribute to information security and business continuity, and they act on that knowledge.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Information Security Training Control](information-security-training-control.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all personnel of the organization: full-time and part-time employees, temporary staff, and contractors. It also applies to suppliers that get access to the systems or information of the organization, as their agreements require.

### Policy Requirements

#### Awareness Programme

1. The ISMS Manager shall plan, run, and maintain the awareness programme, as given in the [Information Security Awareness Programme](information-security-awareness-programme.md).
2. The Business Continuity Manager shall supply the business continuity content, as given in [BCMS Awareness Training](bcms-awareness-training.md).
3. The ISMS Manager shall review the content of the programme at least every 12 months. The ISMS Manager also reviews it after a material change to threats, obligations, or the environment of the organization.

#### Awareness Content

The awareness content shall make each person aware of these topics (ISO/IEC 27001 clause 7.3):

1. The [Information Security Policy](information-security-policy.md) and the topic-specific policies that apply to the role of the person.
2. The contribution of the person to the effectiveness of the information security management system (ISMS), including the benefits of improved information security performance.
3. The implications of not conforming with the ISMS requirements. These include the consequences for the organization, for customers, and for the person, as given in the [Disciplinary Measures Procedure](disciplinary-measures-procedure.md).
4. Current threats, including phishing and social engineering, and how to recognise them.
5. How to report an information security event, as given in the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).
6. The acceptable use of information and other associated assets, as given in the [IT Security Policy](it-security-policy.md).
7. The role of the person before, during, and after a disruption, as given in the [Business Continuity Policy](business-continuity-policy.md).

#### Delivery and Frequency

1. New personnel shall complete the awareness training within the time in the Monitoring Specification of [Information Security Training Control](information-security-training-control.md). They shall complete it before they get privileged access.
2. All personnel shall complete the awareness training again at least every 12 months.
3. A person who changes to a role with higher risk shall complete the awareness content for that role before the change takes effect.
4. The ISMS Manager shall run awareness campaigns during the year on current threats. Campaigns can include phishing simulations.

#### Acknowledgement

1. When hired and at least every 12 months, each person shall acknowledge the [Information Security Policy](information-security-policy.md) and the topic-specific policies that apply to their role. The acknowledgement confirms that the person has read and understood them.
2. Each Line Manager shall make sure that their personnel give this acknowledgement.
3. The ISMS Manager shall track the acknowledgements, as given in [Information Security Policy Control](information-security-policy-control.md). A low acknowledgement rate leads to targeted follow-up.

#### Records and Effectiveness

1. Completion, scores, and acknowledgements shall be recorded for each person in the [Information Security Awareness, Training and Education Participation Records](information-security-awareness-training-and-education-participation-records.md). These records are evidence for [Evidence of Competence](evidence-of-competence.md).
2. The ISMS Manager shall evaluate the understanding of personnel through assessments and phishing simulation results. The results shall be used to improve the content.
3. A person or a group with results below the thresholds shall be trained again, as given in [Information Security Training Control](information-security-training-control.md).

#### Roles & Responsibilities

| Role | Responsibilities |
|---|---|
| Chief Information Security Officer (CISO) | Approve this policy. Make sure that the programme has the necessary resources. |
| ISMS Manager | Own and maintain this policy (Document Owner). Plan and run the programme and the campaigns. Track completion and acknowledgement. |
| Business Continuity Manager | Supply and update the business continuity content. |
| HR Manager | Give the joiner, mover, and leaver events that start the training. |
| Line Manager | Make sure that their personnel complete the training and give the acknowledgement on time. |
| All personnel | Complete the training. Give the acknowledgement. Apply what they learned. |

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An exception shall not permit privileged access before the awareness training is complete.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a material change to threats, obligations, or the environment of the organization. The CISO approves it.

The implementing control [Information Security Training Control](information-security-training-control.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
