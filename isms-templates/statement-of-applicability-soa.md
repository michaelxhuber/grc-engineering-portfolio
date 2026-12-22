# Statement of Applicability (SoA)

- Type: record
- Requirement: required
- PDCA phase: plan
- Artefact ID: ART-264162E7

The Statement of Applicability (SoA) records the decision of the organization on each of the 93 Annex A controls of ISO/IEC 27001:2022.

## Framework mapping

- ISO 27001: 6.1.3, 7.5, 10.1
- NIST RMF: Select
- SOC 2: CC5.1, CC5.2

## Template

### Purpose

The Statement of Applicability (SoA) records the decision of the organization on each of the 93 Annex A controls of ISO/IEC 27001:2022. For each control, it records whether the control is included or excluded, the justification, and the implementation status. The SoA also records each necessary control that is not in Annex A (6.1.3 b and 6.1.3 d). The SoA is the record that ISO/IEC 27001:2022 6.1.3 d requires.

The SoA is the output of the Annex A comparison in the [Risk Treatment Plan](risk-treatment-plan.md). The ISMS Manager compares the controls selected for risk treatment with Annex A, so that no necessary control is omitted (6.1.3 c). The ISMS Manager then records each new or changed control, its justification, and its implementation status in this SoA (6.1.3 d).

The ISMS Manager maintains this record. The Chief Information Security Officer (CISO) approves it.

### Scope

This SoA applies to all information assets, systems, processes, and personnel in the ISMS boundary that the [Scope of the ISMS](scope-of-the-isms.md) defines. The SoA lists all 93 Annex A controls. A control is excluded only with a documented justification.

The SoA records control decisions. It does not accept risk. Risk acceptance follows the risk level rules in the [Risk Acceptance Criteria](risk-acceptance-criteria.md). The Risk Owner approves the treatment plan and accepts the residual risk in the [Risk Treatment Plan](risk-treatment-plan.md) (6.1.3 f). The approval of this SoA does not replace that acceptance.

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain and update the SoA | ISMS Manager | CISO | Risk Owners; Control Owners | Top Management |
| Review applicability decisions | ISMS Manager | CISO | System Owners | Internal ISMS Auditor |
| Prepare and approve the SoA | ISMS Manager (prepares) | CISO (approves) | Process Owners; Legal Counsel and DPO where relevant | Top Management |
| Trigger an SoA review on a scope change | ISMS Manager | CISO | Risk Owners | Compliance Officer |
| Monitor the implementation status | ISMS Manager | CISO | Control Owners; System Owners | None |

The roles follow the documentation ownership table in ISMS Roles and Terminology. The SoA is an ISMS process document for clauses 4 to 10. The ISMS Manager owns and maintains it. The CISO approves it. Top Management (the CEO and the CFO) is informed. Top Management does not approve the SoA.

### Design Examples

This file is a template. It is not an approved SoA of a real organisation. These parts are design examples:

- The Applicable (Y/N) column and the theme totals.
- The Implementation Status column.
- The technology and product names in the justifications, for example MDM, EDR, Qualys, Nessus, Terraform, and Splunk.
- The statement that the organization excludes no control.
- The statement that this design example records no necessary control outside Annex A. This statement is a design example. It is not observed operating evidence.
- The rules on outsourcing and on dedicated tooling in the Exceptions section. These rules are design rules. They do not record real reviews.

The design examples are not observed operating evidence. They are not decisions by the owner of this template.

An instantiated SoA is not approved until two conditions are met:

1. The ISMS Manager validates each applicability decision against the current [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md), the [Risk Treatment Plan](risk-treatment-plan.md), and the [Scope of the ISMS](scope-of-the-isms.md).
2. The Control Owner of each control with the status Implemented gives evidence that the control operates.

Until both conditions are met, the signature table stays blank.

### Control Theme Summary
| Theme | Total Controls | Applicable | Not Applicable |
|---|---|---|---|
| A.5 Organisational Controls | 37 | 37 | 0 |
| A.6 People Controls | 8 | 8 | 0 |
| A.7 Physical Controls | 14 | 14 | 0 |
| A.8 Technological Controls | 34 | 34 | 0 |
| **Total** | **93** | **93** | **0** |

