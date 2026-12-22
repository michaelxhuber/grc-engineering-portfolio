# Equipment Maintenance Programme

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-91A8B4B8

This record holds the preventive maintenance schedule for the equipment of the organization in the ISMS scope.

## Framework mapping

- ISO 27002: 7.13, 7.11
- CIS Controls v8: 12.1
- NIST CSF: PR.PS-03
- SOC 2: A1.2

## Template

### Purpose

This record holds the preventive maintenance schedule for the equipment of the organization in the ISMS scope. Maintained equipment supports availability and integrity. The [Equipment Maintenance Procedure](equipment-maintenance-procedure.md) sets the process. This record supports ISO/IEC 27002:2022 7.13.

### Scope

All equipment in the asset inventory of the organization that needs maintenance: servers, network components, security appliances, end-user devices, UPS systems, OT devices, and supporting data centre infrastructure.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) is the canonical role abbreviation in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| IT Operations Manager | Record Owner. Maintains the annual preventive schedule, reviews due and overdue work each month, and authorises corrections. |
| IT Manager | Approves the schedule and the provider and work scope. |
| Facilities Manager | Is consulted on supporting infrastructure, for example UPS and cooling. |
| System Owner | Agrees service windows and recovery safeguards before work. |
| CISO | Approves this record template and template changes. |

### Equipment Maintenance Schedule

The rows below are examples. They are not company facts.

| Asset ID | Asset Type | Location | System Owner | Maintenance Type | Basis | Frequency | Last Maintenance | Next Due | Provider | Provider Agreement and NDA | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] SRV-001 | Production server | Data centre, Rack A1 | System Owner (ERP) | Preventive hardware check; firmware update | Manufacturer instructions; Tier 1 dependency | Every 6 months | 2025-10-15 | 2026-04-15 | Vendor support | SVC-001; NDA in [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md) | On schedule |
| [EXAMPLE] NET-001 | Core switch | Data centre, Rack B1 | IT Manager | Firmware update; port inspection | Manufacturer instructions | Every 12 months | 2025-11-01 | 2026-11-01 | Vendor support | SVC-002 | On schedule |
| [EXAMPLE] NET-002 | Firewall | Data centre, Rack B2 | IT Manager | Firmware update; hardware check | Manufacturer instructions; security appliance | Every 6 months | 2025-12-01 | 2026-06-01 | Vendor support | SVC-003 | On schedule |
| [EXAMPLE] UPS-001 | UPS | Data centre, power room | Facilities Manager | Battery test; inspection | Manufacturer instructions; safety rules | Every 6 months | 2025-09-10 | 2026-03-10 | UPS service provider | SVC-005 | Overdue: exception EXC-2026-007 approved before the due date |
| [EXAMPLE] OT-001 | SCADA workstation | Plant room | System Owner (OT) | Preventive inspection; firmware check | Manufacturer instructions; BIA-09 dependency | Every 12 months | 2025-07-20 | 2026-07-20 | OT manufacturer | SVC-004 | On schedule |

### Completion Instructions

| Column | How to Complete |
|---|---|
| Asset ID | The identifier from the asset inventory. |
| System Owner | The System Owner who agrees the service window. |
| Maintenance Type | The work, for example hardware check, firmware update, battery test, or filter replacement. |
| Basis | Manufacturer instructions, legal requirements, and assessed criticality, as the procedure requires. |
| Frequency / Next Due | The interval and the calculated next date. |
| Provider Agreement and NDA | The agreement reference. The [Equipment Maintenance Procedure](equipment-maintenance-procedure.md) requires verified supplier assurance and confidentiality terms before sensitive access. |
| Status | On schedule, Overdue, or Exception with its reference. |

**Rules:**

- Complete critical equipment maintenance by its due date, or record an accepted exception before the due date.
- Apply the [Change Control Procedure](change-control-procedure.md) to configuration or production changes.
- Record each completed job in [Equipment Maintenance Records](equipment-maintenance-records.md).
- Review the schedule at least every 12 months and when assets are added to or removed from the inventory.

### Retention and Protection

These are separate record classes with separate retention bases. Do not force them to one period.

| Record Class | Where Kept | Retention Basis |
|---|---|---|
| Approved versions of this schedule | This record | Approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md), as audit evidence of the planned maintenance |
| Provider agreements | [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md) | Contract retention per the approved schedule, after the contract ends |
| Evidence of work done | [Equipment Maintenance Records](equipment-maintenance-records.md) | As given in that record |

Apply legal holds before disposal.

### Corrections

Do not overwrite an approved entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the IT Operations Manager.

### Exceptions

Overdue maintenance on critical equipment needs an exception before the due date, with the risk, interim measures, an owner, and a new date. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
