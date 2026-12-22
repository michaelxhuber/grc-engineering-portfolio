# Return of Assets Records

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-C336B5EA

This record logs the return of the organization assets from employees and contractors on departure, role change, or end of engagement.

## Framework mapping

- ISO 27002: 5.11, 5.18, 6.5, 8.10
- SOC 2: CC6.2, CC6.5

## Template

### Purpose

This record logs the return of the organization assets from employees and contractors on departure, role change, or end of engagement. It tracks physical custody of each asset, confirms entitlement revocation by the authorised end time, and records sanitisation or disposal closure separately for each storage-bearing device. Revocation is executed by the authorised end time regardless of whether the physical asset has been returned.

This record is an output of the [Termination or Change of Employment Procedure](termination-or-change-of-employment-procedure.md) and the [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md). Sanitisation evidence is recorded in [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md). Asset inventory status is updated in [Information and Asset Inventory](information-and-asset-inventory.md).

### Scope

This record covers all the organization-owned assets assigned to employees, contractors, temporary staff, and third-party consultants, including:

- Endpoint hardware (laptops, desktops, mobile devices, tablets).
- FIDO2 tokens and other hardware security keys.
- Access badges, physical keys, and parking permits.
- Removable storage media.
- Software licence seats (named-user).
- Home-office equipment issued by the organization.
- Any other asset recorded in [Information and Asset Inventory](information-and-asset-inventory.md).

It applies to all departure types (resignation, redundancy, dismissal, retirement, end of contract) and to role changes that alter asset entitlements.

### Ownership and Responsibilities

Record Owner: IT Asset Manager. Template Approver: Chief Information Security Officer (CISO). The IT Asset Manager is accountable for completeness, accuracy, access control, and review of this record.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Initiate return process and confirm continuing obligations | HR Manager | HR Manager | Legal Counsel | IT Operations Manager; Facilities Manager |
| Identify handover requirements and retention obligations | Asset Owner | Asset Owner | Legal Counsel | IT Asset Manager |
| Confirm physical return and custody transfer | Line Manager | IT Asset Manager | IT Operations Manager | HR Manager |
| Execute logical entitlement revocation | IT Operations Manager | System Owner | SOC Lead | HR Manager |
| Independently verify privileged or high-risk logical revocation | Verifier (independent of executor) | System Owner | ISMS Manager; IT Operations Manager | HR Manager |
| Confirm technical system dependencies before sanitisation | System Owner | System Owner | IT Operations Manager | Asset Owner |
| Confirm legal holds and lawful basis for retention or erasure | Legal Counsel | Legal Counsel | ISMS Manager; DPO | HR Manager |
| Revoke physical access credentials | Facilities Manager | Facilities Manager | HR Manager | IT Operations Manager |
| Approve sanitisation method and execute | IT Operations Manager | IT Operations Manager | ISMS Manager | Asset Owner |
| Independently verify sanitisation result | Verifier (independent of executor) | ISMS Manager | IT Operations Manager | Asset Owner |
| Approve asset disposal | Asset Owner | Asset Owner | IT Asset Manager | ISMS Manager; CISO |
| Record each return event in this log | IT Asset Manager | IT Asset Manager | IT Operations Manager | HR Manager |

The Line Manager confirms return. The Asset Owner approves disposal and identifies handover and retention requirements. The System Owner confirms technical dependencies before sanitisation. Legal Counsel confirms holds and the lawful basis for retention or disposal. The IT Operations Manager executes revocation and sanitisation. A verifier independent of the executor confirms logical revocation results (for privileged or high-risk entitlements) and sanitisation results. Physical custody, entitlement revocation, and sanitisation closure are tracked as separate gates. Verification time is recorded as well as date, method, and actor.

### Required Gates per Departure

Each applicable gate shall be completed and evidenced before a record entry is closed. Record a reason for each genuinely inapplicable gate.

