# Hardening Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-8F9B948E

This policy sets the security baseline requirements for the systems, networks, databases, and cloud services of the organization, in the cloud and on premises.

## Framework mapping

- ISO 27002: 5.7, 8.8, 8.9, 8.11, 8.12, 8.20, 8.21, 8.22, 8.24, 8.34
- NIS2: Article 21(2)(a), Article 21(2)(e), Article 21(2)(h)
- PCI DSS: 2.1, 2.2
- CIS Controls v8: 4, 10
- SOC 2: CC5.2, CC6.1, CC6.6, CC7.1

## Template

### Introduction

This policy sets the security baseline requirements for the systems, networks, databases, and cloud services of the organization, in the cloud and on premises. It also sets the requirements for vulnerability handling, security testing, data leakage prevention, and threat intelligence. Implementing controls and procedures give the technical detail. This policy does not name products.

### Objective

- Protect the confidentiality, integrity, and availability of information in the cloud and on-premises environments.
- Keep each system on an approved, secure configuration baseline.
- Find and treat technical vulnerabilities within the approved times.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Configuration Management Control](configuration-management-control.md) is within its threshold for two consecutive measurement periods. In the same periods, each Critical and High vulnerability is remediated within the times in the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md). An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all systems, networks, databases, cloud services, and endpoints that store or process information of the organization, in the cloud and on premises. It applies to all personnel and suppliers that design, build, operate, or test these systems.

### Policy Requirements

#### Secure Configuration Baselines

1. Each asset class shall have an approved secure configuration baseline. The baseline shall come from a recognised benchmark and from the risk assessment. [Configuration Management Control](configuration-management-control.md) and [Standard Configuration Templates](standard-configuration-templates.md) hold the baselines.
2. Default accounts, default passwords, unnecessary services, and unnecessary software shall be removed or disabled before a system goes into production.
3. Each system shall be built from its baseline. A deviation from the baseline shall be approved and recorded.
4. Configuration changes shall follow [Change and Configuration Management Policy](change-and-configuration-management-policy.md).
5. The System Owner shall check each system against its baseline at a defined frequency and correct each drift.

#### Cloud and Hosting Environments

1. Cloud services shall be selected, configured, and exited as given in [Cloud Services Policy](cloud-services-policy.md). The shared-responsibility split shall be recorded for each service.
2. Information shall be hosted only in the approved regions. Unused regions shall be disabled where the service permits it.
3. Administrative access to the environments shall follow [Access Management Policy](access-management-policy.md). Administrators shall use named accounts and multi-factor authentication (MFA).
4. Programmatic access tokens and keys shall have an owner, a defined lifetime, and rotation before expiry.
5. Administrative access to servers shall go only through a hardened, monitored access path, for example a bastion host.
6. Storage volumes that hold information shall be encrypted as given in [Cryptography Management and Key Control](cryptography-management-and-key-control.md).

#### Network Security

1. Network domains shall be segregated by trust, sensitivity, and criticality. Production and development environments shall be in separate network segments.
2. Communication between domains shall go through controlled gateways, for example firewalls or filtering routers. The rules shall come from an assessment of the security requirements of each domain.
3. Services that are exposed to the internet shall go through a load balancer and a web application firewall, or an equivalent protection.
4. Wireless access shall be treated as an external connection until it passes a secure gateway. Guest wireless access shall be separate from internal networks.
5. Rules for the use of networks and network services shall state the allowed networks and services. They shall also state the authentication and authorisation requirements, the means of access, and the monitoring of use.
6. Each internal and external network service provider shall implement the agreed security features and service levels. The organization shall keep the right to audit the provider, or shall use independent attestations. The provider shall be monitored as given in [Supplier Management Policy](supplier-management-policy.md).
7. Network devices shall be hardened and administered as given in [Network Security Control](network-security-control.md).

#### Database Security

1. Production databases shall run only in the approved regions and environments.
2. Database storage and backups shall be encrypted.
3. Each application and each administrator shall use a separate database account. Shared database accounts are not permitted.
4. Database backup and retention shall follow [Backup Policy](backup-policy.md).

#### Cryptography

1. Information at rest and in transit shall be encrypted with algorithms and key lengths that [Cryptography Management and Key Control](cryptography-management-and-key-control.md) approves.
2. Cryptographic keys shall be generated, stored, rotated, and destroyed as given in the [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md). Only authorised personnel shall have access to keys.

#### Patch and Vulnerability Management

1. All systems, applications, and databases shall be scanned for vulnerabilities at a defined frequency and after significant change.
2. Each vulnerability shall be assessed and remediated within the times in the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md). These times depend on the severity.
3. Patches shall be tested and deployed through change management. Emergency patches shall follow the emergency change path.
4. A vulnerability that cannot be remediated in time shall have a documented exception (see Compliance & Exceptions).

#### Security Testing

1. Penetration tests shall take place at least annually and after significant change to the environment. Qualified internal or external testers shall do the tests to a recognised method.
2. Testers shall be independent of the systems that they test.
3. Each test finding shall be recorded, assessed, and remediated through the vulnerability process. The Chief Information Security Officer (CISO) shall be informed of each Critical or High finding without delay.
4. A service that supports a critical function shall have a vulnerability assessment before it goes into production. This also applies when it goes back into production after a significant change.
5. Audit and assurance tests on operational systems shall be planned and authorised, so that they do not disrupt the systems, as given in [Audit Testing Security Control](audit-testing-security-control.md).
6. An applicable law or regulation can require a resilience testing programme or threat-led penetration testing. In that case, the organization shall do this testing in the scope, frequency, and form that the law requires. Legal Counsel confirms whether such a requirement applies.

#### Data Leakage Prevention

1. Sensitive information shall be identified and classified as given in [Information Classification and Labelling Control](information-classification-and-labelling-control.md).
2. Channels for data leakage shall be monitored. Examples are email, file transfer, cloud upload, removable media, and mobile devices.
3. Data leakage prevention measures shall detect disclosure of sensitive information and shall block transfers that are not permitted.
4. A permitted export of sensitive information shall have the approval of the Asset Owner and shall be attributable to the user.
5. Sensitive information in backups shall be protected with encryption and access control.
6. Sensitive information shall be masked where users or test environments do not need the full data, as given in [Data Masking Control](data-masking-control.md).
7. [Data Leakage Prevention](data-leakage-prevention.md) gives the control detail.

#### Threat Intelligence

1. The organization shall collect and analyse threat intelligence from defined sources, for example vendor advisories, national CSIRT advisories, and special interest groups.
2. Relevant threat intelligence shall feed vulnerability handling, baseline updates, detection rules, and the risk assessment.
3. [Threat Intelligence Management](threat-intelligence-management.md) gives the control detail.

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually, and after a significant change in the environment or the threat landscape. The Chief Information Security Officer (CISO) approves it.

The implementing control [Configuration Management Control](configuration-management-control.md) measures the effectiveness of this policy in its Monitoring Specification. The ISMS Manager also measures the remediation times against the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md). Internal audits and the results of security testing also give evidence.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
