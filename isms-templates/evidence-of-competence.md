# Evidence of Competence

- Type: record
- Requirement: required
- PDCA phase: check
- Artefact ID: ART-66603865

This record is the documented information that ISO/IEC 27001:2022 7.2 d) requires as evidence of competence.

## Framework mapping

- ISO 27001: 7.2, 7.3
- ISO 27002: 6.3
- NIS2: Article 20(2), Article 21(2)(g)
- CIS Controls v8: 14
- NIST CSF: PR.AT-01, PR.AT-02
- SOC 2: CC1.4

## Template

### Purpose

This record is the documented information that ISO/IEC 27001:2022 7.2 d) requires as evidence of competence. It also holds the evidence that persons who work under the control of the organization are aware of the items in ISO/IEC 27001:2022 7.3. Internal and external auditors use this record as audit evidence.

The Chief Information Security Officer (CISO) is accountable for this record. The ISMS Manager is the Record Owner. The ISMS Manager prepares this record and the CISO approves it, as the rule for ISMS registers and records in [Roles and Responsibilities](roles-and-responsibilities.md) requires.

### Scope

This record applies to all persons who do work under the control of the organization that affects its information security performance. These persons include employees, contractors, and external parties in the [Scope of the ISMS](scope-of-the-isms.md).

This record also holds the competence records for business continuity roles that [Competence Management](competence-management.md) requires. The Business Continuity Manager defines the competence profiles for those roles.

[Information Security Education and Training Programme](information-security-education-and-training-programme.md) gives the training content, frequency, and providers for each role. [Information Security Awareness, Training and Education Participation Records](information-security-awareness-training-and-education-participation-records.md) holds the completion entries for each course. This record does not repeat them. It compares the evidence for each person with the competence profile of the role.

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Define the competence profile of each role | ISMS Manager | CISO | Line Managers; HR Manager; Business Continuity Manager for business continuity roles | Top Management |
| Maintain the competence records | ISMS Manager | CISO | HR Manager; Line Managers | None |
| Track time-limited certifications | ISMS Manager | CISO | Line Managers | HR Manager |
| Do the annual gap analysis | ISMS Manager | CISO | Line Managers | Top Management |
| Evaluate the effectiveness of actions | ISMS Manager | CISO | Line Managers; HR Manager | Top Management |
| Approve this record | CISO | CISO | ISMS Manager | None |

"Line Manager" is the direct manager of the person, at any tier.

### Competence Requirements by Role

ISO/IEC 27001:2022 7.2 a) and b) require the organization to determine the necessary competence and to make sure that each person is competent on the basis of education, training, or experience. The table gives the minimum profile for each role. A person meets the profile when the evidence covers each requirement in the row.

Function groups are not role titles. Line Managers assign each person to a function group.

| Role or function group | Required competence (education, training, experience) | Evidence type | Evidence review |
|---|---|---|---|
| CISO | ISO/IEC 27001 Lead Implementer or Lead Auditor; risk management (ISO/IEC 27005); knowledge of GDPR and NIS2 obligations; leadership experience in information security | Certificate; CPE records; external training confirmation; CV | Annual |
| ISMS Manager | ISO/IEC 27001 Foundation and Implementer; process documentation; document control; audit support | Certificate; internal training completion record | Annual |
| Internal ISMS Auditor | ISO/IEC 27001 audit knowledge; audit method under ISO 19011; a minimum of 2 audits conducted each year | Training record; audit reports | Annual |
| Top Management | ISMS responsibilities; risk acceptance process; escalation obligations; cybersecurity risk management training (NIS2 Article 20(2)) | Briefing record; ISMS Steering Committee attendance | Annual |
| Incident Manager | Incident handling process; evidence handling; regulatory notification deadlines | Training record; incident or exercise reports | Annual |
| SOC Lead and SOC analysts | Network security; SIEM operation; identity and access management; vulnerability management | Certificates (for example CompTIA Security+ or GCIH); training records | Annual |
| IT Manager, IT Operations Manager, and system and network administrators | Secure configuration; hardening; patch management; network segmentation | Internal training completions; vendor certificates | Annual |
| Developers | Secure coding (OWASP Top 10); SAST and DAST tools; security testing; CI/CD security | Learning management system completion record; external certificates | Annual |
| HR Manager and HR personnel | Security requirements for onboarding, role change, and offboarding; background checks; NDA processes | Internal process training; documentation record | Annual |
| Personnel who assess suppliers | Supplier security assessment; GDPR contract clauses; ICT supply chain security | Internal training; workshop record | Annual |
| All personnel | The awareness items in Awareness Evidence below | Learning management system completion; awareness quiz score | Annual |

