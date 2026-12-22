# Scope of the ISMS

- Type: record
- Requirement: required
- PDCA phase: plan
- Artefact ID: ART-6AA6B1B2

This template records the boundaries and applicability of the organization's ISMS for approval by the Chief Information Security Officer (CISO).

## Framework mapping

- ISO 27001: 4.1, 4.2, 4.3, 4.4
- NIST RMF: Prepare
- PCI DSS: 12.5
- SOC 2: CC3.1

## Template

### Purpose

This template records the boundaries and applicability of the organization's ISMS for approval by the Chief Information Security Officer (CISO). The scope identifies the services, information, locations, and interfaces that the ISMS manages. It records the context and requirements that determine these boundaries. Each exclusion requires evidence that the ISMS can still achieve its intended outcomes.

### Scope

Complete this record for the ISMS as a whole. Review it at least annually. The current scope is part of the input pack of each management review in the ISMS Steering Committee, as given in the [Management Review Procedure](management-review-procedure.md). Reassess it when services, entities, locations, technology, suppliers, requirements, objectives, or relevant environmental conditions materially change.

This is an unfilled template. Bracketed fields and role names require validation before approval. Examples in other ISMS records do not establish facts about the organization.

#### Context and Scope Inputs

Use [External and Internal Issues](external-and-internal-issues.md) as the source register for context decisions. The ISMS Manager shall identify issues relevant to the organization's purpose and the ISMS's intended outcomes. These outcomes include protecting confidentiality, integrity, and availability, meeting applicable requirements, and supporting business objectives under the [Information Security Policy](information-security-policy.md).

| Issue / Source Reference | Internal or External | Effect on Intended Outcomes | Boundary / ISMS Decision | Owner / Review Date |
|---|---|---|---|---|
| [Issue and source] | [Internal or external] | [Effect on security outcomes] | [Boundary decision and reason] | [Role and date] |

Consider strategy, governance, resources, skills, technology, threats, suppliers, and applicable obligations. Record the relevant issues and the evidence used to determine their effect on the scope.

The ISMS Manager shall determine whether climate change is a relevant issue. Record the decision even when climate change is not relevant.

| Climate Change Relevant? | Evidence and Rationale | Effect on Scope / Dependencies | Decision Owner / Review Date |
|---|---|---|---|
| [Yes or no] | [Basis for the decision] | [Effect or reason for no change] | [Role and date] |

Consider effects on facilities, utilities, supplier sites, cloud regions, and recovery dependencies. Check [Requirements of Interested Parties](requirements-of-interested-parties.md) for relevant requirements related to climate change. Do not assume that these issues or requirements apply without evidence.

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Draft and maintain scope | ISMS Manager | CISO | Process Owners, System Owners, Legal Counsel, Compliance Officer, Data Protection Officer (DPO), Business Continuity Manager, Facilities Manager | Top Management |
| Identify services, dependencies, and interfaces | Process Owners and System Owners | Top Management | IT Director, IT Operations Manager, Asset Owners, Suppliers | ISMS Manager |
| Validate obligations and interested-party requirements | Compliance Officer (held by Legal Counsel) | CISO | DPO, Process Owners, System Owners | ISMS Manager |
| Approve scope and exclusions | ISMS Manager | CISO | Process Owners; Legal Counsel; DPO | Top Management |
| Maintain ISMS process documentation and document control | ISMS Manager | CISO | Process Owners, System Owners, Document Owners | Top Management |

Top Management (Geschäftsführung: CEO and CFO) approves the [Information Security Policy](information-security-policy.md). The CISO approves the scope as an ISMS process document, and Top Management is informed, as ISMS Roles and Terminology requires. The ISMS Steering Committee is Top Management's ISMS decision forum. The CISO reports to the CEO and is a member of this committee. The ISMS Manager reports to the CISO.

Top Management appoints the Compliance Officer and the DPO. Legal Counsel holds the Compliance Officer appointment. The Compliance Officer maintains the legal and regulatory requirements register. The DPO reports directly to Top Management.

Record the assigned persons and delegated authority before approval. The CISO retains scope approval authority. Apply [Segregation of Duties Control](segregation-of-duties-control.md) when one person holds conflicting duties.

