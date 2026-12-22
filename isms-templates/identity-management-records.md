# Identity Management Records

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-82F32EA2

This record is the authoritative identity inventory and lifecycle history for human and non-person identities within the ISMS scope.

## Framework mapping

- ISO 27002: 5.16, 5.18, 6.5
- SOC 2: CC6.2, CC6.3

## Template

### Purpose

This record is the authoritative identity inventory and lifecycle history for human and non-person identities within the ISMS scope. It supports accountability, ownership, reconciliation, access review, suspension, and revocation. It is the identity source used by [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md), [Access Rights Review Procedure](access-rights-review-procedure.md), and [Access and Identity Security Management](access-and-identity-security-management.md).

### Scope

The register covers workforce, contractor, supplier, customer, privileged, emergency, service account, workload, device, API, and other identities within the ISMS scope. It covers all identity types from creation through deletion.

### Ownership and Responsibilities

Record Owner: IT Operations Manager. Template Approver: Chief Information Security Officer (CISO). Operational decisions follow the governing procedure.

Review interval: Reviewed at least annually and after material change to identity architecture, authoritative sources, or applicable obligations.

Triggered updates: Each joiner, mover, leaver, owner change, expiry, compromise, and deletion event shall update this record. Reconciliation with authoritative sources and target systems runs monthly for the full identity population and weekly for privileged and emergency identities, per [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md).

| Role | Responsibilities |
|---|---|
| IT Operations Manager | Record Owner. Maintain completeness, reconciliation, access control, and lifecycle integrity. Escalate orphaned, dormant, and unauthorised identities. |
| HR Manager | Supply authoritative workforce joiner, mover, and leaver events with effective times and timezones. |
| Line Manager or Sponsor | Confirm identity status, relationship, and business role for human identities. Record separately from non-person ownership. |
| System Owner | Accountable owner for non-person identities. Associate target-system accounts with identity records. Report identities created outside the managed process. Approve non-person identity purpose and parameters. |
| Named Technical Custodian | Named individual responsible for technical configuration, credential management, and lifecycle actions of each non-person identity. Must be a named person, not a team. |
| ISMS Manager | Review orphaned, dormant, shared, privileged, and exceptional identities. Name the independent verifier for reconciliation. Record exceptions in the risk register. |

The IT Operations Manager implements changes as [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md) states.

### Identity Master Register

Each identity receives a stable unique identifier that is never reassigned to another subject.

| Identity ID | Identity Type | Shared (Y/N) | Subject / Display Name | Authoritative Source | Relationship / Purpose | Line Manager or Sponsor (human) | System Owner (non-person) | Technical Custodian (non-person) | Start Date | End Date / Recertification Date | Privileged (Y/N) | Authentication Assurance Reference | Linked Account References | Status | Status Date | Last Reconciled Date | Evidence Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | | |

**Required field notes:**