The theme totals come from the Full Control Table below. The ISMS Manager reconciles them with the table at each SoA review. A mismatch between this summary and the table is a nonconformity against Clause 6.1.3.

### Full Control Table

Each control has one of four implementation status words:

| Status | Meaning |
|---|---|
| **Implemented** | The control operates as specified for its full scope. The Control Owner keeps evidence of its operation. |
| **In Progress** | Implementation has started. The control does not yet operate as specified for its full scope. |
| **Planned** | An action with an owner and a target date exists, for example in the [Risk Treatment Plan](risk-treatment-plan.md). Implementation has not started. |
| **Not Started** | The control is applicable, but no implementation action exists yet. |

The status shows implementation, not effectiveness. The test procedure in each control artefact and [ISMS Review and Monitoring](isms-review-and-monitoring.md) give the effectiveness results.

#### A.5 Organisational Controls
| Control ID | Control Name | Applicable (Y/N) | Justification | Implementation Status |
|---|---|---|---|---|
| A.5.1 | Policies for information security | Y | Mandatory foundation of the ISMS; top-level policy required by Clause 5.2 | Implemented |
| A.5.2 | Information security roles and responsibilities | Y | Clear ownership required for all ISMS processes and assets | Implemented |
| A.5.3 | Segregation of duties | Y | Prevents misuse in critical financial, administrative, and IT processes | In Progress |
| A.5.4 | Management responsibilities | Y | Leadership obligations mandated by ISO 27001:2022 Clause 5.1 | Implemented |
| A.5.5 | Contact with authorities | Y | Required for regulatory reporting and incident notification obligations | Implemented |
| A.5.6 | Contact with special interest groups | Y | CERT coordination and sector-specific threat intelligence sharing | In Progress |
| A.5.7 | Threat intelligence | Y | Proactive threat analysis feeds into risk assessment updates | In Progress |
| A.5.8 | Information security in project management | Y | Security-by-design must be embedded in all IT and business projects | In Progress |
| A.5.9 | Inventory of information and other associated assets | Y | Asset inventory is prerequisite for risk identification and treatment | In Progress |
| A.5.10 | Acceptable use of information and other associated assets | Y | Acceptable Use Policy governs all staff and contractor behaviour | Implemented |
| A.5.11 | Return of assets | Y | Off-boarding process requires return of all company assets | Implemented |
| A.5.12 | Classification of information | Y | Data classification scheme defines protection requirements per asset | In Progress |
| A.5.13 | Labelling of information | Y | Physical and electronic labelling implements the classification scheme | In Progress |
| A.5.14 | Information transfer | Y | Covers internal and external transfers via email, cloud, and API | In Progress |
| A.5.15 | Access control | Y | IAM framework enforces need-to-know and least-privilege principles | Implemented |
| A.5.16 | Identity management | Y | User account lifecycle management from provisioning to deprovisioning | Implemented |
| A.5.17 | Authentication information | Y | Password policy and MFA requirements protect all accounts | Implemented |
| A.5.18 | Access rights | Y | Role-based access control (RBAC) governs all system access | In Progress |
| A.5.19 | Information security in supplier relationships | Y | Third-party risk management is required given reliance on external vendors | In Progress |
| A.5.20 | Addressing information security within supplier agreements | Y | Contractual security clauses are mandatory for all suppliers. A DPA is required where a supplier processes personal data on behalf of the organization | In Progress |
| A.5.21 | Managing information security in the ICT supply chain | Y | Software supply chain security controls required for development pipelines | Planned |
| A.5.22 | Monitoring, review and change management of supplier services | Y | Supplier performance and security posture reviewed at least annually | Planned |
| A.5.23 | Information security for use of cloud services | Y | The organization uses cloud services (IaaS, PaaS, SaaS); cloud security policy required | In Progress |
| A.5.24 | Information security incident management planning and preparation | Y | Formal incident management plan required prior to any incident | Implemented |
| A.5.25 | Assessment and decision on information security events | Y | Triage process distinguishes events from incidents and drives response | Implemented |
| A.5.26 | Response to information security incidents | Y | Documented response procedure covers containment, eradication, recovery | In Progress |
| A.5.27 | Learning from information security incidents | Y | Post-incident reviews and lessons-learned feed continual improvement | In Progress |
| A.5.28 | Collection of evidence | Y | Basic forensic capability required to support disciplinary or legal action | Planned |
| A.5.29 | Information security during disruption | Y | Business continuity integration ensures security controls persist in disruptions | In Progress |
| A.5.30 | ICT readiness for business continuity | Y | Disaster recovery planning for all critical systems | In Progress |
| A.5.31 | Legal, statutory, regulatory and contractual requirements | Y | Compliance with applicable data protection and sector regulations | Implemented |
| A.5.32 | Intellectual property rights | Y | Software licence management prevents IP and compliance violations | Implemented |
| A.5.33 | Protection of records | Y | Retention schedules and log protection meet regulatory requirements | Implemented |
| A.5.34 | Privacy and protection of personal identifiable information (PII) | Y | GDPR compliance obligations apply to all personal data processing | Implemented |
| A.5.35 | Independent review of information security | Y | Internal and external audits required per [Audit Programme](audit-programme.md) | Implemented |
| A.5.36 | Compliance with policies, rules and standards for information security | Y | Compliance monitoring and policy exception tracking | In Progress |
| A.5.37 | Documented operating procedures | Y | SOPs and runbooks required for all critical operational processes | In Progress |

