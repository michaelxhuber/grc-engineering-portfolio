# Configuration Management Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-CD0F76EF

This procedure implements ISO/IEC 27002 8.9 (configuration management) for the organization.

## Framework mapping

- ISO 27002: 8.9, 5.9, 8.32, 8.8, 5.37
- NIS2: Article 21(2)(e)
- NIST CSF: PR.PS-01
- SOC 2: CC5.2, CC7.1, CC8.1

## Template

### Purpose

This procedure implements ISO/IEC 27002 8.9 (configuration management) for the organization. It sets how the organization defines secure configuration baselines, applies them, records the configuration of each configuration item, and finds and corrects configuration drift. It implements the baseline rules of the [Hardening Policy](hardening-policy.md) and the configuration rules of the [Change and Configuration Management Policy](change-and-configuration-management-policy.md).

### Objective

- Build 100% of new production systems from an approved baseline before they go into production.
- Keep at least 95% of in-scope systems compliant with their baseline at each monthly scan.
- Correct each detected drift within the time for its drift severity in Phase 5.
- Record 100% of configuration changes in [Configuration Logs](configuration-logs.md) at the time of implementation.

**Measure of achievement.** This procedure meets its objective in a period when these three conditions are true:

- 100% of executions produce every applicable output in Outputs & Records. The record of an execution states why an output does not apply.
- At least 95% of executions complete within the timescales in Procedure.
- No execution is missing its evidence.

The IT Operations Manager records each shortfall as a deviation. The IT Operations Manager raises a recurring shortfall as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure applies to all configuration items in the ISMS scope: servers, endpoints, network devices, security devices, databases, operating systems, software installations, and cloud resources. It applies on premises and in the cloud.

The [Change Control Procedure](change-control-procedure.md) approves changes. The [Software Installation Procedure](software-installation-procedure.md) covers the approval of software. This procedure covers the configuration state before and after these changes.

### Roles & Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Register configuration items and keep their records current | System Owner | IT Operations Manager | IT Asset Manager | ISMS Manager |
| Define and update security baselines | IT Operations Manager | IT Manager | ISMS Manager; System Owner | Chief Information Security Officer (CISO) |
| Build systems from the baseline | IT Operations Manager | System Owner | ISMS Manager | IT Asset Manager |
| Record configuration changes | IT Operations Manager | Change Manager | System Owner | ISMS Manager |
| Scan for drift and correct it | IT Operations Manager | System Owner | ISMS Manager; Change Manager | IT Manager |
| Configuration audit | ISMS Manager | CISO | IT Operations Manager; System Owner | IT Manager |
| Monthly configuration report | IT Operations Manager | IT Manager | ISMS Manager | CISO |

[Roles and Responsibilities](roles-and-responsibilities.md) defines each role. The IT Operations Manager is the Process Owner and the Document Owner of this procedure.

### Prerequisites & Inputs

- The current baselines in [Standard Configuration Templates](standard-configuration-templates.md).
- The asset records in [Information and Asset Inventory](information-and-asset-inventory.md).
- The change records from the [Change Control Procedure](change-control-procedure.md).
- The scan results of the configuration management tools.
- The vulnerability findings from the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md).

### Procedure

#### Phase 1: Register Configuration Items

1.1 Each configuration item shall be registered in the configuration management database (CMDB) before it goes into production.

1.2 Each CMDB record states the name, the type, the System Owner, the location, the operating system and software versions, the network address, the serial number, the baseline ID, and the status (Production, Test, or Decommissioned).

1.3 Each configuration item shall be linked to its asset record in [Information and Asset Inventory](information-and-asset-inventory.md).

1.4 Automated discovery runs at least weekly. The IT Operations Manager compares the discovery results with the CMDB. Each unregistered item is registered or removed within 5 business days.

1.5 The System Owner keeps the CMDB records of the system current for its whole life cycle.

#### Phase 2: Define Security Baselines

2.1 Each asset class shall have an approved secure configuration baseline in [Standard Configuration Templates](standard-configuration-templates.md).

2.2 The IT Operations Manager derives each baseline from a recognised benchmark, the vendor hardening guide, and the risk assessment. The ISMS Manager reviews each new or changed baseline for security. The IT Manager approves the baseline.

2.3 Baselines are versioned in a protected repository. Only the IT Operations Manager and authorised administrators can change them.

2.4 The IT Operations Manager reviews each baseline at least annually. A baseline is also reviewed within 30 days after a vendor advisory, a vulnerability finding, or a threat intelligence report that affects one of its settings.

#### Phase 3: Build and Change

3.1 New systems shall be built from the approved baseline before they go into production. The IT Operations Manager records the baseline ID in the CMDB record.

3.2 Each change to a configuration item shall go through the [Change Control Procedure](change-control-procedure.md).

