# Access Rights Records

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-A2252608

This record is the decision and implementation trail for every access assignment, modification, suspension, and revocation.

## Framework mapping

- ISO 27002: 5.15, 5.16, 5.18, 6.5, 8.2
- SOC 2: CC6.2, CC6.3

## Template

### Purpose

This record is the decision and implementation trail for every access assignment, modification, suspension, and revocation. It shows who requested, approved, implemented, and independently verified each entitlement. It is the primary evidence output of [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md) and the remediation output of [Access Rights Review Procedure](access-rights-review-procedure.md).

### Scope

The ledger covers direct and inherited logical rights, physical access, roles, groups, delegated permissions, privileged elevation, emergency access, and temporary access for human and non-person identities across the full ISMS scope.

### Ownership and Responsibilities

Record Owner: IT Operations Manager. Template Approver: Chief Information Security Officer (CISO). Operational decisions follow the governing procedure.

Review interval: Reviewed at least annually and after each material change to identity architecture, access procedures, or applicable obligations.

Triggered updates: Any failed revocation, any out-of-band grant, any emergency access event, and any material reconciliation discrepancy shall prompt an immediate record update and escalation.

| Role | Responsibilities |
|---|---|
| IT Operations Manager | Record Owner. Maintain ledger integrity, completeness, and protection. Implement approved changes as [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md) states. Ensure actual implementation and revocation timestamps are recorded. |
| System Owner | Approve each entitlement. Decide continued need in reviews. Receive and act on failed-revocation escalations. Authorise emergency access; this authorisation is separate from risk acceptance. |
| Asset Owner | Confirm access to sensitive information. Approve scope and conditions for sensitive entitlements. |
| Independent Verifier | Confirm high-risk changes, privileged grants, emergency access, and revocations in the target system. Named by the ISMS Manager, independent of the executor. |
| ISMS Manager | Review privileged and conflicting access. Record exceptions in the risk register. |

No person shall approve their own access. Approval and implementation shall be segregated for every grant. Where segregation is infeasible, an independent post-provisioning review is required and recorded here.

### Access Assignment Ledger

Do not store passwords, private keys, tokens, secret seeds, or recovery codes in this ledger or its evidence references. Link to an approved credential-store record only.

Record every grant, change, suspension, and revocation. Do not overwrite history. Revoked and expired assignments remain with status updated.

| Assignment ID | Identity ID | Account Reference | System / Resource | Rule / Entitlement ID | Access Scope | Request Reference | Business Purpose | Requested By | Line Manager / Sponsor Confirmation | Approved By (System Owner; System Owner or IT Manager for emergency) | Asset Owner Confirmation (sensitive info) | SoD Assessment / Exception Ref | Authorised Start (timestamp with timezone) | Authorised End / Expiry (timestamp with timezone) | Implemented By | Implementation Time (actual, timestamp with timezone) | Actual Revocation Time (timestamp with timezone) | Verification (verifier, method, time) | Status | Evidence Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | | | | | |

**Required field notes:**

- **Assignment ID**: Stable unique identifier. Not reassigned.
- **Identity ID**: Link to [Identity Management Records](identity-management-records.md).
- **Rule / Entitlement ID**: Link to [Access Control Rules](access-control-rules.md). Do not describe the entitlement without a rule reference.
- **Authorised Start / Authorised End**: Record the approved start and end timestamps with timezone or UTC offset. Date alone is not sufficient; the by-end-time gate requires a timestamp. Authorised End is mandatory for temporary, supplier, emergency, project, and exceptional access. Blank only for standing access with no defined end; justify in Evidence Reference.
- **Implementation Time (actual)**: Record the actual timestamp with timezone, not the requested date. Compare with the authorised start to detect premature or delayed activation.
- **Actual Revocation Time**: Record the actual disablement timestamp with timezone. Compare with the authorised end to detect overdue revocation. Covers accounts, active sessions, tokens, certificates, delegated grants, recovery methods, and physical credentials as applicable. For involuntary or high-risk departures this is the time directed by the HR Manager and Line Manager. For suspected compromise this is the time of immediate disablement. For other leavers this is no later than the authorised relationship end time. Retained-data handover shall not keep the former user's access active. Preserve retained-data decryption key dependencies per [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md).
- **Verification**: Record the verifier identity, method, and actual time. Required for all privileged, conflicting, emergency, and manually provisioned grants; for all privileged and high-risk revocations immediately after execution; and for every change arising from an access review campaign before that campaign is closed.
- **SoD Assessment**: Record the segregation-of-duties check result. Record the exception reference if a conflict is accepted.

### Assignment Change History

Preserve every state transition. Do not silently overwrite approved entries.

