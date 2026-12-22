# Compliance Management Policy

- Type: policy
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-65CA7473

This policy sets how the organization identifies its legal, statutory, regulatory, and contractual requirements and meets them.

## Framework mapping

- ISO 27002: 5.31, 5.36
- ISO 22301: 4.2.2, 4.3.2, 8.6
- NIS2: Article 21(2)(f)
- PCI DSS: 12.1
- SOC 2: CC3.1, CC4.1

## Template

### Introduction

This policy sets how the organization identifies its legal, statutory, regulatory, and contractual requirements and meets them. It also sets how the organization checks that it follows its own information security policies, rules, and standards. The policy covers the information security management system (ISMS) and the business continuity management system (BCMS).

### Objective

The objective of this policy is to make sure that the organization knows each requirement that applies to it. The organization can also show that it meets each requirement.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Compliance Review Control](compliance-review-control.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all legal, statutory, regulatory, and contractual requirements that are relevant to information security, privacy, and business continuity at the organization. It also applies to the information security policies, rules, and standards of the organization and to all personnel that must follow them.

### Policy Requirements

#### Legal and Regulatory Requirements

1. The Compliance Officer shall keep the [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md) register. Legal Counsel holds the Compliance Officer appointment.
2. Each requirement in the register shall have an owner and the controls that implement it, as given in [Legal Compliance Verification](legal-compliance-verification.md).
3. Each Process Owner shall report the requirements that apply to the process, including the requirements for business continuity.
4. The Compliance Officer shall monitor changes to laws, regulations, and contracts. A new or changed requirement shall be assessed and entered in the register within the time in the Monitoring Specification of [Compliance Review Control](compliance-review-control.md).
5. The organization shall get specialist legal advice for complex areas, for example cryptography and cross-border data transfers. The advice shall be recorded.
6. Legal Counsel and the ISMS Manager shall review each new contractual security commitment before the organization accepts it.

#### Requirements for the BCMS

1. The legal and regulatory requirements that apply to business continuity shall be identified and kept current in the register.
2. These requirements shall be considered when the organization sets the scope of the BCMS.
3. The evaluation of the business continuity documentation and capabilities shall include their compliance with these requirements, as given in [BCMS Documentation and Capability Evaluation](bcms-documentation-and-capability-evaluation.md).

#### Compliance with Policies, Rules, and Standards

1. Each Line Manager, Process Owner, and Control Owner shall regularly check that the information security policies, rules, and standards are followed in their area.
2. The ISMS Manager shall run compliance reviews as given in [Compliance Review Control](compliance-review-control.md). The reviews can use self-assessment, technical compliance checks, or independent review.
3. Each instance of non-compliance shall be recorded and analysed for its cause. Recurring causes shall be treated as one systemic issue.
4. Each corrective action shall have an Action Owner and a due date, as given in the [Corrective Action Procedure](corrective-action-procedure.md).
5. Material or repeated non-compliance shall be reported to the Chief Information Security Officer (CISO) and to the management review through [ISMS Review and Monitoring](isms-review-and-monitoring.md).

#### Effectiveness of Security Measures

1. The effectiveness of the information security measures shall be assessed through the Monitoring Specifications of the implementing controls, internal audits, and the management review.
2. The results shall be used to improve the policies and controls. A requirement that personnel cannot follow in practice shall be corrected.

#### Policy Framework

1. Each information security policy shall be published and communicated to the personnel that it affects.
2. Each information security policy shall be reviewed at least every 12 months and after a material change to the applicable law.
3. The roles and responsibilities for information security shall be defined, as given in the [Information Security Policy](information-security-policy.md). The CISO has the overall responsibility for information security.

#### Roles & Responsibilities

| Role | Responsibilities |
|---|---|
| CISO | Approve this policy and the register. Decide on material non-compliance. |
| ISMS Manager | Own and maintain this policy (Document Owner). Run the compliance reviews. Report the results. |
| Compliance Officer | Keep the legal and regulatory requirements register. Monitor changes to laws and regulations. |
| Legal Counsel | Advise on legal requirements and contracts. Get specialist legal advice. |
| Data Protection Officer (DPO) | Advise on data protection requirements. |
| Process Owners and Control Owners | Report the requirements of their processes. Check compliance in their area. |
| Internal ISMS Auditor | Independently test compliance in internal audits. |

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. No exception shall permit a breach of a legal or regulatory requirement. A known gap to such a requirement needs a remediation plan with a date.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a material change to the applicable law or the contracts of the organization. The CISO approves it.

The implementing control [Compliance Review Control](compliance-review-control.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
