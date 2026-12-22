# Physical Security Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-76492AEF

This policy sets how the organization protects its sites, facilities, equipment, and storage media against unauthorised physical access, damage, theft, and environmental threats.

## Framework mapping

- ISO 27002: 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.8, 7.9, 7.10, 7.12
- NIS2: Article 21(2)(i)
- PCI DSS: 9.1
- SOC 2: CC6.4, CC6.5, CC6.7, A1.2

## Template

### Introduction

This policy sets how the organization protects its sites, facilities, equipment, and storage media against unauthorised physical access, damage, theft, and environmental threats. It covers the premises of the organization and its assets off the premises.

### Objective

The objective of this policy is to make sure that only authorised persons get physical access to the facilities and assets of the organization. These facilities and assets are also protected against physical and environmental threats.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Physical Entry Security Control](physical-entry-security-control.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all sites that the organization owns or leases, and to the equipment and storage media of the organization on and off the premises. It applies to all personnel, contractors, visitors, and third parties with physical access to these sites or assets.

### Policy Requirements

#### Security Perimeters

1. Security perimeters shall protect the areas that contain information and other associated assets. Their design shall follow a risk assessment of the threats and the value of the assets inside.
2. The perimeters shall be documented in [Security Perimeter Plans](security-perimeter-plans.md) and audited as given in [Physical Security Perimeter Audit](physical-security-perimeter-audit.md).

#### Physical Entry

1. Only authorised persons shall enter secure areas. Entry shall be controlled and recorded, as given in [Physical Entry Security Control](physical-entry-security-control.md).
2. Physical access rights shall be reviewed regularly and removed when they are no longer needed.
3. Visitors shall be registered in the [Visitor Logs](visitor-logs.md), wear a visible badge, and be escorted in secure areas.
4. Delivery and loading areas shall be separated from information processing facilities where possible, as given in the [Inspecting Incoming Deliveries Procedure](inspecting-incoming-deliveries-procedure.md).

#### Offices, Rooms, and Facilities

1. Offices, rooms, and facilities shall be designed and protected as given in [Secure Facility Management](secure-facility-management.md).
2. Facilities with critical systems shall not show signs of their purpose.

#### Physical Security Monitoring

Premises shall be monitored for unauthorised physical access, for example with alarms and video surveillance, as given in [Physical Security Monitoring Control](physical-security-monitoring-control.md). Video surveillance shall follow the [Privacy Policy](privacy-policy.md).

#### Physical and Environmental Threats

1. Protection against natural disasters, fire, flooding, and other physical and environmental threats shall follow a risk assessment, as given in [Secure Facility Management](secure-facility-management.md).
2. Emergency plans shall be kept current and exercised.

#### Working in Secure Areas

Work in secure areas shall follow the [Working in Secure Areas Procedure](working-in-secure-areas-procedure.md). Unsupervised work in secure areas shall be avoided.

#### Equipment Siting and Protection

Equipment shall be sited and protected to reduce the risks from physical and environmental threats and from unauthorised access, as given in [Equipment Security and Protection](equipment-security-and-protection.md).

#### Assets Off the Premises

1. The Line Manager shall authorise the use of equipment and storage media off the premises. The removal shall be recorded.
2. Equipment and storage media off the premises shall not be left unattended in public or unsecured places.
3. Off-premises assets shall be protected as given in [Off-Premises Asset Security Control](off-premises-asset-security-control.md).

#### Storage Media

1. Storage media shall be managed through their life cycle of acquisition, use, transport, and disposal, as given in [Storage Media Lifecycle Management](storage-media-lifecycle-management.md).
2. Removable storage media shall be registered and used only where the business needs them.
3. Storage media with Confidential or Restricted information shall be encrypted.
4. Storage media shall be reused or disposed of securely, as given in the [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md).

#### Cabling Security

Power and telecommunications cables shall be protected from interception, interference, and damage, as given in [Cabling Security Control](cabling-security-control.md). Power cables shall be separated from communications cables.

#### Cardholder Data Environment

Physical access to systems in the cardholder data environment shall be restricted and monitored, as PCI DSS requirement 9 requires. The roles and processes for this physical security shall be documented.

#### Roles & Responsibilities

| Role | Responsibilities |
|---|---|
| Chief Information Security Officer (CISO) | Approve this policy. |
| ISMS Manager | Own and maintain this policy (Document Owner). |
| Facilities Manager | Run the physical security controls, the access control system, and the video surveillance. Review the physical access rights. |
| Line Manager | Authorise physical access and the use of assets off the premises. |
| IT Asset Manager | Record equipment and storage media that leave the premises. |
| All personnel | Protect assets, escort visitors, and report physical security events. |

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. A breach of this policy can lead to disciplinary action.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a significant change to the sites, the threats, or a physical security incident. The CISO approves it.

The implementing control [Physical Entry Security Control](physical-entry-security-control.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
