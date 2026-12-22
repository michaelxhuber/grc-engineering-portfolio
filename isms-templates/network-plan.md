# Network Plan

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-71AA5C12

This record documents the network zones of the organization, the controls at each boundary, the remote access methods, and the perimeter controls.

## Framework mapping

- ISO 27002: 8.20, 8.22, 8.21, 8.23
- CIS Controls v8: 12
- NIST CSF: PR.IR-01
- SOC 2: CC6.1, CC6.6

## Template

### Purpose

This record documents the network zones of the organization, the controls at each boundary, the remote access methods, and the perimeter controls. [Network Segregation Control](network-segregation-control.md) requires an approved zone model. This record supports ISO/IEC 27002:2022 8.20 and 8.22.

### Scope

All networks that the organization owns or manages: on-premises LAN and WAN, DMZ segments, cloud virtual networks, OT networks, and remote access infrastructure. It applies to all systems, devices, and users that connect to these networks.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) is the canonical role abbreviation in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| IT Operations Manager | Record Owner. Maintains the network plan and the zone register, and authorises corrections. |
| System Owner | Owns the virtual network constructs of cloud services and approves access to the systems. |
| ISMS Manager | Approves zone changes with the IT Operations Manager. Reviews new remote access methods for security. Gives security approval for privileged access. |
| CISO | Approves the zone model and each change to it. Approves this record template and template changes. |

### Network Zones Register

The rows below are examples. They are not company facts. The trust level is a separate scale for zone design: Untrusted, Low, Medium, High, Privileged, and Isolated. It is not a risk level.

| Zone ID | Zone Name | Purpose | Trust Level | VLAN ID | Subnet (example) | Controls Applied | Representative Systems |
|---|---|---|---|---|---|---|---|
| [EXAMPLE] Z-01 | Corporate LAN | End-user computing | Medium | VLAN 10 | 10.10.10.0/24 | NAC, endpoint protection, DNS filtering, web proxy, IDS | Workstations, IP phones |
| [EXAMPLE] Z-02 | Server zone | Internal application and file servers | High | VLAN 20 | 10.10.20.0/24 | Firewall restrictions, IDS/IPS, vulnerability scanning, no direct internet | ERP, file servers |
| [EXAMPLE] Z-03 | DMZ | Internet-facing services | Low | VLAN 30 | 10.10.30.0/24 | WAF, reverse proxy, strict inbound and outbound firewall rules, IDS/IPS | Web servers, mail relay, public API gateway |
| [EXAMPLE] Z-04 | Management zone | Out-of-band management and administration | Privileged | VLAN 40 | 10.10.40.0/24 | Jump server, MFA, no end-user access, session recording | Network devices, server management interfaces, hypervisors |
| [EXAMPLE] Z-05 | Guest Wi-Fi | Visitor internet access | Untrusted | VLAN 50 | 192.168.50.0/24 | No route to internal zones, bandwidth cap, captive portal | Visitor devices |
| [EXAMPLE] Z-06 | OT | Building and plant automation (BIA-09) | Isolated | VLAN 60 | 172.16.60.0/24 | Physical or logical separation, unidirectional gateway, no dependency on corporate patching | SCADA, PLCs, HMI |
| [EXAMPLE] Z-07 | Cloud (AWS VPC) | Cloud-hosted workloads | High | N/A (security groups) | 10.20.0.0/16 | Security groups, network ACLs, threat detection, audit logging, no public subnets for data tiers | Application servers, managed databases |

### Segmentation Principles

1. **Least connectivity**: Traffic between zones is denied by default. Only approved flows with a business justification are permitted, through documented firewall rules.
2. **Defence in depth**: At least one inspection control protects each zone boundary: firewall, IDS/IPS, or WAF.
3. **Separate management plane**: Administration of network devices and servers goes through the Management zone (Z-04) and a dedicated jump server. Direct administration from the Corporate LAN is prohibited.
4. **Guest isolation**: Guest Wi-Fi (Z-05) has no route to any internal zone.
5. **OT isolation**: OT networks (Z-06) are physically or logically separated from IT networks. Any integration uses a unidirectional gateway.
6. **Cloud parity**: Cloud networks apply the same principles with native constructs. No workload is in a publicly routable subnet without a WAF or load balancer in front of it.
7. **Verification**: Test at the documented frequency that traffic outside approved flows is blocked, as given in [Network Segregation Control](network-segregation-control.md).

