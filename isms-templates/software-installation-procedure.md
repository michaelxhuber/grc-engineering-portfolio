# Software Installation Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-388858B1

This procedure implements ISO/IEC 27002 8.19 (installation of software on operational systems) for the organization.

## Framework mapping

- ISO 27002: 8.19, 8.8, 5.9
- NIS2: Article 21(2)(e)
- NIST CSF: DE.CM-09, ID.AM-02, PR.AA-05, PR.PS-01, PR.PS-05
- SOC 2: CC6.8, CC7.1

## Template

### Purpose

This procedure implements ISO/IEC 27002 8.19 (installation of software on operational systems) for the organization. It sets how the organization requests, assesses, approves, installs, records, and removes software on its systems. Only approved, licensed, and assessed software is installed, and only by authorised personnel. [Software Installation Management](software-installation-management.md) gives the control detail.

### Objective

- Install 100% of software only after a licence check, a security assessment or an Approved Software List entry, and an approval.
- Record 100% of installations and removals in [Information and Asset Inventory](information-and-asset-inventory.md) within 2 business days.
- Remove or approve each unauthorised installation within 5 business days after it is found.

**Measure of achievement.** This procedure meets its objective in a period when these three conditions are true:

- 100% of executions produce every applicable output in Outputs & Records. The record of an execution states why an output does not apply.
- At least 95% of executions complete within the timescales in Procedure.
- No execution is missing its evidence.

The IT Operations Manager records each shortfall as a deviation. The IT Operations Manager raises a recurring shortfall as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure applies to all software installations on systems that the organization operates or manages: laptops, desktops, mobile devices, servers, virtual machines, and cloud instances. It covers first installations, version upgrades, and removals.

Patches and security updates follow the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md) and the [Change Control Procedure](change-control-procedure.md). Cloud services follow the [Cloud Services Policy](cloud-services-policy.md).

### Roles & Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Submit a software request | Requestor | Line Manager | None | IT Operations Manager |
| Approve the business need | Line Manager | Line Manager | Requestor | IT Operations Manager |
| Check the licence | IT Asset Manager | IT Asset Manager | IT Operations Manager | Requestor |
| Assess the security of new software | ISMS Manager | ISMS Manager | IT Operations Manager | Requestor |
| Keep the Approved Software List | ISMS Manager | Chief Information Security Officer (CISO) | IT Asset Manager; IT Operations Manager | All staff |
| Approve installations on production systems | Approvers in the [Change Control Procedure](change-control-procedure.md) | Change Manager | ISMS Manager; System Owner | Requestor |
| Install and test the software | IT Operations Manager | IT Operations Manager | System Owner | Requestor |
| Record the installation or removal | IT Asset Manager | IT Asset Manager | IT Operations Manager | ISMS Manager |
| Reconcile installed software and remove unauthorised software | IT Operations Manager | IT Manager | ISMS Manager; IT Asset Manager | Line Manager of the user |

[Roles and Responsibilities](roles-and-responsibilities.md) defines each role. The IT Operations Manager is the Process Owner and the Document Owner of this procedure. The requestor is the person who needs the software.

### Prerequisites & Inputs

- The software request in the IT service management system.
- The Approved Software List.
- The licence records in [Information and Asset Inventory](information-and-asset-inventory.md).
- The vulnerability information from the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md).
- The change records from the [Change Control Procedure](change-control-procedure.md).

### Procedure

#### Phase 1: Request

1.1 Each request for a new installation or a major version upgrade shall go through the IT service management system. Requests by phone or email alone are not accepted.

1.2 The request states the software and its version, the vendor, the business need, the target systems, the number of licences, and the highest classification of the information that the software will process.

1.3 End users shall not install software themselves. Users do not have administrative rights on managed endpoints, as given in [Endpoint Device Security Control](endpoint-device-security-control.md). The IT Operations Manager can grant time-limited administrative rights only under an exception.

1.4 The Line Manager approves the business need.

#### Phase 2: Check the Licence

2.1 The IT Asset Manager confirms that a valid licence exists for the software and the number of installations. No installation starts before this confirmation.

2.2 The IT Asset Manager records the licence type, its validity, its quantity, and its renewal date in [Information and Asset Inventory](information-and-asset-inventory.md).

2.3 For open-source software, the IT Asset Manager checks the licence conditions, for example copyleft conditions that can affect the code of the organization.

#### Phase 3: Assess the Security

3.1 Software on the Approved Software List does not need a new assessment, unless its major version changes.

3.2 The ISMS Manager assesses each other software product before its first installation. The assessment covers:

- the reputation and the support status of the vendor
- known vulnerabilities in public vulnerability databases
- a vulnerability scan of the installation package
- data protection effects, for example telemetry and transfers to third parties
- network needs, for example ports and external connections
- supply-chain integrity, for example the hash or the code signature