| Gate | Required Action | Applicability | Evidence Required | Blocked Closure |
|---|---|---|---|---|
| G1 — Physical custody | Asset physically returned to confirmed custody or lawfully authorised disposition completed | All tangible assets require actual return or lawfully authorised disposition, including physical keys and non-storage equipment. N/A applies only to genuinely nonphysical entitlements | Custody note or IT Stores receipt signed by Line Manager and IT Asset Manager; for remote personnel, controlled return arrangement with deadline recorded | G1 remains OPEN until actual recovery or lawfully authorised disposition is documented; a return plan with a deadline does not close G1; missing asset: record outstanding item, protective action, and escalation date |
| G2 — Entitlement revocation | All logical access, physical credentials, tokens, and certificates revoked no later than the required revocation deadline; for suspected compromise, immediately on notification; for involuntary or high-risk departures, at the directed time per [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md) and [Termination or Change of Employment Procedure](termination-or-change-of-employment-procedure.md) | Applicable logical or physical entitlements; record a reasoned N/A only if no entitlement applies. Revocation deadline is distinct from actual disablement timestamp | Actual disablement timestamps from [Access Rights Records](access-rights-records.md); source event and time zone recorded; revocation deadline recorded separately from actual disablement; IAM platform confirmation for each token type including FIDO2; badge system reference for physical credentials; all relevant RP and credential registrations revoked with individual evidence | Revocation is never deferred pending physical return |
| G3 — Sanitisation or disposal closure | Storage-bearing device sanitised per [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) and [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md) using the approved method, tool, version, executor, and result with certificate; or disposal approved and executed with certificate | Storage-bearing devices and credential-bearing devices; non-storage, non-credential assets may have reasoned N/A; no N/A for credential-bearing storage | SDL entry reference; internal certificate or certificate of destruction; key dependency check evidence where method relies on cryptographic erase or required key destruction | No storage- or credential-bearing device proceeds to reuse or release until G3 is closed and independently verified; G3 shall not be marked complete before verified safe condition is confirmed |

### Asset Return Log

One row per asset per person. Multiple rows are expected for a single departure.

| Return ID | Person ID | Department | Departure Type | Authorised End Time (date, time, TZ) | Required Revocation Deadline (date, time, TZ) | Asset Type | Asset Tag / ID | Serial No. | Condition on Return | G1 Status | G1 Custody Date / Custodian | G2 Revocation Type | G2 Required Revocation Deadline | G2 Actual Revocation Time | G2 Evidence Reference | G3 Status | G3 SDL Reference | G3 Verification | G3 Disposal Route | Line Manager Confirmation | IT Asset Manager Sign-off | Outstanding Items | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | | | | | | | | |

#### Field Guidance

- **Return ID**: Format `RTN-[YEAR]-[SEQ]`. Assign sequentially.
- **Person ID**: Stable identifier from [Identity Management Records](identity-management-records.md). Full name is not required in this register.
- **Authorised End Time**: Record the exact authorised relationship end time, including time zone. Late physical return never extends the revocation deadline.
- **Required Revocation Deadline**: The deadline by which all entitlements must be revoked, per [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md) and [Termination or Change of Employment Procedure](termination-or-change-of-employment-procedure.md). For suspected compromise, revoke immediately on notification. For involuntary or high-risk departures, use the time directed by the HR Manager and Line Manager. For other leavers, revoke by the authorised relationship end time. Record separately from Authorised End Time and from Actual Revocation Time.
- **G1 Status**: Open / Closed / N/A with reason. Remains Open until actual custody recovery or lawfully authorised disposition is documented.
- **G1 Custody Date / Custodian**: Record actual custody transfer date and the receiving custodian. For remote personnel, record the controlled return arrangement and deadline; G1 remains Open until actual recovery.
- **G2 Revocation Type**: State the entitlement type revoked — logical access, physical badge, FIDO2 token deactivation, VPN certificate revocation, named-user licence seat, etc. Revoke all relevant RP and credential registrations individually with evidence. Use one row per asset or entitlement type where revocation actions differ.
- **G2 Required Revocation Deadline**: The deadline specific to this entitlement type per the governing procedure.
- **G2 Actual Revocation Time**: Record the actual disablement timestamp including time zone. Do not record the requested or scheduled time.
- **G3 Status**: Open / Closed / N/A with reason. No N/A for credential-bearing storage.
- **G3 SDL Reference**: Link to the [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) entry using the approved method, tool, version, executor, result, and certificate. Required before G3 is closed.
- **G3 Verification**: Record the verifier identity, verification date and time, and verification method. The verifier shall be independent of the executor.
- **G3 Disposal Route**: Reuse (internal), Transfer, Donation, or Destruction.
- **Outstanding Items**: Record unresolved actions with owner and target date. Do not mark as complete while items remain open.

