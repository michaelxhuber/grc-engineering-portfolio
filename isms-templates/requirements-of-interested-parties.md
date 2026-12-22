# Requirements of Interested Parties

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-420F1B2A

This register identifies the interested parties that are relevant to the ISMS of the organization.

## Framework mapping

- ISO 27001: 4.2, 4.1, 9.3
- ISO 27002: 5.31
- NIST RMF: Prepare
- SOC 2: CC2.3, CC3.1

## Template

### Purpose

This register identifies the interested parties that are relevant to the ISMS of the organization. It records their relevant requirements, which of these requirements the ISMS addresses, and how. It includes relevant requirements related to climate change, environmental disruption, and continuity resilience. This register supports ISO/IEC 27001:2022 clause 4.2.

This register also holds the principal service commitments of the organization to its customers and the system requirements that support them. SOC 2 criterion CC3.1 asks for this record.

### Scope

This register covers all external and internal parties whose requirements are relevant to the ISMS of the organization. Review it at least every 12 months. Update it when a material change occurs in the requirements of a party or in the relationship of the organization with that party.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) and the Data Protection Officer (DPO) are the canonical role abbreviations in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| ISMS Manager | Record Owner. Maintains this register, collects changes from the party owners, prepares it as a management review input, and authorises corrections. |
| Party owner | One role per party. Follows the requirements of the party and reports changes to the ISMS Manager. |
| Commercial Director | Party owner of the customers. Reports each new or changed service commitment in a customer agreement or service level agreement to the ISMS Manager. |
| Legal Counsel | Confirms the service commitments in the agreement templates and data processing agreements. As Compliance Officer, confirms the commitments that come from legal and regulatory requirements. |
| System Owner and Process Owner | Confirm that each linked system requirement is in their policy or procedure and supports the commitment. |
| CISO | Approves this register, the decisions on which requirements the ISMS addresses, and the service commitments section. |
| Top Management | Reviews this register as a management review input in the ISMS Steering Committee. |

### Interested Parties Register

The rows below are examples. They are not company facts. Validate each party, requirement, and decision before approval.

