# Security Perimeter Plans

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-0135C683

This record documents the physical security perimeters of the organization, their controls, the inspection results, and the gaps to remediate.

## Framework mapping

- ISO 27002: 7.1, 7.2, 7.4, 7.3
- NIST CSF: PR.AA-06
- SOC 2: CC6.4

## Template

### Purpose

This record documents the physical security perimeters of the organization, their controls, the inspection results, and the gaps to remediate. The [Physical Security Policy](physical-security-policy.md) requires it. [Physical Security Perimeter Audit](physical-security-perimeter-audit.md) is the implementing control. This record supports ISO/IEC 27002:2022 7.1 and 7.2.

### Scope

All premises of the organization where information and other associated assets are processed or stored: offices, server rooms, data centres, co-location facilities, and secure storage areas. It applies whether the premises are owned, leased, or shared with a third party.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) is the canonical role abbreviation in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| Facilities Manager | Record Owner. Plans and does the perimeter inspections, maintains this register, and authorises corrections. |
| ISMS Manager | Takes part in the inspections of High and Critical risk locations. Links findings to the risk register. |
| Action Owner | Completes each remediation action by its due date. |
| CISO | Receives the monthly report of overdue actions. Approves this record template and template changes. |

### Physical Security Perimeter Register

The rows below are examples. They are not company facts. The risk level uses the scale in [Risk Assessment Criteria](risk-assessment-criteria.md) and gives the risk register reference.

| Location ID | Site / Area | Perimeter Type | Controls Implemented | Risk Level (risk ref) | Last Inspection | Inspector | Findings | Remediation Actions (Action Owner, due date) | Next Inspection |
|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] LOC-01 | Head office, building perimeter | Outer perimeter, street level | Coded door entry; CCTV at all entrances and exits; security guard 07:00 to 19:00; reception sign-in | Medium (R-0061) | 2026-02-01 | Facilities Manager | Guard absent once before 07:00: shift overlap gap | Shift overlap procedure updated; camera added for early arrivals (Facilities Manager, done 2026-02-20) | 2026-08-01 |
| [EXAMPLE] LOC-02 | Head office, server room (Floor 3) | Secure inner perimeter | Badge and PIN; CCTV inside and in the corridor; no windows; 24-hour intruder alarm; escort for visitors; tailgate sensor; environmental monitoring | High (R-0012) | 2026-02-01 | Facilities Manager and ISMS Manager | Two entries by non-IT staff without an escort record | Escort log mandatory from 2026-03-01; access list reviewed and 3 entries removed (Facilities Manager, done 2026-03-01) | 2026-05-01 |
| [EXAMPLE] LOC-03 | Head office, reception and waiting area | Public, semi-controlled area | Reception barrier; visitor sign-in; escort beyond reception; CCTV | Low (R-0063) | 2026-02-01 | Facilities Manager | One monitor visible from visitor seating | Screen repositioned (Facilities Manager, done 2026-02-02) | 2026-08-01 |
| [EXAMPLE] LOC-04 | Co-location data centre, Cage 4 (third-party facility; hosts cardholder data environment systems) | Shared secure facility, dedicated cage | Biometric and badge access to the cage; provider CCTV; cage lock; separate the organization access list; provider holds ISO/IEC 27001 certificate | High (R-0018) | 2025-11-15 | Facilities Manager and ISMS Manager (site visit) | Provider reduced CCTV retention to 60 days, below the 3 months of PCI DSS 9.2.1.1 | Contract change requested to restore at least 3 months; interim local access logging (ISMS Manager, due 2026-02-15) | 2026-11-15 |
| [EXAMPLE] LOC-05 | Regional branch office | Inner perimeter, office area | Keyed entry; alarm system; CCTV at the entrance; locked network cabinet, no server room | Medium (R-0064) | 2026-01-10 | Facilities Manager (remote review with photo evidence from the local contact) | Network cabinet key kept in an unlocked drawer | Key moved to a locked safe; cabinet upgrade requested for Q3 2026 (Facilities Manager, due 2026-09-30) | 2026-07-10 |

### Perimeter Control Standards

| Control Type | Requirement | Applicable Areas | Minimum Standard |
|---|---|---|---|
| Electronic access control | Mandatory for areas with information systems or Confidential or Restricted information | Server rooms, data centres, secure storage | Badge and PIN, or badge and biometric. No single factor for secure areas. |
| Physical locks | Mandatory at all premises | All sites | High-security cylinder locks or equivalent. Rekey after a key loss or a change of key holder. |
| CCTV | Coverage of all entrances, exits, and sensitive areas | All sites with permanent staff; all server rooms and data centres | Recording with the retention in [Physical Monitoring System Logs](physical-monitoring-system-logs.md) |
| Intruder alarm | Mandatory for areas with Confidential or Restricted information outside staffed hours | Server rooms, data centres, storage areas | Monitored alarm, EN 50131 Grade 3 or equivalent; tested monthly |
| Visitor management | Mandatory at all staffed sites | All offices | As given in [Visitor Logs](visitor-logs.md) |
| Environmental monitoring | Mandatory in server rooms and data centres | Server rooms, data centres, media storage | Temperature, humidity, flood, and fire or smoke detection, with alerts to the on-call team |
| Security lighting | Mandatory at external perimeters and car parks | All sites | Motion-activated; tested each quarter |

### Inspection Frequency and Checklist

Inspect High and Critical risk locations every 3 months. Inspect other locations every 6 months. Inspect a third-party facility at least every 12 months, and use the provider's assurance reports between visits. Inspect again after a material change or a physical security incident.

| Inspection Item | Result |
|---|---|
| All CCTV cameras work and record | Y / N / Partial |
| Access control system works; no door is held open or bypassed | Y / N |
| Intruder alarm tested and working | Y / N |
| Access log reviewed; no anomalous entries since the last inspection | Y / N; anomalies: |
| Environmental monitoring alerts work | Y / N |
| Visitor log complete; all badges accounted for | Y / N; discrepancies: |
| No sensitive information visible | Y / N |
| Locks in good condition; no sign of tampering | Y / N |
| Security lighting works at all external points | Y / N |
| Previous remediation actions completed | Y / N / Partial |

### Completion Instructions

- **Location ID**: Format `LOC-[SEQ]`. Register a new location before it becomes operational.
- **Findings**: Record all findings. Track minor findings even when they are not escalated.
- **Remediation Actions**: Give each finding an Action Owner and a due date. The Facilities Manager reports overdue actions to the CISO each month.
- **Update frequency**: Update the register within 10 business days of each inspection, and at once after a significant physical security incident.

### Retention and Protection

Store this register, the inspection checklists, photographs, and third-party visit reports in the approved ISMS repository. Give access only to the Facilities Manager, the ISMS Manager, the CISO, and auditors on request. Retain them according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). Apply legal holds before disposal.

### Corrections

Do not overwrite an entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the Facilities Manager.

### Exceptions

A perimeter gap that cannot be closed by its due date needs a documented exception with compensating measures, an owner, and a remediation date. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
