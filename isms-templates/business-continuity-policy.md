# Business Continuity Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-DCA5879E

This policy is the business continuity policy of the organization (ISO 22301 clause 5.2).

## Framework mapping

- ISO 27002: 5.29, 5.30, 7.11, 8.14
- ISO 22301: 4.1, 4.2, 4.2.1, 4.2.2, 4.3, 4.3.1, 4.3.2, 4.4, 5.1, 5.2, 5.2.1, 5.2.2, 5.3, 6.2, 6.2.1, 6.2.2, 7.1, 7.2, 8.3, 8.3.1, 8.3.2, 8.3.3, 8.5, 9.1, 9.2, 9.2.1, 9.2.2, 9.3, 9.3.1, 9.3.2, 9.3.3, 10.1, 10.2
- NIS2: Article 21(2)(c)
- NIST CSF: RC.RP
- GDPR: Article 32
- SOC 2: CC7.5, CC9.1, A1.2, A1.3

## Template

### Introduction

This policy is the business continuity policy of the organization (ISO 22301 clause 5.2). It sets the framework of the business continuity management system (BCMS): context, leadership, objectives, resources, business impact analysis, strategies, plans, exercises, performance evaluation, and improvement. It also sets how the organization keeps information security during a disruption.

### Objective

The objective of this policy is to make sure that the organization can continue or recover its prioritized activities within their recovery objectives. Information security shall stay at the required level during a disruption.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [ICT Continuity Readiness Control](ict-continuity-readiness-control.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all prioritized activities of the organization, their locations, and the resources that they depend on. Examples of resources are personnel, information, ICT systems, facilities, utilities, and suppliers. It applies to all personnel that have a role in business continuity.

### Policy Requirements

#### Policy Commitments

1. The organization commits to meet the legal, regulatory, contractual, and other requirements that apply to business continuity.
2. The organization commits to continually improve the BCMS.
3. This policy is the framework for setting the business continuity objectives.
4. This policy shall be available as documented information, communicated to all personnel, and available to interested parties where appropriate.

#### Context and Scope of the BCMS

1. The internal and external issues that affect business continuity shall be recorded in [External and Internal Issues](external-and-internal-issues.md).
2. The requirements of interested parties shall be recorded in [Requirements of Interested Parties](requirements-of-interested-parties.md). The legal and regulatory requirements shall be recorded in [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md).
3. The scope of the BCMS shall be documented. The scope states the products, services, locations, and activities that the BCMS covers, and the reasons for each exclusion.
4. The BCMS shall be established, maintained, and continually improved, as given in [BCMS Effectiveness and Maintenance](bcms-effectiveness-and-maintenance.md).

#### Leadership, Roles, and Resources

1. Top Management shall show leadership and commitment to the BCMS. Top Management shall make sure that the BCMS has the necessary resources.
2. Top Management shall assign the roles, responsibilities, and authorities for business continuity. The Business Continuity Manager runs the BCMS day to day.
3. Persons with a business continuity role shall be competent, as given in [Competence Management](competence-management.md).
4. Each year, the Business Continuity Manager shall identify the resources that the continuity measures need, for the budget of the next year.

#### Business Continuity Objectives

1. Business continuity objectives shall be set, consistent with this policy, measurable, monitored, and communicated.
2. Each objective shall state what will be done, the resources, the responsible person, the completion date, and how the results are evaluated.

#### Business Impact Analysis and Risk Assessment

1. The business impact analysis (BIA) shall identify the prioritized activities, as given in the [Business Impact Analysis Procedure](business-impact-analysis-procedure.md). It shall set their recovery time objective (RTO), recovery point objective (RPO), and minimum business continuity objective (MBCO).
2. The BIA shall identify the dependencies of each prioritized activity, including locations, utilities, suppliers, and ICT systems.
3. The BIA shall be reviewed at least every 12 months and after a material change. The full BIA shall be repeated at least every three years.
4. The risks of disruption to prioritized activities shall be assessed, including environmental, utility, facility, supplier, and regional threats.

#### Strategies and Solutions

1. Business continuity strategies and solutions shall be identified and selected from the BIA and the risk assessment, as given in [Business Continuity Strategy Review](business-continuity-strategy-review.md).
2. The resource requirements of the selected solutions shall be determined.
3. The selected solutions shall be implemented in the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) and the [ICT Continuity Plans](ict-continuity-plans.md). The BCP sets the activation criteria and the activation authority.