The "All personnel" row covers awareness only. It is not a competence profile for a role.

This record holds the evidence for each person. The competence profile of the role can come from one of these sources:

- The table in this section.
- [Competence Management](competence-management.md), for business continuity roles. The Business Continuity Manager defines these profiles.
- [Information Security Education and Training Programme](information-security-education-and-training-programme.md), for a function group that this table does not list. Examples are the Data Protection Officer (DPO), Cloud Architect, and OT Engineer.

The competence record names the source of the profile. The gap analysis compares the evidence with the profile from that source.

### Awareness Evidence

ISO/IEC 27001:2022 7.3 requires that each person who does work under the control of the organization is aware of the items below. The [Awareness Management Policy](awareness-management-policy.md) and the [Information Security Awareness Programme](information-security-awareness-programme.md) deliver this awareness. This record keeps the evidence for each item.

| 7.3 item | Content that the evidence shall show | Evidence |
|---|---|---|
| a) The information security policy | The [Information Security Policy](information-security-policy.md) and the topic-specific policies that apply to the role | Policy acknowledgement; completion of the awareness course |
| b) The contribution of the person to the effectiveness of the ISMS | The security duties of the role, the reporting of events and weaknesses, and the benefits of improved information security performance | Completion of the awareness course; quiz score |
| c) The implications of not conforming with the ISMS requirements | The effect on the organization and its customers, and the [Disciplinary Measures Procedure](disciplinary-measures-procedure.md) | Completion of the awareness course; signed employment terms |

### Competence Record

The ISMS Manager keeps one competence record for each person in scope. Each record contains at minimum these fields:

| Field | Description |
|---|---|
| Person | Full name or employee ID. Use the prefix EXT for an external person. |
| Role or function group | The current role or function group, and the source of its competence profile: the table in Competence Requirements by Role, [Competence Management](competence-management.md) for business continuity roles, or [Information Security Education and Training Programme](information-security-education-and-training-programme.md) for a function group that the table does not list |
| Date assigned to the role | The date when the person started the role |
| Education | The relevant degree, diploma, or qualification. Use N/A with a reason when the profile does not require it. |
| Experience | The relevant work experience, with years and type of work |
| Training and certifications | Title, type (internal, external, e-learning, workshop, or certification), provider, and completion date |
| Validity | The expiry date of a time-limited certificate |
| Evidence document | Certificate, learning management system export, attendance confirmation, CV, or audit report |
| Result | Pass or fail; test score (%) where applicable |
| Profile met | Yes, or No with the gap ID |
| Next due date | The planned renewal date or the next evidence review |

The ISMS Manager keeps the records in a central system, for example the learning management system or the ISMS platform. The records are available to internal and external auditors on request.

### Certification Tracking

The ISMS Manager tracks the time-limited certifications in the table below. The certificate holder renews the certification. The Line Manager confirms that the renewal is planned.

| Certification | Relevant roles | Validity | Renewal requirement |
|---|---|---|---|
| ISO/IEC 27001 Lead Implementer (for example PECB) | CISO; ISMS Manager | 3 years | CPE evidence and recertification |
| ISO/IEC 27001 Lead Auditor (for example CQI/IRCA) | CISO; Internal ISMS Auditor | As the scheme states | CPE evidence and registration renewal, as the scheme requires |
| CISSP (ISC2) | CISO; SOC Lead | 3 years | 120 CPE in 3 years |
| CGRC (ISC2) | ISMS Manager | 3 years | 60 CPE in 3 years |
| CRISC (ISACA) | CISO; Risk Owners | 3 years | 120 CPE in 3 years and a minimum of 20 CPE each year |
| CompTIA Security+ | SOC analysts; system administrators | 3 years | Continuing education programme |
| CCNA (Cisco) | Network administrators | 3 years | Re-examination or continuing education credits |
| Splunk Core Certified User | SOC analysts | As the issuing body states | Re-examination |

