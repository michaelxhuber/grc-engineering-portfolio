# Access Control Rules

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-931BFFED

This record is the authoritative catalogue of approved roles, entitlements, constraints, and approval rules within the organization.

## Framework mapping

- ISO 27002: 5.3, 5.15, 5.18, 8.2, 8.4, 8.18
- CIS Controls v8: 6
- PCI DSS: 7.2, 7.3
- SOC 2: CC5.2, CC6.1, CC6.3

## Template

### Purpose

This record is the authoritative catalogue of approved roles, entitlements, constraints, and approval rules within the organization. It defines what access may be requested and provides the baseline against which provisioned rights are reviewed, under [Access Management Policy](access-management-policy.md) and [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md).

### Scope

The catalogue covers logical and physical access to systems, applications, information, repositories, networks, facilities, administrative utilities, and environments in the ISMS scope. It covers all identity types: workforce, supplier, customer, service accounts, workloads, APIs, and emergency access.

### Ownership and Responsibilities

The Record Owner is the IT Operations Manager. The Chief Information Security Officer (CISO) approves this catalogue per [Documents and Records Policy](documents-and-records-policy.md).

| Role | Responsibilities |
|---|---|
| Asset Owner or System Owner | Define and approve entitlements, permitted actions, prohibited combinations, and review frequency for their asset or system. |
| ISMS Manager | Review privileged, high-risk, and conflicting access rules before approval. |
| IT Operations Manager | Maintain catalogue structure, identifiers, workflow integration, and change evidence. Record Owner. |
| CISO | Approve catalogue changes. |
| Line Manager or sponsor | Confirm business need, identity status, role, and access duration. |

This catalogue shall be reviewed at least annually and after any material change to access rights, roles, or risk; the review cycle is confirmed per [Documents and Records Policy](documents-and-records-policy.md).

No person shall approve their own access. Approval and technical implementation shall be segregated; where infeasible, an independent post-provisioning review is required.

### Entitlement Catalogue

Record the **Confidentiality Level** for each rule: **Public** (approved for release, no harm if disclosed), **Internal** (the organization personnel only, limited harm), **Confidential** (defined group with business need, significant harm if disclosed), or **Restricted** (named persons only, severe harm or legal duty breached if disclosed). Also record the **Integrity Need** (Normal / High) and **Availability Need** (Normal / High) per [Information and Asset Inventory](information-and-asset-inventory.md). A High need requires additional controls beyond the classification level alone — for example integrity checks, change control, backup, or redundancy.

| Rule ID | System / Resource | Business Role or Entitlement | Permitted Actions and Scope | Identity Types | Confidentiality Level | Integrity Need | Availability Need | Owner | Required Approver(s) | Privileged (Y/N) | SoD Conflicts | Conditions / Prerequisites | Start / Expiry Rule | Review Frequency | Status | Effective Date | Evidence Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | | |

### Departing Access Deadlines

Record the actual disablement time for each identity in [Access Rights Records](access-rights-records.md). Tokens, sessions, keys, certificates, recovery methods, delegated access, and privileged group membership shall be revoked or transferred as applicable. Failed revocation shall be escalated immediately to the System Owner, IT Manager, and SOC Lead; apply isolation until access is removed.

| Departure type | Deadline | Authority |
|---|---|---|
| Involuntary or high-risk departure | Disable at the time the HR Manager and Line Manager direct | HR Manager and Line Manager |
| All other leavers | Disable no later than the authorised relationship end time | System Owner confirms |
| Suspected credential compromise | Disable immediately on notification; do not wait for the ordinary ticket queue | SOC Lead and IT Operations Manager |

### Rule Change History

Retired rules remain in this history. Do not delete rules silently. Protected fields (Approved By, Effective Date, Evidence Reference) shall not be altered after approval without recording the correction, the correcting authority, and the reason.

| Change ID | Rule ID | Change Type | Rationale | Risk / SoD Review | Requested By | Approved By | Implemented By | Effective Date | Verification | Evidence Reference |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |

### Completion Instructions

- Assign each rule a stable identifier. Do not identify entitlements only by display name.
- Define exact permitted actions, data scope, environment, and technical role or group.
- Identify who can receive the entitlement and any training, contract, device, location, or authentication prerequisite.
- Mark administrative, security, approval, production, data-export, and control-bypass rights as privileged.
- Record incompatible roles and the required preventive or compensating control.
- State whether access is standing, temporary, time-bound, or event-triggered.
- Changes require owner approval, security review when risk changes, implementation evidence, and effective-date control.

### Retention and Protection

Protect the catalogue against unauthorised modification. Retain approved versions and change evidence per [Documents and Records Policy](documents-and-records-policy.md) and applicable legal, regulatory, contractual, and audit requirements. Legal or investigation holds suspend disposal; do not dispose of any version while a hold is active. Disposal is authorised by the Record Owner under the approved schedule, after confirming no hold is active and the retention period has elapsed. Corrections to protected fields in approved catalogue entries (Approved By, Effective Date, Evidence Reference) require the correcting authority, date, reason, and prior value to be recorded in the Rule Change History before the field is altered; CISO approves catalogue corrections; entitlement approvals remain with the Asset Owner or System Owner as separate authorities.

### Exceptions

Access outside an approved rule requires a documented exception with business need, risk assessment, compensating controls, owner, approver, and expiry date. Risk acceptance follows the authority table in ISMS Roles and Terminology. Link the exception to the resulting assignment in [Access Rights Records](access-rights-records.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
