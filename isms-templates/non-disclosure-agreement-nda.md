# Non-disclosure Agreement (NDA)

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-CCF0C7D9

This record maintains the organization's register of executed confidentiality and non-disclosure agreements (NDAs).

## Framework mapping

- ISO 27002: 6.6, 5.19, 6.2
- SOC 2: CC2.3, CC9.2, C1.1

## Template

### Non-disclosure Agreement (NDA) — ISMS Record

#### Purpose

This record maintains the organization's register of executed confidentiality and non-disclosure agreements (NDAs). It provides evidence that all persons and parties with access to the organization confidential information have signed an enforceable confidentiality commitment before that access was granted, in support of ISO 27002 control 6.6. It does not create policy; policy is stated in [Human Resources Security Policy](human-resources-security-policy.md) and [Supplier Management Policy](supplier-management-policy.md). Operational contract templates and authority to sign on behalf of the organization are governed separately by Legal Counsel.



---

#### Scope

This register covers confidentiality and non-disclosure agreements executed by or on behalf of the organization across all relationship types where access to confidential information is granted: employees and contractors (confidentiality terms embedded in or appended to employment or engagement agreements), third-party organisations, and any other party that receives the organization confidential information. It applies within the ISMS boundary.

A standalone NDA is not required for every system user. Where confidentiality obligations are embedded in an employment contract or contractor agreement, the relevant clause and that agreement's reference are recorded here. Universal standalone NDAs for all system users are not issued; applicability is determined by whether the person or party accesses confidential information, as assessed at onboarding or engagement.

---

#### Ownership and Responsibilities

| Role | Responsibility |
|---|---|
| Record Owner | Legal Counsel. Accountable for completeness, accuracy, access control, and review of this record. Reviews at least annually and on material or legal change. |
| Chief Information Security Officer (CISO) | Approves this record template only. Approval of operational contract templates and delegation of signing authority are separate matters governed by Legal Counsel. |
| HR Manager | Manages confidentiality-term evidence for employees and worker-contractors; holds or references signed employment agreements containing embedded confidentiality clauses. |
| Assigned System Owner or Process Owner (supplier relationship owner per Supplier Management Policy) | Manages NDA execution evidence for third-party suppliers and partners; escalates unsigned agreements before access is granted. |
| Assigned custodian (per entry) | Holds or references the signed agreement, monitors agreement status, and notifies Legal Counsel of upcoming expiry or material change. |

Access to this register and to underlying signed agreements is restricted to Legal Counsel, HR Manager (for employee and contractor entries), the assigned System Owner or Process Owner (for supplier and partner entries), the Customer Success Manager (for customer and prospect entries), and the Chief Information Security Officer (CISO). Access is on a need-to-know basis within assigned cases. Underlying signed agreements may contain personal data; minimal identifiers are used in this register and full documents are held in the controlled repository.

---

#### Signed-Before-Access Gate

A confidentiality agreement applicable to the relationship type must be signed, and the signature must pre-date first access to confidential information. This gate applies to ALL applicable persons and parties — including employees, workers, contractors, suppliers, strategic partners, customers, prospects, and auditors. There is no emergency path permitting confidential access before a required signature is obtained. Renewal does not silently extend unsigned terms. Where an agreement expires and renewal is not executed before expiry, the surviving duties of the expired agreement continue only as explicitly stated in that agreement's survival clause. The access decision for ongoing access must be assessed and documented; access must not continue on the assumption that unsigned renewal terms apply.

---

#### NDA Register

Record one entry per executed agreement or per embedded confidentiality clause reference. For embedded clauses, the NDA ID cross-references the parent agreement record. Underlying signed agreements are held in the controlled repository; this register records minimal identifiers and evidence references.

Before completing a row, verify: (a) the agreement was signed before first access to confidential information; (b) the correct disclosing and receiving party direction is recorded; (c) the survival period is taken from the agreement text, not assumed.

| NDA ID | Disclosing Party | Receiving Party | Relationship — direction note | Agreement type | Template / version | Date signed (YYYY-MM-DD HH:MM TZ) | Agreement start | Agreement end / expiry | Survival period (from agreement text) | Scope of confidential information protected | Custodian | Status | Evidence ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | |

**Field guidance**

