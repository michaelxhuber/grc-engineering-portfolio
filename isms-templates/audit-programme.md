# Audit Programme

- Type: record
- Requirement: required
- PDCA phase: check
- Artefact ID: ART-892FF615

This record is the internal ISMS audit programme for the organization.

## Framework mapping

- ISO 27001: 9.2.2, 9.3.2, 10.1, 10.2
- ISO 22301: 9.2.2
- NIS2: Article 21(1)
- NIST CSF: ID.IM-01
- NIST RMF: Assess
- SOC 2: CC1.2, CC4.1

## Template

### Purpose

This record is the internal ISMS audit programme for the organization. It implements ISO/IEC 27001:2022 clause 9.2.2. It sets a 3-year coverage cycle, the year 1 calendar, the auditor qualification and independence requirements, and the reporting obligations. [Internal Audit Procedure](internal-audit-procedure.md) defines the steps of each audit. The programme gives a systematic and objective evaluation of ISMS conformity and effectiveness. It also states the scope of the internal audits of the business continuity management system (BCMS) that the [Business Continuity Policy](business-continuity-policy.md) requires (ISO 22301:2019 9.2.2).

### Scope

The programme applies to all internal ISMS audits within the scope in [Scope of the ISMS](scope-of-the-isms.md). It also applies to the internal BCMS audits in [BCMS audits](#bcms-audits).

This programme sets a 3-year cycle. The organization shall conduct internal ISMS audits in each year of that cycle.

Each applicable Annex A control in [Statement of Applicability (SoA)](statement-of-applicability-soa.md) shall be audited at least once in each 3-year cycle.

An audit in one year does not audit every applicable control. Process importance and previous audit results can add an audit. An added audit shall not leave a control unaudited for more than 3 years.

The certification body shall recertify the ISMS in year 3 of the certification cycle. Recertification is separate from this internal audit programme. It does not replace an internal audit.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) is accountable for the audit programme.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintaining the audit programme | ISMS Manager | CISO | Internal ISMS Auditor | Top Management |
| Appointing auditors | CISO | CISO | ISMS Manager | Process Owners of the audited areas |
| Conducting audits | Internal ISMS Auditor | CISO | Process Owner; ISMS Manager | Top Management |
| Receiving and acting on findings | Process Owner | Top Management | CISO | ISMS Manager |
| Tracking corrective actions | ISMS Manager | CISO | Action Owners | Top Management |

The auditee is the Process Owner of the audited activity.

### Audit Objectives

The internal ISMS audit programme has these objectives:

1. **Conformity assessment:** Find out whether the ISMS meets the requirements of ISO/IEC 27001:2022 and the policies of the organization.
2. **Effectiveness assessment:** Find out whether the implemented controls reduce risk as intended.
3. **Progress tracking:** Verify the status of open actions from the Risk Treatment Plan and from prior audit findings.
4. **Improvement identification:** Identify weaknesses, gaps, and improvement opportunities in the ISMS.
5. **Management review input:** Give objective information to the ISO/IEC 27001 clause 9.3 management review.

### Auditor Independence and Qualification Requirements

#### Qualification

Each Internal ISMS Auditor shall meet these minimum requirements:

- Demonstrated knowledge of ISO/IEC 27001:2022 (training certificate or equivalent evidence)
- Knowledge of the processes and areas that the auditor audits
- Participation in a minimum of two audits each year to keep competence
- Knowledge of the audit method in ISO 19011

The Internal ISMS Auditor who leads an internal audit shall also have:

- ISO 27001 Lead Auditor certification (for example CQI/IRCA, BSI, or equivalent)
- At least three completed internal or external ISMS audits

The Internal ISMS Auditor who conducts a BCMS audit shall also have demonstrated knowledge of ISO 22301:2019 (training certificate or equivalent evidence).

#### Independence

- An auditor shall not audit their own work.
- An auditor shall not audit a process for which they are directly responsible.
- An auditor shall not come from the same department as the audited area.
- An auditor shall report a conflict of interest to the CISO. The CISO appoints a different auditor.
- An accredited certification body provides the external auditors for certification audits.

### Three-year coverage

| Year | Audit areas | Scope |
|---|---|---|
| Year 1 | Incident Management and Logging; Supplier Management and Cloud Security; Physical Security | A.5.5–A.5.7, A.5.19–A.5.28, A.6.8, A.7.1–A.7.14, A.8.15–A.8.16 |
| Year 2 | Access Control and IAM; Vulnerability, Configuration, and Network Security; Secure Development Lifecycle | A.5.15–A.5.18, A.8.1–A.8.9, A.8.17–A.8.23, A.8.25–A.8.34 |
| Year 3 | ISMS core and organisational controls; Asset Management and Information Transfer; People Controls and Security Awareness; Business Continuity and Backup; Cryptography, Privacy, and Data Protection | Cl. 4–10, A.5.1–A.5.4, A.5.8–A.5.14, A.5.29–A.5.37, A.6.1–A.6.7, A.8.10–A.8.14, A.8.24 |

The three-year programme names every applicable Annex A control in [Statement of Applicability (SoA)](statement-of-applicability-soa.md). Each of those controls is in one year of the cycle.

