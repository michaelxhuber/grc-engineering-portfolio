# Internal Audit Procedure

- Type: procedure
- Requirement: required
- PDCA phase: check
- Artefact ID: ART-BF3411CE

This procedure defines how the organization plans, conducts, reports, and follows up internal audits of the Information Security Management System (ISMS).

## Framework mapping

- ISO 27001: 9.2, 9.2.1, 9.2.2
- NIS2: Article 21(2)(f)
- SOC 2: CC1.2, CC4.1, CC4.2

## Template

### Purpose

This procedure defines how the organization plans, conducts, reports, and follows up internal audits of the Information Security Management System (ISMS). It implements the assurance requirements of [Information Security Policy](information-security-policy.md). It gives the executable steps for the internal-audit cadence in [ISMS Review and Monitoring](isms-review-and-monitoring.md). It sets the independence rules and the evidence for each audit. The audits give Top Management, the Chief Information Security Officer (CISO), and the Gesellschafterversammlung objective assurance that the ISMS:

- Conforms to ISO/IEC 27001.
- Conforms to the requirements of the organization.
- Is effectively implemented and maintained.

### Objective

- Audit every ISMS scope area at least once in the approved audit cycle. [Audit Programme](audit-programme.md) records that cycle.
- Audit every area rated high-risk at least annually.
- Issue each audit report within 10 business days of fieldwork close.
- Route 100% of audit findings into [Corrective Action Procedure](corrective-action-procedure.md) within 5 business days of report issue.

**Measure of achievement.** This procedure meets its objective in a period when these three conditions are true:

- 100% of audits produce every applicable output in Outputs & Records. An audit that finds no nonconformity records the statement "No nonconformity found" in its [audit report](audit-reports.md). That audit does not add a row to [Nature of Nonconformities and any Subsequent Actions Taken](nature-of-nonconformities-and-any-subsequent-actions-taken.md).
- At least 95% of audits complete within the timescales in Procedure.
- No audit is missing its evidence.

