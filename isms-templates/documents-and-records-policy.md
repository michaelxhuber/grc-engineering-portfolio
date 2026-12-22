# Documents and Records Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-28D97BFF

This policy defines how the organization creates, approves, identifies, distributes, changes, protects, retains, retrieves, and disposes of ISMS documents and records.

## Framework mapping

- ISO 27001: 7.5, 7.5.1, 7.5.2, 7.5.3
- ISO 27002: 5.12, 5.13, 5.33, 8.6
- ISO 22301: 7.5, 7.5.1, 7.5.2, 7.5.3, 8.6
- SOC 2: CC2.1, CC5.3, C1.1, C1.2

## Template

### Introduction

This policy defines how the organization creates, approves, identifies, distributes, changes, protects, retains, retrieves, and disposes of ISMS documents and records. Its purpose is to ensure that personnel use current approved instructions and that reliable evidence of decisions and control operation remains available.

### Objective

The objective of this policy is to establish consistent, risk-based, and accountable requirements for documents and records across the organization.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Records Protection and Management Control](records-protection-and-management-control.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all documented information required by the ISMS or determined by the organization to be necessary for effective security management, including:

- Policies, standards, procedures, plans, baselines, templates, and work instructions.
- Registers, logs, approvals, reports, meeting minutes, test results, tickets, attestations, and other evidence.
- Documents and records received from customers, suppliers, regulators, certification bodies, or other external sources.
- Information in repositories, business applications, ticketing systems, source-control platforms, email, paper, and approved cloud services.

### Policy Requirements

#### Document Classes
| Class | Purpose | Typical Examples |
|---|---|---|
| Policy | States direction and mandatory principles. | Information Security Policy, Risk Management Policy |
| Standard | Defines mandatory technical or operational requirements. | Hardening baseline, cryptographic standard |
| Procedure | Defines roles, sequence, inputs, outputs, evidence, and escalation for an activity. | Access review, incident response |
| Plan | Defines intended actions, resources, timing, and responsibilities for a future or recurring activity. | Audit programme, treatment plan |
| Record | Provides evidence of a decision, state, event, result, or completed activity. | Risk register, review minutes, test log |
| External Document | Originates outside the organization but is necessary to plan or operate the ISMS. | Law, standard, contract, supplier instruction |

#### Identification and Document Control
Controlled documents shall include or be associated with:

- Classification.
- Title and unique document identifier.
- Version and lifecycle status.
- Owner and approver.
- Effective date and next review date.
- Change summary or revision history.

Identifiers shall be unique and follow the approved naming convention. Draft, approved, superseded, withdrawn, and archived states shall be distinguishable.

#### Creation and Approval
1. Documents shall use the approved structure for their type and be written for the intended audience.
2. Requirements shall be specific enough to assign accountability and test compliance.
3. Documents shall be reviewed for technical accuracy, operational feasibility, conflicts, applicable obligations, and dependent documents.
4. A document shall not become effective until the approver for its type approves it. Top Management approves the [Information Security Policy](information-security-policy.md). The Chief Information Security Officer (CISO) approves ISMS process documents, including the [Scope of the ISMS](scope-of-the-isms.md), topic-specific policies, and ISMS registers and records. One record is an exception. The Internal ISMS Auditor approves the annual ISMS oversight summary to the Gesellschafterversammlung. The CISO does not approve or change it ([Internal Audit Procedure](internal-audit-procedure.md)). The manager of the function approves an operational procedure. For IT procedures, this is the IT Director. Each document shall state one owner role, one approver, and a review interval.
5. Approval evidence shall be retained with the controlled document or in the workflow system.

#### Publication and Access
1. Current approved versions shall be available where needed and protected against unauthorised modification.
2. Each document and record shall be classified and labelled as given in [Information Classification and Labelling Control](information-classification-and-labelling-control.md).
3. Access shall follow classification, business need, and least privilege.
4. Printed or exported copies are uncontrolled unless explicitly identified and managed as controlled copies.
5. Controlled repositories shall have enough capacity to keep records available for their retention period. Their capacity shall be monitored as given in the [Capacity Management Procedure](capacity-management-procedure.md).
6. External distribution shall be authorised and protected according to classification and contractual restrictions.

#### Change and Version Management
1. Changes shall state what changed, why, who approved the change, and when it becomes effective.
2. Material changes shall trigger review of affected training, procedures, controls, risks, contracts, and related documents.
3. Superseded versions shall be removed from points of use and retained only when required for legal, audit, operational, or knowledge-preservation purposes.
4. Emergency changes may use an expedited approval path but shall receive retrospective review within a defined period.

#### Records Management
1. Records shall be created at the point of activity or as soon as reasonably practical.
2. Entries shall be accurate, complete, attributable, legible, dated, and protected from unauthorised alteration.
3. Corrections shall preserve traceability; records shall not be silently overwritten where auditability is required.
4. Required supporting evidence shall be linked or stored with the record.
5. Blank examples shall be clearly labelled; illustrative data shall not be mistaken for actual evidence.

#### Retention and Disposal
1. Retention periods shall be based on legal, regulatory, contractual, business, risk, audit, and limitation-period requirements.
2. Legal hold, investigation, litigation, regulatory request, or incident preservation requirements suspend routine disposal.
3. Disposal shall be authorised, recorded where required, and performed using methods appropriate to information classification and media type.
4. Records shall not be retained indefinitely without a documented reason.
5. The approved ISMS scope and each superseded approved version shall be retained for at least the certification cycle plus one further cycle, as [Scope of the ISMS](scope-of-the-isms.md) requires. A longer legal or contractual period has priority.

#### External Documents
External documents necessary for the ISMS shall have an identified owner, authoritative source, applicable version, access location, and review mechanism. Changes to external obligations shall be assessed for impact on policies, controls, risk, and evidence requirements.

#### Roles & Responsibilities
| Role | Responsibilities |
|---|---|
| Document Owner | Ensure accuracy, suitability, review, approval, and communication. Define access and retention requirements. Each document has one Document Owner. The ISMS Manager is the default Document Owner of ISMS process documents and topic-specific policies. |
| Approver | Confirm that the document is appropriate, authorised, and consistent with business and compliance requirements. The approver for each document type is given in Creation and Approval. |
| ISMS Manager | Run document control: naming rules, the controlled repository, review status, archived versions, and publication records. Implement access control, backup, integrity, availability, logging, and recovery for controlled repositories. |
| Record Owner | Define required fields, evidence sources, review frequency, protection, retention, and authorised disposal. The ISMS Manager is the Record Owner of ISMS registers. |
| Contributors | Use approved templates, make accurate and timely entries, keep supporting evidence, and follow change controls. |
| Users | Use the current approved version. Report obsolete, inaccessible, inaccurate, or conflicting information. |

#### Compliance & Exceptions
A repository or process that cannot meet this policy requires a documented exception, a risk assessment, compensating controls, an owner, and an expiry date. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. Records under legal hold or regulatory preservation are not eligible for disposal exceptions that shorten retention.

### Monitoring and Review

The ISMS Manager shall monitor:

- Documents overdue for review.
- Missing owners, approvers, versions, or effective dates.
- Use of superseded or uncontrolled documents.
- Access, integrity, backup, and recovery failures.
- Records missing required fields or evidence.
- Retention and disposal actions.

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a material change in repositories, legal obligations, document conventions, or the ISMS operating model. The CISO approves it.

The implementing control [Records Protection and Management Control](records-protection-and-management-control.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