The validity periods and renewal rules are examples. The ISMS Manager confirms them with the issuing body before each instantiation.

The ISMS Manager flags each certification 6 months before it expires. When a required certification expires without renewal, the person no longer meets the profile. The ISMS Manager then records a gap under Gap Analysis Process. When the person must continue in the role, the ISMS Manager requests an exception under Exceptions.

### Gap Analysis Process

ISO/IEC 27001:2022 7.2 c) requires actions to get the necessary competence and an evaluation of the effectiveness of these actions.

1. **Triggers.** The ISMS Manager does the gap analysis each year for all roles in scope. The ISMS Manager also does it when a person starts a role, when a role changes, and when an audit, incident, or exercise shows a competence gap.
2. **Gap identification.** The ISMS Manager compares the evidence of each person with the competence profile of the role. The ISMS Manager records each missing or expired item as a gap, with a gap ID, the person, and the role.
3. **Prioritisation.** Gaps for the CISO, the ISMS Manager, the Internal ISMS Auditor, the Incident Manager, and the SOC Lead have the highest priority. The Action Owner shall close each of these gaps within 90 days. The Action Owner shall close each other gap by its target date, and no later than the next annual gap analysis.
4. **Action planning.** For each gap, the Line Manager assigns an action and one Action Owner with a target date. The ISMS Manager records the action in the ISMS action tracker. Actions include training, mentoring, certification, reassignment of duties, and hiring or contracting of competent persons.
5. **Effectiveness evaluation.** After each action, the Line Manager confirms that the person now meets the profile. The evidence is a new certificate, an assessed task, or an observation in an audit, incident, or exercise. Attendance alone is not evidence of effectiveness. The ISMS Manager records the result in the competence record.
6. **Reporting.** The CISO reports open gaps, overdue actions, and the result of the effectiveness evaluation to Top Management in the ISMS Steering Committee.

[Information Security Training Control](information-security-training-control.md) gives the indicators and thresholds for awareness and training. Do not repeat these measures in this record.

### Completion Instructions

- Complete all applicable fields. Use N/A with a reason when a field does not apply.
- Name the role that prepared each entry and the date.
- Do not enter illustrative data as evidence. Label each example as an example.
- Update the competence record within 5 working days after new evidence is available.

### Retention and Protection

Store the competence records in the approved ISMS repository. Give access only to the ISMS Manager, the CISO, the HR Manager, the Line Manager of the person, and auditors on request. The records contain personal data.

Keep the training and competence evidence for the duration of employment or engagement plus 3 years. For a certification, keep the evidence for the current certification cycle when that period is longer. Legal Counsel and the DPO confirm that this period agrees with applicable legal obligations. Dispose of the records as the [Documents and Records Policy](documents-and-records-policy.md) requires.

### Exceptions

An exception lets a person continue in a role before the person meets the profile, for example during emergency role coverage or a vacancy. The CISO shall approve each exception. Each exception shall name the compensating controls, the Action Owner, and a remediation date. The ISMS Manager records the exception in this record. The CISO reviews each exception that is open for more than 6 months.

When a competence gap causes an information security risk, the ISMS Manager records the risk in the risk register under the [Risk Assessment Criteria](risk-assessment-criteria.md). Acceptance of the residual risk uses the required signatories, the maximum acceptance period, and the minimum review frequency for its risk level in [Risk Acceptance Criteria](risk-acceptance-criteria.md). CISO approval of the competence exception does not accept residual risk. It does not replace those signatories, that expiry, or that review.

### Review and Approval

The ISMS Manager reviews this record each year and after a change to ISMS roles, regulatory requirements, or the skills needed. Each review judges whether the competence profiles are still effective and can be improved. Each review records at least one improvement judgement.

| Role | Duty | Name | Date | Signature |
|---|---|---|---|---|
| ISMS Manager | Prepares the record | | {Today's Date} | |
| CISO | Approves the record | | {Today's Date} | |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