The ISMS Manager records each shortfall as a deviation. The ISMS Manager raises a recurring shortfall as a nonconformity under [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers the entire ISMS. It covers the management-system requirements in ISO/IEC 27001 clauses 4 to 10. It covers the Annex A controls that the [Statement of Applicability (SoA)](statement-of-applicability-soa.md) declares applicable. It covers all in-scope functions, locations, and outsourced or cloud-delivered processes.

An audit of an externally provided process assesses the oversight of the provider by the organization. It does not assess the internal ISMS of the provider. Internal audits of the business continuity management system (BCMS) use the steps of this procedure, as the [Business Continuity Policy](business-continuity-policy.md) requires. For a BCMS audit, the audit criteria are ISO 22301:2019 and the BCMS documents of the organization. The [Audit Programme](audit-programme.md) states the BCMS audit scope.

### Roles & Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain the risk-based audit programme | ISMS Manager | CISO | Internal ISMS Auditor; Risk Owner; Process Owners | Top Management |
| Assign auditors and confirm independence | CISO | CISO | ISMS Manager | Internal ISMS Auditor |
| Plan and conduct each audit | Internal ISMS Auditor | CISO | Process Owner (auditee); ISMS Manager | Affected staff |
| Classify findings and issue the report | Internal ISMS Auditor | CISO | Process Owner (auditee) | ISMS Manager; Top Management |
| Initiate corrective action on findings | Process Owner (auditee) | ISMS Manager | Internal ISMS Auditor | Top Management |
| Verify finding closure | Internal ISMS Auditor | CISO | Process Owner (auditee) | ISMS Manager; Top Management |
| Send the annual ISMS oversight summary to the Gesellschafterversammlung | Internal ISMS Auditor | Internal ISMS Auditor | ISMS Manager | CISO; Top Management |
| Review the summary and record conclusions and instructions | Gesellschafterversammlung | Gesellschafterversammlung | Internal ISMS Auditor; Top Management | CISO |

[Roles and Responsibilities](roles-and-responsibilities.md) defines each role. The auditee is the Process Owner of the audited activity.

The Internal ISMS Auditor shall not audit their own work. The Internal ISMS Auditor shall not audit an area for which they hold operational responsibility. If the organization cannot get independence internally, the CISO shall engage an external auditor.

### Prerequisites & Inputs

- The current [Audit Programme](audit-programme.md) and prior [Audit Reports](audit-reports.md).
- The current risk assessment, the [Statement of Applicability (SoA)](statement-of-applicability-soa.md), and the [Information Security Objectives](information-security-objectives.md).
- Open nonconformities and actions from [Nature of Nonconformities and any Subsequent Actions Taken](nature-of-nonconformities-and-any-subsequent-actions-taken.md) and [Corrective Action Procedure](corrective-action-procedure.md).
- Access to the systems, records, and personnel in the audit scope.
- A trigger: the programme schedule, a significant change, or a request from Top Management.

### Procedure

#### Phase 1: Programme Planning
1.1 The ISMS Manager shall maintain a risk-based [Audit Programme](audit-programme.md). The programme sets the audit frequency by risk rating, control criticality, prior findings, and rate of change.

1.2 This procedure does not set the maximum audit cycle. [Audit Programme](audit-programme.md) records the approved cycle. This procedure and the Audit Programme shall use one cycle.

1.3 The programme shall schedule an audit of each area rated high-risk at least annually.

1.4 The ISMS Manager shall review the programme at least annually. The CISO shall approve the programme after each review. The ISMS Manager shall inform Top Management of the approved programme.

1.5 The CISO shall assign each audit to an Internal ISMS Auditor who is independent of the audited area. The CISO shall record the independence confirmation. The ISMS Manager runs the ISMS processes that the audits examine, so the ISMS Manager does not assign auditors or account for audit conduct (ISO/IEC 27001:2022 9.2.2).

#### Phase 2: Audit Planning
2.1 The Internal ISMS Auditor shall prepare an audit plan. The plan states the objectives, scope, audit criteria, method, and schedule.

2.2 The audit criteria are the relevant ISO/IEC 27001 clauses, the SoA controls, and the documents of the organization.

2.3 The Internal ISMS Auditor shall issue the plan to the auditee at least 5 business days before fieldwork.

#### Phase 3: Fieldwork
3.1 The Internal ISMS Auditor shall gather objective evidence by inspection of records, interview, observation, and re-performance.

3.2 The Internal ISMS Auditor shall use a defined sample when a population is large.

3.3 The Internal ISMS Auditor shall document the evidence against each audit criterion. The Internal ISMS Auditor shall record the source of each item of evidence, so that each conclusion is traceable.

#### Phase 4: Findings and Classification
4.1 The Internal ISMS Auditor shall put each result into one of four classes: Major nonconformity, Minor nonconformity, Observation, or Opportunity for Improvement.

4.2 For each result, the Internal ISMS Auditor shall record the criterion and the supporting evidence.

#### Phase 5: Reporting
5.1 The Internal ISMS Auditor shall issue an [audit report](audit-reports.md) within 10 business days of fieldwork close.

5.2 The report states the scope, the criteria, the findings by class, and an overall conformity conclusion.

5.3 The Internal ISMS Auditor shall send the report to the auditee Process Owner, the ISMS Manager, the CISO, and Top Management.

5.4 Once a year, the Internal ISMS Auditor shall send an ISMS oversight summary to the Gesellschafterversammlung. The deadline is 20 business days after the second planned management review meeting of the year. That meeting receives the audit results. An event-driven review does not start this deadline. The summary covers the 12 months before that meeting. It states:

- The audit programme coverage against plan.
- The findings of the year by class, and the findings that are still open.
- The corrective actions that are overdue.
- Each scope limitation, withheld evidence, or conflict of independence of the year.
- The management review output of the year, from [Management Review Procedure](management-review-procedure.md) step 4.6.

5.5 The Internal ISMS Auditor approves the summary and shall send the summary directly. The CISO and Top Management receive a copy. They do not change it. The Gesellschafterversammlung oversees internal control (SOC 2 CC1.2). At least one managing director (the CEO or the CFO) is a shareholder. This oversight is therefore not independent of management.

5.6 The Gesellschafterversammlung shall review the summary in its next meeting, at least once a year. The Internal ISMS Auditor presents the summary and answers questions. The Gesellschafterversammlung records its conclusions and each instruction to Top Management in its minutes.

5.7 Legal Counsel keeps the minutes of the Gesellschafterversammlung. Within 10 business days after the meeting, Legal Counsel shall give the Internal ISMS Auditor the minutes extract on the review. The Internal ISMS Auditor files the summary and the extract with the [Audit Reports](audit-reports.md).

5.8 Top Management shall report the status of each instruction in the next planned management review ([Management Review Procedure](management-review-procedure.md)).

#### Phase 6: Follow-up
6.1 The auditee Process Owner shall raise a corrective action for each nonconformity within 5 business days of report issue. The corrective action follows [Corrective Action Procedure](corrective-action-procedure.md).

6.2 The auditee Process Owner shall route each Observation and each Opportunity for Improvement into [Corrective Action Procedure](corrective-action-procedure.md) within 5 business days of report issue. The routing follows [Corrective Action Procedure](corrective-action-procedure.md).

6.3 The Internal ISMS Auditor shall verify that each completed action is effective. A finding stays open until this verification is complete.

6.4 The Internal ISMS Auditor shall record the verification in the audit trail.

#### Exceptions and Escalation
The Internal ISMS Auditor shall escalate a scope limitation, withheld evidence, or a conflict of independence to the CISO. The CISO shall escalate an unresolved matter to Top Management within 5 business days.

The organization shall not waive an audit. A deferral needs documented approval from the CISO. A deferred audit stays in the same calendar year. The ISMS Manager shall record the approval in the [Audit Programme](audit-programme.md).

#### Review
The ISMS Manager shall review this procedure annually. The ISMS Manager shall also review it after an audit-programme failure. A missed scheduled audit, a recurring undetected nonconformity, and an external-audit finding against the internal-audit process are audit-programme failures.

The review shall evaluate the effectiveness of this procedure with three measures:

- Programme coverage achieved against plan. The target is 100% in each audit cycle.
- On-time report rate. The target is at least 95%.
- Mean finding-closure lag.

The ISMS Manager shall measure these values in each audit cycle. The ISMS Manager shall report them into [Management Review Procedure](management-review-procedure.md).

Each review shall ask whether this procedure is still effective. Each review shall also ask whether this procedure can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle. This rule applies also when no nonconformity exists.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Approved audit schedule | [Audit Programme](audit-programme.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Audit findings and conclusions | [Audit Reports](audit-reports.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Nonconformities raised | [Nature of Nonconformities and any Subsequent Actions Taken](nature-of-nonconformities-and-any-subsequent-actions-taken.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Annual ISMS oversight summary and the minutes extract of its review | Filed with [Audit Reports](audit-reports.md) by the Internal ISMS Auditor | At least 6 years |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
