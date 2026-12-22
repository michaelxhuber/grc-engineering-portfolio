# Communication Plan

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-A095C8DD

This record is the approved communication matrix for the organization's ISMS.

## Framework mapping

- ISO 27001: 7.4
- ISO 27002: 5.5, 5.26, 6.8
- NIS2: Article 23
- NIST CSF: GV.RR-02, RS.CO
- SOC 2: CC2.2, CC2.3, CC7.4

## Template

### Purpose

This record is the approved communication matrix for the organization's ISMS. It assigns each planned communication a content owner, audience, trigger or deadline, designated sender, approver, fallback route, substitute authority, and evidence requirement. The [Communication Procedure and Plan](communication-procedure-and-plan.md) governs operation and testing.

Boundary: this record holds the ISMS communication rows, including the customer assurance rows COM-13 to COM-15. The matrix in [Communication Procedure and Plan](communication-procedure-and-plan.md) holds the business continuity management system (BCMS) rows, and the Business Continuity Manager owns it. COM-05 to COM-08, COM-11, and COM-12 are in both matrices, with the same sender and approver.

### Scope

All ISMS-related communications at the organization: internal staff and management, statutory notifications, security incidents, and external stakeholders.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) is accountable for ISMS communications. The Data Protection Officer (DPO) advises independently on personal data obligations.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain and update this record | ISMS Manager | CISO | Business Continuity Manager; Legal Counsel; DPO | Top Management |
| Assess and send statutory notifications | Incident Manager | CISO | Legal Counsel; DPO | Top Management |
| Prepare and approve public crisis statements | Commercial Director | CEO | Legal Counsel; CISO; DPO | Business Continuity Manager |

Record Owner: ISMS Manager. Approver: CISO.

Statutory notifications do not wait for public crisis statement approval, complete investigation, or BCP activation. The DPO advises independently on personal data breach duties; the designated sender of statutory notifications is the Incident Manager or an authorised delegate; CISO accountability for statutory notifications is unchanged. Legal Counsel confirms notification duty. Named substitutes must have documented authority before any incident.

### Communication Matrix

> **[EXAMPLE ROWS]** All rows below are illustrative. Validate senders, approvers, deadlines, and channels against the approved scope, applicable law, and active incident procedures before use.

| ID | Communication | Audience | Trigger / deadline | Sender | Approver | Fallback and substitute | Acknowledgement | Evidence artefact |
|---|---|---|---|---|---|---|---|---|
| COM-01 | ISMS policy update | All personnel | On issue or material change | ISMS Manager | CISO | Pre-positioned intranet notice; line-manager briefing; substitute briefed before absence | Per [Information Security Policy Control](information-security-policy-control.md) | Distribution log in controlled repository |
| COM-02 | ISMS performance report and management review | ISMS Steering Committee | Per [Management Review Procedure](management-review-procedure.md) schedule | CISO (the ISMS Manager prepares the report) | CISO approves the report before distribution, per [Management Reports](management-reports.md); no separate dispatch approval | Written summary to CEO and CFO; substitute briefed | Minutes signed by chair | [Results of Management Reviews](results-of-management-reviews.md) |
| COM-03 | Internal incident escalation — P1 | Incident Manager (SOC Lead escalation leg); CISO (Incident Manager immediate notification leg); Top Management (Incident Manager notification leg) | SOC Lead activates Incident Manager immediately on P1; Incident Manager notifies CISO immediately; Incident Manager notifies Top Management within 1 hour of P1; per [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) severity table | SOC Lead (Incident Manager activation leg); Incident Manager (CISO and Top Management notification leg) | Mandatory escalation — no pre-dispatch approval gate; CISO approves the procedure, not individual dispatches | Telephone; on-call contact; named substitute per [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) | CISO acknowledgement recorded | [Information Security Incident Reports](information-security-incident-reports.md) |
| COM-04 | Internal incident escalation — P2 | Incident Manager (SOC Lead escalation leg); CISO (Incident Manager notification leg) | SOC Lead to Incident Manager within 1 hour of P2; Incident Manager to CISO within 2 hours of P2; per [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) severity table | SOC Lead (Incident Manager activation leg); Incident Manager (CISO notification leg) | Mandatory escalation — no pre-dispatch approval gate; procedure approved by CISO separately | As COM-03 | Acknowledgement recorded | [Information Security Incident Reports](information-security-incident-reports.md) |
| COM-05 | GDPR personal data breach — supervisory authority | Supervisory authority | Phase-specific deadlines, awareness trigger, GDPR risk threshold, and no-wait-for-public-statement rule per GDPR notification phase in [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) §Assess Legal Duties and Communicate; duty decision, applicability, and each computed deadline recorded there | Incident Manager | CISO | Authority-approved fallback; substitute with documented authority pre-assigned | Submission receipt and reference number | Restricted notification evidence; retention per applicable law |
| COM-06 | GDPR personal data breach — individual notification | Affected data subjects | Phase-specific deadline, likely-high-risk threshold, and applicable Article 34 exceptions per GDPR individual notification phase in [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) §Assess Legal Duties and Communicate; computed deadline recorded against awareness timestamp | Incident Manager | CISO | Postal or approved alternative; substitute pre-assigned | Delivery evidence or attempted-delivery record | Restricted notification evidence |
| COM-07 | NIS2 early warning — phase 1 (where applicable) | Competent authority / CSIRT | Phase 1 (early warning) deadline, significant-incident threshold, and required suspected-cause and cross-border content per NIS2 early warning phase in [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) §Assess Legal Duties and Communicate; no-wait-for-public-statement rule applies; trust-service provider incident notification deadline is in COM-08, not this phase | Incident Manager | CISO | Official authority channel; substitute pre-assigned | Submission confirmation | Restricted NIS2 notification evidence |
| COM-08 | NIS2 incident notification and final report — phases 2–3 (where applicable) | Competent authority / CSIRT | Phases 2–3 deadlines — including trust-service incident notification deadline — intermediate report (on CSIRT/authority request), and final report timing per NIS2 notification table in [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) §Assess Legal Duties and Communicate; each computed deadline recorded against original awareness timestamp | Incident Manager | CISO | As COM-07 | Submission confirmation | Restricted NIS2 notification evidence |
| COM-09 | Security awareness campaign | All personnel | Per programme schedule | ISMS Manager | CISO | Fallback channel tested quarterly; substitute briefed | Training completion recorded in LMS | [Information Security Awareness, Training and Education Participation Records](information-security-awareness-training-and-education-participation-records.md) |
| COM-10 | Internal audit results | Process Owner; ISMS Manager; CISO; Top Management | Within 10 business days of fieldwork close per [Internal Audit Procedure](internal-audit-procedure.md) | Internal ISMS Auditor | Mandatory dispatch — no pre-dispatch approval gate; CISO approves the record template and procedure, not individual auditor-issued reports | Written report; auditor independence preserved | Debrief attendance or acknowledgement | [Audit Reports](audit-reports.md) |
| COM-11 | Public crisis statement | Media; public | When authorised by CEO; when facts materially change | Commercial Director | CEO | Verified media contact; named substitute pre-approved by CEO | None — public release | Approved statement version and release record |
| COM-12 | BCP activation and urgent instructions | Response personnel; affected staff | Within 60 minutes of BCP activation | Business Continuity Manager | COO | Emergency notification system; telephone cascade; substitute pre-briefed | Acknowledgement within 15 minutes; fallback on no response | [Warning and Communication Procedures](warning-and-communication-procedures.md) evidence log |
| COM-13 | Customer trust page: system boundaries, principal service commitments, and customer responsibilities in summary | Customers, prospects, and the public | At least every 12 months; within 10 business days of a change to a commitment, a boundary, or a customer responsibility | Commercial Director (the ISMS Manager prepares the page) | CISO | Public trust page; customer notice to the contract contact | None — public release | Each approved trust page version with its approval and publication date, per [Communication Procedure and Plan](communication-procedure-and-plan.md) §Give Customers Assurance Information |
| COM-14 | Detailed system description and assurance reports | Customers and prospects with a signed NDA | On request; after each new description or report | Customer Success Manager | CISO | Access-controlled customer portal; encrypted email to a verified contact | Release record: recipient, NDA reference, version, date, and channel | Release record and the [Non-disclosure Agreement (NDA)](non-disclosure-agreement-nda.md) register |
| COM-15 | Change to commitments, boundaries, or customer responsibilities | Affected customers | Before the change takes effect, and at least as early as the notice period in the customer agreement requires | Customer Success Manager | Commercial Director; the CISO approves the content | Notice to the contract contact; access-controlled customer portal | Delivery status recorded | Change notice with its delivery status, per [Communication Procedure and Plan](communication-procedure-and-plan.md) §Give Customers Assurance Information |

