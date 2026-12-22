# Authentication Information

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-C1ED92AF

This record inventories approved authentication implementations and authenticator bindings for the organization.

## Framework mapping

- ISO 27002: 5.17, 8.5
- SOC 2: CC6.1, CC6.2

## Template

### Purpose

This record inventories approved authentication implementations and authenticator bindings for the organization. It supports assurance decisions, lifecycle management, periodic review, and incident response. It does not restate rules; those are in [Authentication Information Allocation and Management Process](authentication-information-allocation-and-management-process.md).

### Scope

The inventory covers authentication services, applications, identity providers, privileged access systems, remote access, physical access, API access, and authenticators for human and non-person identities within the ISMS boundary. Complete the Scope Confirmation field each quarter to confirm the boundary remains accurate.

### Ownership and Responsibilities

| Role | Responsibility |
|---|---|
| IT Operations Manager | Record Owner. Maintains inventory completeness, authorises traceable corrections, owns quarterly review, and holds monthly objective-evidence pointers. |
| Chief Information Security Officer (CISO) | Approves this record template and any subsequent template changes; Record Owner reviews annually and after material change. |
| System Owner | Sets and owns assurance requirements. Accountable for binding decisions and recovery actions for their system. Accountable for retained-data key dependencies. |
| IT Operations Manager | Implements bindings, resets, revocations, and non-person secret rotation on instruction. |
| ISMS Manager | Names an independent verifier for each high-risk recovery action. |
| Independent Verifier | Named per action by ISMS Manager. Provides prior approval for high-risk recovery before binding occurs. Reviews high-risk recovery evidence by the next business day. |

Transaction authority (binding, reset, recovery, revocation) sits with IT Operations Manager under System Owner accountability. Template approval sits with the CISO. These are separate.

### Never Store in This Record

Do not enter passwords, password hashes, private keys, seed values, bearer tokens, TOTP seeds, FIDO private material, recovery codes, or sensitive identity-proofing details. Record restricted service-ticket references only.

---

### Authentication System Inventory

Record one row per system or service. Split the table if column width becomes unmanageable.

#### System Identity and Assurance

| System ID | System / Service | System Owner | Identity Provider | Population Description | Assurance Requirement | Assurance Set By (ticket ref) | Last Assurance Review Date (YYYY-MM-DD HH:MM TZ) |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

#### Authentication Methods and MFA Coverage

| System ID | Approved Authentication Methods | MFA Required | MFA Scope (all / partial) | Excluded Population and Reason | Phishing-resistant Required | Non-person Auth Method | Non-person Assurance Requirement |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

For partial MFA coverage, name the excluded population exactly and reference the exception or risk acceptance ticket.

#### System Configuration and Recovery

| System ID | Recovery / Reset Method | Session and Reauthentication Rule | Brute-force / Rate-limit Protection | Secret Storage / Key Protection Method | Retained-data Key Dependency | Configuration Evidence Reference | Logging Source |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Retained-data key dependencies must be noted so that key recovery or rotation does not silently break access to retained encrypted records.

#### Non-person Assurance Guidance

For each non-person identity (service account, workload, API client, automation), record the applicable approved assurance level and the approval reference. Do not claim interactive MFA compliance where it is technically inapplicable. Short-lived credentials are preferred for workloads where the platform supports them. Where an approved assurance requirement cannot be met, a valid accepted exception per the Exceptions section is required; blanket exemptions are not permitted. Record actual unmet requirements explicitly.

#### Secret Age and Rotation Inventory

Record one row per secret or credential type per system. Quarterly breach records alone do not demonstrate maximum-age compliance; the approved maximum age and its approval reference must be recorded here.

| System ID | Binding ID / Non-person ID | Secret / Credential Type | Approved Maximum Secret Age | Max-age Approval Reference | Last Rotation Date (YYYY-MM-DD HH:MM TZ) | Next Rotation Due (YYYY-MM-DD) | Non-secret Credential / Binding Reference | Approved Storage Method | Rotation-on-exposure Procedure Reference |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

