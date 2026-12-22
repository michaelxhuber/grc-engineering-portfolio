# Information Security Policy

- Type: policy
- Requirement: required
- PDCA phase: plan
- Artefact ID: ART-3ABB1FB6

This policy establishes the organization's information security direction and the principles for its Information Security Management System (ISMS).

## Framework mapping

- ISO 27001: 4.1, 4.2, 4.3, 4.4, 5.1, 5.2, 5.3, 6.2, 6.3, 7.1, 7.4, 7.5, 8.1
- ISO 27002: 5.1, 5.2, 5.4, 5.5, 5.6, 5.32, 5.35, 5.37, 6.4
- NIS2: Article 21(2)(a), Article 21(2)(c), Article 21(2)(d), Article 21(2)(e), Article 21(2)(f), Article 21(2)(g), Article 21(2)(i), Article 21(4)
- PCI DSS: 12.1
- NIST CSF: GV.PO, GV.RR
- SOC 2: CC1.1, CC1.2, CC1.3, CC2.2, CC3.1, CC5.3

## Template

### Introduction

This policy establishes the organization's information security direction and the principles for its Information Security Management System (ISMS). The ISMS protects the confidentiality, integrity, and availability of information. It supports business objectives, applicable requirements, and risk decisions within approved authority.

### Objective

The objective of this policy is to establish consistent, risk-based, and accountable requirements for information security within the approved [Scope of the ISMS](scope-of-the-isms.md).

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Information Security Policy Control](information-security-policy-control.md) meets its threshold for two consecutive quarterly periods. The control defines the method, evaluator, thresholds, and response to deviations.

### Scope

This policy applies to:

- All personnel who perform activities within the approved [Scope of the ISMS](scope-of-the-isms.md), including employees, contractors, temporary workers, and interns.
- All information that the organization, or a third party on its behalf, handles within the approved ISMS scope.
- All technology, facilities, business processes, products, services, suppliers, and cloud services within the approved [Scope of the ISMS](scope-of-the-isms.md).
- All third-party dependencies and interfaces identified in the approved ISMS scope, according to their documented security responsibilities.
- Information in any form, including electronic, physical, verbal, visual, and recorded information.

Requirements remain applicable during normal operations, projects, organisational change, incidents, and disruptions. Applicable legal, regulatory, and contractual obligations shall be met. Where law, regulation, contract, or another approved policy sets a stricter requirement, the stricter requirement applies. Managers shall refer conflicting requirements to the ISMS Manager and the Compliance Officer, who maintains the legal and regulatory requirements register. The Chief Information Security Officer (CISO) shall decide within delegated authority. Decisions that require policy approval or exceed delegated authority shall be escalated to Top Management.

### Policy Requirements

#### Management Commitment

Top Management commits the organization to satisfying applicable information security requirements and continually improving the ISMS.

1. Top Management shall establish and approve this policy and the information security objectives. Both shall suit the organization's purpose and strategic direction.
2. Top Management shall ensure that the ISMS achieves its intended outcomes and that its requirements form part of business processes.
3. Top Management shall ensure that the ISMS has the resources that it needs.
4. Top Management shall communicate the importance of effective information security management and compliance with ISMS requirements.
5. Top Management shall direct and support personnel who contribute to ISMS effectiveness. It shall support managers who lead security activities within their areas.
6. Top Management shall promote continual improvement. It shall decide necessary ISMS changes and resource needs through the [Management Review Procedure](management-review-procedure.md).

#### Governance and Alignment

1. The organization shall establish, implement, maintain, and continually improve an ISMS that conforms to ISO/IEC 27001:2022.
2. The ISMS shall be aligned with the organization's strategy, operating model, risk appetite, and applicable obligations.
3. The ISMS Manager shall maintain [Scope of the ISMS](scope-of-the-isms.md), [External and Internal Issues](external-and-internal-issues.md), and [Requirements of Interested Parties](requirements-of-interested-parties.md). These records shall identify boundaries, requirements, dependencies, and interfaces, including shared security responsibilities. The ISMS Manager shall review the context and interested-party records at least annually and after material changes. Scope changes and exclusions require CISO approval. Top Management is informed.
4. The ISMS Manager shall own and maintain the ISMS process documentation and document process interactions. The CISO is accountable for ISMS processes and approves their documentation. Process and System Owners shall supply inputs, outputs, dependencies, interfaces, and measures of effectiveness for their processes.
5. Managers shall include information security in strategic decisions, procurement, projects, product development, architecture, change management, and supplier relationships.
6. Security decisions shall identify an accountable owner and retain evidence that supports the decision.
7. The ISMS Manager shall connect risk assessment, risk treatment, control operation, monitoring, audit, management review, and corrective action. Process outputs shall inform updates to risks, objectives, controls, and improvement actions.