#### A.6 People Controls
| Control ID | Control Name | Applicable (Y/N) | Justification | Implementation Status |
|---|---|---|---|---|
| A.6.1 | Screening | Y | Background checks performed prior to employment for roles with sensitive access | Implemented |
| A.6.2 | Terms and conditions of employment | Y | Security obligations embedded in employment contracts and offer letters | Implemented |
| A.6.3 | Information security awareness, education and training | Y | Mandatory annual security awareness training for all staff and contractors | Implemented |
| A.6.4 | Disciplinary process | Y | Formal disciplinary procedure addresses policy violations consistently | Implemented |
| A.6.5 | Responsibilities after termination or change of employment | Y | Off-boarding checklist covers access revocation and asset return | Implemented |
| A.6.6 | Confidentiality or non-disclosure agreements | Y | NDAs required for all employees and third parties with access to confidential information | Implemented |
| A.6.7 | Remote working | Y | Remote working policy and secure remote access controls are in place | Implemented |
| A.6.8 | Information security event reporting | Y | All staff required to report suspected incidents via defined channel | Implemented |

#### A.7 Physical Controls
| Control ID | Control Name | Applicable (Y/N) | Justification | Implementation Status |
|---|---|---|---|---|
| A.7.1 | Physical security perimeters | Y | Server rooms and office entry points require defined security perimeters | Implemented |
| A.7.2 | Physical entry | Y | Badge and PIN access control restricts entry to authorised personnel | Implemented |
| A.7.3 | Securing offices, rooms and facilities | Y | Sensitive areas including server rooms and data processing areas are locked | Implemented |
| A.7.4 | Physical security monitoring | Y | CCTV and access logs provide detective controls for physical security | In Progress |
| A.7.5 | Protecting against physical and environmental threats | Y | Fire suppression, UPS, and environmental monitoring protect infrastructure | Implemented |
| A.7.6 | Working in secure areas | Y | Clean-desk policy and visitor supervision apply in all secure areas | Implemented |
| A.7.7 | Clear desk and clear screen | Y | Policy communicated and compliance monitored through periodic checks | Implemented |
| A.7.8 | Equipment siting and protection | Y | Server rack security, cable management, and screen positioning controls | Implemented |
| A.7.9 | Security of assets off-premises | Y | Mobile device management and remote-access policy cover off-site assets | In Progress |
| A.7.10 | Storage media | Y | Media handling, classification, and secure disposal procedures in place | In Progress |
| A.7.11 | Supporting utilities | Y | UPS and redundant power supply protect against utility failures | Implemented |
| A.7.12 | Cabling security | Y | Structured cabling, labelling, and physical protection of network cabling | Implemented |
| A.7.13 | Equipment maintenance | Y | Maintenance contracts and secure disposal requirements are documented | In Progress |
| A.7.14 | Secure disposal or re-use of equipment | Y | Applicable regardless of who performs the work. A certified ITAD provider delivers disposal, but the organization retains accountability. The organization specifies erasure and destruction standards in the contract (A.5.19–A.5.22) and verifies certificates of destruction | Implemented |