### FIDO2 Tokens and Storage-Bearing Credential Devices

FIDO2 tokens store credential material. They are not treated as data-free. For every FIDO2 token and hardware security key:

1. Deactivate the token in the IAM or FIDO2 platform and record the actual deactivation time in G2. Revoke all relevant relying-party and credential registrations individually and record evidence for each; do not assume one IAM platform covers all registrations.
2. Recover the physical token and record custody in G1.
3. Record G3 as follows: select the approved method and tool per [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md) appropriate to the media type and highest classification; perform and independently verify the result; record the method, tool, version, executor, verifier, result, and SDL reference. A credential reset or device reset is approved and verified per the applicable procedure — it is not automatic proof of sanitisation. If physical destruction is required by the Asset Owner or ISMS Manager based on classification, follow [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md) and record destruction evidence with certificate.
4. Do not record `N/A` in G3 for FIDO2 tokens or any storage-bearing credential device.

### Sanitisation Method Requirements

Sanitisation method, tool, version, executor, result, certificate, and independent verification are recorded in [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) per [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md) and [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md). Those procedures are the authoritative source for approved methods by media type and highest classification held. Restricted storage requires Destroy per those procedures. Apply any cloud-specific equivalent method only where the procedure expressly permits it and all conditions are evidenced. Otherwise, use the required method or record an approved exception. A wipe, reset, or key deletion alone does not prove compliance.

Key dependency checks are required before any sanitisation that relies on cryptographic erase or required key destruction. Where completion of G3 relies on cryptographic erase or key destruction, the IT Operations Manager shall confirm with the System Owner that the key protects no retained backup, archive, or snapshot before the key is destroyed. If retained data still needs the key, the key shall not be destroyed; select an alternative approved method or leave G3 open. Do not block proper physical destruction or other approved methods solely because unrelated retained data uses a different key. Physical custody (G1) and entitlement revocation (G2) remain separate from G3 and are not blocked by key dependency checks.

Generic BitLocker key deletion, DoD overwrite, or factory reset alone are not accepted as proof of sanitisation. Each method shall be verified independently and linked to an SDL entry.

### Data Handover and Holds Before Sanitisation

Before any sanitisation or wipe, the IT Operations Manager records these confirmations:

1. Legal Counsel confirms any legal hold, investigation, or regulatory preservation requirement and its scope.
2. The Asset Owner confirms business handover and retention requirements, with Legal Counsel advice on legal obligations.
3. The System Owner confirms service dependencies, scheduled tasks, and retained backup or archive key dependencies.

If a hold applies, the device is not sanitised. Record the hold reference, the affected scope (individual device or data set — not the whole register unless warranted), and the expected end. Legal Counsel shall confirm the hold release in writing, identifying the affected scope and the preservation or disposal decision, before sanitisation may proceed. No affected held information shall be erased unless Legal Counsel confirms in writing the release or a lawful preservation route that satisfies the hold; urgency of departure does not override this requirement.

If business records require handover, Legal Counsel shall identify the lawful delegation basis before any mailbox forwarding or delegated access is configured. Do not forward all messages automatically. Record the purpose, duration, lawful basis, and approval for any delegation.

### Retained Backup and Archive Key Dependencies

Where an asset being returned carried an encryption key that also protects retained backup or archive data, and where G3 completion relies on destruction of that key:

1. Do not destroy the key until all dependent retained data has expired or been re-encrypted. Preserve backup and archive decryption capability; never erase a key needed by retained copies.
2. Record the key as in use with its final dependency expiry date in [Cryptography Management and Key Control](cryptography-management-and-key-control.md).
3. Record this as a blocked G3 closure with the dependency reference and expected resolution date.
4. Mark the Return ID as outstanding until the key dependency is resolved and the final key destruction is evidenced.

This block applies only where G3 completion relies on cryptographic erase or required key destruction. It does not prevent or delay physical destruction or other approved sanitisation methods that do not require key destruction, nor does it block G1 or G2 closure.

### Asset Return Checklist (per departure)

