# Change and Configuration Management Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-2B48BA7E

This policy sets how the organization plans, approves, tests, implements, and reviews changes to its information processing facilities and information systems.

## Framework mapping

- ISO 27002: 8.9, 8.19, 8.32
- ISO 22301: 6.3
- NIS2: Article 21(2)(e), Article 21(3)
- PCI DSS: 2.2, 6.5.1
- SOC 2: CC5.2, CC7.1, CC8.1

## Template

### Introduction

This policy sets how the organization plans, approves, tests, implements, and reviews changes to its information processing facilities and information systems. It also sets how the organization defines and keeps the configurations of its hardware, software, services, and networks. Finally, it sets how the organization plans changes to its business continuity management system (BCMS). This policy does not name products.

### Objective

The objective of this policy is to make sure that each change is authorised, tested, and traceable. Each system also keeps its approved secure configuration.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Change Management Oversight](change-management-oversight.md) is within its threshold for two consecutive measurement periods. In the same periods, configuration drift is corrected within the times in the [Configuration Management Procedure](configuration-management-procedure.md). An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all changes to the production infrastructure, applications, databases, networks, and cloud services of the organization, and to their configurations. It also applies to changes to the BCMS. It applies to all personnel and suppliers that request, approve, or implement changes.

### Policy Requirements

#### Change Management

1. Each change shall be recorded in the change management system before it is implemented, as given in the [Change Control Procedure](change-control-procedure.md).
2. Each change record shall state the reason, the description, the affected systems, the security impact, the test plan, and the rollback plan.
3. The Change Manager shall classify each change as Standard, Normal, or Emergency, as given in the [Change Control Procedure](change-control-procedure.md).
4. Each change shall be approved by the authorised roles for its class before it is implemented. Standard changes use their pre-approval. Change approval does not accept residual risk. Residual risk acceptance follows [Risk Acceptance Criteria](risk-acceptance-criteria.md).
5. Each change shall be tested in an environment that is separate from production. The test shall show that the change has no adverse effect on security or operations.
6. Each change shall have a rollback plan that returns the system to a secure state when the change fails.
7. An Emergency change can be implemented before the normal approval, as given in the [Change Control Procedure](change-control-procedure.md). It shall be reviewed and approved retrospectively.
8. After implementation, the Change Manager shall confirm that the change achieved its purpose and that the affected security requirements are still met.

#### Configuration Management

1. Each asset class shall have an approved secure configuration template, as given in the [Hardening Policy](hardening-policy.md) and [Standard Configuration Templates](standard-configuration-templates.md).
2. Each system shall be configured from its template, as given in the [Configuration Management Procedure](configuration-management-procedure.md).
3. The configuration of each system shall be recorded. The record states the owner, the date of the last change, the version of the template, and the relation to other configurations.
4. A change to a configuration shall follow the change management process. The change shall be recorded in [Configuration Logs](configuration-logs.md).
5. Configurations shall be monitored for drift from the template. Drift shall be corrected within the times for its severity in the [Configuration Management Procedure](configuration-management-procedure.md).
6. The templates shall be reviewed at least annually and when new threats, vulnerabilities, or software versions need a change.

#### Software Installation

Software shall be installed on operational systems only as given in [Software Installation Management](software-installation-management.md) and the [Software Installation Procedure](software-installation-procedure.md).

#### Security in Acquisition and Maintenance

1. Changes that acquire, develop, or maintain systems shall consider the security requirements and the handling of vulnerabilities, as given in the [Secure Development Policy](secure-development-policy.md) and the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md).
2. Changes that bring in supplier products or services shall consider the vulnerabilities and the security practices of the supplier, as given in the [Supplier Management Policy](supplier-management-policy.md).

#### Changes to the BCMS

1. Changes to the BCMS shall be planned.
2. The plan shall consider these items:
   - The purpose of the change and its possible consequences.
   - The integrity of the BCMS.
   - The availability of resources.
   - The allocation or reallocation of responsibilities and authorities.
3. The Business Continuity Manager shall assess the effect of each such change on the business continuity plans and the response structure.

#### Roles & Responsibilities

| Role | Responsibilities |
|---|---|
| Chief Information Security Officer (CISO) | Approve this policy. Approve Emergency changes as given in the [Change Control Procedure](change-control-procedure.md). |
| ISMS Manager | Own and maintain this policy (Document Owner). Advise on security-relevant changes. |
| Change Manager | Run the change management process. Classify changes. Confirm the result of each change. |
| IT Manager | Approve Emergency changes as given in the [Change Control Procedure](change-control-procedure.md). |
| IT Operations Manager | Keep the configuration templates and records. Monitor configuration drift. |
| System Owner | Request and accept changes to the system. |
| Business Continuity Manager | Plan the changes to the BCMS. |

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An exception shall not permit an unrecorded change to a production system.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a significant change to the IT environment or a failed change with a material effect. The CISO approves it.

The implementing control [Change Management Oversight](change-management-oversight.md) measures the effectiveness of this policy in its Monitoring Specification. The ISMS Manager also measures the drift correction times against the [Configuration Management Procedure](configuration-management-procedure.md).

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