Secrets must also be rotated immediately on confirmed or suspected compromise, per the authoritative procedure; ownership change and platform change also trigger rotation per that procedure. Short-lived workload secrets are preferred where the platform supports them.

#### System Review and Exceptions

| System ID | Exception Reference | Last Configuration Verified (YYYY-MM-DD HH:MM TZ) | Verified By | Verification Evidence Reference |
|---|---|---|---|---|
| | | | | |

---

### Authenticator Binding Register

Record one row per binding event. Use actual timestamps with timezone. Store non-secret identifiers only.

#### Binding and Identity

| Binding ID | Identity ID | Identity Type (human / non-person) | System ID | Authenticator Type | Non-secret Authenticator Identifier | Assurance Level | Issued / Bound By |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

#### Lifecycle Timestamps

| Binding ID | Binding Date (YYYY-MM-DD HH:MM TZ) | Identity Check Method | Identity Check Evidence (ticket ref) | Independent Notification Sent (YYYY-MM-DD HH:MM TZ) | Notification Channel | Activation Expiry (YYYY-MM-DD HH:MM TZ) | Invalidated After First Use (Y / N / NA) |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

#### Status and Revocation

| Binding ID | Status (active / suspended / revoked / expired) | Expiry / Review Date (YYYY-MM-DD HH:MM TZ) | Revocation Date (YYYY-MM-DD HH:MM TZ) | Revocation Trigger | Sessions Revoked (Y / N / partial) | Session Revocation Failures | Revocation Evidence Reference |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

---

### Reset, Recovery, and Replacement Register

Record one row per reset, recovery, or replacement action.

| Event ID | Binding ID | Identity ID | System ID | Action Type (reset / recovery / replacement) | Requester Verified By | Verification Method | Verification Evidence (ticket ref) |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

| Event ID | High-risk Flag (Y / N) | Independent Verifier Named | Prior Approval Reference | Prior Approval Date (YYYY-MM-DD HH:MM TZ) | New Binding ID | Evidence Reviewed By Next Business Day (Y / N / NA) | Review Evidence Reference |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

| Event ID | Previous Authenticator Invalidated (Y / N) | Recovery Codes Invalidated After Use (Y / N / NA) | Active Sessions Revoked (Y / N / partial) | Session Revocation Failures | Subject Notified Via Independent Channel (Y / N) | Notification Evidence (ticket ref) |
|---|---|---|---|---|---|---|
| | | | | | | |

---

---

### Mandatory Restricted Action-Evidence Section

Every Binding ID, Event ID, and Incident ID that involves a restricted action must link to a restricted service ticket. No raw proofing data or secret values are stored in this register. Missing evidence keeps the action open; an open action cannot be counted as complete.

Each linked restricted ticket must contain the following evidence fields. These fields may be satisfied within the ticket itself; this register records only the ticket reference. Applicable fields are mandatory; genuinely inapplicable fields require a reasoned N/A. Identity verification cannot be N/A for binding or recovery actions. Independent prior approval cannot be N/A for high-risk recovery. This does not permit omission of applicable evidence or waiver of mandatory gates.

| Evidence Field | Requirement |
|---|---|
| Identity verification | Method used and confirmed outcome |
| Executor | Named individual who performed the action |
| Actual action timestamp and timezone | Exact date, time, and timezone of execution |
| Independent verified-channel notification time and evidence | Timestamp and evidence that notification was sent via a channel independent of the affected authenticator |
| Temporary activation-secret issuance timestamp | Exact issuance date, time, and timezone |
| Activation-secret expiry timestamp | 24 h from issuance if unused; exact timestamp recorded |
| Use-invalidation timestamp | Exact timestamp of invalidation after first use; unused secrets that expire at 24 h are also recorded here |
| High-risk recovery: prior independent approval before new binding | Named Independent Verifier, approval reference, and approval timestamp before any new binding is created |
| High-risk recovery: post-use review timestamp | Actual timestamp of evidence review; must be by next business day |
| Scope confirmation timestamp | Exact date, time, and timezone at which affected scope was confirmed |
| Affected factor and session revocation | Immediate revocation following scope confirmation; Y / partial / N |
| Revocation failure escalation | Any failure escalated to SOC Lead with timestamp |