### Scope Statement
> The ISMS of the organization covers the delivery of [products and services] to [customers and markets] by [legal entities] at [locations]. It covers [business functions and technology environments]. It governs the people, processes, information, technology, facilities, and third-party dependencies needed for these services. The boundary tables identify the included items and interfaces. The exclusions table records each excluded item and its justification.

The ISMS Manager shall check this statement against the boundary tables, context decisions, and requirement decisions.

### Organisational Boundaries
| Item | Included Entity / Function | Rationale | Owner |
|---|---|---|---|
| Legal entities | [Enter legal entities] | [Why included] | [Role] |
| Business services | [Enter services/products] | [Why included] | [Role] |
| Supporting functions | [Enter HR, Finance, IT, etc.] | [Dependency] | [Role] |
| Personnel | [Employees, contractors, third parties] | [Applicability] | [Role] |

### Physical and Geographic Boundaries
| Location / Region | Activities | Information / Systems | Included? | Rationale |
|---|---|---|---|---|
| [Location] | [Activities] | [Assets] | [Yes/No] | [Reason] |

The location table shall address remote work, home offices, co-working facilities, data centres, and supplier locations that process or protect in-scope information. Record relevant environmental exposure that affects availability, facility resilience, supplier dependencies, or recovery assumptions.

### Technology Boundaries
| Environment / Platform | Purpose | Data / Criticality | Responsibility Model | Included? |
|---|---|---|---|---|
| [On-premises / cloud / SaaS / OT / development environment] | [Purpose] | [Classification] | [Company / shared / supplier] | [Yes/No] |

Include identity services, endpoints, networks, source repositories, CI/CD, production, backup, monitoring, security tooling, and administrative interfaces relevant to in-scope services.

### Information Boundaries
| Information Category | Owners | Classification | Processing Context | Applicable Obligations |
|---|---|---|---|---|
| [Customer, employee, product, security, financial, etc.] | [Role] | [Class] | [Where/how processed] | [Law/contract] |

### Interfaces and Dependencies
| Interface / Dependency | Direction | Information or Service Exchanged | Security Responsibility | Assurance / Control |
|---|---|---|---|---|
| [Supplier, customer, shared corporate service, authority] | [Inbound/outbound/both] | [Description] | [Owner] | [Contract, control, evidence] |

An interface does not fall outside the ISMS solely because another party operates it. For each shared responsibility, identify the party that performs the control and the party that provides evidence. Identify how the organization checks that evidence and manages control failures.

### Interested Parties and Requirements
Use [Requirements of Interested Parties](requirements-of-interested-parties.md) as the source register. Use [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md) to confirm applicable obligations. Record which relevant requirements the ISMS addresses and how each decision affects its scope.

| Interested Party / Register Reference | Relevant Requirement / Source | Basis | Addressed Through ISMS? / Rationale | Scope Effect / ISMS Mechanism |
|---|---|---|---|---|
| [Party and entry] | [Requirement and source] | [Legal, contractual, or voluntary] | [Yes or no, with reason] | [Boundary and ISMS mechanism] |

Include relevant requirements related to climate change when the source register identifies them. A scope exclusion cannot remove a binding information security obligation.

### Exclusions
| Excluded Item | Reason | Dependency on In-Scope Services | Risk / Impact Analysis | Approval |
|---|---|---|---|---|
| [Item] | [Reason] | [None or describe] | [Why exclusion does not compromise intended outcomes] | [Role/date] |

Exclusions shall not depend solely on ownership, outsourcing, inconvenience, or current control maturity. The ISMS Manager shall assess each proposed exclusion against context, requirements, information flows, and dependencies. Use [Risk Assessment Criteria](risk-assessment-criteria.md) under the [Risk Management Policy](risk-management-policy.md). Record the assessment in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md).

The Risk Owner shall request acceptance of current or residual risk. The ISMS Manager shall prepare the request and record the decision. The [Risk Acceptance Criteria](risk-acceptance-criteria.md) set the required signers, the maximum acceptance period, and the expiry for each risk level. Scope approval does not replace risk acceptance or change its delegated authority.

An excluded entity or activity can still supply a dependency that the ISMS must manage. Record these interfaces above. If there are no exclusions, record that decision explicitly.

