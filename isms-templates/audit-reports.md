# Audit Reports

- Type: record
- Requirement: required
- PDCA phase: check
- Artefact ID: ART-5345E035

This record holds the internal ISMS audit reports of the organization and the register of those reports.

## Framework mapping

- ISO 27001: 9.2.1, 9.2.2, 7.5, 9.3.2, 10.2
- NIS2: Article 21(4)
- NIST RMF: Assess
- SOC 2: CC1.2, CC4.1, CC4.2

## Template

### Purpose

This record holds the internal ISMS audit reports of the organization and the register of those reports. Each report is the output of [Internal Audit Procedure](internal-audit-procedure.md). It is the evidence of the audit results that ISO/IEC 27001:2022 clause 9.2.2 requires.

The report is an input to management review (clause 9.3.2). The report starts corrective action for each nonconformity (clause 10.2).

### Scope

This record covers all internal ISMS audits in the scope of the ISMS of the organization. Each report records one audit from [Audit Programme](audit-programme.md).

This record also covers the internal audits of the business continuity management system (BCMS) in [Audit Programme](audit-programme.md). For a BCMS audit, a requirement in the finding classes can be a requirement of ISO 22301:2019.

### Ownership and Responsibilities

The Internal ISMS Auditor prepares and issues each report. The Chief Information Security Officer (CISO) is accountable for the issue of each report. The CISO approves this record template.

The Internal ISMS Auditor shall not audit their own work. [Internal Audit Procedure](internal-audit-procedure.md) sets the other independence rules.

The auditee is the Process Owner of the audited activity. The Process Owner routes the findings into [Corrective Action Procedure](corrective-action-procedure.md). Action Owners do the corrective actions.

The ISMS Manager presents the audit results at management review. [Management Review Procedure](management-review-procedure.md) defines the review.

### Finding Classes

The Internal ISMS Auditor shall put each result into one of these four classes. The classes are the classes in step 4.1 of [Internal Audit Procedure](internal-audit-procedure.md).

| Class | Use |
|---|---|
| Major nonconformity | A requirement of ISO/IEC 27001 or of the organization is not met, and the failure affects the ability of the ISMS to achieve its intended results. |
| Minor nonconformity | A requirement is not met in a single or limited case. The ISMS can still achieve its intended results. |
| Observation | No requirement is broken now. The condition can become a nonconformity if no person acts. |
| Opportunity for Improvement | No requirement is broken. A change can make the ISMS more effective. |

For a BCMS audit, the finding classes, the report rules, and the conclusion apply to the BCMS: read "the ISMS" as "the BCMS" and "ISO/IEC 27001" as "ISO 22301:2019".

The response time for each finding is the time in [Corrective Action Procedure](corrective-action-procedure.md). This record does not set that time.

### Report Rules

1. The Internal ISMS Auditor shall issue the report within 10 business days of fieldwork close.
2. The report shall state the scope, the audit criteria, the findings by class, an overall conformity conclusion, and an evidence-based conclusion on whether the ISMS is effectively implemented and maintained in the audited area.
3. For each finding, the report shall state the criterion and the supporting evidence.
4. The Internal ISMS Auditor shall send the report to the Process Owner, the ISMS Manager, the CISO, and Top Management.
5. The Process Owner shall route each finding of the four classes into [Corrective Action Procedure](corrective-action-procedure.md) within 5 business days of report issue.
6. When the audit finds no nonconformity, the report shall record the statement "No nonconformity found". That audit does not add a row to [Nature of Nonconformities and any Subsequent Actions Taken](nature-of-nonconformities-and-any-subsequent-actions-taken.md).

### Audit Report Template

#### Internal ISMS Audit Report

**Audit ID:** AUD-{YYYY}-{NNN}
**Audit Programme entry:** {Audit area and planned month from [Audit Programme](audit-programme.md)}
**Audit area:** {Audit area}
**Fieldwork dates:** {YYYY-MM-DD} to {YYYY-MM-DD}
**Fieldwork close:** {YYYY-MM-DD}
**Report issue date:** {YYYY-MM-DD, not later than 10 business days after fieldwork close}
**Audit criteria:** {ISO/IEC 27001:2022 clauses; applicable controls in [Statement of Applicability (SoA)](statement-of-applicability-soa.md); documents of the organization. For a BCMS audit: ISO 22301:2019 clauses and the BCMS documents of the organization}
**Internal ISMS Auditor:** {Name}
**Other auditors:** {Names or "None"}
**Independence confirmation:** {Reference to the recorded confirmation}
**Process Owner (auditee):** {Name and process}

