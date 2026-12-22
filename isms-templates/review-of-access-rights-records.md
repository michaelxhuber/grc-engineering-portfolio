# Review of Access Rights Records

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-24D3C2F9

This record captures the scope, reconciliation, explicit entitlement decisions, remediation, independent verification, and final sign-off for each access review campaign.

## Framework mapping

- ISO 27002: 5.15, 5.16, 5.18, 8.2
- SOC 2: CC6.2, CC6.3

## Template

### Purpose

This record captures the scope, reconciliation, explicit entitlement decisions, remediation, independent verification, and final sign-off for each access review campaign. It is the primary evidence output of [Access Rights Review Procedure](access-rights-review-procedure.md) and demonstrates that access was recertified by informed decision rather than bulk approval or silence.

### Scope

The record applies to scheduled and event-driven reviews of human and non-person identities, roles, direct and inherited entitlements, privileged access, supplier access, emergency access, physical access, and segregation-of-duties conflicts across the ISMS scope.

### Ownership and Responsibilities

Record Owner: System Owner (per system in scope). Coordinated by the IT Operations Manager. Template Approver: Chief Information Security Officer (CISO). Operational decisions follow the governing procedure.

Review interval: Reviewed at least annually and after any material change to access procedures or identity architecture.

Triggered updates: Update this record as each campaign starts, each decision or action occurs, and each campaign closes. Record event-driven review triggers when received.

| Role | Responsibilities |
|---|---|
| IT Operations Manager | Maintain the review schedule, reconcile source extracts, coordinate campaign logistics, and implement approved changes. Record actual change times and target-system evidence. |
| System Owner | Decide each entitlement. Sign off the campaign. Receive failed-revocation escalations. |
| Asset Owner | Confirm continued need for access to sensitive information. |
| Line Manager or Sponsor | Confirm current identity status, relationship, and business role for each identity in scope. |
| ISMS Manager | Review privileged, conflicting, and high-risk access. Name the independent verifier. Record exceptions in the risk register. |
| Independent Verifier | Confirm each change in the target system. Named by the ISMS Manager, independent of the implementer. |
| IT Manager | Receive procedure-defined escalations of overdue actions and material exposure. |

Approver of this record template: Chief Information Security Officer (CISO), per [Documents and Records Policy](documents-and-records-policy.md).

### Review Campaign Register

| Review ID | Review Type | System(s) / Population | Risk Basis for Frequency | Trigger Reference and Time | Campaign Start Date | Period Covered | Source Extract Date | Total Accounts Extracted | Live Account Count (target system) | Reconciliation Discrepancies | Reconciliation Resolved (Y/N) | Reviewer(s) | Decision Due Date | Total Entitlements in Scope | Retained | Modified | Revoked | Suspended | Exceptions Accepted | Undecided | Excluded / Missing Population Reference | Open Actions at Close | Sign-off By (System Owner) | Sign-off Date | Evidence Package Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | | | | | | | | | | |

**Required field notes:**

- **Review Type**: Scheduled (all-user, at least every 6 months); Privileged / Emergency / Supplier / Non-person (at least quarterly); Event-driven (start within 5 business days of the triggering event). Set the decision deadline before distribution. Decisions for every campaign are due within 10 business days per [Access Rights Review Procedure](access-rights-review-procedure.md). Record the Trigger Reference and Time, Campaign Start Date, and Decision Due Date. For a scheduled campaign, identify the approved schedule as the trigger reference.
- **Risk Basis for Frequency**: Record the risk or control requirement that sets this campaign's frequency. These company intervals are not claimed as ISO requirements; a shorter assessed interval takes precedence.
- **Reconciliation Discrepancies**: Record any mismatch between source extract and live account counts before decisions are distributed. Decisions issued against an unreconciled extract are invalid.
- **Open Actions at Close**: A campaign shall not be signed off with open remediation actions unless each action is covered by a formally risk-accepted exception with reference, signers, expiry, and explicit limitations recorded in the Remediation and Verification Tracker. Do not label accepted open actions as verified or complete. Acceptance cannot waive applicable law or continue high-risk unauthorised access.

### Entitlement Decision Register

Record one explicit decision for each entitlement. All entitlements require an explicit decision; there is no threshold of materiality below which a decision may be omitted. Silence, non-response, and bulk approval without individual review do not count as certification. Do not use the Internal ISMS Auditor as an operational reviewer.

| Decision ID | Review ID | Identity ID | Account Reference | System / Resource | Entitlement / Role | Reviewer | Reviewer Role | Decision (Retain / Modify / Revoke / Suspend / Exception) | Rationale | Decision Time | Action ID (if not Retain) | Exception Reference | Evidence Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | |

**Required rationale cases:**

- Privileged access: record why the privilege level is still justified.
- Conflicting access (SoD): record the SoD assessment result and any accepted exception.
- Supplier access: record the current supplier relationship and access scope.
- Emergency access: confirm removal after use and within 4 hours. Continuing ordinary rights require a new ordinary approval. Do not extend emergency access through rolling re-authorisation.
- Non-person identity: record current owner, purpose, and expiry or recertification date.
- Dormant access: record business justification or revoke.
- Exceptional access: record the current exception reference and confirm it has not expired.