The year 3 core audit covers clauses 4–10. The auditor is an external auditor. That auditor is not the certification body that certifies the organization.

### BCMS audits

The [Business Continuity Policy](business-continuity-policy.md) requires internal BCMS audits in each year of this 3-year cycle. Each BCMS requirement shall be audited at least once in each cycle. The audits follow [Internal Audit Procedure](internal-audit-procedure.md).

| Year | BCMS audit area | ISO 22301:2019 scope |
|---|---|---|
| Year 1 | Business impact analysis, risk assessment, and business continuity strategies and solutions | 8.1, 8.2, 8.3 |
| Year 2 | Business continuity plans and procedures, the exercise programme, and the evaluation of business continuity documentation and capabilities | 8.4, 8.5, 8.6 |
| Year 3 | BCMS core: context, leadership, planning, support, performance evaluation, and improvement | Cl. 4–7, 9, 10 |

The year 3 business continuity controls in [Three-year coverage](#three-year-coverage) are ISO/IEC 27001 Annex A controls. The BCMS audits in this table are a separate scope.

### Year 1 calendar

| Month | Audit Area | Scope | Auditor | Status |
|---|---|---|---|---|
| March | Incident Management and Logging | A.5.5–A.5.7, A.5.24–A.5.28, A.6.8, A.8.15–A.8.16 | Internal ISMS Auditor | Open |
| May | Supplier Management and Cloud Security | A.5.19–A.5.23 | Internal ISMS Auditor | Open |
| June | Physical Security | A.7.1–A.7.14 | Internal ISMS Auditor | Open |
| September | BCMS: business impact analysis, risk assessment, and business continuity strategies and solutions | ISO 22301:2019 8.1–8.3 | Internal ISMS Auditor | Open |
| December | Open Action Follow-Up and Management Review Preparation | All open findings | ISMS Manager | Open |

The Year 1 calendar is the first year of the 3-year cycle. The September row is the year 1 BCMS audit in [BCMS audits](#bcms-audits).

### Audit Steps

[Internal Audit Procedure](internal-audit-procedure.md) defines the full steps. This section gives the steps that the calendar depends on.

#### Before the Audit

1. Send the audit plan to the Process Owner at least 5 business days before fieldwork.
2. Review prior audit reports and open findings.
3. Prepare checklists and interview questions from ISO/IEC 27001:2022, from ISO 22301:2019 for a BCMS audit, and from the internal policies.

#### During the Audit

1. Hold an opening meeting with the Process Owner.
2. Do document review, interviews, technical tests, and observations.
3. Classify each finding as a Major nonconformity, a Minor nonconformity, an Observation, or an Opportunity for Improvement, as given in step 4.1 of [Internal Audit Procedure](internal-audit-procedure.md).

#### After the Audit

1. Hold a closing meeting to present the findings.
2. Issue the audit report within 10 business days of fieldwork close.
3. Send the report to the Process Owner, the ISMS Manager, the CISO, and Top Management.
4. Route each finding into [Corrective Action Procedure](corrective-action-procedure.md), as given in Phase 6 of [Internal Audit Procedure](internal-audit-procedure.md).
5. Follow the time limits for corrective action in [Corrective Action Procedure](corrective-action-procedure.md). This programme does not set these time limits.

### Reporting Obligations

| Report Type | Recipients | Deadline | Format |
|---|---|---|---|
| Individual Audit Report | Process Owner, ISMS Manager, CISO, Top Management | 10 business days after fieldwork close | Written report with findings |
| Quarterly Summary | ISMS Steering Committee | End of quarter | Dashboard or summary |
| Annual Audit Report | Top Management, in the ISO/IEC 27001 clause 9.3 management review | Before the next management review meeting | Full report with trend analysis |
| Action Tracker | ISMS Manager | Ongoing | Digital tracking (ISMS tool or ITSM) |

The clause 9.3 management review takes place in 2 of the 4 quarterly ISMS Steering Committee meetings, and on significant change. [Management Review Procedure](management-review-procedure.md) defines the review. The December calendar row prepares the next management review meeting.

### Programme Review

1. The ISMS Manager shall review and update the audit programme each year before the calendar year starts.
2. The review shall ask whether the programme is still effective and whether it can be improved.
3. The ISMS Manager shall record at least one improvement judgement in each review cycle. This rule applies also when no nonconformity exists.
4. The CISO shall approve the programme after each review.
5. The ISMS Manager shall inform Top Management of the approved programme.

### Completion Instructions

Complete all applicable fields, use `N/A` with justification where a field does not apply, identify the preparer and reviewer, and record approval where required.

### Retention and Protection

Store the completed record in the approved ISMS repository with access appropriate to its classification. Retain it according to the organization's records retention requirements and applicable legal, regulatory, and contractual obligations.

### Exceptions

A deferral of a scheduled audit shall have written approval from the CISO with a documented justification. A deferred audit shall be rescheduled within the same calendar year. A deferral shall not move that audit into a later year of the cycle.

**Review owner:** ISMS Manager
**Review frequency:** Annual

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