#### A.8 Technological Controls
| Control ID | Control Name | Applicable (Y/N) | Justification | Implementation Status |
|---|---|---|---|---|
| A.8.1 | User end point devices | Y | Laptop and mobile device management policy and tooling (MDM) in place | Implemented |
| A.8.2 | Privileged access rights | Y | Privileged access management (PAM) controls administrative accounts | In Progress |
| A.8.3 | Information access restriction | Y | RBAC and data access controls restrict access based on classification | In Progress |
| A.8.4 | Access to source code | Y | Repository access controls (Git) limit source code access by role | Implemented |
| A.8.5 | Secure authentication | Y | MFA and SSO standards enforced across all critical systems | Implemented |
| A.8.6 | Capacity management | Y | Capacity monitoring and planning prevent performance-related availability loss | In Progress |
| A.8.7 | Protection against malware | Y | EDR and AV deployed on all endpoints and servers | Implemented |
| A.8.8 | Management of technical vulnerabilities | Y | Vulnerability management programme using Qualys/Nessus | In Progress |
| A.8.9 | Configuration management | Y | Hardening baselines and Infrastructure-as-Code (Terraform) enforce configuration | In Progress |
| A.8.10 | Information deletion | Y | Data deletion policy enforces retention schedules and secure erasure | In Progress |
| A.8.11 | Data masking | Y | Pseudonymisation and anonymisation applied to test and development data | In Progress |
| A.8.12 | Data leakage prevention | Y | DLP controls protect sensitive data in email and cloud storage channels | Planned |
| A.8.13 | Information backup | Y | Backup strategy follows 3-2-1 rule; recovery tested at least annually | Implemented |
| A.8.14 | Redundancy of information processing facilities | Y | High-availability configuration for all business-critical systems | In Progress |
| A.8.15 | Logging | Y | Centralised log aggregation via SIEM (Splunk) covers all critical systems | In Progress |
| A.8.16 | Monitoring activities | Y | SIEM-based alerting and anomaly detection with defined response playbooks | In Progress |
| A.8.17 | Clock synchronization | Y | NTP synchronisation enforced on all systems to ensure log integrity | Implemented |
| A.8.18 | Use of privileged utility programs | Y | Controls on privileged tools (sudo, admin consoles) limit misuse risk | In Progress |
| A.8.19 | Installation of software on operational systems | Y | Software deployment policy and application whitelisting restrict unauthorised installs | In Progress |
| A.8.20 | Networks security | Y | Firewall rules and network segmentation protect the internal environment | Implemented |
| A.8.21 | Security of network services | Y | Secure configuration of DNS, DHCP, VPN, and other network services | Implemented |
| A.8.22 | Segregation of networks | Y | VLAN segmentation and DMZ architecture isolate sensitive network zones | Implemented |
| A.8.23 | Web filtering | Y | Proxy and URL filtering applied to all internet-bound traffic | Implemented |
| A.8.24 | Use of cryptography | Y | TLS enforced in transit; encryption at rest for classified data stores | Implemented |
| A.8.25 | Secure development life cycle | Y | Secure SDLC and DevSecOps practices integrated into development pipelines | In Progress |
| A.8.26 | Application security requirements | Y | Security requirements documented and reviewed at the start of all projects | In Progress |
| A.8.27 | Secure system architecture and engineering principles | Y | Security-by-design and zero-trust principles guide architecture decisions | Planned |
| A.8.28 | Secure coding | Y | Code review standards and SAST/DAST tooling enforce secure coding | In Progress |
| A.8.29 | Security testing in development and acceptance | Y | Penetration testing and security acceptance criteria gate production releases | In Progress |
| A.8.30 | Outsourced development | Y | Security requirements contractually imposed on all external development partners | In Progress |
| A.8.31 | Separation of development, test and production environments | Y | Separate environments enforced; production data is prohibited in test environments | Implemented |
| A.8.32 | Change management | Y | Formal change management process controls all changes to production systems | Implemented |
| A.8.33 | Test information | Y | Production data anonymised before use in test and development environments | In Progress |
| A.8.34 | Protection of information systems during audit testing | Y | Internal audits and vulnerability scans assess operational systems; test scope, timing, tooling and read-only access are agreed with system owners in advance to limit disruption | In Progress |