#### Information Security and ICT Continuity

1. Information security shall be kept at the required level during a disruption, as given in [Information Security Continuity Control](information-security-continuity-control.md).
2. ICT services that support prioritized activities shall be ready to recover within the RTO and RPO, as given in [ICT Continuity Readiness Control](ict-continuity-readiness-control.md) and the [ICT Continuity Plans](ict-continuity-plans.md).
3. Information processing facilities shall have the redundancy that the availability requirements need, as given in [Redundancy for Information Processing Facilities](redundancy-for-information-processing-facilities.md).
4. Backups shall support the RPO, as given in the [Backup Policy](backup-policy.md).

#### Supporting Utilities

1. Facilities that process information shall be protected against failures of power and other supporting utilities, as given in [Utility Protection and Resilience](utility-protection-and-resilience.md).
2. The equipment for supporting utilities shall be maintained, inspected, and tested as its manufacturer specifies. Its capacity shall be checked against business growth.
3. Critical utilities shall have alarms for malfunctions and, where the BIA requires, multiple feeds with diverse routing.
4. Emergency lighting and communication shall be available.

#### Exercises and Testing

1. The business continuity plans and the ICT continuity plans shall be exercised and tested, as given in the [Business Continuity Exercise Programme](business-continuity-exercise-programme.md).
2. Each exercise shall have defined objectives. Its results shall be recorded in [Business Continuity Plan (BCP) Test Records](business-continuity-plan-bcp-test-records.md) and lead to improvements.
3. The business continuity documentation and capabilities shall be evaluated, as given in [BCMS Documentation and Capability Evaluation](bcms-documentation-and-capability-evaluation.md).

#### Awareness

Personnel shall be aware of this policy and of their role before, during, and after a disruption, as given in the [Awareness Management Policy](awareness-management-policy.md).

#### Performance Evaluation and Improvement

1. The performance and the effectiveness of the BCMS shall be monitored and measured. The measures include the indicators in the Monitoring Specification of [ICT Continuity Readiness Control](ict-continuity-readiness-control.md).
2. The BCMS shall be audited internally in each year of the 3-year programme cycle of the ISMS audits. Each BCMS requirement shall be audited at least once in each 3-year cycle. The audits shall follow the method of the [Internal Audit Procedure](internal-audit-procedure.md). The [Audit Programme](audit-programme.md) shall state the scope of the BCMS audits.
3. Top Management shall review the BCMS in the ISMS Steering Committee, in the same 2 of the 4 quarterly meetings as the ISMS management review. The 2 meetings together shall cover all inputs and outputs of ISO 22301 clause 9.3.
4. Nonconformities, failed exercises, and missed recovery objectives shall be corrected and their causes removed, as given in the [Corrective Action Procedure](corrective-action-procedure.md).
5. The suitability, adequacy, and effectiveness of the BCMS shall be continually improved.

#### Crisis Management

A disruption that becomes a crisis shall be managed as given in the [Crisis Management Policy](crisis-management-policy.md).

#### Roles & Responsibilities

| Role | Responsibilities |
|---|---|
| Top Management | Endorse this policy in the ISMS Steering Committee minutes (ISO 22301 clause 5.2). Show leadership and commitment. Give the resources. Assign the roles. Review the BCMS in the management review. |
| Chief Information Security Officer (CISO) | Approve this policy. Make sure that information security continues during a disruption. |
| ISMS Manager | Own and maintain this policy (Document Owner). |
| Business Continuity Manager | Run the BCMS. Run the BIA, the strategy review, the plans, and the exercise programme. Report BCMS performance. |
| Process Owners | Give the BIA input for their processes. Keep the continuity arrangements of their processes current. |
| IT Manager | Keep the ICT continuity plans and the ICT recovery capability current. |
| Facilities Manager | Protect the facilities and the supporting utilities. |
| Internal ISMS Auditor | Audit the BCMS independently. |

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. Stricter local laws and regulations take priority over this policy.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually, with the Business Continuity Manager. The ISMS Manager also reviews it after a material change to the business, the BIA results, or the applicable law. The CISO approves it. Top Management endorses it in the ISMS Steering Committee minutes, which covers ISO 22301 clause 5.2.

The implementing control [ICT Continuity Readiness Control](ict-continuity-readiness-control.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
