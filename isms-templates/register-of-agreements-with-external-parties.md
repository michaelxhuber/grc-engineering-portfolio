# Register of Agreements with External Parties

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-75097D88

This register records all agreements between the organization and suppliers or other external parties that have access to the organization information assets, systems, or premises.

## Framework mapping

- ISO 27002: 5.19, 5.20, 5.21, 5.22
- GDPR: Article 28
- PCI DSS: 12.8, 12.9
- CIS Controls v8: 15
- SOC 2: CC2.3, CC9.2

## Template

### Purpose

This register records all agreements between the organization and suppliers or other external parties that have access to the organization information assets, systems, or premises. It provides a central view of third-party relationships, the security controls required in each agreement, and the review cycle for each engagement, in accordance with [Supplier Management Policy](supplier-management-policy.md) and ISO 27002 controls 5.19, 5.20, 5.21, and 5.22.

The [Supplier Management Policy](supplier-management-policy.md) delegates the following decisions to this register:

- Tier definitions, including the criteria that distinguish each tier from the contextual risk bands used in the risk assessment process.
- The minimum security clauses required at each tier.
- The review frequency for each tier.

The tier scheme and review frequencies in this register are approved internal choices. They are not requirements of ISO/IEC 27001 or ISO 27002.

> **Template notice.** Replace every `the organization` placeholder. Illustrative rows labelled `[EXAMPLE]` must be removed before the register is placed in controlled use. Blank rows are the approved form for new entries.

---

### Scope

This register covers all the organization suppliers, contractors, cloud service providers, outsourcing partners, and any other external party that processes, stores, or transmits the organization information, or that has physical or logical access to the organization systems or premises.

It includes:

