# IT Security Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-E10FC72A

This policy sets how personnel of the organization use and protect endpoint devices and other IT resources.

## Framework mapping

- ISO 27002: 6.7, 7.7, 7.13, 7.14, 8.1, 8.7, 8.17, 8.23
- NIS2: Article 21(2)(i)
- PCI DSS: 1.2.1, 1.2.5
- SOC 2: CC6.6, CC6.7, CC6.8, C1.1

## Template

### Introduction

This policy sets how personnel of the organization use and protect endpoint devices and other IT resources. It covers endpoint devices, malware protection, web filtering, clock synchronisation, clear desk and clear screen, and remote working. It also covers equipment maintenance and the secure disposal or reuse of equipment. Network and server baselines are in the [Hardening Policy](hardening-policy.md). This policy does not name products.

### Objective

The objective of this policy is to protect endpoint devices and IT resources against malware and misuse. Information on them stays protected wherever personnel work.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Vulnerability Management Control](vulnerability-management-control.md) is within its threshold for two consecutive measurement periods. In the same periods, each Critical and High patch is applied within the times in the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md). An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all personnel, contractors, and other authorised users of the IT resources of the organization. It covers laptops, desktops, mobile devices, servers, network equipment, and cloud services that store or process information of the organization. It applies at the office, at home, and on the move.

### Policy Requirements

#### Endpoint Devices

1. Each endpoint device that accesses information of the organization shall be registered in the asset inventory, as given in [Asset Management Policy](asset-management-policy.md).
2. Endpoint devices shall be managed and configured as given in [Endpoint Device Security Control](endpoint-device-security-control.md). The configuration includes disk encryption, a screen lock after a short period of inactivity, a host firewall, and endpoint protection.
3. Operating systems and software shall be updated as given in the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md).
4. A personal device shall be used for work only when the Chief Information Security Officer (CISO) approved this use. The device shall meet the requirements of [Endpoint Device Security Control](endpoint-device-security-control.md).
5. Personnel shall report the loss or theft of a device to the IT service desk without delay. The IT Operations Manager shall then lock or wipe the device remotely where possible.

#### Malware Protection

1. Each endpoint device and each server shall run endpoint protection that is kept current, as given in [Malware Protection Control](malware-protection-control.md).
2. Files that are received over networks or on storage media shall be scanned for malware.
3. Software shall be installed only as given in the [Software Installation Procedure](software-installation-procedure.md). Unauthorised software shall be prevented or detected, for example with application allowlisting.
4. Personnel shall report suspected malware without delay, as given in the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).
5. Recovery from a malware attack shall be possible through the backups in the [Backup Policy](backup-policy.md).

#### Web Filtering

1. Access to websites that are known or suspected to be malicious shall be blocked, as given in [Web Filtering Control](web-filtering-control.md).
2. The blocked categories and domains shall be recorded in the [List of Prohibited Websites and Domains](list-of-prohibited-websites-and-domains.md).

#### Clock Synchronisation

The clocks of all systems shall be synchronised to approved reference time sources, as given in [Clock Synchronization Control](clock-synchronization-control.md).

#### Clear Desk and Clear Screen

1. Paper documents and storage media with Confidential or Restricted information shall be locked away when they are not in use. They shall always be locked away when the workplace is left.
2. Unattended endpoint devices shall be locked.
3. Printouts shall be collected from printers immediately.
4. Confidential or Restricted information on whiteboards and screens shall be removed when it is no longer needed.
5. [Clear Desk and Screen Compliance Check](clear-desk-and-screen-compliance-check.md) gives the checks.

#### Remote Working

1. Remote working shall follow [Remote Work Security Control](remote-work-security-control.md).
2. Remote access to the network of the organization shall use an encrypted connection and multi-factor authentication.
3. Personnel shall protect information at the remote workplace against unauthorised persons, including family members and the public. The clear desk and clear screen rules also apply there.
4. Only equipment that the organization approved shall be used for remote working.
5. Access rights and equipment for remote working shall be removed or returned when the remote working arrangement ends.

#### Network Security Controls

1. Configuration standards for network security controls shall be defined, implemented, and maintained, as given in the [Hardening Policy](hardening-policy.md) and [Network Security Control](network-security-control.md).
2. Each allowed service, protocol, and port shall be identified, approved, and have a defined business need.

#### Equipment Maintenance

1. Equipment shall be maintained as the supplier specifies, as given in the [Equipment Maintenance Programme](equipment-maintenance-programme.md).
2. Only authorised maintenance personnel shall repair equipment. Maintenance personnel on site shall be supervised. Remote maintenance shall be authorised and controlled.
3. Each fault and each maintenance activity shall be recorded in [Equipment Maintenance Records](equipment-maintenance-records.md).
4. Before equipment leaves the premises for maintenance, information on it shall be protected or deleted.
5. After maintenance, equipment shall be inspected for tampering and correct function.

#### Secure Disposal or Reuse of Equipment

Before equipment with storage media is disposed of or reused, information and licensed software on it shall be deleted, or the media shall be destroyed. [Secure Equipment Disposal and Reuse Control](secure-equipment-disposal-and-reuse-control.md) and the [Information Deletion Procedure](information-deletion-procedure.md) give the methods.

#### Roles & Responsibilities

| Role | Responsibilities |
|---|---|
| CISO | Approve this policy. Approve the use of personal devices. |
| ISMS Manager | Own and maintain this policy (Document Owner). Carry out the clear desk and clear screen checks. |
| IT Operations Manager | Manage and configure endpoint devices, endpoint protection, web filtering, and clock synchronisation. Lock or wipe lost devices. |
| IT Asset Manager | Register endpoint devices. Record maintenance and disposal. |
| Line Manager | Approve remote working and make sure that personnel follow this policy. |
| All users | Use IT resources only for authorised purposes. Protect devices and information. Report losses and suspected malware. |

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An exception shall not permit an unmanaged device to hold Confidential or Restricted information.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a material change to the IT environment, the working practices, or the threats. The CISO approves it.

The implementing control [Vulnerability Management Control](vulnerability-management-control.md) measures the effectiveness of this policy in its Monitoring Specification. The ISMS Manager also measures the patch times against the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md).

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