3.3 The ISMS Manager gives each product a software rating. The software rating is a separate scale. It is not a risk level.

| Software rating | Meaning | Decision |
|---|---|---|
| Green | No concerns | The ISMS Manager approves the product and adds it to the Approved Software List. |
| Amber | Concerns that conditions can control | The CISO approves the product with conditions, for example restricted use. The Approved Software List records the conditions. |
| Red | Concerns that conditions cannot control | Installation is prohibited. The ISMS Manager recommends an alternative and tells the requestor in writing. |

#### Phase 4: Approve the Change

4.1 Each installation on a production system goes through the [Change Control Procedure](change-control-procedure.md). The change type and its approvers follow that procedure.

4.2 An installation that closes an actively exploited vulnerability follows the emergency change path of the [Change Control Procedure](change-control-procedure.md) and the deadlines of the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md). The full documentation follows within 2 business days.

#### Phase 5: Install

5.1 Only IT operations personnel with the necessary privileges install software. They use their named administrator accounts.

5.2 Software comes only from verified sources: the vendor or the internal software library. The installer confirms the integrity with the hash or the signature before installation.

5.3 The installer records the installation steps and the configuration changes in the ticket. Configuration changes are recorded as given in the [Configuration Management Procedure](configuration-management-procedure.md).

5.4 Where possible, the installer tests the installation in a test environment before the installation on the production system. The previous version and its configuration are kept until the new version works, so that a rollback is possible.

#### Phase 6: Test and Close

6.1 After the installation, IT operations tests that the software works, shows no errors, and makes no unexpected network connections.

6.2 IT operations runs a vulnerability scan of the target system.

6.3 The requestor confirms that the software meets the business need.

6.4 The ticket closes only after all tests pass.

#### Phase 7: Record

7.1 The IT Asset Manager records each installation in [Information and Asset Inventory](information-and-asset-inventory.md) within 2 business days. The record states the software, the version, the date, the target system, the encrypted licence key, and the Asset Owner.

7.2 The IT Asset Manager marks each removed software as removed, with the date and the reason.

#### Phase 8: Keep the Approved Software List

8.1 The ISMS Manager keeps the Approved Software List. It lists each approved product with its version, its software rating, its conditions, and its permitted uses.

8.2 Software that is not on the Approved Software List shall not be installed without a completed assessment and an approval.

8.3 The ISMS Manager and the IT Asset Manager review the Approved Software List at least every six months. They mark each product that is at its end of life or no longer supported. The IT Operations Manager makes a plan to remove or replace it.

8.4 These categories are prohibited:

| Category | Examples | Reason |
|---|---|---|
| Unlicensed or cracked software | Pirated applications | Legal and security risk |
| Remote access tools that are not approved | Personal editions of remote access tools | Uncontrolled access channel |
| Peer-to-peer file sharing | File-sharing clients | Data leakage and malware |
| Cryptocurrency mining software | Mining agents | Abuse of resources |
| Software without vendor support | Operating systems and applications after their end of support | No security updates |

#### Phase 9: Reconcile Installed Software

9.1 The IT Operations Manager compares the installed software on all managed systems with the Approved Software List and [Information and Asset Inventory](information-and-asset-inventory.md) at least monthly. Where application allowlisting is in force, the check is continuous.

9.2 The IT Operations Manager removes each unauthorised installation, or the installation is approved under this procedure, within 5 business days after it is found.

9.3 Software from an untrusted source, or software that fails its integrity check, is blocked at once. The IT Operations Manager reports it as an information security event, as given in the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md). [Malware Protection Control](malware-protection-control.md) applies.

#### Exceptions and Escalation

Developers can install software in isolated sandbox environments without the full approval process. These environments have no connection to production systems and no production information.

Each other exception, for example standing local administrative rights for a developer, shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The ISMS Manager records the exception in the risk register. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.

The IT Operations Manager escalates repeated unauthorised installations by one user to the Line Manager and the ISMS Manager.

#### Review

The IT Operations Manager owns this procedure and reviews it at least annually. The IT Operations Manager also reviews it after a significant change to the software management tools or the endpoint environment. The IT Director approves it.

Each review uses the reconciliation results, the tickets, and the results of the tests of [Software Installation Management](software-installation-management.md).

Each review shall judge whether this procedure is still effective and whether it can be improved. The IT Operations Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Software requests, approvals, and test results | IT service management ticket | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Security assessments and software ratings | Approved Software List | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Change records | [Change Control Procedure](change-control-procedure.md) records and [Configuration Logs](configuration-logs.md) | Per [Configuration Logs](configuration-logs.md) |
| Installed software and licences | [Information and Asset Inventory](information-and-asset-inventory.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly reconciliation results | ISMS repository | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions and their acceptance | Risk register and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