#### Information Security Objectives

1. The ISMS Manager shall maintain [Information Security Objectives](information-security-objectives.md) for relevant functions and levels. The CISO is accountable for the objectives. Top Management shall ensure their alignment with this policy.
2. Objectives shall consider applicable requirements and the results of risk assessment and risk treatment.
3. Each objective shall have a measurable outcome where practicable. The Action Owner shall document the reason and evaluation method when a numerical measure is impracticable.
4. Each objective shall identify planned actions, required resources, an assigned Action Owner, and a completion date. It shall define how results are evaluated.
5. The ISMS Manager shall retain objectives as controlled documented information. The ISMS Manager shall communicate them to the relevant functions through the [Communication Plan](communication-plan.md).
6. Action Owners shall monitor progress quarterly. The ISMS Manager shall prepare quarterly reports for the CISO. Top Management shall review results in the management review, in 2 of the 4 quarterly ISMS Steering Committee meetings, as given in the [Management Review Procedure](management-review-procedure.md).
7. The ISMS Manager shall review objectives after material changes to requirements, risks, scope, or business direction. The objectives shall be updated where necessary.
8. When an objective cannot be achieved by its due date, the Action Owner shall tell the ISMS Manager before that date and give the reason for the delay. Top Management shall decide each change to a target or a due date, and each removal of an objective, in the ISMS Steering Committee. The ISMS Manager shall record the decision and the reason in [Information Security Objectives](information-security-objectives.md).

#### Risk Management

1. Information security risks shall be identified, analysed, evaluated, and treated using the approved [Risk Management Policy](risk-management-policy.md) and [Risk Assessment Criteria](risk-assessment-criteria.md). They shall be accepted, monitored, and communicated using the [Risk Acceptance Criteria](risk-acceptance-criteria.md).
2. Risk assessments shall be performed at planned intervals and when significant change, threat, vulnerability, incident, supplier issue, or legal obligation may materially alter risk.
3. Treatment decisions shall consider business value, threat likelihood, potential impact, control effectiveness, cost, feasibility, dependencies, and residual risk.
4. No individual may accept a risk outside their delegated authority. The following acceptance rules apply under [Risk Acceptance Criteria](risk-acceptance-criteria.md):

   | Risk level (score) | Required signatories | Consulted | Informed | Maximum acceptance period |
   |---|---|---|---|---|
   | Low (1–4) | Risk Owner | Control Owner; System Owner or Asset Owner | CISO | 24 months |
   | Medium (5–9) | Risk Owner and Business Function Head | Control Owner; System Owner or Asset Owner; Data Protection Officer (DPO) and Compliance Officer where relevant | CISO | 12 months |
   | High (10–16) | Risk Owner and CISO and Accountable Executive | Control Owner; Compliance Officer; DPO when personal data is affected | Top Management; ISMS Steering Committee | 6 months |
   | Critical (17–25) | Top Management and Risk Owner | CISO (written recommendation); Compliance Officer; DPO | Affected Control Owners | 90 days |

   The ISMS Manager shall prepare each acceptance request and record the decision in the risk register.

   The CISO shall never accept High risk alone. Critical risk is normally not accepted. Exceptional acceptance requires an active reduction plan and a written CISO recommendation. Top Management and the Risk Owner sign the Critical acceptance. The ISMS Manager shall record the decision in ISMS Steering Committee minutes.

   A higher authority may accept a lower risk. A lower authority cannot accept a higher risk. Acceptance expires at the end of its period. Renewal requires a new decision. The ISMS Manager shall report all open acceptances at each management review.

   Vulnerability exceptions use the risk level in context. CVSS sets remediation deadlines only. All decisions shall meet the applicable conditions and review frequencies in [Risk Acceptance Criteria](risk-acceptance-criteria.md).
5. The ISMS Manager shall record assessments in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md). Risk Owners shall record treatment actions in the [Risk Treatment Plan](risk-treatment-plan.md). Selected controls shall be reconciled with the [Statement of Applicability (SoA)](statement-of-applicability-soa.md).

#### Information and Asset Protection

1. Information and associated assets shall have identified owners and be inventoried according to business and security relevance.
2. Information shall be classified and handled according to its sensitivity, criticality, legal obligations, and impact if compromised.
3. Access shall be based on business need, least privilege, need-to-know, segregation of duties, and timely removal when no longer required.
4. Authentication, cryptography, physical protection, backup, monitoring, retention, transfer, and disposal controls shall be proportionate to risk and classification.

