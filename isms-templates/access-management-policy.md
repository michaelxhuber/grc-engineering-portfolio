# Access Management Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-18FABD34

This policy sets how the organization identifies users and non-person entities and authorises their access.

## Framework mapping

- ISO 27002: 5.3, 5.15, 5.16, 5.17, 5.18, 8.2, 8.4, 8.5, 8.11, 8.12, 8.18
- NIS2: Article 21(2)(c), Article 21(2)(e), Article 21(2)(i), Article 21(2)(j)
- NIST CSF: PR.AA
- CIS Controls v8: 6
- PCI DSS: 7.1, 7.2, 7.3, 8.1
- GDPR: Article 32
- SOC 2: CC5.2, CC6.1, CC6.2, CC6.3

## Template

### Introduction

This policy sets how the organization identifies users and non-person entities and authorises their access. It also sets how the organization protects authentication information, manages privileged access, and removes rights that are no longer justified. Access decisions shall be attributable, risk-based, least-privileged, and reviewable.

### Objective

The objective of this policy is to establish consistent, risk-based, and accountable requirements for access management across the organization.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Access and Identity Security Management](access-and-identity-security-management.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to:

- Workforce members, contractors, suppliers, customers, service accounts, workloads, devices, APIs, and other identities that access the organization information or resources.
- Logical and physical access where identity and authorisation controls protect information or systems.
- On-premises, cloud, SaaS, development, production, network, source-code, security, and administrative environments.
- Interactive, programmatic, emergency, temporary, federated, and remote access.

### Policy Requirements

#### Identity Principles
1. Each person shall use a unique identity attributable to them.
2. Shared identities are prohibited unless a documented technical or operational constraint requires them. Their use shall be approved, time-limited where feasible, and logged. Compensating controls shall make each use attributable to a person.
3. Non-person identities shall have a System Owner, a defined purpose, approved permissions, managed authenticators, review frequency, and expiry or recertification date.
4. Identity records shall be created from an authoritative source and reconciled with target systems.
5. Dormant, orphaned, duplicate, default, and unauthorised identities shall be identified and remediated.

#### Access Authorisation
1. Access shall be granted only for a documented business purpose. The Line Manager or sponsor and the Asset Owner or System Owner shall approve it.
2. Rights shall follow least privilege, need-to-know, role appropriateness, information classification, and segregation of duties.
3. Role-based or attribute-based models should be used where they improve consistency and reviewability.
4. Access shall have a defined start date and, for temporary, supplier, emergency, or project access, an expiry date.
5. Approval and technical implementation shall be segregated. Where this is infeasible, an independent post-provisioning review is required.
6. Access shall not be granted solely by copying another user's rights without validating the target role and conflicts.

#### Joiner, Mover, and Leaver Lifecycle
1. Joiner access shall not become active before the approved start date unless specifically authorised.
2. Role changes shall trigger review of existing rights before new rights are added. Incompatible or unnecessary rights shall be removed promptly.
3. Access for involuntary or high-risk departures shall be disabled at the time that the HR Manager and the Line Manager direct.
4. Other leaver access shall be disabled no later than the end of the person's authorised relationship with the organization.
5. Tokens, sessions, keys, certificates, recovery methods, physical credentials, delegated access, and privileged group membership shall be revoked or transferred as applicable.
6. Unowned data, processes, service accounts, and scheduled jobs shall be reassigned before identity deletion.

#### Privileged Access
1. Privileged rights shall be restricted to named authorised personnel and non-person identities with demonstrated operational need.
2. Administrators shall use separate standard and privileged identities.
3. Privileged access shall use multi-factor authentication and phishing-resistant authentication where supported and proportionate to risk.
4. Standing privilege shall be minimised. Just-in-time, just-enough, approval-based, or time-bound elevation should be used for high-risk systems.
5. Privileged sessions and significant administrative actions shall be logged and monitored. Session recording shall be used where justified by risk, privacy, and legal requirements.
6. Emergency access shall be controlled, monitored, expire automatically, and receive retrospective review.

#### Authentication
1. Authentication strength shall be selected according to information classification, threat, privilege, transaction risk, user population, and recovery risk.
2. Multi-factor authentication is required for privileged access, remote administrative access, access to sensitive or critical services, and other scenarios designated by risk assessment.
3. Phishing-resistant authentication shall be offered for high-value services and required for privileged or high-risk access where technically feasible.
4. Password-only authentication shall not be used where the assessed assurance requirement demands multiple factors.
5. Password controls shall follow current approved guidance. This guidance requires long passwords or passphrases and blocks compromised passwords. It does not require arbitrary composition rules or periodic change, unless compromise or risk justifies a change.
6. Authentication information shall be protected in transit and storage, never exposed in clear text, and issued or reset only after appropriate identity verification.
7. Account recovery shall not be materially weaker than normal authentication. Knowledge-based security questions shall not be used as a primary recovery mechanism.
8. Session lifetime, inactivity timeout, reauthentication, and step-up authentication shall reflect the assurance level and risk of the activity.

#### Access Reviews
1. Asset Owners and System Owners shall review access at a risk-based frequency and after significant events.
2. Privileged, supplier, emergency, dormant, and conflicting access shall receive enhanced scrutiny.
3. Reviews shall compare authoritative identity status, approved role, current entitlements, actual use where available, and segregation-of-duties rules.
4. Reviewers shall explicitly confirm, modify, revoke, or escalate each material entitlement. Silence is not approval.
5. Revocation actions shall be tracked to completion and independently verified.

#### Source Code and Administrative Utilities
1. Source-code access shall be limited by repository, project, branch, environment, and role.
2. Protected branches, peer review, signed or attributable changes, and separation of development and production authority shall be applied according to risk.
3. Privileged utility programs capable of bypassing controls shall be inventoried, restricted, authorised, logged, and reviewed.
4. Unnecessary default, vendor, diagnostic, and utility access shall be disabled or removed.

#### Data Masking and Leakage Prevention
1. Users shall see sensitive information in full only when their role needs it. Other users shall see masked data, as given in [Data Masking Control](data-masking-control.md).
2. Access rights shall restrict the export, copy, and upload of sensitive information. [Hardening Policy](hardening-policy.md) and [Data Leakage Prevention](data-leakage-prevention.md) set the leakage prevention requirements.

#### Logging and Monitoring
Authentication events, failed attempts, lockouts, privilege changes, provisioning, revocation, emergency access, and significant administrative actions shall be logged according to the [Logging and Monitoring Policy](logging-and-monitoring-policy.md). Monitoring shall identify suspicious, stale, orphaned, excessive, or anomalous access.

#### Roles & Responsibilities
| Role | Responsibilities |
|---|---|
| Chief Information Security Officer (CISO) | Approve this policy, the access principles, and the risk-based authentication requirements. Decide material escalations. |
| ISMS Manager | Own and maintain this policy (Document Owner). |
| Control Owner of [Access and Identity Security Management](access-and-identity-security-management.md) | Maintain identity lifecycle processes, authoritative integrations, access models, authentication standards, and access evidence. |
| Asset Owner | Define roles and entitlements. Approve access based on business need and classification. Review continued need. |
| System Owner | Implement and monitor access controls. Maintain entitlement inventories. Support reviews and timely revocation. |
| Line Manager or sponsor | Confirm identity, employment or contractual status, role, need, duration, and changes that affect access. |
| HR Manager | Give authoritative joiner, mover, and leaver events without delay. |
| IT Operations Manager | Provision approved rights, maintain technical controls, keep approval separate from implementation, and keep evidence. |
| Users | Protect authenticators, use only assigned identities, comply with acceptable-use requirements, and report compromise or unexpected access. |
| Internal ISMS Auditor | Independently test design and operating effectiveness. |

No person shall approve their own access. Privileged access, conflicting duties, and exceptional access require independent approval.

#### Compliance & Exceptions
Each exception requires a documented business need, a risk assessment, compensating controls, an owner, and an expiry date. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An exception shall not permit anonymous privileged access or prevent attribution of high-risk activity.

Suspected credential compromise, unauthorised access, orphaned privilege, or material segregation conflict shall be treated as a security event and escalated promptly.

### Monitoring and Review

The Control Owner of [Access and Identity Security Management](access-and-identity-security-management.md) shall report to the CISO at least quarterly. The report covers joiner, mover, and leaver timeliness, review completion, dormant and orphaned accounts, and privileged access. It also covers MFA coverage, failed revocations, exceptions, and material access incidents.

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a material change in identity architecture, threats, regulation, business, or technology. The CISO approves it.

The implementing control [Access and Identity Security Management](access-and-identity-security-management.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