Self-review prohibition: No person shall certify their own privileged access. The System Owner's own access is decided by an independent System Owner or the IT Manager.

### Remediation and Verification Tracker

For an accepted open action, link the acceptance record from Evidence Reference. It must identify scope, all required signers, expiry, and limitations.

Link each non-retain decision to an action. Track to completion and independent verification before campaign closure.

| Action ID | Review ID | Decision ID | Finding / Required Change | Risk Level | Owner | Due Date | Implemented By | Implementation Result | Implementation Time (actual) | Verified By | Verification Method | Verification Time | Status | Escalation Reference | Evidence Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | |

**Escalation rules:**

- Leaver and high-risk unauthorised access: disable immediately and inform the SOC Lead. Record the event if access was active after the authorised end time.
- Other approved removals: complete within 5 business days.
- Overdue decisions: escalate to the IT Manager on the next business day after the decision deadline.
- Overdue actions (past the implementation deadline): escalate to the System Owner and IT Manager immediately after the deadline passes. Inform the CISO for material exposure.
- Failed revocations: escalate immediately to the System Owner, IT Manager, and SOC Lead. Apply isolation until access is removed.
- Independent verification is required for every change before campaign closure; not only for selected changes.

### Data Quality and Limitations Register

Record unresolved data-quality issues, missing exports, stale connectors, excluded or missing populations, and mapping uncertainty. Record their estimated entitlement counts and source references here. Link this register from the campaign Evidence Package Reference. Do not claim complete coverage for incomplete data.

| Limitation ID | Review ID | Description | Affected Population (estimated) | Risk Assessment | Compensating Action | Owner | Due Date | Status |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Correction History

The Record Owner authorises evidence corrections. Record the approval reference, prior value, reason, correcting actor, and timestamp. Correction history follows the approved schedule, lawful erasure requirements, and scoped holds.

Protected fields (Decision, Sign-off By, Sign-off Date, Verified By, Verification Time) shall not be altered after entry without recording the correction authority, date, reason, and prior value.

| Correction ID | Record ID (Campaign, Decision, or Action) | Field Corrected | Prior Value | Corrected Value | Reason | Correcting Authority | Correction Date and Time |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Traceable Decisions

Each campaign record traces:

- Complete population and reconciliation evidence. Record undecided and excluded entitlements separately; do not claim full coverage when evidence is missing.
- One explicit decision per entitlement, with reviewer identity and timestamp. Total Entitlements in Scope equals Retained + Modified + Revoked + Suspended + Exceptions Accepted + Undecided. Each entitlement has one primary decision category, or remains Undecided. At decision completion, Undecided equals zero. Never remove known in-scope entitlements from the denominator to report full coverage.
- Rationale for all privileged, conflicting, supplier, emergency, exceptional, and non-person access decisions.
- Implementation evidence with actual timestamps.
- Independent verification evidence with verifier identity and method for every change.
- Campaign sign-off by the System Owner only after all actions are verified or validly risk-accepted with reference, signers, expiry, and explicit limitations on outstanding items. Do not label accepted open actions as verified or complete.

### Retention and Protection

Apply need-to-know within assigned cases and systems. A listed role does not receive access to all entries.

For each record class, the Record Owner records the approved schedule ID, purpose, jurisdiction, start trigger, approved period or deletion date, approval reference, and disposal evidence.

Purpose-based retention schedule:

| Record type | Retention period | Start trigger | Basis |
|---|---|---|---|
| Campaign register and sign-off | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record approved period, purpose/jurisdiction, and authorised disposal basis on instantiation | Campaign close date | Audit trail; certification evidence; record the specific applicable basis on instantiation |
| Entitlement decision register | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record approved period and basis on instantiation | Campaign close date | Accountability for each entitlement decision |
| Remediation and verification records | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record approved period and basis on instantiation | Action close date | Audit trail; incident investigation |
| Data quality and limitations records | Same as campaign register | Campaign close date | Audit trail |

Legal Counsel confirms any legal hold release in writing before disposal resumes. Apply holds before any disposal action.

Retain per [Documents and Records Policy](documents-and-records-policy.md). Legal hold, investigation, or regulatory request suspends routine disposal.

Protect review packages from alteration and unauthorised disclosure. Access is restricted to the IT Operations Manager, System Owners, the ISMS Manager, the CISO, and personnel with an audit or investigation need.

### Exceptions

Document incomplete reviews, missing source data, unavailable reviewers, overdue decisions, overdue remediation, and entitlements excluded from coverage. Define the affected population, risk level, compensating action, owner, due date, and escalation path. The ISMS Manager records exceptions in the risk register and applies the acceptance authority in [Risk Acceptance Criteria](risk-acceptance-criteria.md). Acceptance does not waive applicable law and cannot continue high-risk unauthorised access. A campaign shall not be closed as complete with undisclosed missing evidence or undecided entitlements.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