### Remote Access Methods

| Method | MFA | Approval | Logging | Permitted Users | Notes |
|---|---|---|---|---|---|
| [EXAMPLE] Corporate VPN | Yes: authenticator app or hardware token | Access request approved by the Line Manager and the System Owner, as given in the access procedures | VPN logs on the central log platform | Employees and approved contractors | Default method; split tunnelling disabled |
| [EXAMPLE] Privileged access workstation with VPN | Yes: FIDO2 hardware token | System Owner approval and ISMS Manager security approval, as given in [Privileged Access Rights Management](privileged-access-rights-management.md) | Enhanced logging and session recording | Administrators with approved privileged rights | Required for all privileged remote administration |
| [EXAMPLE] Vendor remote access portal | Yes: vendor MFA and the organization one-time code | System Owner approval for each session | Session recording, retained per [System Access Logs](system-access-logs.md) | Named vendor contacts | Time-limited sessions; access removed after each task |
| [EXAMPLE] Cloud console (AWS and Azure) | Yes: SSO with MFA | System Owner approval for role assignment; ISMS Manager security approval for privileged roles | Cloud audit logs on the central log platform | Cloud operations administrators | Roles reviewed each quarter; no permanent admin keys |

### Perimeter Control Inventory

| Control Type | Product / Solution | Location | Owner | Last Review | Next Review | Notes |
|---|---|---|---|---|---|---|
| [EXAMPLE] Next-generation firewall | [Vendor / Model] | Internet perimeter and zone boundaries | IT Operations Manager | 2025-12-01 | 2026-06-01 | Rule set reviewed every 6 months and after an incident |
| [EXAMPLE] Web application firewall | [Vendor / Model] | DMZ ingress | IT Operations Manager | 2026-01-15 | 2026-07-15 | Rules updated monthly; blocking mode |
| [EXAMPLE] Intrusion detection and prevention | [Vendor / Model] | Server zone and DMZ | SOC Lead | 2026-02-01 | 2026-08-01 | Signature updates automated; tuning reviewed monthly |
| [EXAMPLE] Network access control | [Vendor / Model] | Corporate LAN | IT Operations Manager | 2025-11-01 | 2026-05-01 | Posture check: endpoint protection, patch level, disk encryption |
| [EXAMPLE] DNS filtering | [Vendor / Model] | All zones | IT Operations Manager | 2026-01-01 | 2026-07-01 | Linked to web filtering and threat intelligence |
| [EXAMPLE] DDoS mitigation | [Vendor / CDN service] | Internet perimeter | IT Operations Manager | 2026-01-01 | 2026-07-01 | Cloud scrubbing service above a defined traffic threshold |

### Completion Instructions

- **Zone Register**: Update when a zone is created, its purpose changes, or its controls change materially, through the [Change Control Procedure](change-control-procedure.md). Changes must be approved by the IT Operations Manager and ISMS Manager. The CISO approves each change to the zone model, as given in [Network Segregation Control](network-segregation-control.md).
- **Remote access**: A new remote access method needs a security risk assessment before deployment and must be listed here.
- **Update frequency**: Review the full plan every 12 months. Update within 5 business days of a network architecture change.

### Retention and Protection

Keep the current version and the diagrams in the approved ISMS repository with access on a need-to-know basis. Archive superseded versions. Retain them according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Corrections

Change the plan only through a new approved version. Record the prior value, the new value, the reason, the actor, the date, and the approval.

### Exceptions

A flow, zone, or remote access method that does not meet these principles needs a documented exception with compensating controls, an owner, and an expiry. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
