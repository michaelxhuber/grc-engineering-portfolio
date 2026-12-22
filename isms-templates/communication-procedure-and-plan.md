# Communication Procedure and Plan

- Type: procedure
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-74E1878C

This procedure implements Business Continuity Policy for the organization.

## Framework mapping

- ISO 27001: 7.4
- ISO 22301: 7.4, 8.4.2.1, 8.4.2.2, 8.4.2.3, 8.4.2.4, 8.4.3, 8.4.3.1, 8.4.3.2
- SOC 2: CC2.2, CC2.3, CC7.4

## Template

### Purpose

This procedure implements [Business Continuity Policy](business-continuity-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Give 100% of planned communications a content owner, audience, trigger, channel, approver, and evidence requirement.
- Notify assigned response personnel within 60 minutes of Business Continuity Plan (BCP) activation in 100% of activations.
- Test 100% of primary and fallback emergency channels quarterly.
- Record approval, dispatch time, delivery status, and follow-up for 100% of material incident communications.

The Business Continuity Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers routine business continuity management system (BCMS) communication, disruption warnings, enquiries, and coordinated internal and external messages.
It also covers customer assurance communication about the system: the system boundaries, the principal service commitments, and the responsibilities of the customers (ISO/IEC 27001:2022 7.4; SOC 2 CC2.3).
It does not replace security incident classification or statutory notification decisions in [Information Security Incident Response Procedure](information-security-incident-response-procedure.md).

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The Business Continuity Manager is the Process Owner and the Document Owner of this procedure. The COO approves it.
The Commercial Director is the Process Owner of the customer assurance communication step. The CISO approves its content before release.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. Named substitutes need documented authority before they act.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain the BCMS communication matrix in this procedure and its contacts | Business Continuity Manager | Business Continuity Manager | Process Owners; HR Manager | Assigned senders |
| Supply verified operational facts | Process Owner | Business Function Head | IT Manager; Facilities Manager | Business Continuity Manager |
| Send staff warnings and continuity instructions | Business Continuity Manager | COO | HR Manager; Incident Manager | Affected personnel |
| Prepare and approve public crisis statements | Commercial Director | CEO | Legal Counsel; CISO; DPO | Business Continuity Manager |
| Determine and send statutory notifications | Incident Manager | CISO | Legal Counsel; DPO | Top Management |
| Record delivery and follow-up | Assigned sender | Business Continuity Manager | Recipient owner | Incident Manager |
| Prepare the customer trust page and the detailed system description | ISMS Manager | CISO | Commercial Director; Legal Counsel; DPO | Customer Success Manager |
| Give customer assurance information and change notices to customers | Customer Success Manager | Commercial Director | ISMS Manager; Legal Counsel | CISO |

### Prerequisites & Inputs

- The requirements in [Business Continuity Policy](business-continuity-policy.md).
- Applicable [Requirements of Interested Parties](requirements-of-interested-parties.md) and their contact owners.
- The principal service commitments in [Principal Service Commitments and System Requirements](requirements-of-interested-parties.md#principal-service-commitments-and-system-requirements) and the system boundaries in [Scope of the ISMS](scope-of-the-isms.md).
- Verified incident facts, BCP activation status, approved audience needs, and current [Communication Plan](communication-plan.md).
- Notification duties from [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md) and [Information Security Incident Response Procedure](information-security-incident-response-procedure.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Prepare the Communication Matrix

Boundary: the matrix in this procedure holds the business continuity management system (BCMS) rows. The Business Continuity Manager maintains and approves it. [Communication Plan](communication-plan.md) holds the ISMS communication rows, including the customer assurance rows COM-13 to COM-15. The ISMS Manager maintains that record and the CISO approves it. The public crisis statement, statutory incident notification, and BCP activation rows are in both matrices, with the same sender and approver.

1. The Business Continuity Manager shall maintain a controlled matrix before use, with approved contact and substitute details.
2. Each row shall state content, audience, trigger or frequency, sender, approver, channel, fallback, deadline, acknowledgement, and record location.
3. Confirm language, accessibility, confidentiality, contact authority, legal duties, and relevant external-party requirements.
4. Keep need-to-know contacts protected and an approved offline copy accessible to authorised senders during an ICT outage.
5. Check contact owners and substitutes quarterly and immediately after a notified change. Remove obsolete recipients without delay.
6. Brief assigned senders before duty. Do not rely on an unbriefed substitute or inaccessible primary account.

| Communication | Audience | Trigger or frequency | Sender and approver | Primary and fallback route |
|---|---|---|---|---|
| Approved policy, roles, plans, and material changes | Affected personnel | Before changed duties take effect | Business Continuity Manager; COO | Controlled notice and briefing; offline briefing |
| Exercise instructions and results | Participants and activity owners | Before each exercise; results after review | Business Continuity Manager; COO | Approved collaboration channel; telephone |
| Management review and improvement decisions | Assigned owners | After each approved decision | Business Continuity Manager; COO | Restricted action record; direct briefing |
| BCP activation and urgent instructions | Assigned response personnel and affected staff | Within 60 minutes of activation | Business Continuity Manager; COO | Emergency notification system; telephone cascade |
| Recovery status | Affected staff, customers, and suppliers | At least every 60 minutes during active recovery | Assigned sender; Business Continuity Manager | Approved status channel; verified telephone contact |
| Public crisis statement | Media and public | When authorised and when facts materially change | Commercial Director; CEO | Approved public channel; verified media contact |
| Statutory incident notification | Relevant authority or affected individuals | Applicable legal trigger and deadline | Incident Manager; CISO | Required official route; authority-approved fallback |

#### Give Customers Assurance Information

This step tells customers what the system is, what the organization commits to, and what the customers must do themselves. The Commercial Director is the Process Owner. The CISO approves the content before release. The matrix rows for this step are COM-13 to COM-15 in [Communication Plan](communication-plan.md).

1. The ISMS Manager takes the inputs from approved records only. The principal service commitments come from [Principal Service Commitments and System Requirements](requirements-of-interested-parties.md#principal-service-commitments-and-system-requirements). The system boundaries come from [Scope of the ISMS](scope-of-the-isms.md).
2. The ISMS Manager records the responsibilities of the customers. A complementary user entity control (CUEC) is a control at the customer that the design of the system depends on. Other user entity responsibilities are duties of the customer that the commitments do not depend on. Record each CUEC and each other responsibility in the customer agreement or the user guide.
3. The ISMS Manager prepares the customer trust page as a public summary. It states the services and the system boundaries in summary, the principal service commitments, and the responsibilities of the customers. It also states the available certifications and assurance reports, how to request the detailed information, and how to report a security concern under [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).
4. The trust page contains only information at the Public level of [Information Labelling Procedure](information-labelling-procedure.md). Legal Counsel checks that its statements agree with the customer agreement. The CISO approves each version. The Commercial Director publishes it.
5. The ISMS Manager maintains the detailed system description. It states the system boundaries, the components of the system, the principal service commitments and system requirements, the CUECs, and the subservice organisations. The CISO approves each version. Classify the description and each assurance report, for example a SOC 2 report, as Confidential.
6. The Customer Success Manager gives the detailed system description and the assurance reports only to a customer or prospect with a signed NDA. Legal Counsel confirms the NDA. The Customer Success Manager checks the NDA entry in [Non-disclosure Agreement (NDA)](non-disclosure-agreement-nda.md) before release. The Customer Success Manager sends them only through an access-controlled customer portal or encrypted email to a verified contact.
7. When a commitment, a system boundary, or a customer responsibility changes, the ISMS Manager informs the Commercial Director within 5 business days of the approval of the change. The Customer Success Manager tells the affected customers before the change takes effect, and at least as early as the notice period in the customer agreement requires. The ISMS Manager updates the trust page and the detailed system description within 10 business days of the approval.
8. A change that reduces a commitment needs a change to the customer agreement first. This step does not change an agreement.
9. The ISMS Manager reviews the trust page and the detailed system description at least every 12 months. The ISMS Manager also reviews them after each change in step 7, after each new assurance report, and after each significant incident that affects a commitment. The CISO approves the result of each review.
10. Incident and recovery messages to customers use the routes in this procedure and in [Information Security Incident Response Procedure](information-security-incident-response-procedure.md). This step does not replace them.
11. Keep these records: each approved version of the trust page with its approval and publication date, and each version of the detailed system description with its approval. Also keep the release record for each description or report (recipient, NDA reference, version, date, and channel), and each change notice with its delivery status.

#### Warn, Escalate, and Send

1. Receive and verify warnings from personnel, monitoring, suppliers, and authorities. Record source, receipt time, reliability, and affected activities.
2. Report suspected security events immediately through [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md). Do not wait for a planned broadcast.
3. Activate continuity communications when the BCP is activated or an urgent warning needs action before activation.
4. Immediate safety instructions and pre-approved warnings do not wait for a public crisis statement approval.
5. The Business Continuity Manager shall contact response personnel within 60 minutes of activation and record acknowledgement or alternate contact.
6. For urgent action messages, require acknowledgement within 15 minutes of dispatch. Retry through the fallback route when it is missing.
7. Escalate unreachable critical recipients immediately to their named substitute and the Business Continuity Manager. Record failed delivery.
8. Verify facts with the relevant Process Owner and Incident Manager. Separate confirmed facts, uncertainties, actions, and the next update time.
9. The named approver shall approve the message before ordinary release. Record an authorised substitute if the approver is unavailable.
10. Limit personal data, technical detail, and sensitive recovery information to what each audience needs. Seek DPO and Legal Counsel advice where relevant.
11. Confirm recipient identity and route before sending confidential messages. Protect message integrity and preserve the approved version.
12. Give recovery updates at least every 60 minutes during active recovery. State when no material status change has occurred.
13. If both normal channels fail, use the approved independent fallback and record the attempt. Do not place sensitive content on an unapproved public channel.

#### Control Statutory and Public Messages

1. The Incident Manager shall coordinate statutory notification assessment through [Information Security Incident Response Procedure](information-security-incident-response-procedure.md), with Legal Counsel and DPO advice.
2. Distinguish GDPR personal-data-breach awareness from applicable NIS2 significant incident awareness. Preserve each original trigger and deadline.
3. Statutory notifications shall not wait for CEO public-statement approval, complete investigation, BCP activation, or a routine status update.
4. The CISO shall arrange delegated notification authority and a substitute before an incident, with lawful phased reports where information is incomplete.
5. This communication plan does not reset or extend statutory clocks. Use the incident procedure for specific deadlines and follow-up reports.
6. The Commercial Director shall prepare public statements for CEO approval. Authorise a substitute before use and keep public statements consistent with verified facts.
7. Personnel shall route media enquiries to the Commercial Director. This routing does not restrict lawful protected reporting or access to authorities.
8. Do not publish management review details, incident evidence, or personal data merely because they appear in the internal communication matrix.

#### Handle Enquiries, Record, and Test

1. Acknowledge identified ordinary enquiries within 1 business day and provide an answer or expected response date within 5 business days.
2. Apply shorter legal, safety, contractual, or incident deadlines first. An enquiry target does not postpone incident reporting.
3. Route anonymous feedback through the confidential event route. Protect good-faith reporting and necessary access restrictions.
4. Record content, version, approval, sender, recipient group, dispatch time, channel, delivery status, response, and required follow-up.
5. Correct material errors immediately through the original audience and channel, with an approval and correction record.
6. Test primary and independent fallback emergency channels quarterly, including unavailable personnel and loss of ordinary ICT.
7. Use [Warning and Communication Procedures](warning-and-communication-procedures.md) evidence and [Business Continuity Plan (BCP) Test Records](business-continuity-plan-bcp-test-records.md) for observed results and missed acknowledgements.
8. Review communication after each disruption or exercise within 10 business days, with actions, owners, due dates, and verified closure.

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

The Business Continuity Manager checks the objective targets monthly using the output records. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and test results of [Warning and Communication Procedures](warning-and-communication-procedures.md). Its control measures remain authoritative.
The Business Continuity Manager owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The Business Continuity Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The COO approves changes. Company targets do not override shorter applicable duties.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Approved BCMS matrix, contacts, substitutes, route tests, and offline distribution | The controlled matrix in this procedure and controlled contact records; ISMS rows in [Communication Plan](communication-plan.md) | Per the justified purpose-based schedule under [Documents and Records Policy](documents-and-records-policy.md) |
| Warnings, approved messages, dispatch, delivery, acknowledgement, corrections, and enquiries | Controlled communication log and linked incident record | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Statutory triggers, authority, dispatch, and follow-up | [Information Security Incident Reports](information-security-incident-reports.md) and restricted notification evidence | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exercises, failures, and improvement actions | [Business Continuity Plan (BCP) Test Records](business-continuity-plan-bcp-test-records.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Trust page versions, system description versions, approvals, releases under NDA, and customer change notices | Controlled customer assurance record and the [Non-disclosure Agreement (NDA)](non-disclosure-agreement-nda.md) register | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.
Use purpose-based retention for personal data. Review deletion dates; a security purpose does not justify indefinite storage.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
