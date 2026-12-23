# Secure Development Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-6B2632BF

This policy sets the security requirements for the development of software and web applications at the organization.

## Framework mapping

- ISO 27002: 5.8, 8.25, 8.26, 8.27, 8.28, 8.29, 8.31, 8.33
- NIS2: Article 21(2)(e), Article 21(3)
- NIST CSF: PR.PS-06
- CIS Controls v8: 16
- PCI DSS: 6.1, 6.2, 6.5
- SOC 2: CC5.2, CC8.1

## Template

### Introduction

This policy sets the security requirements for the development of software and web applications at the organization. Security shall be part of each phase, from requirements and design to deployment and maintenance. The principles are security by design, security by default, and defence in depth.

### Objective

The objective of this policy is to set consistent, risk-based, and accountable requirements for secure development across the organization.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Secure Development Lifecycle Control](secure-development-lifecycle-control.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all software and web application development for the organization. It applies to in-house development, to suppliers that develop for the organization, and to projects that change information systems.

### Policy Requirements

#### Secure Development Lifecycle

1. Each development project shall follow a secure software development lifecycle (SDLC). [Secure Development Lifecycle Control](secure-development-lifecycle-control.md) gives the control detail.
2. Security requirements shall come from the risk assessment, the classification of the information, and the applicable legal and contractual obligations. They shall be specified before design.
3. Each project shall include information security activities, as given in [Information Security Integration in Project Management](information-security-integration-in-project-management.md).
4. Threat modelling shall take place in the design phase for each new system and each significant change.
5. The system architecture shall apply secure engineering principles, as given in [Secure System Engineering Control](secure-system-engineering-control.md).

#### Secure Coding

1. Developers shall apply secure coding practices that prevent common vulnerabilities, for example injection and cross-site scripting. [Secure Coding Control](secure-coding-control.md) gives the coding standard.
2. Code shall follow the principles of least privilege and fail securely.
3. Each change shall have a security code review before it is merged. A second person shall do the review.
4. Developers shall complete secure coding training at a defined frequency.
5. Each new component shall use a memory-safe language. A new component in a memory-unsafe language, for example C or C++, needs an exception (see Compliance & Exceptions). Each change to code in a memory-unsafe language, in a new or an existing component, shall have the compensating controls in [Secure Coding Control](secure-coding-control.md).
6. Each owned component in a memory-unsafe language shall have a memory-safety roadmap. The roadmap states which parts move to a memory-safe language, and when.

#### Security Testing

1. Static and dynamic security testing shall take place in the development pipeline.
2. A penetration test or an equivalent security test shall take place before a new web application goes into production, and after a significant change.
3. Each Critical or High finding shall be resolved before release. Each other finding shall be remediated within the times in the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md). A Medium or Low finding that is not remediated before release needs an exception (see Compliance & Exceptions).

#### Separation of Environments and Test Information

1. Development, test, and production environments shall be separate, as given in [Environment Segregation Control](environment-segregation-control.md). No environment shall trust another environment automatically.
2. Test environments shall have access controls at the same level as the production environment when they hold production information.
3. Production information shall be used for testing only when it is approved. Sensitive information shall be removed or masked before use.
4. Each copy of production information into a test environment shall be logged.
5. Production information shall be deleted from the test environment when the test is complete. [Test Information Security Management](test-information-security-management.md) gives the control detail.

#### Third-Party Components and Outsourced Development

1. Each third-party component shall have a security assessment before it is used. The Chief Information Security Officer (CISO) or a delegate shall approve its use.
2. Third-party components shall be inventoried and kept up to date. New vulnerabilities in components shall be handled through the vulnerability process.
3. Suppliers that develop for the organization shall apply security engineering practices that meet this policy. [Outsourced Development Oversight](outsourced-development-oversight.md) gives the control detail.
4. Each supplier of critical software shall be asked for its memory-safety roadmap. [Supplier Security Control](supplier-security-control.md) gives how the roadmap is assessed and how a missing or weak roadmap is recorded as a risk.

#### Web Application Protection

Web applications that are exposed to the internet shall be protected by a web application firewall (WAF) or an equivalent protection. The WAF configuration shall allow only the functions that the application needs.

#### Compliance & Exceptions

Compliance with this policy is mandatory for all development teams and suppliers. Each exception shall be documented, risk-assessed, and time-limited. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. A breach of this policy can lead to disciplinary action.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a significant change in threats or technology. The Chief Information Security Officer (CISO) approves it.

The implementing control [Secure Development Lifecycle Control](secure-development-lifecycle-control.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