| Interested Party | Category | Their Requirements | Relevance to ISMS | Addressed Through ISMS? | How Addressed | Review Frequency | Party Owner | Last Reviewed |
|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] Employees | Internal | Secure working environment; clear security policies; training to fulfil security obligations; protection of their personal data | Employees are the primary users of ISMS-controlled systems. They are a source of both risk and control effectiveness. | Yes: all listed requirements are in the ISMS scope. | Security awareness training; [IT Security Policy](it-security-policy.md); HR security processes; employee data handling under the GDPR | Every 12 months | HR Manager | {Date} |
| [EXAMPLE] Customers | External | Confidentiality and integrity of their data; service availability; prompt breach notification; evidence of security controls, for example certifications | Customer data is a primary information asset. Customer contracts set security requirements. | Yes: security and notification requirements. No: commercial pricing terms, because they are outside the ISMS. | Contractual security clauses; DPAs; privacy notice; SLA commitments, recorded in [Principal Service Commitments and System Requirements](#principal-service-commitments-and-system-requirements); customer assurance communication in [Communication Procedure and Plan](communication-procedure-and-plan.md); certification evidence | Every 12 months and on contract change | Commercial Director | {Date} |
| [EXAMPLE] Regulatory authorities | External | Compliance with applicable laws and regulations, for example the GDPR, NIS2, and sector rules; cooperation with investigations; timely notification | Non-compliance creates legal liability and reputational risk. Regulatory requirements set ISMS control requirements. | Yes: through the legal register and the implementing controls. | [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md) with its applicability decisions; DPO appointed; incident notification procedure | Every 12 months and on new regulatory publication | Compliance Officer | {Date} |
| [EXAMPLE] Shareholders (Gesellschafterversammlung) | Internal | Protection of company value and reputation; evidence of governance and oversight | Shareholders own the organization. They hold no operational ISMS role. They oversee internal control. At least one managing director (the CEO or the CFO) is a shareholder, so this oversight is not independent of management. Top Management (CEO and CFO) sets the risk appetite in the ISMS Steering Committee. | Yes: governance and oversight evidence. No: return on investment, because it is a business decision outside the ISMS. | Annual ISMS oversight summary from the Internal ISMS Auditor, with the management review output; ISMS performance reports by the CISO to Top Management in the ISMS Steering Committee | Every 12 months | CEO | {Date} |
| [EXAMPLE] Suppliers and partners | External | Clear security requirements; proportionate security obligations in contracts; prompt notification of incidents that affect shared data | Suppliers and partners are part of the supply chain. They can introduce risk or be affected by the organization incidents. | Yes: security requirements and incident notification. | [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md); security clauses in material agreements; DPAs; supplier security reviews | Every 12 months and on new engagement | ISMS Manager | {Date} |
| [EXAMPLE] Law enforcement | External | Cooperation with lawful investigations; evidence preservation; compliance with legal production orders | Law enforcement can require logs, data, or records. ISMS controls must support evidence preservation. | Yes: evidence preservation and lawful disclosure. | Legal hold process; log retention; incident response procedure with law enforcement liaison | Every 12 months | Legal Counsel | {Date} |
| [EXAMPLE] Insurance providers | External | Accurate disclosure of security controls at inception and renewal; prompt notification of incidents that can give rise to claims; minimum control standards | Cyber insurance cover depends on the declared security controls. Non-compliance can void the cover. | Yes: control disclosure and incident notification. No: premium and cover decisions, because they are financial decisions outside the ISMS. | Annual control attestation; ISMS Manager review of the policy schedule; incident notification procedure covers the insurer | Every 12 months, at renewal | CFO | {Date} |
| [EXAMPLE] Certification body | External | Conformity with ISO/IEC 27001:2022; maintained ISMS documentation; availability for audits; timely correction of nonconformities | The findings of the certification body affect the certification status of the organization. | Yes: all listed requirements. | Internal audit programme; corrective action tracking; management review; audit readiness | Every 12 months, aligned with the certification cycle | ISMS Manager | {Date} |
| [EXAMPLE] Continuity-critical customers and service recipients | External | Assurance that service availability, recovery commitments, supplier dependencies, and environmental and climate-related disruption are understood and managed | Customer-facing services can depend on facilities, utilities, suppliers, cloud regions, or regional conditions. | Yes: continuity and resilience requirements. | Scope review; [Business Impact Analysis (BIA)](business-impact-analysis-bia.md); supplier risk review; business continuity plans; customer SLA and notification commitments | Every 12 months and on material service or dependency change | Business Continuity Manager | {Date} |

### Principal Service Commitments and System Requirements

This section records the principal service commitments of the organization to its customers. It also records the system requirements that support each commitment. It supports ISO/IEC 27001:2022 clauses 4.2 and 6.2 and SOC 2 criterion CC3.1.

A service commitment is a promise that the organization makes to its customers about the security, availability, or confidentiality of the system. A system requirement is a specification in an approved policy or procedure that the organization meets to achieve a commitment.

#### Sources of Commitments

Service commitments come from these sources:

- The customer agreement and its security terms.
- The service level agreement (SLA).
- The data processing agreement (DPA), where the organization processes personal data for the customer.
- Legal and regulatory requirements in [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md), for example LEG-01 for the GDPR and LEG-07 for the contractual security requirements of customers.
- Public statements about the system, for example the customer trust page. The trust page states only commitments that this section holds.

#### Rules

1. The ISMS Manager is the Record Owner of this section. The CISO approves it together with the register.
2. Record each commitment once, with a stable identifier `SC-##`. Record the standard commitment of the agreement template. Record a customer-specific commitment that differs from the template as a separate row, with the agreement reference.
3. Link each commitment to at least one system requirement in an approved policy or procedure. Before the organization agrees to a new or changed commitment, the ISMS Manager checks that a system requirement supports it. If no system requirement supports it, the ISMS Manager records a deviation and informs the CISO.
4. Link each commitment to the information security objective that measures it, by its OBJ ID in [Information Security Objectives](information-security-objectives.md). That objective names the commitment as its source (an applicable requirement). If no objective measures a commitment, record the reason and the control evidence that shows that the organization meets it.
5. The service commitments are an input to risk identification under [Risk Assessment Criteria](risk-assessment-criteria.md). The ISMS Manager uses this section in each risk assessment. Each risk to a commitment names its `SC-##` identifier in the Affected Asset or Objective column of [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md). A new or changed commitment is a new or changed contractual obligation. It triggers a reassessment of the affected risks.
6. The customer assurance communication in [Communication Procedure and Plan](communication-procedure-and-plan.md) gives the commitments, the system boundaries, and the responsibilities of the customers to the customers.

#### Commitments Register

The rows below are examples. They are not company facts. Replace each placeholder with the value in the approved agreement, and validate each link before approval.

| Commitment ID | Service Commitment | Source | Trust Services Category | System Requirements | Objective | Risk Input | Commitment Owner | Last Reviewed |
|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] SC-01 | Monthly availability of [service] of at least [target]%, outside announced maintenance | SLA [reference] | Availability | Recovery tier in [Business Impact Analysis (BIA)](business-impact-analysis-bia.md); [Capacity Management Procedure](capacity-management-procedure.md) | [OBJ-##] | [RS-##] | IT Operations Manager | {Date} |
| [EXAMPLE] SC-02 | Recovery of [service] after a disaster within a recovery time objective (RTO) of [hours] and a recovery point objective (RPO) of [hours] | SLA [reference] | Availability | [Business Impact Analysis (BIA)](business-impact-analysis-bia.md); [Backup Policy](backup-policy.md); restore tests in [Results of Backup Tests](results-of-backup-tests.md) | [OBJ-##] | [RS-##] | Business Continuity Manager | {Date} |
| [EXAMPLE] SC-03 | Encryption of customer data in transit and at rest | Customer agreement security terms [reference] | Security; Confidentiality | [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md); [Information Transfer Security Control](information-transfer-security-control.md) | [OBJ-##] | [RS-##] | IT Manager | {Date} |
| [EXAMPLE] SC-04 | Access to customer data only by authenticated users that the customer authorised, and by staff only for a recorded reason | Customer agreement security terms; DPA [reference] | Security; Confidentiality | [Access Management Policy](access-management-policy.md); [Access Rights Review Procedure](access-rights-review-procedure.md); [Privileged Access Rights Management](privileged-access-rights-management.md) | Example OBJ-01 | RS-01 | System Owner | {Date} |
| [EXAMPLE] SC-05 | Notification of a security incident that affects customer data without undue delay, and within [period] | Customer agreement; DPA; LEG-01 | Security | [Information Security Incident Response Procedure](information-security-incident-response-procedure.md); [Communication Plan](communication-plan.md) | [OBJ-##] | [RS-##] | Incident Manager | {Date} |
| [EXAMPLE] SC-06 | Deletion of customer data within [days] after the contract ends | Customer agreement; DPA [reference] | Confidentiality | [Information Deletion Procedure](information-deletion-procedure.md); [Results of Deletion](results-of-deletion.md) | [OBJ-##] | [RS-##] | System Owner | {Date} |

#### Review of Commitments

The ISMS Manager reviews this section with the full register, at least every 12 months and before the management review. The ISMS Manager also updates it within 10 business days after each of these events:

- A change to the customer agreement template, the SLA, or the DPA template.
- A new customer-specific commitment.
- A new or changed legal or regulatory requirement that sets a commitment.
- A change to a linked system requirement in a policy or procedure.
- A material change to the system boundaries in [Scope of the ISMS](scope-of-the-isms.md).

After each change, the ISMS Manager informs the Commercial Director. The customer assurance communication in [Communication Procedure and Plan](communication-procedure-and-plan.md) then tells the affected customers.

### Completion Instructions

- **Interested Party**: Identify each party as specifically as practical. Use a broad category, for example regulators, only when the parties in it have substantially the same requirements.
- **Their Requirements**: State what the party needs from the ISMS of the organization. Make each requirement specific enough to assess. Include climate-related, environmental, or continuity-resilience requirements where relevant.
- **Relevance to ISMS**: Explain why the requirements of this party are material to the design, operation, or scope of the ISMS.
- **Addressed Through ISMS?**: For each requirement, record Yes or No with the rationale (clause 4.2 c). The CISO approves each decision. A legal requirement stays applicable even when another management system addresses it.
- **How Addressed**: Link the policies, procedures, contracts, or controls that address each requirement with Yes. Update the link when the mechanism changes.
- **Review Frequency**: Every 12 months is the minimum. Parties with fast-changing requirements can need more frequent review.
- **Party Owner**: One role per party.
- **Service Commitment**: State the commitment as the agreement states it. Make it specific enough to measure. Give the agreement reference in Source.
- **System Requirements**: Link the approved policy, procedure, or control that sets each requirement.
- **Commitment Owner**: One role per commitment. This role runs the process or system that meets the commitment.

**Update frequency:** Review the full register at least every 12 months. Present it as an input to the management review in the ISMS Steering Committee (clause 9.3). The management review takes place in 2 of the 4 quarterly meetings. Update the register within 10 business days of a material change in the requirements of a party.

### Retention and Protection

Keep the current version in the ISMS document management system. Attach each reviewed version to the ISMS Steering Committee minutes. Retain the current and superseded versions according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Apply legal holds before disposal.

### Corrections

Do not overwrite an approved entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the ISMS Manager.

### Exceptions

Record each omission, overdue update, or missing evidence as a deviation. Assign an owner and a target date. Escalate material deviations to the ISMS Manager and the CISO.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
