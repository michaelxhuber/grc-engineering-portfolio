# Information Processing Facilities Operating Procedures

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-1408544B

This procedure implements ISO/IEC 27002 5.37 (documented operating procedures) for the organization.

## Framework mapping

- ISO 27002: 5.37, 8.32, 8.9, 5.9
- SOC 2: CC5.3, CC8.1

## Template

### Purpose

This procedure implements ISO/IEC 27002 5.37 (documented operating procedures) for the organization. It sets how the organization writes, approves, publishes, reviews, and retires the standard operating procedures (SOPs) for its information processing facilities. [Documented Procedures Control](documented-procedures-control.md) gives the control detail. The [Documents and Records Policy](documents-and-records-policy.md) sets the document control rules that apply to each SOP.

### Objective

- Have an approved SOP for 100% of critical systems and recurring operational tasks in the SOP register.
- Review at least 95% of SOPs by their next review date in the SOP register.
- Update each SOP within 30 days after a change or an incident shows that it is wrong or incomplete.

**Measure of achievement.** This procedure meets its objective in a period when these three conditions are true:

- 100% of executions produce every applicable output in Outputs & Records. The record of an execution states why an output does not apply.
- At least 95% of executions complete within the timescales in Procedure.
- No execution is missing its evidence.

The IT Operations Manager records each shortfall as a deviation. The IT Operations Manager raises a recurring shortfall as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure applies to the SOPs for all information processing facilities in the ISMS scope: servers, network infrastructure, cloud platforms, backup systems, monitoring systems, and end-user computing. It applies to all IT operations personnel, administrators, and managed service providers that operate these facilities.

Business process procedures and ISMS process documents follow the [Documents and Records Policy](documents-and-records-policy.md) directly. They are not SOPs under this procedure.

### Roles & Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Write and update an SOP | Document Owner of the SOP (System Owner or Process Owner) | IT Operations Manager | ISMS Manager; users of the SOP | IT Manager |
| Check an SOP for technical accuracy | Peer reviewer from the same team | Document Owner of the SOP | None | IT Operations Manager |
| Check an SOP for security before its first publication | ISMS Manager | Chief Information Security Officer (CISO) | Document Owner of the SOP | IT Manager |
| Approve an SOP | IT Director | IT Director | ISMS Manager | Users of the SOP |
| Keep the SOP register and the SOP versions | IT Operations Manager | IT Manager | ISMS Manager | None |
| Publish an SOP and tell its users | IT Operations Manager | IT Manager | None | Users of the SOP |
| Review an SOP on its review date | Document Owner of the SOP | IT Operations Manager | ISMS Manager | IT Manager |
| Authorise a temporary procedure | IT Manager | IT Manager | Document Owner of the SOP | ISMS Manager |

[Roles and Responsibilities](roles-and-responsibilities.md) defines each role. The IT Operations Manager is the Process Owner and the Document Owner of this procedure. Each SOP has one Document Owner: the System Owner or the Process Owner of the system or task that the SOP covers. The IT Director approves each SOP, as the [Documents and Records Policy](documents-and-records-policy.md) requires for IT procedures.

### Prerequisites & Inputs

