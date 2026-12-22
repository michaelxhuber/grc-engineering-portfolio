# Employment Contractual Agreements

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-C55A5C09

This register documents the information security obligations, confidentiality requirements, and acceptable-use clauses included in employment and contractor agreements at the organization.

## Framework mapping

- ISO 27002: 6.2, 6.6, 5.10, 5.31
- NIST CSF: GV.OC-03, GV.RR-04
- SOC 2: CC1.1, CC2.3, C1.1

## Template

### Purpose

This register documents the information security obligations, confidentiality requirements, and acceptable-use clauses included in employment and contractor agreements at the organization. It tracks the template version used for each agreement, individual or party signature evidence, signature time, and the effective security-term version. It supports coverage reconciliation and material-change acceptance so that security obligations are contractually binding before first access, in accordance with **ISO 27002:2022 6.2** (Terms and conditions of employment) and **6.6** (Confidentiality or non-disclosure agreements).

This record does not duplicate the requirements in [Human Resources Security Policy](human-resources-security-policy.md), [Employment Agreement Control](employment-agreement-control.md), [Confidentiality Agreement Control](confidentiality-agreement-control.md), or [IT Security Policy](it-security-policy.md). Follow those documents for the operative requirements. This record provides the evidence that those controls require.

### Scope

All contract types used at the organization, including permanent and fixed-term employment contracts, temporary worker agreements, consultant contracts, supplier service agreements, and internship contracts within the ISMS boundary defined in [Scope of the ISMS](scope-of-the-isms.md).

### Ownership and Responsibilities

The **HR Manager** is the Record Owner and is accountable for completeness, accuracy, access control, and review. The **Chief Information Security Officer (CISO)** approves this ISMS record template only; this approval covers the ISMS record artefact and does not extend to operational employment or contractor agreements. Operational contract execution follows documented HR, Legal, and delegated signatory authority — the authorised the organization contract signatory and the individual or party sign each agreement under that authority, which is separate from the CISO's ISMS record template approval. The ISMS Manager coordinates annual review with the HR Manager. Legal Counsel reviews contract templates for legal compliance.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain this register and entries | HR Manager | HR Manager | ISMS Manager | CISO |
| Approve this ISMS record template | HR Manager (prepares) | CISO (approves this ISMS record template) | Legal Counsel; DPO where personal data is affected | Top Management |
| Execute operational contracts (employment and contractor agreements) | Authorised signatory (HR or Legal) per documented authority | HR Manager | Legal Counsel | CISO |
| Legal compliance review of templates | Legal Counsel | HR Manager | DPO | CISO |
| Annual record review | HR Manager | HR Manager | ISMS Manager; Legal Counsel | CISO |
| Coverage reconciliation | HR Manager | HR Manager | IT Operations Manager; System Owners | ISMS Manager |
| Correction of protected fields | HR Manager | HR Manager | Legal Counsel | ISMS Manager |

### Required Gates Before First Access

The following gates must be satisfied before any person or party begins work or receives access to the organization information or systems. Record evidence of each gate in the register below. Document justified N/A per applicability; there is no N/A for signed security terms (G1).

| Gate | Requirement | Applicability | Evidence Required |
|---|---|---|---|
| G1 | Security terms signed before engagement or work starts and before first access | All relationships within scope — no exceptions | Signed agreement with date, signature time (HH:MM TZ), authoritative earliest start/access deadline reference, and template version recorded; signature must pre-date engagement or work start and first access |
| G2 | Confidentiality agreement where applicable | Required before access to confidential information per [Human Resources Security Policy](human-resources-security-policy.md) and [Confidentiality Agreement Control](confidentiality-agreement-control.md); document N/A with reason if no confidential information is accessed | Entry in [Non-disclosure Agreement (NDA)](non-disclosure-agreement-nda.md) register cross-referenced here, or embedded confidentiality clause reference with date; N/A with justification if genuinely not applicable |
| G3 | Acceptable-use duties evidenced | Applicable to all personnel and contractors operating the organization systems; duties may be embedded in the main agreement or a referenced policy clause | Reference to clause in signed agreement with date; no standalone AUP or IT Policy acknowledgement gate is created by this register |
| G4 | DPA in place (processor relationships only) | Required only where the organization engages the party as a data processor under GDPR Article 28; record the lawful relationship role and applicability evidence — not all contractors are processors | Executed DPA reference with applicability evidence; N/A with documented role assessment if no processor relationship exists |