### Communication Log

| Log ID | COM ID | Notification phase | Legal trigger event | Applicability decision reference | Original escalation trigger timestamp | Awareness timestamp | Computed deadline | Approved version | Actual dispatch | Sender | Approver | Recipient group | Channel | Delivery confirmed | Response received | Corrections | Evidence reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | | |

### Completion Instructions

- Assign a stable COM-nn identifier to each planned communication.
- State explicit deadlines. Do not use "as required" where a legal or procedural deadline applies.
- Record the original trigger timestamp (receipt of report or detection alert, whichever is earlier) against each incident communication row; this timestamp is not altered on reclassification.
- Reclassification of an incident does not restart a response or notification clock already running; record the reclassification event separately.
- Statutory notification rows must name the applicable jurisdiction and legal basis. Legal Counsel confirms duty.
- Statutory notifications must not wait for public crisis statement approval, investigation completion, or BCP activation.
- Test primary and fallback emergency channels quarterly and record results per [Communication Procedure and Plan](communication-procedure-and-plan.md).
- Route media enquiries to the Commercial Director. This routing does not restrict lawful reporting to authorities.
- Review this record at least annually and after any material change to applicable law, ISMS structure, or incident response procedures.

### Retention, Protection, and Holds

| Artefact | Retention basis | Minimum period | Legal hold |
|---|---|---|---|
| Approved matrix (this record) and superseded versions | ISMS documented information; ISO 27001 7.5 | Per the approved purpose-based schedule in [Documents and Records Policy](documents-and-records-policy.md); holds suspend disposal | Hold on audit or dispute |
| Communication log | Operational accountability; incident audit trail | Per [Documents and Records Policy](documents-and-records-policy.md) purpose-based schedule | Hold on incident, legal, or authority enquiry |
| Statutory notification evidence (GDPR, NIS2, other) | Applicable law; accountability duty | Per each applicable jurisdiction — assess before disposal | Hold for duration of authority enquiry |
| ISMS Steering Committee minutes | Governance record; management review evidence | At least 6 years | Hold on audit or legal proceeding |
| Public crisis statement versions | Accountability and legal record | Per [Documents and Records Policy](documents-and-records-policy.md) | Hold on legal claim |

Access restricted to ISMS Manager, CISO, Business Continuity Manager, Legal Counsel, and Incident Manager.

### Corrections History

| Correction ID | Date | Field corrected | Prior value | Corrected value | Corrected by | Approved by |
|---|---|---|---|---|---|---|
| | | | | | | |

### Exceptions

Document deviations, missing evidence, and overdue reviews. Assign owner and target date. Escalate to ISMS Manager and CISO.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