| Item | Applicable To | Action Required | Gate |
|---|---|---|---|
| Corporate laptop / desktop | All staff with assigned device | Recover (G1); confirm hold and handover checks before sanitisation; sanitise per [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md) with approved method, tool, version, executor, result, and independent verification; log SDL reference (G3) | G1, G3 |
| Corporate mobile device | Staff with assigned mobile | Recover (G1); confirm hold and handover checks; MDM wipe confirmed in platform; method and classification per [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md); log SDL reference (G3) | G1, G3 |
| FIDO2 token / hardware security key | Staff with token assigned | Revoke in IAM platform and revoke all relevant RP and credential registrations individually with evidence (G2); recover physically (G1); sanitise per approved method appropriate to media type and classification with independent verification (G3) — never N/A for G3 | G1, G2, G3 |
| Access badge / physical key | All staff with site access | Deactivate in access control system at or before required revocation deadline; record actual deactivation time; recover physical item | G1, G2 |
| VPN certificate / credentials | Remote workers; contractors | Revoke in VPN platform by required revocation deadline; record actual revocation time | G2 |
| Named-user software licence seat | Named user licences | Reassign or deactivate in licence management system; record in [Information and Asset Inventory](information-and-asset-inventory.md) | G2 |
| Parking permit / swipe card | Where issued | Recover and deactivate | G1, G2 |
| Home-office equipment | Staff with company-issued home-office kit | Arrange return or confirm ownership transfer with Asset Owner disposition authority; HR confirms contractual and people conditions; record in [Information and Asset Inventory](information-and-asset-inventory.md) | G1 |
| Removable storage media | Where issued | Recover; sanitise per [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md) using approved method, tool, version, executor, result, and independent verification; log SDL reference | G1, G3 |

### Evidence Tables

#### G2 Revocation Evidence

| Return ID | Entitlement Type | System / Platform | Actual Revocation Time | Verifier | Verification Method | Evidence Reference | Failed Actions |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

#### G3 Sanitisation Evidence

| Return ID | Device / Media | SDL Reference | Method Used | Standard Applied | Executor | Verifier | Verification Date and Time | Verification Method | Certificate Reference | Key Dependency Check Outcome | Blocked Closure Reason |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | |

#### Outstanding Items Tracker

| Return ID | Item Type | Description | Owner | Target Date | Escalated To | Resolution Date | Resolution Evidence |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Correction History

Corrections to closed entries shall be traceable. Record the original value, the reason for correction, the correcting authority, and the date. Silent overwriting of closed entries is not permitted. The IT Asset Manager, as Record Owner, authorises evidence corrections. Record the prior value, reason, correcting actor, timestamp, and approval reference. Correction history follows the approved schedule, lawful erasure, and scoped holds.

| Correction ID | Return ID | Field Corrected | Original Value | Corrected Value | Reason | Corrected By | Date and Time | Approved By |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Monitoring and Review

The IT Asset Manager reconciles all open return events monthly. Each monthly check records the total population, closed entries, outstanding G1 / G2 / G3 items, and exceptions. Record and escalate outstanding sign-offs through [Termination or Change of Employment Procedure](termination-or-change-of-employment-procedure.md).

This record is reviewed annually as part of the management review cycle. Triggered reviews are required after:

- A material incident involving an unreturned or unsanitised asset.
- A change to the [Termination or Change of Employment Procedure](termination-or-change-of-employment-procedure.md) or [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md).
- An internal or external audit finding relating to asset return or entitlement revocation.
- A change in the approved sanitisation standards or legal requirements.

Each review shall judge whether this record design remains effective and whether improvement is possible. The IT Asset Manager shall record at least one improvement judgement per review cycle.

### Retention Schedule

Retention periods are purpose-based. No universal fixed period applies to all entry types. On instantiation, the Record Owner shall record the approved schedule ID, purpose, jurisdiction, retention period, start trigger, deletion date, hold status, approval reference, and disposal evidence for each record class per [Documents and Records Policy](documents-and-records-policy.md), applicable law, jurisdiction, purpose, and legal basis. Do not import unreviewed SDL or external retention schedules as approved without confirmation by Legal Counsel. History of correction and erasure follows the approved schedule too.

