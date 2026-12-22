# Information Security Awareness, Training and Education Participation Records

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-4F4487DC

This record holds, for each person, the completion of information security awareness, training, and education activities and the policy acknowledgements.

## Framework mapping

- ISO 27002: 6.3, 5.33
- CIS Controls v8: 14.7
- NIST CSF: PR.AT-01, GV.RR-04
- SOC 2: CC1.4, CC2.2

## Template

### Purpose

This record holds, for each person, the completion of information security awareness, training, and education activities and the policy acknowledgements. It shows who has outstanding mandatory training or acknowledgements. The [Awareness Management Policy](awareness-management-policy.md) sets the requirements. [Information Security Training Control](information-security-training-control.md) sets the deadlines and thresholds. This record is evidence for [Evidence of Competence](evidence-of-competence.md). It supports ISO/IEC 27001:2022 clause 7.3 and ISO/IEC 27002:2022 6.3.

### Scope

All persons who do work under the control of the organization: full-time and part-time employees, temporary staff, and contractors. It also covers supplier personnel with access to the systems or information of the organization, as their agreements require.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) and the Data Protection Officer (DPO) are the canonical role abbreviations in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| ISMS Manager | Record Owner. Tracks completion and acknowledgements, escalates overdue items, and authorises corrections. |
| HR Manager | Supplies the joiner, mover, and leaver events that assign the training. |
| Line Manager | Makes sure that their personnel complete the training and give the acknowledgements on time. |
| CISO | Approves this record template and template changes. Receives escalations. |

### Training Participation Register

The rows below are examples. They are not company facts.

| Person ID | Name | Role / Department | Line Manager | Course or Activity | Trigger | Assigned | Due | Completed | Result | Evidence | Certificate Expiry | Next Due |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] EMP-0101 | J. Smith | IT | {Name} | Information Security Fundamentals | Annual | 2026-01-12 | 2026-02-11 | 2026-02-10 | Passed (92%) | LMS certificate | N/A | 2027-02-10 |
| [EXAMPLE] EMP-0101 | J. Smith | IT | {Name} | Phishing Recognition (e-learning) | Annual | 2026-01-12 | 2026-02-11 | 2026-02-15 | Passed (88%), 4 days late | LMS certificate | N/A | 2027-02-15 |
| [EXAMPLE] TMP-0007 | K. Brown | Sales (temporary staff) | {Name} | Information Security Fundamentals | Hire | 2026-02-02 | 2026-03-04 | 2026-02-12 | Passed (85%) | LMS certificate | N/A | 2027-02-12 |
| [EXAMPLE] EMP-0103 | L. Davis | IT administration | {Name} | Privileged User: Advanced Obligations | Role change to privileged access | 2026-02-20 | Before privileged access | 2026-03-01 | Attended (in person) | Attendance confirmation | N/A | 2027-03-01 |
| [EXAMPLE] EXT-0021 | M. Jones ({Supplier}) | Contractor, IT support | {Name} | Information Security Fundamentals | Engagement start | 2026-03-02 | Before access | Pending | N/A | N/A | N/A | Access not granted until completed |

### Policy Acknowledgement Register

| Person ID | Name | Policy | Version | Trigger | Acknowledged | Method and Evidence | Next Due |
|---|---|---|---|---|---|---|---|
| [EXAMPLE] EMP-0101 | J. Smith | [Information Security Policy](information-security-policy.md) | {Version} | Annual | 2026-02-10 | LMS acknowledgement record | 2027-02-10 |
| [EXAMPLE] TMP-0007 | K. Brown | [Information Security Policy](information-security-policy.md) | {Version} | Hire | 2026-02-12 | LMS acknowledgement record | 2027-02-12 |
| [EXAMPLE] TMP-0007 | K. Brown | [IT Security Policy](it-security-policy.md) | {Version} | Hire | 2026-02-12 | LMS acknowledgement record | 2027-02-12 |

### Completion Instructions

| Column | How to Complete |
|---|---|
| Person ID | Unique identifier. Prefix: EMP (employee), TMP (temporary staff), EXT (contractor or supplier personnel). |
| Name | Full name. For contractors and supplier personnel, add the company name. |
| Line Manager | The direct manager who follows up overdue items. For supplier personnel, the contact who manages the agreement. |
| Course or Activity | The training module, campaign, or education activity. |
| Trigger | Hire, engagement start, annual, role change, policy change, or retraining after a result below the threshold. |
| Assigned / Due | The assignment date and the due date. The deadlines are in [Information Security Training Control](information-security-training-control.md). |
| Completed | The completion date. Write "Pending" until the person completes it. |
| Result | Assessment result as a percentage, or "Attended" for in-person sessions. |
| Evidence | The certificate, attendance confirmation, or LMS record. For an external certification, add the issuing body. |
| Certificate Expiry / Next Due | The expiry of a certificate where applicable, and the date by which the training must be repeated. |
| Policy, Version, Acknowledged | One row for each person, policy, and version. The date on which the person confirmed that they read and understood that version. |

**Rules:**

- A person completes the awareness training by the deadline in [Information Security Training Control](information-security-training-control.md), and again at least every 12 months.
- A person gives the policy acknowledgement on issue of a new or changed policy, within 30 days of hire, and at least every 12 months, as given in [Information Security Policy Control](information-security-policy-control.md).
- A person completes the role content before a change to a higher-risk role takes effect. A person completes the training before privileged access is granted.
- A result below the threshold in [Information Security Training Control](information-security-training-control.md) leads to retraining. Record the retraining as a new row.

**Update frequency:** Update from LMS exports at least weekly. Add in-person or externally delivered training within 5 working days. The LMS sends reminders to the person and the Line Manager 30, 14, and 7 days before the due date. Escalate an item that is overdue to the Line Manager. Escalate an item that is overdue by more than 30 days to the CISO and the HR Manager.

### Retention and Protection

This record contains personal data. Store it in the LMS with a copy in the approved ISMS repository. Give access only to the ISMS Manager, the CISO, the HR Manager, the Line Manager of the person, and auditors on request. Do not record more personal data than this record needs.

Keep the training and acknowledgement evidence of a person for the duration of employment or engagement plus 3 years. For a certification, keep the evidence for the current certification cycle when that period is longer. This is the same period as in [Evidence of Competence](evidence-of-competence.md). Legal Counsel and the DPO confirm that this period agrees with applicable legal obligations. Dispose of the records as the [Documents and Records Policy](documents-and-records-policy.md) requires. Apply legal holds before disposal.

### Corrections

Do not overwrite a completion or acknowledgement entry without a trace. Record the prior value, the corrected value, the reason, the actor, the date, and the approval of the ISMS Manager.

### Exceptions

A documented leave-related delay or an onboarding period within the deadline is a time-bound exception. Record it with the reason and the new due date. No exception permits privileged access before the awareness training is complete. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept any other residual risk.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
