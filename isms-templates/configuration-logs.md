# Configuration Logs

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-48B33510

This log records each implemented configuration change within the ISMS scope of the organization.

## Framework mapping

- ISO 27002: 8.9, 8.32, 8.15
- CIS Controls v8: 4.1, 4.2
- NIST CSF: ID.RA-07, PR.PS-01
- SOC 2: CC7.1, CC8.1

## Template

### Purpose

This log records each implemented configuration change within the ISMS scope of the organization. It gives an audit trail for change control, incident investigation, and baseline integrity. The [Configuration Management Procedure](configuration-management-procedure.md) requires each change to be recorded here at the time of implementation. The [Change Control Procedure](change-control-procedure.md) sets the authorisation. This record supports ISO/IEC 27002:2022 8.9 and 8.32.

### Scope

All production systems, network components, security systems, and cloud resources operated by the organization.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) is the canonical role abbreviation in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| IT Operations Manager | Record Owner. Records each implemented change and authorises corrections. |
| Change Manager | Is accountable for the change records. Records the CAB decisions and the CAB review of emergency changes. |
| System Owner | Names a verifier independent of the implementer. |
| CISO | Gives security approval for High and Critical risk changes before the CAB decision. Can authorise an emergency change. Approves this record template and template changes. |

### Configuration Change Log

The rows below are examples. They are not company facts.

| Date / Time | System | Change Type | Change Description | Implemented By | Authorisation | CISO Security Approval | Previous Value | New Value | Change Ref | Verified By | Emergency CAB Review (within 3 business days) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] 2026-01-08 10:00 CET | Firewall FW-01 | Normal | New rule: permit TCP 443 from 10.0.1.0/24 to the CRM API | IT Operations engineer | CAB, 2026-01-06 | Not required (Low risk change) | No rule | permit src 10.0.1.0/24 dst CRM-API:443 | CHG-2026-001 | Named verifier, 2026-01-08 | N/A | Completed |
| [EXAMPLE] 2026-01-15 09:30 CET | Directory services | Normal | Password policy aligned with BL-001: minimum length from 12 to 15 characters | IT Operations engineer | CAB, 2026-01-13 | CISO, 2026-01-12 (High risk change) | MinPasswordLength = 12 | MinPasswordLength = 15 | CHG-2026-002 | Named verifier, 2026-01-15 | N/A | Completed |
| [EXAMPLE] 2026-02-03 18:00 CET | VPN concentrator | Standard | IKEv1 disabled; IKEv2 only (catalogue entry STD-NET-04) | IT Operations engineer | CAB catalogue entry STD-NET-04 | Not required | IKEv1 and IKEv2 active | IKEv2 only | CHG-2026-003 | Named verifier, 2026-02-03 | N/A | Completed |
| [EXAMPLE] 2026-02-14 02:10 CET | Cloud network security group (production subnet) | Emergency | Inbound RDP from external addresses removed during an active brute-force attack | IT Operations engineer | Prior authorisation: CISO, 2026-02-14 02:00 | Covered by the emergency authorisation | Permit any:3389 | Deny any:3389 | CHG-2026-004 | Named verifier, 2026-02-14 | CAB, 2026-02-17 | Completed |

### Completion Instructions

| Column | How to Complete |
|---|---|
| Date / Time | When the change was implemented, with the time zone. |
| Change Type | Standard (approved catalogue entry), Normal (CAB approval before implementation), or Emergency. |
| Authorisation | The CAB decision, the catalogue entry, or, for an Emergency change, the prior authorisation by the CISO or the IT Manager. An emergency change always needs prior authorisation. There is no retrospective approval path. |
| CISO Security Approval | Required for High and Critical risk changes before the CAB decision. CAB approval and CISO security approval do not accept residual risk. |
| Previous / New Value | The configuration before and after the change. |
| Verified By | A verifier independent of the implementer. |
| Emergency CAB Review | The CAB reviews each emergency change within 3 business days of implementation. |
| Status | Completed, Rolled back, or Failed. |

**Update frequency:** Record each change at the time of implementation. A drift that matches an approved change but has no entry is recorded at once as a deviation. A drift that matches no approved change is reported through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

### Retention and Protection

This log is audit evidence. Protect it from alteration. Store it with the linked change records in the approved ISMS repository. Give access only to the IT Operations Manager, the Change Manager, the IT Manager, the ISMS Manager, the CISO, and auditors on request. Retain it according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Apply legal holds before disposal.

### Corrections

Do not alter an entry. Record a correction as a new entry with the prior value, the corrected value, the reason, the actor, the date, and the approval of the IT Operations Manager.

### Exceptions

Record each missing entry, missing verification, or late emergency review as a deviation with an owner and a target date.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