- **NDA ID**: Assign at execution using format `NDA-[YEAR]-[SEQ]`. For embedded clauses, prefix `EMB-` and cross-reference the parent agreement ID.
- **Disclosing Party / Receiving Party**: Record the actual direction. Where both parties disclose and receive, record both in both columns and note "mutual" in the agreement-type column. Do not use "inbound" or "outbound" without stating which organisation is disclosing and which is receiving.
- **Relationship — direction note**: State the relationship type (e.g., employment, contractor engagement, supplier, strategic partner, customer, prospect evaluation) and confirm the direction of information flow that the agreement protects.
- **Agreement type**: Mutual (both parties disclose confidential information to each other and both are bound to protect it) or one-way (one named party discloses; the other is bound to protect).
- **Template / version**: Record the Legal-approved template identifier and version used. If the agreement is bespoke (e.g., counterparty paper reviewed by Legal), record "bespoke — Legal ref: [ref]".
- **Date signed**: Record the date and time with timezone at which the last required signature was obtained. This timestamp is compared against first-access evidence.
- **Agreement start / end**: Record actual contractual start and expiry dates from the agreement. Leave expiry blank only if the agreement is explicitly indefinite or its end is tied to an event (state the event).
- **Survival period**: Record the post-termination or post-expiry survival period as stated in the agreement. Do not assume or insert a default period. If the agreement is silent on survival, record "not stated — Legal review required".
- **Scope**: Describe the categories of confidential information covered, as defined in the agreement. Do not record personal data of third parties in this field.
- **Status**: Active | Expiring (notify custodian and Legal Counsel) | Expired — surviving duties | Expired — duties ended | Terminated | Superseded.
- **Evidence ref**: Record the controlled-repository path or document management reference for the mandatory evidence package, which must include the signed agreement together with all gate, approval, and coverage evidence. Do not reproduce personal data in this register.

---

#### Relationship Types and Applicable Confidentiality Mechanism

The roles described in the table below are review and coordination roles only; actual contractual approval and signatory authority follows documented delegation and is recorded in each mandatory evidence package. The CISO record-template approval is separate.

This table states the applicable mechanism by relationship type. It does not set fixed survival periods; those are determined by Legal Counsel in the approved template and recorded per agreement in the register above.

| Relationship type | Applicable confidentiality mechanism | Template / authority | Review / coordination roles | Notes |
|---|---|---|---|---|
| Employee (permanent or fixed-term) | Confidentiality obligations embedded in employment contract; standalone NDA for roles with heightened access scope where Legal Counsel determines it is required | Employment agreement template — Legal Counsel and HR Manager | HR Manager; Legal Counsel for standalone NDA | Embedded clause reference recorded in register as EMB- entry. Applicability and scope determined at onboarding. |
| Contractor / freelancer | Confidentiality clause in contractor agreement or standalone NDA, depending on access scope — determined by Legal Counsel | Contractor agreement template or standalone NDA template — Legal Counsel | Legal Counsel; Line Manager | Must be signed before any access to confidential information or document sharing, per [Employment Contractual Agreements](employment-contractual-agreements.md) gate G2. |
| Supplier — standard | One-way or mutual depending on direction of information flow — assessed by Legal Counsel and assigned System Owner or Process Owner | Supplier NDA template — Legal Counsel | assigned System Owner or Process Owner; Legal Counsel | Where the supplier processes personal data as a processor, a DPA is required separately under [Privacy Policy](privacy-policy.md); the DPA does not replace the NDA or confidentiality clause. |
| Strategic partner | Mutual where both parties exchange confidential information; one-way if only one party discloses — assessed by Legal Counsel | Partner NDA template — Legal Counsel | Legal Counsel reviews template; actual contractual approval/signatory authority per documented HR/Legal/delegated signatory authority — recorded separately from this template approval | IP ownership and scope reviewed at each renewal. Renewal does not silently extend unsigned terms. |
| Customer | Confidentiality clause in the customer agreement, or a standalone NDA where the agreement has no clause that covers the information exchanged — assessed by Legal Counsel | Customer agreement template or standalone NDA template — Legal Counsel | Legal Counsel; Customer Success Manager | Required before the detailed system description or the assurance reports are given to the customer under [Communication Procedure and Plan](communication-procedure-and-plan.md). Legal Counsel confirms the NDA. The Customer Success Manager checks the register entry before release. |
| Prospect / due diligence | Mutual or one-way depending on information exchanged — assessed by Legal Counsel | Standalone NDA template — Legal Counsel | Legal Counsel | Required before sharing non-public information. Agreement end and survival period recorded from agreement text. |
| Auditor / certification body | Signed applicable engagement letter or confidentiality agreement verified before access — professional status alone is not sufficient | CB standard agreement or bespoke — reviewed by Legal Counsel | Legal Counsel verifies signed evidence before access; Chief Information Security Officer (CISO) approves this record template only; actual access decision requires verified signed engagement/confidentiality evidence | Signed applicable evidence must be verified and recorded before confidential access is granted. |

---

#### Material Change and Reacceptance

When the approved confidentiality template changes materially, Legal Counsel determines which existing agreement holders are required to re-sign or execute a supplemental agreement. Re-sign events are recorded in the register as a new entry (referencing the original NDA ID) or as an update to the existing entry with prior version and reason recorded. Reacceptance is required before the new obligations take effect; existing obligations continue under the prior agreement until reacceptance. Scope changes to individual agreements are recorded with prior scope, reason, actor, date and time, and approver.

---

#### Coverage Reconciliation