A DPA applies only where a processor relationship exists. Security terms (G1) must be signed before engagement and before first access; a DPA does not replace them or applicable confidentiality and acceptable-use duties (G2 and G3).

### Employment Agreement Security Clauses Register

| Entry ID | Contract Type | Template ID | Template Version | Party Name or Role | Organisation | Agreement Date (Signed) | Signature Time (HH:MM TZ) | Earliest Authorised Start / Access Deadline (date, time, TZ) | Effective Security-Term Version | G1 | G2 | G3 | G4 | Delegated Contract Approval Reference | Delegated Contract Approver Role | Delegated Contract Approval Date | DPA Reference | Last Template Update | Legal Review Date | Coverage Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| _(blank — add one row per agreement)_ | | | | | | | | | | | | | | | | | | | | | |

**Column guidance**

| Column | How to Complete |
|---|---|
| Entry ID | Unique identifier, e.g. ECA-2026-001. Assign sequentially at point of execution. |
| Contract Type | Name the category: Permanent Employment, Fixed-Term Employment, Temporary Worker, Consultant / Freelancer, Supplier Service Agreement, Internship, or Other. |
| Template ID | Reference to the approved contract template used, e.g. HR-EMPL-v4. |
| Template Version | Version of the template in force when the agreement was signed. |
| Party Name or Role | Full name of the individual, or legal name of the entity. Use a role label only where naming individuals in this register conflicts with data minimisation requirements; if so, link to the restricted HR case file. |
| Organisation | The organization department (employees) or external legal entity (contractors, suppliers). |
| Agreement Date (Signed) | YYYY-MM-DD. The date all required parties signed. |
| Signature Time (HH:MM TZ) | Record time and time zone. The signature time must precede both engagement or work start and first access. Record verifiable prior-signing evidence if exact signature time is unavailable. |
| Earliest Authorised Start / Access Deadline | Record the earliest of engagement or work start and first access, with date, time, time zone, and authoritative HR or procurement event references. G1 is satisfied only when signing precedes both events. |
| Effective Security-Term Version | Version of the security clauses and referenced policies in force at signing, e.g. IS-TERMS-2026-Q1. Enables reconciliation when policy versions change. |
| G1–G4 | Record Yes / No / N/A and the evidence reference (document ID or file path) for each gate. G4 is N/A unless a processor relationship exists. |
| Delegated Contract Approval Reference | Reference to the HR, Legal, or delegated signatory authority record under which the operational agreement was approved and signed. |
| Delegated Contract Approver Role | The role of the authorised signatory who approved this agreement under documented HR or Legal authority. |
| Delegated Contract Approval Date | YYYY-MM-DD when the authorised signatory approved this agreement. |
| DPA Reference | DPA document ID if G4 applies. Leave blank otherwise. |
| Last Template Update | YYYY-MM-DD when the template was last revised. |
| Legal Review Date | YYYY-MM-DD when Legal Counsel last confirmed compliance with current law. |
| Coverage Status | Current / Gap / Pending Remediation. |
| Notes | Material exceptions, open actions, or cross-references. |

### Template Inventory and Approval Record

Track each approved contract template separately. The CISO approves this ISMS record template. Operational employment and contractor agreement templates are reviewed by Legal Counsel and approved under documented HR or Legal authority; that approval is separate from the CISO's ISMS record template approval.

| Template ID | Contract Category | Current Version | Legal Review Date | Security Clauses Summary | Acceptable-Use Method (clause reference) | Confidentiality Method (clause or NDA reference) | Predecessor Template ID | Delegated Template Approval Reference | Delegated Template Approver Role | Delegated Template Approval Date | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| _(blank — add one row per template)_ | | | | | | | | | | | |

### Material-Change Acceptance Tracking

When a template is updated materially, existing agreements must be reviewed and, where required, supplemented or re-executed. Record each change cycle here.

| Change Ref | Template ID | Change Description | Change Effective Date | Legal Deadline (if change is legally driven) | Parties Requiring Re-execution | Re-execution Deadline | Evidence of Acceptance | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|
| _(blank)_ | | | | | | | | | |