- The SOP register and the SOP template.
- The system records in [Information and Asset Inventory](information-and-asset-inventory.md) and the configuration item records from the [Configuration Management Procedure](configuration-management-procedure.md).
- Approved changes from the [Change Control Procedure](change-control-procedure.md).
- Lessons from incident reviews in [Information Security Incident Reports](information-security-incident-reports.md).
- The document control rules in the [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### SOP Register

The IT Operations Manager keeps the SOP register. The register lists each approved SOP with its ID, title, system or task, critical system flag, Document Owner, version, last review date, and next review date. Each system in the register is linked to its record in [Information and Asset Inventory](information-and-asset-inventory.md).

The rows below are examples. They show the structure only.

| SOP ID | Title | System or task | Critical system | Document Owner | Version | Last reviewed | Next review |
|---|---|---|---|---|---|---|---|
| [EXAMPLE] SOP-OPS-001 | Server startup and shutdown | All production servers | Yes | System Owner of the server platform | 1.2 | 2026-05-04 | 2026-11-04 |
| [EXAMPLE] SOP-OPS-002 | Backup and restore | Backup platform | Yes | System Owner of the backup platform | 2.0 | 2026-06-01 | 2026-12-01 |
| [EXAMPLE] SOP-OPS-003 | Patch deployment | All systems | Yes | Process Owner of patch deployment | 1.5 | 2026-08-17 | 2027-02-17 |
| [EXAMPLE] SOP-OPS-004 | User account provisioning | Identity and access management | Yes | System Owner of the directory | 1.3 | 2026-07-01 | 2027-01-01 |
| [EXAMPLE] SOP-OPS-005 | Escalation of operational incidents | Office printers | No | Process Owner of operational escalation | 1.1 | 2026-03-16 | 2027-03-16 |

An SOP that covers at least one critical system has a six-month review interval. An SOP for all systems or all production systems covers critical systems. The other SOPs have a 12-month interval. A critical system is a system that supports a prioritized activity in the [Business Impact Analysis (BIA)](business-impact-analysis-bia.md).

#### Phase 1: Write the SOP

1.1 A new system or a new recurring operational task shall have an approved SOP before it goes into production. The Document Owner writes the SOP from the SOP template.

1.2 Each SOP uses the canonical procedure structure: Purpose, Objective, Scope, Roles & Responsibilities, Prerequisites & Inputs, Procedure, and Outputs & Records.

1.3 The Procedure section of each SOP covers these topics, where they apply to the system or task:

- numbered steps, each with its expected result, for installation and configuration, the processing and handling of information, scheduling, and backup
- verification: how to confirm the result
- error handling: what to do when a step fails, with the support and escalation contacts
- restart and recovery: how to restart the system, recover it, or reverse the change
- logs and monitoring: which logs and monitoring the task uses or affects

1.4 Links to policies, controls, and other SOPs stay in the step where the reader needs them. An SOP has no separate list of related documents.

1.5 Configuration steps refer to the approved baseline in [Standard Configuration Templates](standard-configuration-templates.md). They do not copy it.

1.6 SOPs use short, imperative steps, for example "Select Save". Each step has one action. Warnings use one consistent format.

1.7 SOPs shall not contain passwords, keys, or other authentication information. They name the place where authorised personnel get this information.

#### Phase 2: Review and Approve

2.1 The Document Owner marks the SOP as Draft.

2.2 A peer reviewer from the same team checks the SOP for technical accuracy and completeness. The peer reviewer is not the author.

2.3 Before the first publication, the ISMS Manager checks the SOP for security. The ISMS Manager also checks each later version that changes a security step.

2.4 The IT Director approves the SOP and marks it as Approved.

#### Phase 3: Publish and Distribute

3.1 The IT Operations Manager publishes each approved SOP in the controlled repository and updates the SOP register within 5 business days after the approval.

3.2 Access to SOPs follows the classification of the SOP. Restricted SOPs, for example SOPs with security configuration details, are available only to authorised IT operations personnel.

3.3 The IT Operations Manager tells the users of the SOP about each new version by email. The notice states the version and a summary of the changes.

3.4 SOPs for critical systems shall also be available when the primary systems are not available, for example as a protected offline copy.

3.5 Personnel shall not keep copies of SOPs on personal drives or in email inboxes. The controlled repository is the only valid source.

#### Phase 4: Version Control

4.1 An editorial change, for example a typo or a format correction, increases the minor version, for example from 1.0 to 1.1.

4.2 A change to a step increases the major version, for example from 1.4 to 2.0.

4.3 The controlled repository keeps all versions. Earlier versions are archived and marked as superseded, as given in the [Documents and Records Policy](documents-and-records-policy.md).

#### Phase 5: Update and Review

5.1 The Document Owner updates an SOP within 30 days after one of these triggers:

- A change to the system or the task through the [Change Control Procedure](change-control-procedure.md). Where the change alters a step, the updated SOP is approved before the change is closed.
- A post-incident review that finds a gap or an error in the SOP.
- A new legal, regulatory, or contractual requirement.
- A finding from an internal audit or a control test.

5.2 The Document Owner reviews each SOP at least on its next review date in the SOP register.

5.3 Each quarter, the IT Operations Manager reports to the IT Manager the SOPs that are due in the next 90 days and the SOPs that are overdue.

5.4 The Document Owner retires an SOP when its system or task ends. The IT Operations Manager marks it as withdrawn in the SOP register and archives it.

#### Phase 6: Temporary Procedures

6.1 When an urgent operational need requires a deviation from an approved SOP, the Document Owner writes a temporary procedure. A temporary procedure is an exception. See Exceptions and Escalation.

6.2 The IT Manager authorises the temporary procedure in writing only after the residual risk is accepted. The ISMS Manager is informed.

6.3 A temporary procedure is valid for no more than 30 days. The Document Owner updates the SOP within this period, or the temporary procedure ends.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. This includes each temporary procedure and each operation without an approved SOP. A newly onboarded system can operate without an approved SOP for no more than 30 days, with an interim note and a completion date. The IT Operations Manager records the interim note in the SOP register. The ISMS Manager records the exception in the risk register. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.

The IT Operations Manager escalates each SOP that is more than 30 days overdue to the IT Manager.

#### Review

The IT Operations Manager owns this procedure and reviews it at least annually. The IT Operations Manager also reviews it after a major change to IT operations or to the controlled repository. The IT Director approves it.

Each review uses the SOP register, the quarterly reports, and the results of the tests of [Documented Procedures Control](documented-procedures-control.md).

Each review shall judge whether this procedure is still effective and whether it can be improved. The IT Operations Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Approved SOPs and their versions | Controlled repository | Per [Documents and Records Policy](documents-and-records-policy.md) |
| SOP register | Controlled repository | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Peer review, security check, and approval records | Controlled repository, with each SOP version | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Quarterly review reports | Controlled repository | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Temporary procedures and interim notes | Controlled repository | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions and their acceptance | Risk register and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