#### Secure Technology and Change

1. Systems and services shall be securely designed, configured, developed, tested, deployed, maintained, monitored, and decommissioned.
2. Approved security baselines shall be applied and deviations formally managed.
3. Vulnerabilities shall be identified and remediated according to risk-based service levels.
4. Changes shall be authorised, assessed for security impact, tested, documented, and reversible where feasible.
5. Security logging shall support detection, investigation, accountability, and compliance while respecting privacy and retention requirements.

#### Suppliers and Cloud Services

1. Security due diligence shall be proportionate to the information, access, service criticality, concentration risk, and supply-chain dependency involved.
2. Agreements shall define applicable security, privacy, incident notification, audit, continuity, data location, subcontracting, return, and deletion requirements.
3. Supplier security performance and material changes shall be monitored throughout the relationship.

#### People and Security Culture

1. Security responsibilities shall be included in role descriptions, contracts, onboarding, role changes, and offboarding.
2. Personnel shall receive baseline and role-specific awareness, education, and training.
3. Suspected events and weaknesses shall be reportable through accessible channels without unreasonable delay.
4. Violations shall be investigated fairly and addressed through the approved disciplinary process.

#### Incident and Continuity Management

1. Security events shall be assessed, classified, contained, investigated, communicated, and resolved through approved incident procedures.
2. Evidence shall be protected where legal, regulatory, disciplinary, or forensic use is reasonably foreseeable.
3. Security controls required to protect critical activities shall continue or be restored during disruption.
4. Lessons from incidents, exercises, audits, metrics, and control failures shall feed risk treatment and continual improvement.

#### Communication

1. Internal and external ISMS communication shall follow the [Communication Plan](communication-plan.md). The CISO shall communicate policy updates. External security communication shall follow the responsible roles named in that plan.
2. The plan shall define the subject, timing, recipients, channel, and responsible communicator for each communication activity.
3. The CISO shall communicate this policy and relevant changes to personnel on issue and during onboarding. Managers shall ensure that their personnel acknowledge it. The ISMS Manager shall track acknowledgement under [Information Security Policy Control](information-security-policy-control.md).
4. The ISMS Manager shall make the approved policy available to interested parties where appropriate. External distribution shall follow classification, confidentiality, and approval requirements in the [Documents and Records Policy](documents-and-records-policy.md).
5. Responsible communicators shall retain logs of the date, recipients, content, and responsible party. The incident communication rules in the [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) take precedence for incidents. Responsible communicators shall meet applicable legal deadlines.

#### Documented Information and Evidence

1. The ISMS Manager shall identify the documented information required by ISO/IEC 27001:2022 and additional information needed for effective ISMS operation.
2. Each procedure shall identify one Document Owner and one approver. The Document Owner is the Process Owner or System Owner for an operational procedure. The ISMS Manager is the Document Owner for ISMS process documentation. Document Owners shall maintain identification, version, status, owner, approver, and review dates under the [Documents and Records Policy](documents-and-records-policy.md). They shall define suitable language, format, and media.
3. Authorised approvers shall review documents for suitability and adequacy before issue. Top Management shall approve this policy and its changes.
4. Document Owners shall make current approved information available where needed. They shall control distribution, access, retrieval, use, and changes.
5. The ISMS Manager shall ensure that documented information is protected against loss, improper use, and loss of integrity or confidentiality. The ISMS Manager shall also implement access control, backup, and recovery for the controlled repository under the [Documents and Records Policy](documents-and-records-policy.md). Storage shall preserve availability and legibility.
6. Document Owners shall identify and control external documents needed to plan and operate the ISMS.
7. Record Owners shall apply retention, legal hold, and disposal requirements under the [Documents and Records Policy](documents-and-records-policy.md). Document Owners shall withdraw superseded versions from points of use.
8. Control Owners shall retain evidence of control operation that demonstrates performance and supports independent verification.
9. Owners shall report known control failures, exceptions, and overdue actions accurately. They shall not present failed controls as effective operation.

#### Roles & Responsibilities

Top Management shall assign and communicate responsibilities and authorities for information security roles within the organization. The assignments in [Organizational Chart](organizational-chart.md) shall identify who fills each role and the limits of delegated authority. Top Management is the Geschäftsführung: CEO and CFO. The ISMS Manager reports to the CISO. The CISO reports to the CEO and is a member of the ISMS Steering Committee. This committee is Top Management’s ISMS decision forum. The CISO reports ISMS performance and significant security matters to Top Management. The Accountable Executive is the member of Top Management accountable for the affected business area. The Business Function Head leads the business function that owns the risk. Top Management appoints the Compliance Officer and DPO. Legal Counsel holds the Compliance Officer appointment. The DPO reports directly to Top Management.