- **Identity ID**: Stable unique identifier. Never reassigned. Do not use a display name or email address as the only identifier.
- **Identity Type**: Human (employee, contractor, supplier, customer, privileged user, emergency) or Non-person (service account, workload, device, API). Record the actual identity type; shared status is a separate field.
- **Shared (Y/N)**: Mark Y if this identity is used by more than one person or process. Human joint accounts that are shared require an attributable person mapping and an approved exception per [Access Management Policy](access-management-policy.md); link the exception case under Exceptions, including approval, expiry, and attribution evidence. Shared status does not determine whether the identity is human or non-person.
- **Authoritative Source**: The system or process that confirms the existence and status of this identity (e.g., HR system, supplier contract, service request). Must be named. An identity without an authoritative source is an orphan and is recorded as an exception case under Exceptions.
- **Relationship / Purpose**: For human identities, the employment or engagement basis. For non-person identities, the technical and business purpose. Vague entries such as "system use" are not acceptable.
- **Line Manager or Sponsor (human)**: Named person accountable for the continued need of a human identity. Mandatory for all human identity types. Record separately from non-person ownership.
- **System Owner (non-person)**: Named System Owner with business accountability for a non-person identity, per [Access Management Policy](access-management-policy.md) identity principles. Mandatory for all non-person identity types.
- **Technical Custodian (non-person)**: Required for non-person identities. The named individual responsible for technical configuration, credential management, and lifecycle actions of the identity. Must be a named individual, not a team.
- **End Date / Recertification Date**: For fixed-term, supplier, contractor, and non-person identities: the scheduled end or next recertification date. Blank only for indefinite standing workforce identities; justify in Evidence Reference. No identity without an owner or a defined end or recertification date is acceptable for non-person types.
- **Privileged**: Mark Y if the identity has administrative, security, approval, data-export, or control-bypass rights.
- **Authentication Assurance Reference**: Record the approved authentication assurance level and method for this identity type, per [Authentication Information Allocation and Management Process](authentication-information-allocation-and-management-process.md). For non-interactive workloads, device identities, and API identities, record the applicable managed identity, certificate store, or equivalent mechanism; do not record a binary MFA Y/N that implies interactive MFA compliance where it does not apply.
- **Linked Account References**: Stable account identifiers in target systems. Do not store passwords, private keys, tokens, secret seeds, recovery codes, or FIDO2 credential material here. FIDO2 authenticators store credential material on the device; record device registration status only.
- **Status**: Use controlled values: Pending (approved but not yet active), Active, Suspended (temporarily disabled), Disabled (access removed; identity record retained), Expired (past end date), Removed (all access removed and identity deleted from target systems; record retained for lifecycle history).

### Lifecycle Event History

Record every status transition. Preserve full history. Do not overwrite prior events.

| Event ID | Identity ID | Event Type | Authoritative Event Time (timestamp with timezone) | Actual Target Action Time (timestamp with timezone) | Source Event Reference | Requested / Initiated By | Approved By | Processed By | Result | Verification (verifier, method, time) | Evidence Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | |

**Event types**: Created, Activated, Modified (role or attribute change), Suspended, Reactivated, Owner Changed, Custodian Changed, Compromised (immediate disablement triggered), Expired, Disabled, Deleted, Reconciliation Finding.

**Authoritative Event Time**: Record the source event timestamp and time zone, such as HR termination time, contract end, or compromise notification. Link the Source Event Reference.

**Actual Target Action Time**: Record the actual target-system action timestamp and time zone separately. The verification field records the verifier, method, and actual verification time. Compare source and actual times to test the deadline. Never substitute scheduled processing time.

- Other leavers: disablement by the authorised relationship end time; record that time from the authoritative source.
- Involuntary or high-risk departures: disablement at the time the HR Manager and Line Manager direct; record the directed time.
- Compromise: immediate disablement; record the time of immediate disablement.
- Retained data and services ownership transfer must not keep the former user's access active. Preserve backup and archive key dependencies per [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md).

### Non-person Identity Register

Non-person identities require additional governance. Maintain this register in addition to the Identity Master.

| Identity ID | Service / Workload Name | System Owner | Named Technical Custodian | Purpose | Systems Accessed | Permissions Summary | Credential Type | Credential Rotation Due | Expiry / Next Recertification | Last Reviewed | Review Outcome | Exception Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | |

**Required field notes:**

- **Credential Type**: Record the type (e.g., service account password, API key, client certificate, managed identity). Do not record credential values.
- **Credential Rotation Due**: Record the next rotation date per the approved cryptoperiod in [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md) or relevant standard.
- **Expiry / Next Recertification**: Mandatory. No non-person identity is permitted without a defined expiry or recertification date.
- **Review Outcome**: Justified (purpose and permissions confirmed), Modified (permissions reduced or purpose updated), or Revoked.

### Reconciliation Record

Monthly reconciliation covers all identities. Weekly reconciliation covers privileged and emergency identities.

| Reconciliation ID | Date | Frequency (monthly / weekly) | Population Type | Authoritative Source Count | Identity Register Count | Target System Account Count | Orphaned Accounts Found | Dormant Accounts Found (90+ days) | Duplicate Identities Found | Population Completeness Note | Source Extract Reference | Target System Extract Reference | Discrepancy Detail | Discrepancy Owner | Containment Action / Due Date | Verification Actor | Verification Method | Verification Time | Resolved By | Resolution Date | Evidence Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | | | | | | |

