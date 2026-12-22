# Cloud Services Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-9EC7C160

This policy sets how the organization acquires, uses, manages, and exits cloud services.

## Framework mapping

- ISO 27002: 5.23, 8.6, 8.10
- NIS2: Article 21(2)(d)
- SOC 2: CC9.2, A1.1

## Template

### Introduction

This policy sets how the organization acquires, uses, manages, and exits cloud services. A cloud service holds information of the organization outside the systems that the organization operates itself. This policy keeps that information inside the controls of the information security management system (ISMS). It does not name products or providers.

### Objective

The objective of this policy is to make sure that each cloud service is approved, securely configured, monitored, and exited without loss of information.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Cloud Service Management](cloud-service-management.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all cloud services that hold or process information of the organization in the scope of the ISMS. Examples are infrastructure as a service (IaaS), platform as a service (PaaS), and software as a service (SaaS). It applies to all personnel, contractors, and third parties that request, buy, configure, or use these services.

### Policy Requirements

#### Approval and Registration

1. Each cloud service shall have a System Owner.
2. A cloud service shall be used only after it is risk-assessed and approved against the selection criteria. The selection criteria cover security, legal and regulatory compliance, data location, provider assurance, and exit.
3. The System Owner shall request the approval. The Chief Information Security Officer (CISO) approves each cloud service that holds information above Public.
4. Each cloud service shall be recorded in the cloud service register before its first use. The register records the System Owner, the approved use, the classification of the information, and the data location.
5. A cloud service that is in use without approval shall be withdrawn or approved within the time in the Monitoring Specification of [Cloud Service Management](cloud-service-management.md).

#### Contracts and Provider Assurance

1. A cloud provider is a supplier. The [Supplier Management Policy](supplier-management-policy.md) applies to it.
2. Legal Counsel shall review the contract before the first use of the service. The contract shall state these items:
   - The security obligations of the provider.
   - The data location.
   - The notification of incidents.
   - The use of subcontractors.
   - The assurance or audit rights.
   - The return and deletion of information at exit.
3. A contract for a service that processes personal data shall include a data processing agreement, as the [Privacy Policy](privacy-policy.md) requires.
4. The System Owner shall review the provider assurance at the frequency of the supplier risk tier. Examples of assurance are certifications and independent attestation reports.

#### Shared Responsibility and Secure Configuration

1. The split of security responsibilities between the organization and the provider shall be recorded for each service.
2. Each service shall be configured to the approved baselines in [Hardening Policy](hardening-policy.md). The baselines cover identity, network, encryption, and logging.
3. The security posture of each service shall be monitored for misconfiguration, exposure, and drift. Critical misconfigurations shall be remediated within the time in the Monitoring Specification of [Cloud Service Management](cloud-service-management.md).
4. The organization shall remediate vulnerabilities in the layers that it manages, as given in the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md).

#### Access and Encryption

1. Access to cloud services shall follow [Access Management Policy](access-management-policy.md). Administrative access shall use multi-factor authentication.
2. Information above Public that is stored in a cloud service shall be encrypted at rest and in transit, as given in [Cryptography Management and Key Control](cryptography-management-and-key-control.md).
3. Access to the encryption keys shall be restricted to authorised roles.

#### Capacity

1. The System Owner shall define the capacity requirements of each cloud service. The use of key resources and service limits shall be monitored, as given in the [Capacity Management Procedure](capacity-management-procedure.md).
2. Capacity planning shall consider new business and system requirements.

#### Incidents

Security incidents in a cloud service shall be managed as given in the [Incident Management Policy](incident-management-policy.md). The response shall follow the recorded split of responsibilities and the notification duties of the provider in the contract.

#### Exit and Deletion

1. Each critical cloud service shall have an exit plan. The plan covers data extraction, the transition to another service, and deletion. The exit plan shall be tested and reviewed at the frequency in the Monitoring Specification of [Cloud Service Management](cloud-service-management.md).
2. When a service ends, or when information is no longer needed, information shall be deleted as given in the [Information Deletion Procedure](information-deletion-procedure.md).
3. The System Owner shall get evidence of deletion from the provider, as given in [Information Deletion Verification](information-deletion-verification.md).

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An exception shall not permit a cloud service that holds information of the organization without registration.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a material change to the cloud services, the providers, or the applicable law. The CISO approves it.

The implementing control [Cloud Service Management](cloud-service-management.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