### Control Library and Risk Traceability

The control library has 78 control artefacts with ISO 27002 mappings in themes 5 to 8. Together, these mappings cover all 93 Annex A controls. This is the intended mapping of the control library. It is not one artefact for each control.

One artefact can cover several controls, and one control can appear on more than one artefact. This overlap is intended. Examples:

| Control artefact | Annex A controls |
|---|---|
| [Information Security Policy Control](information-security-policy-control.md) | A.5.1, A.5.2, A.5.35 |
| [Access and Identity Security Management](access-and-identity-security-management.md) | A.5.15, A.5.16, A.5.17, A.5.18 |
| [Supplier Security Control](supplier-security-control.md) | A.5.19, A.5.20, A.5.21, A.5.22 |
| [Incident Management Control](incident-management-control.md) | A.5.24, A.5.25, A.5.26, A.5.27, A.5.28 |
| [AI Agent Governance Control](ai-agent-governance-control.md) | Also cites A.5.3, A.5.15 to A.5.18, and several A.8 controls |
| [AI Supply Chain Security Control](ai-supply-chain-security-control.md) | Also cites A.5.7, A.5.19 to A.5.23, A.5.30, A.5.34, and several A.8 controls |

The mapping shows which artefact describes each control. It does not prove that the artefact operates. Operating evidence comes from the evidence and test sections of each control artefact.

The [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md) links 88 of the 93 controls to at least one risk scenario. Five controls have no scenario by design: A.5.1, A.5.2, A.5.4, A.5.37, and A.8.34. These five controls operate the management system. Their applicability comes from ISMS requirements, not from a risk scenario.

### Necessary Controls Outside Annex A

The SoA also records each necessary control that is not in Annex A (6.1.3 b and 6.1.3 d).

ISO/IEC 27001:2022 6.1.3 b determines every control that is necessary to implement the selected risk treatment. ISO/IEC 27001:2022 6.1.3 d requires this SoA to contain each of those controls. A necessary control that is not in Annex A still needs a row in this section.

Each row in this section has four fields: the control ID, the control name, the inclusion justification, and one implementation status word from the Full Control Table. Do not use an Annex A control ID in this section.

This design example records no necessary control outside Annex A.

| Control ID | Control name | Inclusion justification | Implementation status |
|---|---|---|---|
| None | None | None | None |

### Completion Instructions

1. Copy the controls that the [Risk Treatment Plan](risk-treatment-plan.md) selects and compare them with Annex A (6.1.3 c).
2. For each control, record Y or N in the Applicable column.
3. Record a justification for each Annex A control. The justification is not empty. For an excluded control, state which of the three reasons in the Exceptions section applies. When the reason is the separately accepted risk, name the acceptance record in the justification. Also state in the justification that no binding obligation requires the control.
4. Record one implementation status word for each control. Use only the four words that the Full Control Table defines.
5. Replace the design examples with validated decisions and evidence references.
6. Reconcile the Control Theme Summary with the Full Control Table.
7. Use `N/A` with a reason where a field does not apply.
8. Ask the CISO to approve the SoA after the two approval conditions in the Design Examples section are met.
9. When the Risk Treatment Plan selects a necessary control that is not in Annex A, add one row under Necessary Controls Outside Annex A. Give the control ID, the control name, the inclusion justification, and one of the four status words.

### Retention and Protection

