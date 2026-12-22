# Working in Secure Areas Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-36EA3386

This procedure implements Physical Security Policy for the organization.

## Framework mapping

- ISO 27002: 7.6, 7.2, 7.7, 7.1
- SOC 2: CC6.4

## Template

### Purpose

This procedure implements [Physical Security Policy](physical-security-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Record approved purpose, identity, expiry, and entry evidence for 100% of secure-area access.
- Escort 100% of visitors in all secure zones throughout each visit.
- Review 100% of active permissions quarterly and remove unjustified rights immediately.
- Report 100% of suspected unauthorised entry immediately.

The Facilities Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers employees, contractors, maintainers, and visitors in secure areas at all in-scope sites.
Physical zones are separate from information classification and contextual risk levels.

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The Facilities Manager is the Process Owner and the Document Owner of this procedure. The COO approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. Named substitutes need documented authority before they act.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Define zones and protection | Facilities Manager | Facilities Manager | ISMS Manager; System Owner | Affected personnel |
| Approve area access | Facilities Manager | Facilities Manager | System Owner; ISMS Manager | IT Operations Manager |
| Escort and record visitors | Named employee escort | Facilities Manager | Visit sponsor | ISMS Manager |
| Review rights and revoke access | Facilities Manager | Facilities Manager | HR Manager; System Owner | ISMS Manager |
| Coordinate security response | Incident Manager | CISO | Facilities Manager; SOC Lead | HR Manager |

### Prerequisites & Inputs

- The requirements in [Physical Security Policy](physical-security-policy.md).
- The approved site boundary, safety rules, emergency exits, and area map.
- Identity and entitlement evidence from [Access Rights Records](access-rights-records.md).
- Approved work orders and visitor purpose, sponsor, identity, and scheduled end.
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Define Zones and Prepare Access

1. The Facilities Manager shall maintain a site map with boundaries, access owners, alarms, doors, and emergency routes.
2. Use Zone 1 for restricted equipment areas, Zone 2 for controlled support rooms, and Zone 3 for monitored operations areas.
3. Zone numbers do not express information classification or residual risk acceptance authority.
4. Define protection from the site risk assessment. Use individual card plus PIN for Zone 1 and individual card access for Zone 2.
5. Keep secure-area doors locked against unauthorised entry. Do not obstruct emergency exits or lawful evacuation.
6. The Facilities Manager shall assess access requests within 2 business days and approve purpose, zone, identity, and expiry before activation.
7. Obtain the System Owner's concurrence for Zone 1. The requester shall not approve their own access.
8. Issue temporary access for at most 30 days. Configure automatic expiry or assign a named revocation action.
9. Revoke rights on departure or role change through [Termination or Change of Employment Procedure](termination-or-change-of-employment-procedure.md) without waiting for a quarterly review.

#### Control Visitors and Work

1. Verify visitor identity and purpose before entry. Record name, organisation, escort, area, entry time, and exit time.
2. Visitors in all secure zones shall remain with a named employee escort throughout the visit.
3. An access waiver does not permit unescorted visitors in any secure zone. Independently authorised personnel follow staff controls.
4. Collect visitor badges and close the visit record on departure. Check people and tools against the work order.
5. Keep personal cameras, recording devices, food, beverages, and unapproved media outside Zone 1 and Zone 2.
6. The Facilities Manager shall approve necessary work devices and tools before entry, with purpose and removal checks.
7. Do not search people or property without lawful authority. Seek Legal Counsel advice on proposed search arrangements.
8. Lock unattended screens. Secure documents and clear sensitive whiteboards before leaving, under [Clear Desk and Screen Compliance Check](clear-desk-and-screen-compliance-check.md).
9. Close and latch doors after entry. Never defeat an interlock or admit an unverified follower.
10. Report tailgating, lost badges, door propping, and suspicious entry immediately through [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).
11. Do not confront a person where that would endanger safety. Notify the Facilities Manager and follow site emergency instructions.

#### Protect Lone Workers

1. Avoid lone work in Zone 1 outside the site's documented staffed hours.
2. The Facilities Manager shall assess safety and authorise any necessary lone work before entry, with the IT Operations Manager consulted.
3. Prohibit lone work where law, electrical safety, fire, or site rules require another person. Risk acceptance cannot override safety law.
4. Assign a named monitor, communication channel, task scope, entry time, and expected exit time.
5. The worker shall check in before entry, every 30 minutes, and on departure.
6. The monitor shall start the agreed welfare and security response immediately when a check-in is missed.
7. If the monitor or communications are unavailable, stop lone work and leave safely.

#### Review Access and Privacy

1. The Facilities Manager shall reconcile 100% of active secure-area permissions with current role need at least quarterly.
2. Revoke unjustified or expired access immediately. Investigate leaver access as a security event.
3. Record population, decisions, revocation times, reviewer, and exceptions in [Access Rights Records](access-rights-records.md).
4. Restrict visitor and entry logs by purpose and lawful retention under [Documents and Records Policy](documents-and-records-policy.md). Do not copy identity documents by default.
5. Assess CCTV necessity, transparency, staff participation, and access restrictions with Legal Counsel and DPO advice before operation.
6. Use [Physical Entry Security Control](physical-entry-security-control.md) evidence for access operation. Do not treat surveillance as authority for unrestricted staff monitoring.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
Operational authorisation does not replace residual risk acceptance.
Acceptance does not waive law or extend statutory deadlines.
Apply Low 1–4, Medium 5–9, High 10–16, and Critical 17–25 to contextual risk scores.
Low needs the Risk Owner, for at most 24 months. Medium needs the Risk Owner and Business Function Head, for at most 12 months.
High needs the Risk Owner, CISO, and Accountable Executive, for at most 6 months.
Critical is normally not accepted. Exceptional acceptance needs Top Management and the Risk Owner, for at most 90 days.
Record Critical acceptance in ISMS Steering Committee minutes. Apply the consultation and notification duties in [Risk Acceptance Criteria](risk-acceptance-criteria.md).
Record the affected scope, safeguards, treatment, signatures, expiry, and review date. Acceptance expires without automatic extension.
Report suspected compromise immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The Facilities Manager checks the objective targets monthly using the output records. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and test results of [Physical Entry Security Control](physical-entry-security-control.md). Its control measures remain authoritative.
The Facilities Manager owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The Facilities Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The COO approves changes. Company targets do not override shorter applicable duties.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Zone map, access approvals, expiry, reviews, and actual revocations | [Access Rights Records](access-rights-records.md) and controlled site map | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Visitor entry, exit, escort, and work-device checks | Controlled visitor and maintenance visit records | Per the justified purpose-based schedule under [Documents and Records Policy](documents-and-records-policy.md) |
| Lone-work assessment, approval, check-ins, and response | Controlled site work record | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Security events and required action | [Information Security Incident Reports](information-security-incident-reports.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.
Use purpose-based retention for personal data. Review deletion dates; a security purpose does not justify indefinite storage.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