Links below must name the specific Binding ID, Event ID, or Incident ID row to which each ticket applies; a generic ticket pointer without a named row reference is not sufficient.

| Action Row Reference (Binding ID / Event ID / Incident ID) | Restricted Ticket Reference | Evidence Complete (Y / N / open) | Open Items |
|---|---|---|---|
| | | | |

---

### Loss and Compromise Register

Report losses and suspected or confirmed compromises immediately through [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md). Revocation of affected factors and sessions is required immediately after affected-scope confirmation per the authentication procedure. Revocation failures must be escalated to SOC Lead. Record actual action time, scope-confirmation time, and revocation time separately; do not conflate or estimate these timestamps.

Record each reported loss, suspected compromise, or confirmed compromise.

| Incident ID | Identity ID | System ID | Affected Authenticator Type | Non-secret Authenticator Identifier | Reported Date (YYYY-MM-DD HH:MM TZ) | Reported By | Confirmed (Y / N / investigating) |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

| Incident ID | Scope of Affected Factors and Sessions | Revocation Date (YYYY-MM-DD HH:MM TZ) | Factors Revoked | Sessions Revoked | Revocation Failures | Related Accounts Reviewed (Y / N) | Event Procedure Reference |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

---

### Scope Confirmation

Complete each quarter. Confirm that all in-scope systems appear in the Authentication System Inventory.

| Confirmation Date (YYYY-MM-DD HH:MM TZ) | Confirmed By | Systems Added | Systems Removed | Changes Noted | Evidence Reference |
|---|---|---|---|---|---|
| | | | | | |

---

### Quarterly Review Record

Complete each quarter. Review inventory completeness, recovery-action integrity, MFA coverage, non-person secret age, and legacy method status.

| Review Date (YYYY-MM-DD HH:MM TZ) | Reviewed By | Inventory Complete (Y / N) | MFA Coverage Gaps | Non-person Secret Age Breaches | Legacy Methods in Use | Reset Abuse Findings | Actions Raised | Evidence Reference |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

---

### Monthly Objective Evidence Pointers

The IT Operations Manager records the population, numerator, denominator, and exceptions for each monthly check. Where no executions occur in the period, record not applicable with the reason.

| Check Month (YYYY-MM) | Check Owner | Objective | Population | Numerator | Denominator | Exceptions | Evidence Reference |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

---

### Exceptions

For each system or population not meeting the approved assurance requirement, record a pointer to the accepted exception. Do not copy risk tables into this record.

| Exception ID | System ID | Affected Population | Compensating Controls Summary | Risk Acceptance Reference | Required Signers (per [Risk Acceptance Criteria](risk-acceptance-criteria.md)) | Acceptance Expiry (YYYY-MM-DD) | Migration Target | Exception Owner |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

Acceptance does not waive applicable law. An expired acceptance requires a new decision before the affected access continues.

---

### Correction History

The Record Owner authorises all corrections. Corrections are traceable. Silent overwrites are not permitted where auditability is required. Correction history follows the approved retention schedule and lawful erasure rules.

| Correction ID | Field / Row Corrected | Prior Value | Reason for Correction | Corrected By | Correction Date (YYYY-MM-DD HH:MM TZ) | Authorised By | Authorisation Evidence |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

---

### Retention and Protection

| Schedule ID | Purpose / Jurisdiction | Start Trigger | Approved Retention Period | Deletion Date (YYYY-MM-DD) | Approval Evidence | Disposal Method | Disposal Evidence |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Retain according to the schedule approved under [Documents and Records Policy](documents-and-records-policy.md). Apply legal holds before disposal. Legal Counsel must provide written release before a hold is lifted. Restrict access to this record by need-to-know within assigned cases. Treat the record as security-sensitive.

Leaver access shall not be retained for handover purposes. Revoke access at the end of the authorised relationship and record the revocation above.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