- All active agreements.
- All terminated agreements that remain within the approved retention schedule (see [Section: Retention and Disposal](#retention-and-disposal)). Termination of an agreement does not mean all closure evidence is complete. Each terminated record shall remain open until all closure evidence items are confirmed.

This register does not limit entries to agreements signed within any fixed prior period. Retention is governed by the approved retention schedule, not by a rolling cutoff.

---

### Ownership and Responsibilities

| Role | Responsibility |
|---|---|
| **Record Owner — ISMS Manager** | Accountable for completeness, accuracy, access control, and scheduled review of this register. Authorises corrections. Reviews this record at least annually and after any material change to the supplier base or applicable obligations. |
| **Approver — Chief Information Security Officer (CISO)** | Approves this record template and any changes to it. |
| **Relationship Owner (System Owner or Process Owner, per supplier)** | One named Relationship Owner per supplier, as required by [Supplier Management Policy](supplier-management-policy.md). Responsible for managing the relationship, maintaining the supplier's entries, and triggering reviews. The Relationship Owner is normally the owner of the service the supplier delivers. |
| **ISMS Manager** | Conducts the pre-onboarding information security assessment for each supplier before onboarding. |
| **Supplier Approval Authority** | The authority that approves the use of a supplier (Approved / Provisional / Not Approved) and any delegated contract signature authority are separate from the CISO approval role for this record. Record the actual approval state, the authority who granted it, and the reference document for each supplier in the Supplier Record. Do not assume a universal approval role. |
| **Assigned Contributors** | Create or update entries promptly on any new agreement, renewal, termination, scope change, or material finding. Retain supporting evidence linked to the relevant entry. |

---

### Risk Tier Definitions

These tiers are defined here by delegation from [Supplier Management Policy](supplier-management-policy.md). They are distinct from the contextual risk bands (likelihood × impact scores) used in the organisation's risk assessment process. A supplier's risk band from the risk assessment informs tier assignment but does not replace it; tier assignment follows the criteria below.

| Tier | Label | Criteria | Examples |
|---|---|---|---|
| **Tier 1** | Critical | Supplier processes, stores, or transmits sensitive or confidential the organization information at scale; or provides a service whose failure or compromise would have significant impact on the organization operations, reputation, or obligations; or provides critical ICT infrastructure or managed security functions. | Cloud IaaS/PaaS/SaaS (production), managed SOC/SIEM, payroll processors, primary data centres, critical SaaS platforms |
| **Tier 2** | Important | Supplier has access to the organization systems or data in a limited capacity, or provides a service that could affect security if compromised, but whose failure would have contained impact. | IT maintenance providers with system access, document management services, professional services firms with data access, software development partners |
| **Tier 3** | Low Risk | Supplier has no access to the organization data or systems. Any physical site access is escorted at all times. Service disruption would have minimal security impact. | Couriers handling unclassified items, catering suppliers with no system or data access |

**Note — Cleaning and escorted-access suppliers.** Suppliers in this category do not automatically qualify for Tier 3. The absence of data access does not waive security obligations where the supplier has physical access to premises containing information assets. The Relationship Owner shall confirm at each review that the escorted-access condition remains met and that the service scope has not changed. If unescorted physical access is granted, re-assess the tier before access is provided.

**Account-data suppliers (PCI DSS).** A supplier that stores, processes, or transmits account data, or that can affect the security of account data, requires compliance monitoring at least every 12 months regardless of tier. This is in addition to, not instead of, the tier review frequency.

---

### Minimum Security Clauses by Tier

These are the minimum clauses required in the signed agreement at each tier, by delegation from [Supplier Management Policy](supplier-management-policy.md). The Relationship Owner shall confirm that the signed agreement contains each required clause or records an approved N/A with reason.

| Clause Area | Tier 1 — Critical | Tier 2 — Important | Tier 3 — Low Risk |
|---|---|---|---|
| Information security controls | Required — specify controls applicable to the service | Required — reference applicable controls | Standard terms of business; confirm escorted-access condition |
| Confidentiality obligations | Required | Required | Required — confidentiality duties are not waived for low-risk or escorted-access suppliers |
| Incident notification | Required — without undue delay as stated in the agreement; the agreement shall not set a blanket 24-hour permission to wait where faster notification is needed | Required — without undue delay as stated in the agreement | Required where any information of the organization could be accessed |
| Assurance and audit rights | Required — right to audit or to receive assurance evidence (e.g. ISO 27001 certificate, SOC 2 report, or equivalent); assurance evidence shall not assert certification by default — actual current evidence is required | Required — confirmation that controls remain in place | Not required unless scope changes |
| Subcontractor obligations | Required — supplier shall pass equivalent security requirements to subcontractors that support the service | Required where subcontractors have access | Not required unless scope changes |
| Return and deletion of information | Required — method, timeline, and evidence of deletion | Required | Required where any information of the organization was held |
| ICT supply chain, concentration, and continuity | Required — assess subcontractors, critical components, and concentration of critical services | Not required by default; include if relevant to service risk | Not required |
| DPA (Data Processing Agreement) | Required only if the supplier is a processor of personal data on behalf of the organization — Tier 1 classification does not automatically mean the supplier is a processor; assess the relationship | Required only if the supplier is a processor of personal data on behalf of the organization | Required only if the supplier is a processor of personal data on behalf of the organization |
| PCI DSS written responsibility acknowledgement | Required if supplier stores, processes, or transmits account data or can affect its security | Required if supplier stores, processes, or transmits account data or can affect its security | Required if supplier stores, processes, or transmits account data or can affect its security |

**N/A use.** A clause may be recorded as N/A only where it is genuinely not applicable to the service and the relationship. The N/A reason must be recorded and approved. A blanket N/A for an entire supplier category (e.g. cleaning) is not permitted without confirming the specific conditions that make each clause inapplicable.

---

### Review Frequencies by Tier

These frequencies are defined here by delegation from [Supplier Management Policy](supplier-management-policy.md) and are approved internal choices.

| Tier | Scheduled Review Frequency | Additional Triggers |
|---|---|---|
| **Tier 1 — Critical** | Security review every 6 months. Formal review with supplier at least annually. | Material change to service scope, subcontractors, or data locations; supplier security incident; significant change to the organization risk profile. |
| **Tier 2 — Important** | Annually. | Material change to service scope or controls; supplier security incident; change to data processing activities. |
| **Tier 3 — Low Risk** | Every 2 years, or on contract renewal, whichever is earlier. | Change to service scope that may elevate the tier; loss of escorted-access control. |
| **All tiers — Account-data suppliers** | Compliance status monitoring at least every 12 months, in addition to the tier review above. | |
| **All tiers — Annual tier assessment** | The tier of every supplier shall be re-assessed at least annually and on any material change to service scope. | |

**Review sign-off distinction.** The Relationship Owner (System Owner or Process Owner) signs off the relationship review. The ISMS Manager or CISO (as appropriate and recorded in the Supplier Record) signs off the security review. These are separate sign-off events. For Tier 1 suppliers, the security review sign-off shall be recorded with the reviewer role clearly stated; do not conflate the Relationship Owner review with the security review.

---

### Supplier Index

One row per supplier. Each supplier shall also have one or more Agreement Records (see [Section: Agreement Record](#agreement-record)).

| Supplier ID | Supplier Name | Status | Risk Tier | Approval State | Approval Authority | Approval Ref | Relationship Owner | ISMS Manager Pre-Onboarding Assessment Ref | Tier Last Assessed | Tier Next Assessment Due | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| _(new entry)_ | | | | | | | | | | | |

**Supplier ID format.** Assign sequentially as `SUP-[NNN]`. Do not reuse IDs from terminated suppliers.

**Approval State values.** Approved / Provisional (record treatment plan ref and expiry) / Not Approved. Record the actual authority and reference; do not invent a universal approval role.

---

### Agreement Record

One record per agreement per supplier. A supplier may have multiple agreements (e.g. MSA, DPA, NDA, SLA). Each agreement has a stable ID and version.

---

#### Agreement Record — Form

**Use one copy of this form per agreement. Link it to the parent Supplier ID in the Supplier Index.**

```
Agreement ID:                          [AGR-NNN-NN]
Version:                               [e.g. 1.0]
Supplier ID:                           [SUP-NNN]
Supplier Name:
Agreement Type:                        [MSA / DPA / NDA / SLA / Licence / Other]
Agreement Title / Reference:
Status:                                [Active / Terminated / Expired / Under Renewal]
Contract Scope (brief description of services covered):
Data Locations (where the organization data is stored or processed by the supplier):
Subcontractors Listed in Agreement:    [Names, or None Declared, or Unknown — investigate]
Subcontractor Change Notification:     [Y / N / N/A — state clause ref]

--- Access ---
Information Access:                    [Describe categories and classification of information accessible]
Logical Access:                        [Systems / environments accessible; access method]
Physical Access:                       [Sites; escorted Y/N; conditions]
Authorised Parties (supplier side):    [Named roles or individuals, or reference to schedule]
Signature / Authorisation Before Access:
  Last required signature — actual timestamp (YYYY-MM-DD HH:MM TZ):
  First applicable access — actual timestamp (YYYY-MM-DD HH:MM TZ):
  Authoritative access event reference:
  All required signatures / evidence refs:
  Gate verifier identity and outcome (signed agreement strictly preceded first applicable access — Y/N; no waiver permitted):
  Delegated contract approval / signatory authority reference:
  Signatory authority role:
  Signatory authority date:
  CISO template approval ref:

--- Agreement Dates ---
Execution Date:
Effective Date:
Expiry / End Date:
Renewal Mechanism:                     [Auto-renew / Mutual written agreement / Other]
Renewal Notice Period:
Scope Change History:                  [Date | Change | Ref]

--- Security Clauses ---
  (Record Y, N, or N/A with reason for each. Y requires clause reference. N/A requires documented approval.)
  Controls clause:                     [Y — ref: | N | N/A — reason:                    approved by:]
  Confidentiality obligations:         [Y — ref: | N | N/A — reason:                    approved by:]
  Incident notification:               [Y — ref: | N | N/A — reason:                    approved by:]
    Notification obligation wording (summarise; do not default to 24h if agreement states otherwise):
  Assurance and audit rights:          [Y — ref: | N | N/A — reason:                    approved by:]
  Subcontractor obligations:           [Y — ref: | N | N/A — reason:                    approved by:]
  Return and deletion clause:          [Y — ref: | N | N/A — reason:                    approved by:]
  ICT supply chain / continuity:       [Y — ref: | N | N/A — reason:                    approved by:]
    (Tier 1 only — if N/A, state reason and approval)

--- DPA ---
Is this supplier a processor of personal data on behalf of the organization?
  Relationship assessment:             [Processor / Controller-to-Controller / Not applicable]
  Assessment basis:
  If Processor — DPA signed:           [Y — ref: | N — action required]
  If Y — DPA execution actual timestamp (YYYY-MM-DD HH:MM TZ):
  First personal-data-processing actual timestamp (YYYY-MM-DD HH:MM TZ):
  Authoritative personal-data-processing event ref:
  Signed DPA version / evidence ref:
  Note: N/A is not permitted for a processor relationship. Required DPA before processing cannot be risk-accepted or waived.
  If not a processor — confirm not-processor basis: [ref:]
  If not Processor — N/A reason:
  Note: Tier 1 classification does not automatically establish a processor relationship. Assess independently.

--- PCI DSS ---
Does this supplier store, process, or transmit account data, or can it affect account data security?
  Answer:                              [Y / N]
  If Y —
    Written responsibility acknowledgement:   [Y — ref: | N — action required]
    Shared responsibility mapping ref:        [Ref | Not yet completed — action required]
    12-month compliance status evidence:      [Current / Overdue — last evidenced date:]

--- Risk and Risk Acceptance ---
Risk assessment ref (from risk register):
Residual risk accepted:                [Y — see canonical risk acceptance record at: | N — treatment in progress | N/A]
Risk acceptance signers:               [Per [[Risk Acceptance Criteria]] for the applicable risk level — do not record here; canonical record is at the ref above]
Risk acceptance expiry:                [Per canonical record]
Note: No law or regulatory requirement is waived by risk acceptance. Record the canonical pointer only; do not copy risk tables here.

--- Supplier Assurance Evidence ---
  (Record actual evidence received. Do not assert certification without confirming current validity.)
  Evidence type:                       [ISO 27001 cert / SOC 2 report / Pen test summary / Self-assessment / Other]
  Evidence ref:
  Evidence date:
  Valid until:
  Received by:
  Next evidence due:

--- Reviews ---
  Security Review (separate from Relationship Owner review):
    Last security review date:
    Security reviewer role:
    Security review sign-off ref:
    Findings summary:
    Open findings ref:
    Next security review due:

  Relationship Owner Review:
    Last relationship review date:
    Relationship Owner:
    Relationship review sign-off ref:
    Next relationship review due:

  Formal Annual Review (Tier 1 — record separately from 6-month security review):
    Last formal annual review date:
    Participants:
    Ref:
    Next formal annual review due:

  Account-Data Compliance Monitoring (if applicable):
    Last compliance status check date:
    Evidence ref:
    Next check due:

--- Termination and Closure (complete when agreement ends) ---
Termination / expiry date:
Termination notice ref:
Return / deletion of the organization information:
  Method:
  Completed date:
  Evidence ref:
  Verification completed by:
Access revocation:
  Logical access revoked:              [Y — date: | N — action required]
  Physical access revoked:             [Y — date: | N — action required]
  Access revocation evidence ref:
Surviving obligations confirmed:       [Y — list or ref: | N/A]
Open items at termination:             [List with owner and target date, or None]
Closure evidence complete:             [Y — date: | No — outstanding items:]
Note: A terminated agreement remains in this register until closure evidence is complete and the retention period is met.

--- Correction History ---
  (Complete for any correction to a submitted entry. Silent overwriting is not permitted where auditability is required.)
  | Date and Time (YYYY-MM-DD HH:MM TZ) | Field corrected | Prior value | Corrected value / controlled version ref | Reason | Actor | Approval |
  |---|---|---|---|---|---|---|
  | | | | | | | |
```

---

### Exceptions

Supplier Policy's urgent/provisional pre-assessment exception is limited to the restricted assessment path. It never waives the required signed agreement before applicable access, required lawful screening before applicable sensitive access, or required DPA before personal data-processing. Breached mandatory gates keep affected access and processing blocked and tracked; risk acceptance cannot waive law.

Record any omissions, overdue updates, unavailable evidence, or deviations from this register's requirements.

| Exception ID | Agreement ID | Description | Owner | Target Date | Escalated To | Status |
|---|---|---|---|---|---|---|
| | | | | | | |

Material exceptions shall be escalated to the Record Owner (ISMS Manager). An urgent onboarding before the ISMS Manager pre-onboarding assessment is complete is an exception under [Supplier Management Policy](supplier-management-policy.md) and shall be documented here with a restricted-access condition and treatment plan reference.

---

### Outsourced Development and Cloud Services

Where a supplier provides outsourced development or cloud services, apply the additional requirements in [Outsourced Development Oversight](outsourced-development-oversight.md), [Secure Development Policy](secure-development-policy.md), and [Cloud Services Policy](cloud-services-policy.md) as applicable. Record the relevant policy cross-references in the Agreement Record. These are cross-references to existing policies; this register does not create new policy requirements.

---

### Retention and Disposal

| Schedule ID | Record Class | Purpose | Jurisdiction | Retention Start Trigger | Retention Period | Approval | Disposal Evidence Required |
|---|---|---|---|---|---|---|---|
| RET-SUPP-01 | Active supplier agreement records | Legal, audit, contractual, and ISMS evidence | | Contract execution date | | | |
| RET-SUPP-02 | Terminated supplier agreement records and closure evidence | Legal, regulatory, limitation period, and audit | | Contract termination or expiry date | | | |
| RET-SUPP-03 | Pre-onboarding assessment records | ISMS evidence and audit | | Assessment completion date | | | |

> **Instructions.** Complete jurisdiction, retention period, approval, and disposal evidence fields before this register is placed in controlled use. Retention periods shall be based on legal, regulatory, contractual, business, risk, audit, and limitation-period requirements per [Documents and Records Policy](documents-and-records-policy.md). Do not retain records indefinitely without a documented reason. Do not set a fixed period here until the organisation's legal and compliance review is complete.

**Legal holds.** A legal hold, investigation, litigation, regulatory request, or incident preservation requirement suspends routine disposal. Holds are scoped to the specific records required. Routine disposal of records not in scope of the hold is not suspended. Release of a hold requires written authorisation from Legal Counsel.

**Disposal.** Disposal shall be authorised, recorded, and performed using methods appropriate to the information classification and media type of the records being disposed of.

---

### Access Control

Access to this register and supporting supplier agreement documents is restricted to those with a need to know by assigned case. Access is not granted to a role class by default; it is granted to individuals based on their specific case assignment and role.

The Record Owner (ISMS Manager) maintains the access list and reviews it at each annual review and on any change in personnel.

Contract originals are held by Legal. The controlled register is maintained in the ISMS document management system.

---

### Correction Procedure

The Record Owner (ISMS Manager) authorises corrections to submitted entries. Corrections shall preserve the prior value, the reason for the change, the actor making the change, the time of the change, and the approval reference. Silent overwriting is not permitted where auditability is required. Correction history follows lawful retention and erasure requirements applicable to the record class.

See the Correction History table in each Agreement Record form.

---

### Completion Instructions

| Field | Instruction |
|---|---|
| Supplier ID | Assign sequentially as `SUP-[NNN]` at point of registration. Do not reuse IDs from terminated suppliers. |
| Agreement ID | Assign as `AGR-[SUP number]-[NN]` per agreement per supplier. |
| Risk Tier | Assessed by ISMS Manager at onboarding using the Supplier Risk Assessment process. Re-assessed annually and on any material change in service scope. Record tier assessment date and next due date in the Supplier Index. |
| Approval State | Record actual state (Approved / Provisional / Not Approved), the actual authority who granted it, and the reference document. Do not invent a universal approval role. |
| Security Clauses | Record Y only if the signed agreement explicitly includes the obligation. Y requires a clause reference. N/A requires a reason and approval. Do not apply blanket N/A to a supplier category without confirming the specific conditions for each clause. |
| Incident notification wording | Summarise the actual agreement wording. Do not default to 24 hours if the agreement states a different obligation. The agreement shall not grant a blanket permission to wait where faster notification is needed. |
| DPA | Assess whether the supplier relationship is a processor relationship before recording Y or N/A. Tier 1 classification does not automatically establish a processor relationship. DPA is required before personal data processing begins. |
| Assurance evidence | Record actual current evidence. Do not assert certification by default. Confirm evidence is current and valid. |
| Risk acceptance | Record the canonical risk acceptance pointer only. Do not copy risk tables into this register. |
| Relationship Owner | One System Owner or Process Owner per supplier. |
| Signature before access | Confirm that the signed agreement or applicable document was in place strictly before first applicable access. No concurrent, same-time, provisional, or risk-based waiver of this gate is permitted. Record the authoritative source event and evidence. |
| Correction | Use the Correction History table. Do not silently overwrite prior values. |
| Closure evidence | Operational closure is reached when all applicable exit obligations are independently verified complete; a lawful retention decision may justify retaining affected data instead of deletion ONLY. It does not replace access revocation or verification of other exit obligations. Data retention and record retention remain distinct obligations. The record is retained after operational closure until the approved retention schedule and any applicable holds permit disposal; a retained record must not be labelled as deleted. Access revocation evidence must include actual revocation timestamp (YYYY-MM-DD HH:MM TZ), verifier identity, verification method, and verification timestamp; a retained record must not keep former-supplier access active. Mandatory restricted exit case evidence may be linked by reference rather than reproduced here. For access revocation deadlines refer to the authoritative provisioning procedure (ordinary exit: by end of agreement; compromise: immediate). |
| Blank entries | Blank rows and blank form fields are the approved form for new entries. Illustrative `[EXAMPLE]` rows must be removed before controlled use. |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