The Record Owner (Legal Counsel), with HR Manager and assigned System Owner or Process Owner, reconciles the register against the population with access to the organization confidential information at the frequency defined in [Confidentiality Agreement Control](confidentiality-agreement-control.md). The reconciliation produces a coverage report identifying any access holder without a current signed agreement. Any gap is escalated for remediation — obtaining signature or removing access — per [Confidentiality Agreement Control](confidentiality-agreement-control.md). The coverage report is retained as evidence.

---

#### Mandatory Evidence Package

Each NDA ID must have a linked controlled evidence package referenced via the Evidence ref field. A pointer to the signed contract alone is not sufficient. Required fields:

- **Legal-approved template**: version identifier + Legal Counsel approval ref and date.
- **Contractual approval / signatory authority**: delegated approval ref, role, and date — separate from this record-template approval.
- **All required signatures**: confirmation all signatures obtained; last signature date/time/TZ.
- **First confidential access**: authoritative date/time/TZ, event ref, gate verifier identity, verification time, and outcome.
- **Material change**: prior version, new version, affected holders, effective date, legal deadline, and actual reacceptance evidence confirming reacceptance before effect.
- **Renewal / expiry**: Legal Counsel confirmation that signed terms still cover actual scope and dates; System Owner access decision with date/time and evidence; where not confirmed, access removed or restricted pending renewal.
- **Coverage population**: extract ref, total count, signed-and-covered count, identified gaps, actions with owner and due date, and actual close evidence.
- **Coverage frequency**: approved reconciliation frequency and next due date.

---

#### Expiry, Renewal, and Access Decisions

1. The assigned custodian monitors agreement expiry dates and notifies Legal Counsel when an agreement approaches expiry. No default advance-notice period is prescribed here; the Record Owner sets and records the applicable notice period in the review cycle.
2. Legal Counsel assesses whether renewal is required, whether the scope remains appropriate, and whether the current template version applies.
3. If renewal is executed, a new or updated entry is created. The renewed agreement must be signed before the prior agreement expires to avoid a gap. If a gap occurs, it is recorded as an exception.
4. Renewal does not silently extend unsigned terms. Survival of old terms is not automatic permission for new disclosures or continuing access. Where an agreement has expired, Legal Counsel must confirm in writing that the signed survival terms still cover the actual scope and dates of any continuing activity. The System Owner approves continuing access separately and documents that decision with date/time and evidence. Where Legal Counsel confirmation or System Owner approval is not obtained, confidential access must be removed or restricted pending renewal. Coverage gaps may not remain open while unsigned access continues; no invented or arbitrary remediation windows apply.
5. Expired agreements where surviving duties remain are recorded with status "Expired — surviving duties" until the survival period ends, then "Expired — duties ended".
6. Expired agreements and access decisions are distinguished: the record states whether access was terminated, continued under surviving duties, or assessed as no longer involving confidential information.

---

#### Retention and Disposal

Retention of NDA records is governed by the retention schedule approved by Legal Counsel. The schedule entry must state: scheduleID, purpose, jurisdiction, start trigger, retention period or deletion date, approval evidence, and disposal evidence. It must distinguish contractual survival periods from the ISMS record retention period. A universal period is not applied; the approved schedule governs.

Scoped legal holds must record the affected scope. Legal Counsel must provide written release before disposal of any held record. Disposal must be authorised by Legal Counsel, recorded, and performed using methods appropriate to the classification of the document.

Record Owner (Legal Counsel) explicitly authorises any evidence corrections; controlled history follows the approved schedule and lawful erasure rules.

Access to retained records after relationship end is restricted to Legal Counsel and, where required, the Chief Information Security Officer (CISO).

---

#### Corrections and Amendment Log

Corrections to entries in this register must not silently overwrite prior values where auditability is required. Each correction records: prior value, reason for correction, actor, date and time, and approver. Lawful history retention or erasure of personal data in the register is handled per [Privacy Policy](privacy-policy.md) and under Legal Counsel direction.

| Entry ref | Field corrected | Prior value | Corrected value | Reason | Actor | Date/time (YYYY-MM-DD HH:MM TZ) | Approver |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

---

#### Exceptions

Record omissions, overdue updates, coverage gaps, unsigned-before-access findings, and other deviations. Assign an owner and escalate material exceptions to Legal Counsel and the ISMS Manager. Each exception must record: owner, due date, and — where risk acceptance applies — the [Risk Acceptance Criteria](risk-acceptance-criteria.md) signers, scope, reference, and expiry. Where no applicable law or no signed gateway waiver exists the existing provisions continue to apply. No acceptance waives legal requirements or the signed-before-access gate.

| Exception ID | Description | Discovered (date) | Owner | Status | Resolution / escalation note |
|---|---|---|---|---|---|
| | | | | | |

---

#### Record Review

The Record Owner (Legal Counsel) reviews this record at least annually and on material or legal change. The review confirms: register completeness, coverage reconciliation completion, template currency, survival and retention schedule accuracy, and completeness and scope of the mandatory evidence packages. Review evidence is retained.

| Review date | Reviewer | Outcome | Next review due |
|---|---|---|---|
| | | | |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
