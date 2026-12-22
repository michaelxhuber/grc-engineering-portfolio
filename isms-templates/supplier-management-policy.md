# Supplier Management Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-7E7B2F5A

This policy sets how the organization manages information security and continuity in its supplier relationships.

## Framework mapping

- ISO 27002: 5.19, 5.20, 5.21, 5.22, 8.30
- ISO 22301: 8.2.2, 8.3.4, 8.6
- NIS2: Article 21(2)(d)
- NIST CSF: GV.SC
- CIS Controls v8: 15
- PCI DSS: 12.8, 12.9
- GDPR: Article 32
- SOC 2: CC2.3, CC9.2

## Template

### Introduction

This policy sets how the organization manages information security and continuity in its supplier relationships. It covers the full relationship: assessment before onboarding, the agreement, monitoring, change, and exit. It also covers the ICT supply chain and outsourced development.

### Objective

The objective of this policy is to make sure that suppliers protect information of the organization and support its continuity throughout the supplier relationship.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Supplier Security Control](supplier-security-control.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all suppliers that have access to information, systems, or premises of the organization. It also applies to suppliers whose product or service supports an activity in the scope of the information security management system (ISMS). Examples are contractors, subcontractors, cloud providers, managed service providers, and outsourced developers. Cloud services also follow the [Cloud Services Policy](cloud-services-policy.md).

### Policy Requirements

#### Supplier Ownership and Register

1. Each supplier shall have one System Owner or Process Owner as the owner of the supplier relationship. This is normally the owner of the service that the supplier delivers.
2. Each supplier and each agreement shall be recorded in the [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md).
3. Each supplier shall have a risk tier, as defined in the [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md). The risk tier sets the depth of the assessment, the minimum agreement clauses, and the review frequency.

#### Assessment Before Onboarding

1. The ISMS Manager shall assess the information security of each supplier before onboarding. The depth of the assessment depends on the risk tier.
2. The assessment shall consider the access of the supplier to information and systems, its certifications and assurance reports, its security practices, and its continuity capability.
3. For a critical supplier, the assessment shall also consider the ICT supply chain of the supplier. This includes its subcontractors, its components, and the concentration of critical services at one provider.
4. A critical supplier can be required to accept an audit by the organization.
5. Each supplier shall have one of these approval states:
   - **Approved**: The organization can use the supplier.
   - **Provisional**: The organization can use the supplier with a time-limited treatment plan for the open findings.
   - **Not Approved**: The organization shall not use the supplier.

#### Supplier Agreements

1. Each supplier with access to information or systems of the organization shall sign an agreement with information security requirements before it gets access. This also applies to a supplier with unescorted access to the premises. The minimum clauses depend on the risk tier, as given in the [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md).
2. The agreement shall state these items:
   - The controls that the supplier shall apply.
   - The confidentiality obligations.
   - The notification of incidents.
   - The assurance or audit rights.
   - The obligations for subcontractors.
   - The return and deletion of information at the end of the agreement.
   - The standards of conduct in the [Human Resources Security Policy](human-resources-security-policy.md) for the supplier staff with access, and the contractual remedies for a breach.
3. Before access starts, the owner of the supplier relationship shall give the standards of conduct to the supplier. The supplier shall communicate them to its staff with access and confirm this in writing.
4. A supplier that processes personal data for the organization shall sign a data processing agreement, as the [Privacy Policy](privacy-policy.md) requires.
5. Some suppliers store, process, or transmit account data for the organization, or can affect its security. Each such supplier shall acknowledge in writing its responsibility for the security of that account data. The organization shall record which PCI DSS requirements the supplier manages and which the organization manages.
6. Where the organization is a service provider that can affect the account data of its customers, it shall acknowledge this responsibility in writing to its customers. It shall give its customers the PCI DSS compliance information that they need.

#### ICT Supply Chain and Outsourced Development

1. Critical suppliers shall pass the security requirements of the organization to their own subcontractors that support the service.
2. Outsourced development shall be directed, monitored, and reviewed as given in [Outsourced Development Oversight](outsourced-development-oversight.md) and the [Secure Development Policy](secure-development-policy.md). The organization shall test delivered software for security before production. A statement of the supplier alone is not sufficient.

#### Monitoring, Review, and Change

1. The owner of the supplier relationship shall review the supplier at the frequency of its risk tier. The review covers assurance evidence, service performance, security incidents, and changes to the service.
2. The organization shall monitor the compliance status of each supplier that manages account data at least every 12 months.
3. A change to a supplier service shall be risk-assessed before it is accepted. Examples are a new subcontractor, a new data location, and a change to the security controls.
4. Each material finding shall be tracked to closure.
5. The review of a supplier with access also covers adherence of its staff to the standards of conduct. The owner of the supplier relationship records each reported breach.
6. For a breach of the standards of conduct by supplier staff or a contractor, the organization uses the contractual remedies in the agreement. Employee sanctions are only for employees of the organization, as the [Disciplinary Measures Procedure](disciplinary-measures-procedure.md) states.

#### Supplier Continuity

1. The business impact analysis shall identify the suppliers that support prioritized activities, as given in the [Business Impact Analysis Procedure](business-impact-analysis-procedure.md).
2. Business continuity solutions shall state the supplier resources that they need.
3. The continuity capability of each critical supplier shall be evaluated at onboarding, in each review, and after a material change.

#### Supplier Incidents

1. Suppliers shall report security incidents that affect the organization without delay, as their agreement states.
2. A supplier incident shall be managed as given in the [Incident Management Policy](incident-management-policy.md).

#### Exit

1. At the end of an agreement, the owner of the supplier relationship shall make sure that the supplier returns or deletes the information of the organization. The supplier shall give evidence of deletion.
2. The access of the supplier shall be revoked, as given in [Access Management Policy](access-management-policy.md).
3. Obligations that continue after the end of the agreement shall be confirmed. An example is confidentiality.

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An urgent onboarding before the assessment is complete is an exception. The supplier then gets only restricted access until the assessment is complete.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a material change to the supplier base, the ICT supply chain, or the applicable law. The Chief Information Security Officer (CISO) approves it.

The implementing control [Supplier Security Control](supplier-security-control.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