Reconciliation does not constitute closure from matching counts of different populations. Record population completeness, link evidence extracts and target system references, assign a discrepancy owner and containment due date, and record the verification actor, method, and time before marking a discrepancy resolved.

Orphaned privileged accounts: threshold is zero. Any orphaned privileged account requires immediate containment and escalation to the System Owner, IT Manager, and SOC Lead. Also escalate to the CISO for material exposure.

Dormant accounts (90 days without use): record the approved risk/control criteria and use metric from [Access and Identity Security Management](access-and-identity-security-management.md) for the applicable population. Do not apply a percentage threshold as a safe harbour for dormant or unauthorised access; the criterion is a monitoring indicator, not a permission level. Each dormant account is reviewed through [Access Rights Review Procedure](access-rights-review-procedure.md).

### Correction History

The Record Owner authorises evidence corrections. Record the approval reference, prior value, reason, correcting actor, and timestamp. Correction history follows the approved schedule, lawful erasure requirements, and scoped holds.

Protected fields (Authoritative Source, Status, Status Date, Approved By in lifecycle events, Authoritative Event Time, Actual Target Action Time) shall not be altered after entry without recording the correction authority, date, reason, and prior value.

| Correction ID | Identity ID or Event ID | Field Corrected | Prior Value | Corrected Value | Reason | Correcting Authority | Correction Date and Time |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Traceable Decisions

Each entry in this record is evidence of an identity governance decision. The following decisions are individually traceable:

- Creation authorised by an approved authoritative event with a named manager or sponsor.
- Activation date and any conditions.
- Each mover event: review of prior rights before new rights are granted.
- Each suspension: reason, authorising role, and expected reactivation or review date.
- Each termination: actual disablement time, directed by HR Manager and Line Manager for involuntary or high-risk departures.
- Non-person identity recertification: confirmed justification of purpose and permissions.
- Each compromise event: immediate disablement time, investigator, and post-incident review reference.
- Each owner or custodian change: prior and new owner, effective date, and approval.

### Retention and Protection

Apply need-to-know within assigned cases and systems. A listed role does not receive access to all entries.

For each record class, the Record Owner records the approved schedule ID, purpose, jurisdiction, start trigger, approved period or deletion date, approval reference, and disposal evidence.

Purpose-based retention schedule:

| Record type | Retention period | Start trigger | Basis |
|---|---|---|---|
| Active identity entries | While the identity is active | — | Operational necessity |
| Disabled and removed identity lifecycle history | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record approved period, purpose/jurisdiction, and authorised disposal basis on instantiation | Date of final disablement or removal | Audit trail; incident investigation; legal limitation periods; record the specific applicable basis on instantiation |
| Non-person identity register entries | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record approved period and basis on instantiation | Date of decommissioning | Audit trail |
| Reconciliation records | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record approved period and basis on instantiation | Run date | Audit trail |
| Correction records | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record approved period and basis on instantiation | Date of correction | Accountability |

Legal Counsel confirms any legal hold release in writing before disposal resumes. Apply holds before any disposal action.

Retain per [Documents and Records Policy](documents-and-records-policy.md). Legal hold, investigation, litigation, or regulatory request suspends routine disposal. Apply holds before any disposal action.

Restrict access to identity data according to privacy, employment, contractual, and security requirements. Access is restricted to the IT Operations Manager, the ISMS Manager, the CISO, HR Manager (for workforce identities), and personnel with an audit or investigation need. Entries shall not be silently overwritten. This register does not store secrets, credential values, private keys, tokens, recovery codes, or FIDO2 credential material.

### Exceptions

Record identities lacking an authoritative source, owner, sponsor, custodian, expiry or recertification date, or reliable target-account linkage. Record identities created outside the managed process. Assign remediation and escalate orphaned or unauthorised identities according to risk. The ISMS Manager records exceptions in the risk register and applies the acceptance authority in [Risk Acceptance Criteria](risk-acceptance-criteria.md). An identity without an accountable owner is not eligible for routine acceptance.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