**Legal deadline rule.** When a legal or regulatory change requires a contract update, the updated terms must be effective by the legally confirmed deadline. Legal Counsel confirms the binding deadline from applicable law and records it in the Legal Deadline column above. The HR Manager tracks closure against that date with a recorded owner, due date, and closure evidence.

### Coverage Reconciliation

The HR Manager reconciles the in-scope population against signed-agreement coverage at the defined frequency under [Employment Agreement Control](employment-agreement-control.md). Record the approved frequency, next due date, and evidence for each run.

| Reconciliation Date / Approved Frequency / Next Due Date | In-Scope Population Count | Agreements with All Gates Satisfied | Gaps Identified | Gap Owner | Remediation Deadline | Closed Date | Evidence Reference |
|---|---|---|---|---|---|---|---|
| _(blank)_ | | | | | | | |

Coverage gaps must be closed by obtaining the required signatures or by removing access. Granting access with no signed security agreement is not acceptable. Route supplier-relationship gaps through [Supplier Management Policy](supplier-management-policy.md) remediation.

### Retention Schedule

Retention periods are purpose-based in accordance with [Documents and Records Policy](documents-and-records-policy.md) and applicable law. There is no universal fixed period for all agreement types.

| Record Type | Retention Basis | Retention Period | Start Event | Legal Hold Eligible | Disposal Method | Disposal Evidence Required |
|---|---|---|---|---|---|---|
| Signed employment agreements (employees) | Per approved schedule — [Documents and Records Policy](documents-and-records-policy.md); employment law; limitation periods; confirmed by Legal Counsel per jurisdiction, record class, purpose, and legal basis | Per approved schedule — record approved period, start event, deletion date, and approval basis on instantiation; no fixed or default period is set by this template | Per approved schedule start event confirmed on instantiation | Yes | Secure destruction or approved deletion method per [Information Deletion Procedure](information-deletion-procedure.md) | Yes — record disposal date, method, authorising role, and confirmation that no legal hold was active |
| Signed contractor / consultant agreements | Per approved schedule — [Documents and Records Policy](documents-and-records-policy.md); contract law; limitation periods; confirmed by Legal Counsel per jurisdiction, record class, purpose, and legal basis | Per approved schedule — record approved period, start event, deletion date, and approval basis on instantiation; no fixed or default period is set by this template | Per approved schedule start event confirmed on instantiation | Yes | Secure destruction or approved deletion method per [Information Deletion Procedure](information-deletion-procedure.md) | Yes — record disposal date, method, authorising role, and confirmation that no legal hold was active |
| Signed supplier service agreements | Per approved schedule — [Documents and Records Policy](documents-and-records-policy.md); contract law; limitation periods; audit requirements; confirmed by Legal Counsel per jurisdiction, record class, purpose, and legal basis | Per approved schedule — record approved period, start event, deletion date, and approval basis on instantiation; no fixed or default period is set by this template | Per approved schedule start event confirmed on instantiation | Yes | Secure destruction or approved deletion method per [Information Deletion Procedure](information-deletion-procedure.md) | Yes — record disposal date, method, authorising role, and confirmation that no legal hold was active |
| Executed NDAs | Per [Non-disclosure Agreement (NDA)](non-disclosure-agreement-nda.md) and [Documents and Records Policy](documents-and-records-policy.md); approved schedule per record class, purpose, and jurisdiction confirmed by Legal Counsel | Per approved schedule — record approved period, start event, deletion date, and approval basis on instantiation; no fixed period is set by this template | Per approved schedule start event confirmed on instantiation | Yes | Secure destruction or approved deletion method per [Information Deletion Procedure](information-deletion-procedure.md) | Yes — record disposal date, method, authorising role, and confirmation that no legal hold was active |
| Superseded template versions | Audit evidence; per [Documents and Records Policy](documents-and-records-policy.md) approved schedule | Per approved schedule confirmed by Legal Counsel — record approved period, start event, deletion date, and approval basis on instantiation; no fixed period is set by this template | Date of supersession | Yes | Approved deletion method | Yes |
| Coverage reconciliation records | ISMS audit evidence | Per [Documents and Records Policy](documents-and-records-policy.md) and applicable audit cycle — record approved period, start event, deletion date, and approval basis on instantiation | Date of record | Yes | Approved deletion method | Yes |