| Record Type | Retention Period | Start Trigger | Basis |
|---|---|---|---|
| Return log entries | Per approved schedule — record approved period, start trigger, deletion date, hold status, authoriser, and disposal evidence on instantiation per [Documents and Records Policy](documents-and-records-policy.md); no fixed default period is set by this template | Per approved schedule start trigger confirmed on instantiation | Per approved schedule confirmed by Legal Counsel per record class, purpose, jurisdiction, and legal basis |
| G2 revocation evidence (access rights) | Per approved schedule — record approved period, start trigger, deletion date, hold status, authoriser, and disposal evidence on instantiation per [Documents and Records Policy](documents-and-records-policy.md) and [Access Rights Records](access-rights-records.md) | Per approved schedule start trigger confirmed on instantiation | Per approved schedule confirmed by Legal Counsel |
| G3 sanitisation evidence and SDL entries | Per approved schedule — record approved period, start trigger, deletion date, hold status, authoriser, and disposal evidence on instantiation per [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) and [Documents and Records Policy](documents-and-records-policy.md) | Per approved schedule start trigger confirmed on instantiation | Per approved schedule confirmed by Legal Counsel |
| Key dependency records for blocked closures | Per approved schedule — record approved period, start trigger, deletion date, hold status, authoriser, and disposal evidence on instantiation per [Documents and Records Policy](documents-and-records-policy.md) | Per approved schedule start trigger confirmed on instantiation | Per approved schedule confirmed by Legal Counsel |
| Legal hold records | Per approved schedule — duration of hold plus post-hold period confirmed by Legal Counsel per [Documents and Records Policy](documents-and-records-policy.md) | Date hold is lifted in writing by Legal Counsel | Legal proceedings |

A legal hold, investigation, litigation, or regulatory preservation requirement suspends routine disposal of affected records until Legal Counsel confirms release in writing.

### Legal Holds and Disposal Evidence

#### Active Legal Holds

| Return ID | Hold Reference | Applied By | Hold Start Date | Scope | Expected End Date | Actual End Date | Released By | Disposal Eligible From |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

#### Disposal Evidence

Disposal of a record entry after retention expiry requires IT Asset Manager authorisation and shall be recorded with disposal proof. Entries under active legal hold are not eligible for disposal regardless of retention period. Asset disposal and record entry disposal are separate actions: a physical asset that left scope without required sanitisation evidence is an information security event and shall be reported immediately per [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md); record entries are disposed under the approved schedule with record-disposal proof, not necessarily an SDL certificate for each row.

| Return ID | Record Type | Retention Expiry Date | Disposal Authorised By | Disposal Date | Disposal Method | Evidence Reference |
|---|---|---|---|---|---|---|
| | | | | | | |

#### Disposal Exceptions

| Return ID | Exception Description | Risk Level | Risk Owner | Compensating Control | Expiry Date | Accepted By | Acceptance Reference |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Exceptions

Document omissions, overdue updates, unavailable evidence, unsanitised devices held pending a hold, and other deviations in this table. Each exception requires an owner, a target date, and escalation to the IT Asset Manager and ISMS Manager for material items. Recurring or material exceptions enter the [Corrective Action Procedure](corrective-action-procedure.md).

| Exception ID | Return ID | Description | Risk Level | Owner | Target Date | Status | Escalated To | Resolution Evidence |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Record Administration

**Storage path:** `/ISMS/Records/AssetReturns/[Year]/`

**Access:** Restricted to IT Asset Manager, IT Operations Manager, HR Manager, ISMS Manager, and CISO within assigned cases and systems. A listed role does not receive access to all entries. Audit and legal access requires an assigned need.

**Repository:** Controlled ISMS repository per [Documents and Records Policy](documents-and-records-policy.md). Entries shall not be silently overwritten. Use Correction History for any post-approval change.

**Approval of template:** CISO approves this template. Operating approvals (Line Manager confirmation of return; Asset Owner approval of disposal; IT Operations Manager execution of sanitisation; independent verifier sign-off of G3) are recorded per departure in the Asset Return Log and Evidence Tables above. These operating approvals are separate from template approval.

| Role | Duty | Name | Date | Signature |
|---|---|---|---|---|
| IT Asset Manager | Record Owner — maintains this record | | | |
| CISO | Template Approver | | | |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
