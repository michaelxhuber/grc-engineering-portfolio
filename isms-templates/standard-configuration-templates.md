# Standard Configuration Templates

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-80823A14

This record is the register of approved secure configuration baselines of the organization.

## Framework mapping

- ISO 27002: 8.9, 8.8
- CIS Controls v8: 4
- NIST CSF: PR.PS-01
- SOC 2: CC5.2, CC7.1

## Template

### Purpose

This record is the register of approved secure configuration baselines of the organization. Each asset class is built from and checked against its baseline. The [Configuration Management Procedure](configuration-management-procedure.md) sets the process. This record supports ISO/IEC 27002:2022 8.9.

### Scope

All asset classes within the ISMS boundary of the organization that have a secure configuration baseline: servers, workstations, network devices, and cloud instances. It applies to new deployments and to the monthly drift scans of existing systems.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) is the canonical role abbreviation in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| IT Operations Manager | Record Owner. Derives and maintains the baselines, keeps them versioned in a protected repository, and authorises corrections. |
| ISMS Manager | Reviews each new or changed baseline for security. Audits the configuration at least every six months. |
| IT Manager | Approves each baseline. |
| System Owner | Is consulted on the baselines of the system and owns its exceptions. |
| CISO | Is informed of baseline changes. Approves this record template and template changes. |

### Hardening Baseline Register

The rows below are examples. They are not company facts.

| Baseline ID | Asset Class | OS / Platform Version | Benchmark and Version | Key Settings Summary | Security Review (ISMS Manager) | Approved By (IT Manager) | Version and Effective Date | Last Reviewed |
|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] BL-001 | Windows Server | Windows Server 2022 | CIS Benchmark Level 2 (Server) v{version} | Password and lockout policy, audit policy, service hardening, RDP controls, Defender configuration, SMBv1 disabled | 2025-01-10 | 2025-01-14 | v1.0, 2025-01-15 | 2026-01-15 |
| [EXAMPLE] BL-002 | Linux Server | Ubuntu 22.04 LTS | CIS Benchmark Level 1 (Server) v{version} | SSH hardening, PAM password policy, sysctl hardening, auditd, unnecessary services removed, host firewall | 2025-01-10 | 2025-01-14 | v1.0, 2025-01-15 | 2026-01-15 |
| [EXAMPLE] BL-003 | Network devices | Cisco IOS 15.x / IOS-XE 17.x | CIS Cisco IOS Benchmark v{version} | AAA with TACACS+, SSH v2 only, Telnet disabled, authenticated NTP, SNMPv3, central logging | 2025-02-24 | 2025-02-27 | v1.0, 2025-03-01 | 2026-03-01 |
| [EXAMPLE] BL-004 | Cloud VM | AWS EC2 (Amazon Linux 2023 / Ubuntu) | CIS Amazon Linux Benchmark v{version}; AWS Foundational Security Best Practices | IMDSv2, Session Manager access without SSH key pairs, monitoring agent, encrypted volumes, no public IP without approval | 2025-03-25 | 2025-03-28 | v1.0, 2025-04-01 | 2026-04-01 |
| [EXAMPLE] BL-005 | Cloud VM | Azure Virtual Machines (Windows Server 2022) | CIS Microsoft Azure Foundations Benchmark v{version} | Defender for Servers, disk encryption with a customer-managed key, monitoring agent, JIT VM access, no direct RDP or SSH from the internet | 2025-03-25 | 2025-03-28 | v1.0, 2025-04-01 | 2026-04-01 |

### Baseline Summaries

Where a baseline setting differs from its benchmark, record the reason. The password settings below follow the [Authentication Information Allocation and Management Process](authentication-information-allocation-and-management-process.md), which does not permit periodic password change without a documented risk reason.

#### BL-001 — Windows Server 2022

| Setting Category | Key Configuration | Benchmark Reference |
|---|---|---|
| Password Policy | Minimum length 15 characters for single-factor passwords (8 only within MFA), as the [Authentication Information Allocation and Management Process](authentication-information-allocation-and-management-process.md) requires; history 24; no periodic expiry (change on compromise, recovery, or another documented risk reason). Deviation from the CIS maximum-age setting, approved with the baseline. | CIS 1.1.x |
| Account Lockout | Lockout after 5 failed attempts; lockout duration 15 minutes | CIS 1.2.x |
| Audit Policy | Logon and logoff, object access, privilege use, policy change, and system events audited for success and failure | CIS 17.x |
| Remote Access | RDP only through the approved jump server; NLA required; idle session timeout 15 minutes | CIS 18.x |
| Services | Telnet, FTP, IIS (if not required), and Print Spooler (on non-print servers) disabled | CIS 5.x |
| Endpoint Protection | Real-time protection, cloud-delivered protection, and tamper protection on | CIS 18.9.x |
| SMB | SMBv1 disabled; SMB signing required | CIS 18.3.x |
| Host Firewall | Enabled on all profiles; default deny inbound; logging on | CIS 9.x |