Top Management shall give the CISO responsibility and authority to ensure that the ISMS conforms to ISO/IEC 27001:2022 (clause 5.3 a). The CISO shall report ISMS performance to Top Management in the ISMS Steering Committee (clause 5.3 b). The ISMS Manager shall coordinate daily ISMS operation, prepare performance reports for the CISO, and present the results through [ISMS Review and Monitoring](isms-review-and-monitoring.md) and the [Management Review Procedure](management-review-procedure.md).

| Role | Responsibilities |
|---|---|
| Top Management | Approve this policy. Set risk appetite and assign authority. Provide resources and ensure intended ISMS outcomes. Review performance and support improvement. |
| CISO | Be accountable for the ISMS and its processes. Ensure that the ISMS conforms to ISO/IEC 27001:2022 (clause 5.3 a). Oversee risk management, objectives, and external security reporting. Co-accept High risk with the Risk Owner and Accountable Executive under [Risk Acceptance Criteria](risk-acceptance-criteria.md). Approve ISMS process documentation. Report performance and material risk to Top Management. |
| ISMS Manager | Run the ISMS day to day. Own and maintain ISMS process documentation. Coordinate daily operation, document control, risk management, objectives, audit, communication, and improvement. Prepare performance reports for the CISO and management review. |
| Risk Owners | Own business risks; approve treatment decisions; accept residual risk within delegated authority; ensure overdue actions are escalated. |
| Asset Owners | Classify assets; define access and protection requirements; review access and lifecycle decisions. |
| Control Owners | Design, operate, evidence, monitor, and improve assigned controls; report failures and exceptions. |
| Process and System Owners | Embed approved security requirements into processes and systems throughout their lifecycle. Supply process inputs, outputs, dependencies, interfaces, and measures of effectiveness to the ISMS Manager. Own operational procedures as Document Owners. |
| Managers | Ensure personnel understand and fulfil security responsibilities; enforce requirements; support training and incident reporting. |
| All staff | Protect information, follow approved policies and procedures, complete required training, and promptly report suspected events, weaknesses, or violations. |
| Legal Counsel | Advise on legal and contractual obligations and on external incident communication. |
| Compliance Officer | Maintain the legal and regulatory requirements register. Consult the ISMS Manager and DPO. The CISO is accountable for the register. |
| DPO | Advise on personal data protection and relevant risk decisions. |
| IT Operations Manager | Maintain the SOP register and versions. |
| Internal ISMS Auditor | Independently evaluate whether the ISMS and controls are suitably designed and operating effectively. |

Managers shall separate conflicting duties under [Segregation of Duties Control](segregation-of-duties-control.md). Where separation is not feasible, managers shall obtain independent risk approval and define compensating controls, an owner, and an expiry date. Combined roles shall preserve independent assurance.

#### Compliance & Exceptions

Compliance is mandatory. Suspected noncompliance shall be reported to the manager, Control Owner, ISMS Manager, or designated reporting channel.

Exceptions require:

- A documented business justification and defined scope.
- Assessment of risk and affected obligations.
- Compensating controls where feasible.
- An accountable owner and expiry date.
- Approval of the exception by the Document Owner or Control Owner. This approval does not accept residual risk. Residual risk acceptance requires all signatories for its risk level under the Risk Management section.
- Periodic review and closure when the exception is no longer required.

An exception cannot authorise violation of law or a binding contractual obligation. Material violations may result in access restriction, corrective action, disciplinary measures, contractual remedies, or legal escalation.

### Monitoring and Review

- The ISMS Manager owns this policy. Top Management approves it.
- The ISMS Manager shall monitor policy implementation through [ISMS Review and Monitoring](isms-review-and-monitoring.md) and prepare reports for the CISO and Top Management.
- The ISMS Manager shall review this policy at least annually and after significant changes. Triggers include changes to strategy, scope, risk, technology, obligations, incidents, and audit conclusions.
- Each review shall assess the policy's suitability, adequacy, effectiveness, and opportunities for improvement. The ISMS Manager shall record an improvement judgement even when no nonconformity exists.
- The ISMS Manager shall retain review decisions, approvals, Action Owners, and due dates. Findings and improvements shall inform affected risks and objectives through the [Corrective Action Procedure](corrective-action-procedure.md) and [Management Review Procedure](management-review-procedure.md).
- Top Management shall approve policy changes. The CISO shall communicate approved changes through the [Communication Plan](communication-plan.md).
- The implementing control [Information Security Policy Control](information-security-policy-control.md) measures the effectiveness of this policy against defined indicators and thresholds.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