#### Summary

{Two to four sentences. State the overall result in the audited area. State the number of findings in each class. If there is no nonconformity, write "No nonconformity found".}

#### Scope and Criteria

| Element | Description |
|---|---|
| In scope | {Processes, systems, locations, and functions that the audit examined} |
| Excluded | {Items that the audit did not examine, and the reason} |
| Audit criteria | {Clauses, controls, and documents that the audit used} |
| Assessment period | {From YYYY-MM-DD to YYYY-MM-DD} |

#### Method

- Inspection of records, policies, and procedures
- Interviews with the Process Owner and staff
- Observation of the activity
- Re-performance of a control, where applicable
- Sampling: {Population, sample size, and selection method}

#### Findings

The rows below are placeholders. They do not record a completed audit.

| Ref | Class | Criterion (clause or Annex A control) | Finding | Evidence | Corrective Action Procedure reference |
|---|---|---|---|---|---|
| F-{NNN} | Major nonconformity | {Clause or control} | {Statement of the requirement that is not met} | {Source of the evidence} | {Reference} |
| F-{NNN} | Minor nonconformity | {Clause or control} | {Statement of the requirement that is not met} | {Source of the evidence} | {Reference} |
| F-{NNN} | Observation | {Clause or control} | {Statement of the condition} | {Source of the evidence} | {Reference} |
| F-{NNN} | Opportunity for Improvement | {Clause or control} | {Statement of the possible improvement} | {Source of the evidence} | {Reference} |

#### Conclusion

{The ISMS conforms / partially conforms / does not conform to the audit criteria in the audited area.} {The ISMS is / is partially / is not effectively implemented and maintained in the audited area. State the evidence that supports this conclusion.} The Process Owner routes each finding into [Corrective Action Procedure](corrective-action-procedure.md). The Internal ISMS Auditor verifies that each completed action is effective. A finding stays open until that verification is complete.

#### Distribution

| Recipient | Purpose | Date sent |
|---|---|---|
| Process Owner (auditee) | Action on findings | {YYYY-MM-DD} |
| ISMS Manager | Report recipient | {YYYY-MM-DD} |
| CISO | Report recipient | {YYYY-MM-DD} |
| Top Management | Report recipient | {YYYY-MM-DD} |

### Audit Register

The ISMS Manager updates the register after each report is issued. The row below is a placeholder. It does not record a completed audit.

| Audit ID | Audit area | Fieldwork close | Report issue date | Internal ISMS Auditor | Findings (Major / Minor / Observation / Opportunity for Improvement) | Status | Report reference |
|---|---|---|---|---|---|---|---|
| AUD-{YYYY}-{NNN} | {Audit area} | {YYYY-MM-DD} | {YYYY-MM-DD} | {Name} | {n} / {n} / {n} / {n} | {Open / Closed} | {Reference} |

### Completion Instructions

Complete all applicable fields. Write `N/A` and a reason when a field does not apply. Identify the person who prepares the report and the person who reviews it. Record the approval where it is necessary.

### Retention and Protection

Keep each completed report as controlled documented information (clause 7.5). Store it in the approved ISMS repository. Give access that agrees with its classification. Keep it as [Documents and Records Policy](documents-and-records-policy.md) specifies.

### Exceptions

A deviation from this template needs approval from the ISMS Manager. An example is a short report for an audit that finds no nonconformity. Each report shall be kept as documented information, also when it uses a different format.

### Review

The ISMS Manager is the Record Owner of this register.
The ISMS Manager shall review this template and the register annually. The review shall ask whether this record is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle. This rule applies also when no nonconformity exists.

**Review owner:** ISMS Manager
**Review frequency:** Annual; register updated after each report is issued

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