#### BL-002 — Ubuntu Linux 22.04 LTS

| Setting Category | Key Configuration | Benchmark Reference |
|---|---|---|
| SSH | PermitRootLogin no; MaxAuthTries 4; X11Forwarding no; PasswordAuthentication no (keys only); AllowTcpForwarding no | CIS 5.2.x |
| PAM Password Policy | Minimum length 15 for single-factor passwords; complexity through libpam-pwquality; history 24; no periodic expiry (deviation from the CIS maximum-age setting, approved with the baseline) | CIS 5.3.x |
| Filesystem | /tmp, /var/tmp, and /home on separate partitions with noexec and nosuid; sticky bit on world-writable directories | CIS 1.1.x |
| Network (sysctl) | IP forwarding off; ICMP redirects off; TCP SYN cookies on; source routing off | CIS 3.2.x |
| Logging (auditd) | auditd active; rules for privileged commands, file access, and authentication events | CIS 4.1.x |
| Unnecessary Services | Avahi, CUPS, DHCP server, LDAP server, rsh, talk, and telnet removed if not required | CIS 2.1.x |
| Host Firewall | Enabled; default deny inbound; logging on | CIS 3.5.x |
| sudo | Dedicated admin group only; sudo log file configured | CIS 5.4.x |

#### BL-003 — Cisco IOS / IOS-XE Network Devices

| Setting Category | Key Configuration | Benchmark Reference |
|---|---|---|
| Authentication | AAA with TACACS+; strong local fallback account; enable secret with type 9 (scrypt) hashing | CIS 1.1.x |
| Remote Access | SSH v2 only; Telnet disabled on all VTY lines; management access only from the Management Zone in [Network Plan](network-plan.md) | CIS 1.3.x |
| Password Storage | Type 9 (scrypt) hashing for enable and local passwords | CIS 1.2.x |
| NTP | NTP authentication on; at least 2 approved internal NTP sources | CIS 2.2.x |
| SNMP | SNMPv1 and v2c disabled; SNMPv3 with authPriv | CIS 2.4.x |
| Logging | Logging to the central log platform; NTP-synchronised timestamps; buffered logging | CIS 3.1.x |
| Banner | Login banner with an authorised-use warning | CIS 1.4.x |

#### BL-004 — AWS EC2 Instances

| Setting Category | Key Configuration | Benchmark Reference |
|---|---|---|
| Instance Metadata | IMDSv2 enforced; IMDSv1 disabled through an organisation policy | AWS Foundational Security Best Practices |
| Access | No SSH key pairs on production instances; access through Session Manager only | CIS AWS |
| Monitoring | Monitoring agent installed; VPC Flow Logs on for production VPCs; logs sent to the central log platform | CIS AWS |
| Storage Encryption | All volumes encrypted with a customer-managed KMS key; unencrypted volume creation blocked by policy | CIS AWS |
| Network Exposure | No public IP on production instances without an approved change and ISMS Manager security review; security groups limited to required ports | CIS AWS |
| Patch Management | Patch manager configured; patches applied within the deadlines of the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md) | Procedure |

#### BL-005 — Azure Virtual Machines (Windows Server 2022)

| Setting Category | Key Configuration | Benchmark Reference |
|---|---|---|
| Defender for Servers | Plan 2 enabled on all production VMs | CIS Azure; MCSB |
| Disk Encryption | Encryption with a customer-managed key in Key Vault | CIS Azure |
| Monitoring Agent | Monitoring agent deployed; logs sent to the central log platform | CIS Azure |
| Just-in-Time Access | JIT VM access on; RDP and SSH ports blocked by default; each JIT request needs System Owner approval | CIS Azure |
| Remote Access | No direct RDP or SSH from the internet; access through Azure Bastion with MFA | CIS Azure; MCSB |
| Patch Management | Update management configured; patches applied within the deadlines of the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md) | Procedure |

### Completion Instructions

- **Baseline ID**: Format `BL-[SEQ]`. A new asset class needs an approved baseline before production deployment.
- **Benchmark and Version**: Name the benchmark and its version. Review the baseline within 30 days of a vendor advisory, vulnerability finding, or threat report that affects it.
- **Drift and exceptions**: Monthly scans compare each system with its baseline. Drift is corrected by the drift-severity deadlines in the [Configuration Management Procedure](configuration-management-procedure.md). A system that cannot meet its baseline needs an exception in the risk register, as that procedure requires.
- **Update frequency**: Review each baseline at least every 12 months.

### Retention and Protection

Keep the baselines versioned in the protected repository. Archive superseded versions; do not delete them while they are needed as audit evidence. Retain them according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Give access only to the IT Operations Manager, authorised administrators, the ISMS Manager, the IT Manager, and the CISO.

### Corrections

Change a baseline only through a new approved version. Record the prior setting, the new setting, the reason, the reviewer, and the approval.

### Exceptions

Record each missing baseline or overdue review as a deviation with an owner and a target date. Exceptions for systems follow the [Configuration Management Procedure](configuration-management-procedure.md). The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
