# Risk Management Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-F70D806C

This policy sets one consistent, decision-oriented method for managing information security risk and business continuity risk at the organization.

## Framework mapping

- ISO 27001: 6.1, 6.1.1, 6.1.2, 6.1.3, 8.2, 8.3
- ISO 22301: 6.1, 6.1.1, 6.1.2, 8.2.3
- NIS2: Article 21(2)(a)
- NIST RMF: Prepare
- NIST CSF: GV.RM
- PCI DSS: 12.3
- SOC 2: CC3.1, CC3.2, CC3.3, CC3.4, CC5.1

## Template

### Introduction

This policy sets one consistent, decision-oriented method for managing information security risk and business continuity risk at the organization. It covers the information security management system (ISMS) and the business continuity management system (BCMS). Risk management shall support the business objectives, set priorities for resources, make uncertainty explicit, and make sure that only the authorities in [Risk Acceptance Criteria](risk-acceptance-criteria.md) accept residual risk.

### Objective

The objective of this policy is to make sure that the organization assesses, treats, accepts, and monitors its risks consistently and on time.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [ISMS Review and Monitoring](isms-review-and-monitoring.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to the information security risks and the business continuity risks that affect:

- Information, systems, products, services, facilities, personnel, suppliers, projects, and business processes in the scope of the ISMS and the BCMS.
- Confidentiality, integrity, availability, privacy, safety, resilience, legal compliance, contractual commitments, financial performance, and reputation.
- Strategic, operational, project, change, supplier, technology, and incident-driven decisions.

It applies throughout the life cycles of assets, systems, suppliers, projects, and information.

### Policy Requirements

#### Risks and Opportunities

1. Risks and opportunities for the ISMS and the BCMS shall be determined. Actions to address them shall be planned, integrated into the processes, and evaluated for effectiveness.
2. The risk management method shall support the risk appetite and risk tolerance that Top Management sets.

#### Risk Statements

Risks shall be recorded as plausible scenarios that connect these elements:

1. A valued business objective or asset.
2. A threat source or event.
3. A vulnerability, condition, or dependency.
4. A potential consequence.

Risk statements should use the form: **Because of [condition or threat], [event] may occur, leading to [business impact].**

The scenarios in the [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md) are the starting point.

#### Risk Assessment

1. Risk assessments shall use the approved [Risk Assessment Criteria](risk-assessment-criteria.md), so that repeated assessments give consistent, valid, and comparable results.
2. Each risk shall have a Risk Owner. The Risk Owner is a person with authority over the affected business objective, not only the person who administers the register.
3. Risk identification shall consider business objectives, threats, vulnerabilities, legal and contractual requirements, suppliers, technology, changes, incidents, audit findings, and existing controls.
4. Inherent risk shall show the exposure before existing controls. Current risk shall consider the design and the demonstrated operating effectiveness of existing controls. Target residual risk shall show the expected exposure after planned treatment.
5. Uncertainty, assumptions, data quality, and confidence shall be recorded where they could affect the decision. A numerical score shall support professional judgement and scenario analysis, not replace them.
6. Risk assessments shall be performed at planned intervals and when significant changes are proposed or occur. All risks shall be reassessed at least annually, as [Risk Assessment Criteria](risk-assessment-criteria.md) require.
7. The business continuity risk assessment shall identify the risks of disruption to prioritized activities and their resources.
8. The results shall be recorded in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md).

#### Evaluation and Prioritisation

1. Risks shall be compared with the approved [Risk Acceptance Criteria](risk-acceptance-criteria.md).
2. Priority shall also consider these factors:
   - The speed of the risk and correlated exposure.
   - Legal or contractual limits on acceptance.
   - The effect on critical services and single points of failure.
   - The lead time of treatment.
3. Risks that exceed the appetite, breach a mandatory obligation, or have uncertain but potentially severe consequences shall be escalated.

#### Risk Treatment

1. Risk Owners shall select one or more options: modify, avoid, share, or retain the risk. Sharing a risk does not remove accountability.
2. Treatment plans shall state the actions, the Action Owners, the resources, the dependencies, the target dates, the expected risk reduction, and the evidence. They shall be recorded in the [Risk Treatment Plan](risk-treatment-plan.md).
3. The selected controls shall be compared with Annex A of ISO/IEC 27001 and recorded in the [Statement of Applicability (SoA)](statement-of-applicability-soa.md).
4. The Risk Owners shall approve the treatment plan and accept the residual risk.
5. The treatment plan shall be implemented, and the results shall be recorded in [Results of Risk Treatment Process](results-of-risk-treatment-process.md).

#### Risk Acceptance

1. Acceptance shall be explicit, documented, time-limited, and based on current information.
2. Only the signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk, within the maximum period for that level.
3. Acceptance of a risk does not waive legal, regulatory, or contractual obligations.
4. Accepted risks remain subject to monitoring and reassessment.

#### Targeted Risk Analysis

Where PCI DSS lets the organization set the frequency of a requirement, a targeted risk analysis shall set that frequency. Each targeted risk analysis shall be documented. It shall identify the assets that the requirement protects, the threats, and the factors for likelihood and impact. It shall state the resulting frequency and its justification. Each targeted risk analysis shall be reviewed at least every 12 months and updated when needed.

#### Monitoring and Reassessment

1. Each risk shall be reviewed at the frequency in [Risk Acceptance Criteria](risk-acceptance-criteria.md). It shall also be reviewed when controls fail or treatment becomes overdue. Material changes, incidents, audit findings, new vulnerabilities, and threat intelligence also start a review.
2. A closed risk shall keep an audit trail that explains why the exposure no longer exists or is addressed elsewhere.
3. Risk reporting shall distinguish inherent, current, and target residual risk. It shall show overdue treatment and exceptions and explain significant changes.

#### Roles & Responsibilities

| Role | Responsibilities |
|---|---|
| Top Management | Approve the risk appetite. Review the material risk exposure in the management review. Sign Critical acceptances with the Risk Owner. |
| Chief Information Security Officer (CISO) | Approve this policy and the risk method. Be accountable for the risk management process. Sign High acceptances as [Risk Acceptance Criteria](risk-acceptance-criteria.md) require. |
| ISMS Manager | Own and maintain this policy (Document Owner). Run the risk process. Facilitate assessments. Aggregate and report risk. Challenge inconsistent scoring or unsupported acceptance. |
| Risk Owner | Validate the scenario and the assessment. Choose the treatment. Secure resources. Accept residual risk within authority. Monitor the exposure. |
| Action Owner and Control Owner | Implement treatment actions and controls. Give evidence and status. Escalate delays or ineffective controls. |
| Asset Owner, Process Owner, and System Owner | Identify risks and dependencies. Give business and technical context. |
| Business Continuity Manager | Run the business continuity risk assessment with the ISMS Manager. |
| All staff | Report threats, vulnerabilities, incidents, changes, and control weaknesses that can affect risk. |
| Internal ISMS Auditor | Independently check that the risk process is applied consistently and that decisions are supported by evidence. |

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An alternative method needs the approval of the CISO and evidence that its results can be compared with the method of the organization. Scores shall not be changed to fit an acceptance authority or to avoid escalation.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a material change to the risk appetite, the obligations, the business context, or the threats. The CISO approves it.

The implementing control [ISMS Review and Monitoring](isms-review-and-monitoring.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