Legal holds suspend routine disposal of the affected records. The HR Manager applies a hold on notification from Legal Counsel or the CISO. Held records are not disposed of until Legal Counsel confirms the hold is released in writing; the release confirmation shall identify the affected scope and the preservation or disposal decision. Record each hold, its basis, the date applied, the scope, and the date lifted in the correction history below or in a linked legal-hold register.

Disposal of personal data in agreements follows [Privacy Policy](privacy-policy.md) and [Protection of PII Procedure](protection-of-pii-procedure.md). A security retention purpose does not justify indefinite storage. Correction and erasure of agreement records also follow the approved schedule and lawful basis.

### Correction History

Protected fields — Party Name or Role, Organisation, Agreement Date, Signature Time, Effective Security-Term Version, and Gates evidence — must not be altered after approval without recording the correction here. The HR Manager, as Record Owner, authorises each evidence correction. Correction history follows the approved schedule, lawful correction and erasure requirements, and scoped legal holds.

| Correction ID | Entry ID Affected | Field Changed | Prior Value | New Value | Reason | Correcting Role | Record Owner Authorisation Reference | Date and Time |
|---|---|---|---|---|---|---|---|---|
| _(blank)_ | | | | | | | | |

Silent overwriting of signed-agreement evidence is not permitted. Corrections are additive: the prior value is preserved in this table.

### Exceptions

Document omissions, overdue gate completions, missing signatures, coverage gaps, overdue legal reviews, and other deviations here. Assign an owner and target remediation date. Escalate material exceptions to the HR Manager and ISMS Manager. Exceptions that expose a risk require treatment under [Risk Acceptance Criteria](risk-acceptance-criteria.md).

| Exception ID | Entry ID or Template ID | Description | Risk Level | Owner | Target Date | Compensating Control | Acceptance Reference | Status |
|---|---|---|---|---|---|---|---|---|
| _(blank)_ | | | | | | | | |

An exception does not permit access to the organization information without a signed agreement containing security terms. Pre-existing agreements that predate current security clauses require a documented remediation plan — they are exceptions, not permanent gaps.

### Retention and Protection of This Register

This register is stored in the approved ISMS repository. Access is restricted to HR Manager, Legal Counsel, CISO, and the ISMS Manager on a need-to-know basis by assigned duty. Personal data in this register is subject to [Privacy Policy](privacy-policy.md) and data minimisation requirements. The HR Manager reviews access rights to this register at least annually.

Retain each entry and its linked records under the approved schedule per record class, purpose, and jurisdiction, with individual deletion triggers, protection for audit and legal holds, and preservation of correction history. Record the schedule ID, purpose, jurisdiction, approved retention period, start event, deletion date, approval reference, and disposal evidence for each record class on instantiation. Do not use the longest active agreement as a blanket retention rule — this over-retains records of unrelated people. Legal holds take priority over routine disposal and apply per entry, not to the whole register.

### Review Intervals and Triggers

**Annual review.** The HR Manager reviews all entries and the template inventory at least annually. The ISMS Manager coordinates this review as part of the management review cycle.

**Triggered updates.** Update this register and the affected template or entry within the time specified when any of the following occur.

| Trigger | Required Action | Deadline |
|---|---|---|
| New employment or engagement | Create entry; satisfy applicable gates | Before engagement or work starts and before first access |
| Legal or regulatory change requiring contract update | Update contract template under documented HR or Legal authority; Legal Counsel confirms the binding effective deadline from applicable law; re-execute affected agreements | By the legally confirmed effective deadline — not a generic grace period; record owner, due date, and closure evidence |
| Material change to referenced policies or security terms | Assess whether re-execution is required; record in material-change tracking table; assign an owner and due date | Per controlled change process with recorded owner, due date, and closure evidence; no fixed calendar target is set by this template |
| Role change or contract renewal | Confirm gates remain satisfied under current template version | Before new access rights take effect |
| Termination or engagement end | Record end date; confirm continuing obligations briefed; link to [Post-Termination Information Security Responsibilities](post-termination-information-security-responsibilities.md) | At or before relationship end |
| Coverage gap identified in reconciliation | Obtain signature or remove access | Per [Employment Agreement Control](employment-agreement-control.md) service level |
| Legal hold applied or lifted | Update hold status; suspend or resume disposal accordingly | Immediately on notification |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