3.3 The IT Operations Manager records each implemented change in [Configuration Logs](configuration-logs.md) at the time of implementation. The entry states the date, the system, the change, the person who made it, the approver, the previous value, the new value, and the change reference.

3.4 Infrastructure-as-code and configuration management tools are the preferred way to apply baselines and changes, because they make each change traceable and repeatable.

3.5 A temporary change for a test shall be recorded as a change and reversed when the test ends.

3.6 Routine configuration tasks shall have a documented operating procedure, as given in the [Information Processing Facilities Operating Procedures](information-processing-facilities-operating-procedures.md).

#### Phase 4: Scan for Drift

4.1 Automated configuration scans compare each in-scope system with its baseline at least monthly. Systems with continuous monitoring are compared at least daily.

4.2 A detected deviation from the baseline is drift. Each drift creates an alert to the IT Operations Manager and the ISMS Manager.

4.3 The IT Operations Manager compares each drift with the change records:

- A drift that matches an approved change, but the change is not recorded in [Configuration Logs](configuration-logs.md), is recorded now. The IT Operations Manager records a deviation of this procedure.
- A drift that matches no approved change is an unexplained drift. The IT Operations Manager reports it as an information security event, as given in the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

4.4 Configuration findings that are vulnerabilities are remediated within the times in the [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md).

#### Phase 5: Correct Drift

5.1 The IT Operations Manager sets the drift severity of each drift. Drift severity is a separate scale. It is not a risk level.

| Drift severity | Criteria | Correction deadline |
|---|---|---|
| Critical | A security deviation on an internet-facing system or on a critical system, in any environment | Within 24 hours |
| High | A security deviation on any other production system | Within 5 business days |
| Medium | A security deviation on any other test system, or a deviation without security effect on a production system | Within 30 days |
| Low | A deviation without security effect on a test system | Within 90 days, or in the next maintenance window if that is earlier |

5.2 Each drift is either a security deviation or a deviation without security effect. A security deviation is a drift that weakens a setting that protects confidentiality, integrity, or availability. It includes a security setting that is off, a value that is weaker than the baseline, and a service, port, account, or permission that the baseline does not permit. Examples are disabled logging, disabled multi-factor authentication (MFA), a shorter minimum password length, wider file permissions, and an enabled prohibited service. If the IT Operations Manager is not sure, the drift is a security deviation.

5.3 The IT Operations Manager checks the rows from Critical to Low and uses the first row that matches. A critical system is a system that supports a prioritized activity in the [Business Impact Analysis (BIA)](business-impact-analysis-bia.md).

5.4 The deadline starts when the drift is detected. If the drift is also a vulnerability under step 4.4, the shorter of the two deadlines applies.

5.5 The IT Operations Manager corrects the drift through the [Change Control Procedure](change-control-procedure.md). An emergency change is permitted for Critical drift.

5.6 A drift that cannot be corrected within its deadline needs an exception. See Exceptions and Escalation.

#### Phase 6: Audit and Report

6.1 The ISMS Manager audits the configuration at least every six months. The audit compares a sample of systems with the CMDB record and the approved baseline. The audit also checks that open exceptions are within their expiry dates.

6.2 The ISMS Manager records the audit result in a configuration audit report. Each finding gets an Action Owner and a due date under the [Corrective Action Procedure](corrective-action-procedure.md).

6.3 The IT Operations Manager reports to the IT Manager each month: the baseline compliance rate, the open drift by drift severity, the drift corrected late, and the open exceptions. The ISMS Manager receives a copy.

#### Exceptions and Escalation

A system that cannot meet its baseline, for example a legacy system, needs a documented exception. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The ISMS Manager records the exception in the risk register. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. The CMDB record of the system shows the exception and its expiry date.

The IT Operations Manager escalates each Critical or High drift that is not corrected within its deadline to the IT Manager and the ISMS Manager. The ISMS Manager escalates an unresolved escalation to the CISO.

#### Review

The IT Operations Manager owns this procedure and reviews it at least annually. The IT Operations Manager also reviews it after a significant change to the asset landscape, the tools, or the benchmarks. The IT Director approves it.

The Monitoring Specification of [Configuration Management Control](configuration-management-control.md) measures the effect of this procedure. Each review uses these results and the results of the configuration audits.

Each review shall judge whether this procedure is still effective and whether it can be improved. The IT Operations Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Configuration item records | CMDB, linked to [Information and Asset Inventory](information-and-asset-inventory.md) | For the life of the item, then per [Documents and Records Policy](documents-and-records-policy.md) |
| Approved baselines and their versions | [Standard Configuration Templates](standard-configuration-templates.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Configuration changes and drift corrections | [Configuration Logs](configuration-logs.md) | Per [Configuration Logs](configuration-logs.md) |
| Configuration audit reports and monthly reports | ISMS repository | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions and their acceptance | Risk register and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Unexplained drift reports | [Information Security Incident Reports](information-security-incident-reports.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