| Change ID | Assignment ID | Change Type | Previous State | Approved State | Initiated By | Approved By | Implemented By | Effective Time (actual) | Verified By | Verification Time | Evidence Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | |

### Emergency Access Log

Emergency access requires separate tracking. Remove emergency access as soon as use ends, and in all cases within 4 hours. No extension beyond 4 hours is permitted. Review actions and approvals within 1 business day. The System Owner or IT Manager authorises emergency access; this authorisation is separate from risk acceptance and does not constitute residual risk acceptance for any continuing control exception.

| Emergency ID | Identity ID | System / Resource | Authorised By | Business Justification | Scope (minimum necessary) | Start Time (timestamp with timezone) | Authorised End Time (4-hour cap) | Actual Revocation Time (timestamp with timezone) | Actions Taken | SOC Lead Notified | Post-Use Review (within 1 business day) | Assignment ID Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | |

### Reconciliation and Exceptions

| Reconciliation ID | Date | Population Covered | Source Extract Date | Live Account Count | Authorised Assignment Count | Discrepancies Found | Discrepancy Detail | Action Ref | Resolved By | Resolution Date | Evidence Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | |

Monthly reconciliation covers all authorised identities and rights against active accounts. Weekly reconciliation covers privileged and emergency accounts per [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md).

### Correction History

The Record Owner authorises evidence corrections. Record the approval reference, prior value, reason, correcting actor, and timestamp. Correction history follows the approved schedule, lawful erasure requirements, and scoped holds.

Record Owner authorises evidence corrections. Protected fields (Approved By, Implementation Time, Revocation Time, Evidence Reference) shall not be altered after entry without recording the correction authority, date, reason, prior value, and the approving actor. Prior value, reason, actor, and time are preserved; corrections do not overwrite that history.

| Correction ID | Assignment ID or Change ID | Field Corrected | Prior Value | Corrected Value | Reason | Correcting Authority | Correction Date and Time |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Traceable Decisions

Each record entry is evidence of an access decision. The following decisions are individually traceable:

- Approval of each ordinary grant (System Owner; Asset Owner for sensitive information).
- Ordinary privileged and conflicting grants: System Owner approval and ISMS Manager review. Accepted exceptions also require the signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md).
- Emergency grants: prior authorisation by the System Owner or IT Manager, minimum scope, action log, and SOC Lead notification. Remove after use, within the 4-hour cap; review within 1 business day.
- Implementation segregated from approval; where infeasible, independent post-provisioning review recorded here.
- Revocation directed by the HR Manager and Line Manager for involuntary or high-risk departures.
- Revocation at the authorised relationship end time for other leavers.
- Immediate disablement on suspected compromise without waiting for the ordinary ticket queue.
- Independent verification of every privileged revocation and high-risk change.
- Escalation of failed revocations to the System Owner, IT Manager, and SOC Lead.

### Retention and Protection

For each record class, the Record Owner records the approved schedule ID, purpose, jurisdiction, start trigger, approved period or deletion date, approval reference, and disposal evidence.

Purpose-based retention schedule:

| Record type | Retention period | Start trigger | Basis |
|---|---|---|---|
| Active assignment entries | While the assignment is active | — | Operational necessity |
| Revoked and expired assignment entries | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record the approved period, purpose/jurisdiction, and authorised disposal basis on instantiation | Date of revocation or expiry | Audit trail; incident investigation; legal limitation periods; record the specific applicable basis on instantiation |
| Emergency access log | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record the approved period and basis on instantiation | Date of emergency access event | Audit and incident investigation |
| Reconciliation records | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record the approved period and basis on instantiation | Run date | Audit trail |
| Exception and correction records | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record the approved period and basis on instantiation | Date of acceptance or correction | Accountability |

Legal Counsel confirms any legal hold release in writing before disposal resumes. Apply holds before any disposal action.

Retain per [Documents and Records Policy](documents-and-records-policy.md). Legal hold, investigation, litigation, or regulatory request suspends routine disposal. Apply holds before any disposal action.

Protect the ledger as security-sensitive evidence. Apply need-to-know within assigned systems and cases; listed roles do not automatically receive full access to all entries. Access is restricted to the IT Operations Manager, CISO, System Owners, the ISMS Manager, and personnel with a specific audit or investigation need for those records. Entries shall not be silently overwritten.

### Exceptions

Record missing approvals, out-of-band grants, implementation mismatches, failed or overdue revocations, and absent or incomplete verification as exceptions. Assign an owner and due date. Escalate active unauthorised access immediately to the System Owner, IT Manager, and SOC Lead. Apply isolation until access is removed. The ISMS Manager records exceptions in the risk register and applies the acceptance authority in [Risk Acceptance Criteria](risk-acceptance-criteria.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