Scope exclusions do not permit exclusion of ISO/IEC 27001 requirements in Clauses 4 to 10 when claiming conformity. Retain requirements needed to address identified risks or binding obligations. Document Annex A control applicability and justification in the [Statement of Applicability (SoA)](statement-of-applicability-soa.md).

### ISMS Processes and Interactions

The organization shall establish, implement, maintain, and continually improve the ISMS in accordance with ISO/IEC 27001 and the [Information Security Policy](information-security-policy.md). The ISMS includes the required processes and their interactions. This scope record identifies boundaries and process references. It does not provide evidence that those processes operate effectively.

The ISMS Manager owns and maintains the ISMS process documentation and runs document control. The CISO is accountable for the ISMS and approves its process documentation, including this scope. Top Management approves the Information Security Policy.

Each procedure shall state one Document Owner, one approver, and a review interval. The Process Owner or System Owner is the Document Owner for an operational procedure. The ISMS Manager owns the process documentation for Clauses 4 to 10.

Complete the table with the processes needed for the approved scope. Identify inputs, outputs, and handoffs for planning, operation, monitoring, audit, management review, corrective action, and continual improvement.

| Process / Procedure Reference | Process Owner / Document Owner | Inputs / Upstream Process | Outputs / Downstream Process | Criteria / Evidence Reference |
|---|---|---|---|---|
| [Process and approved procedure] | [Process Owner role and one Document Owner role] | [Input and source process] | [Output and receiving process] | [Execution criteria and evidence] |

Trace context and requirements into [Information Security Objectives](information-security-objectives.md), [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md), the [Risk Treatment Plan](risk-treatment-plan.md), and the SoA. Trace operational evidence into [ISMS Review and Monitoring](isms-review-and-monitoring.md) and management review. Trace findings into the [Corrective Action Procedure](corrective-action-procedure.md) and risk reassessment. Use [Results of Management Reviews](results-of-management-reviews.md) to record improvement decisions and required changes to the ISMS.

### Completion Instructions

1. Identify the products and services whose security outcomes the ISMS must protect.
2. Record relevant internal and external issues and the climate change relevance decision.
3. Record relevant interested parties and the requirements that the ISMS addresses.
4. Trace the people, processes, information, technology, facilities, and suppliers needed to deliver the services.
5. Identify the legal entities and locations with accountability or processing responsibilities.
6. Record the boundaries and shared responsibilities for each interface.
7. Check the boundaries against inventories, process maps, data flows, contracts, risk assessments, continuity plans, and the SoA.
8. Record each exclusion and its impact on ISMS outcomes and obligations.
9. Use precise boundaries and evidence references. Use `N/A` with a reason where a field does not apply.
10. Record each assumption as `[ASSUMPTION]` with its basis, validation owner, and due date. Resolve material boundary uncertainty before approval.
11. Obtain CISO approval of the scope, including exclusions, and inform Top Management. Complete the document header with the version and effective date.
12. Make the current approved scope available as documented information under the [Documents and Records Policy](documents-and-records-policy.md).

### Scope Approval and Review

The ISMS Manager owns this record. The CISO approves it.
The document header is the source for the version, approver, effective date, next review date, and changes.
Record the CISO approval evidence in the table below.

| Preparer / Date | Review Evidence | Approval Reference |
|---|---|---|
| [Name or role and date] | [Context, requirements, boundaries, exclusions, and process checks] | [CISO approval reference and date] |

The scope review shall assess whether the boundaries support an effective ISMS and whether improvement is needed. Record the conclusion in [Results of Management Reviews](results-of-management-reviews.md). Assign each required change an owner and due date. The ISMS Manager, as the SoA Document Owner, updates the SoA after each approved scope change. Update affected risks, objectives, inventories, contracts, procedures, and the SoA when the scope changes.

### Retention and Protection

Retain the current approved scope and superseded approved versions for at least the certification cycle plus one additional cycle. Apply longer periods when the [Documents and Records Policy](documents-and-records-policy.md) or applicable obligations require them. Protect the record and its approval evidence from unauthorised change. Make the approved scope available to relevant interested parties under the [Documents and Records Policy](documents-and-records-policy.md).

### Exceptions

The ISMS Manager shall escalate scope disputes and proposed exclusions to the CISO and Top Management. Record temporary uncertainty as an action with an owner and due date. Do not omit an uncertain boundary. Do not treat a draft as an approved scope.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