The SoA is documented information (ISO/IEC 27001:2022 7.5). The ISMS Manager controls it under the [Documents and Records Policy](documents-and-records-policy.md) (7.5.3).

- **Identification**: the document header gives the title, document ID, version, owner, approver, and dates. Leave these fields blank in this template. Complete them on instantiation.
- **Format**: the SoA is a Markdown record with one table row for each Annex A control and one table row for each necessary control outside Annex A.
- **Storage and access**: store the approved SoA in the approved ISMS repository. Restrict access according to its classification.
- **Change control**: each change gets a new version and an entry in the `changes` field. Each version needs CISO approval before use.
- **Retention**: keep superseded versions, because each risk treatment decision uses the SoA that was current at that time. Retain them according to the records retention requirements of the organization and the applicable legal, regulatory, and contractual obligations.

### Exceptions

A control marked Not Applicable (N) needs a documented justification. The ISMS Manager reviews each exclusion at each SoA review. In this design example, the organization excludes no Annex A control. All 93 controls are applicable.

This template sets two design rules. Neither case below makes a control not applicable:

- **Outsourcing.** When a supplier delivers an activity, the control stays applicable. An example is equipment disposal under A.7.14. The organization keeps accountability under Clause 8.1. The organization shows the control through contract requirements, supplier monitoring, and evidence such as certificates of destruction.
- **No dedicated tooling.** When the underlying activity occurs, the control stays applicable without a specific product or infrastructure. A.8.34 applies because audits and scans test operational systems, whatever the location of the tools.

An Annex A control is not necessary only for one of three reasons:

1. The activity, asset class, or risk is outside the ISMS scope.
2. Or another control that this SoA already lists treats that risk, and the risk assessment shows that the Annex A control is not necessary. That other control has its own inclusion justification and implementation status.
3. Or the risk is inside the ISMS scope, the risk assessment shows that no control is necessary, and a separate documented acceptance exists for that risk.

The third reason has these safeguards:

- The acceptance record has a rationale and an expiry. Record it in the [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md).
- The [Risk Acceptance Criteria](risk-acceptance-criteria.md) set the acceptance authority, the maximum period, and the review frequency.
- The SoA justification names that acceptance record. The SoA does not accept the risk.
- This reason is allowed only when no binding obligation requires the control. A binding obligation is a law, a regulation, or a binding contract.
- When a binding obligation requires the control, the control stays applicable. A documented acceptance does not exclude that control.

An exclusion does not accept residual risk. The Risk Owner accepts residual risk under the [Risk Acceptance Criteria](risk-acceptance-criteria.md).

An exclusion is a nonconformity when an in-scope risk has no control and has no separate documented acceptance. An exclusion is a nonconformity when a binding obligation requires the control.

### Review and Approval

The ISMS Manager reviews the SoA at least annually. The ISMS Manager also reviews it when one of these events occurs:

- The ISMS scope ([Scope of the ISMS](scope-of-the-isms.md)) changes.
- The [Risk Treatment Plan](risk-treatment-plan.md) changes.
- The [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md) or the control library changes.
- A significant organisational, technical, or regulatory change occurs.
- An internal or external audit identifies gaps.

Each review checks that the SoA is still accurate. Each review also judges whether the SoA and the control selection are still effective and can be improved. The ISMS Manager records at least one improvement judgement for each review cycle (continual improvement, ISO/IEC 27001:2022 10.1).

A gap that a review or an audit finds is handled through the [Corrective Action Procedure](corrective-action-procedure.md) (10.2).

The ISMS Manager reports the result of each SoA review as an input to the clause 9.3 management review. The management review takes place in the ISMS Steering Committee, in 2 of the 4 quarterly meetings.

The ISMS Manager prepares the SoA and each revision. The CISO approves the SoA and each revision (7.5.2). Top Management is informed.

| Role | Duty | Name | Date | Signature |
|---|---|---|---|---|
| ISMS Manager | Prepares the SoA | | | |
| CISO | Approves the SoA | | | |

This table does not record risk acceptance. The signers that the [Risk Acceptance Criteria](risk-acceptance-criteria.md) require sign each acceptance record.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
