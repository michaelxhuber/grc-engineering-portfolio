# Protection of PII Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-9563905D

This procedure implements Privacy Policy for the organization.

## Framework mapping

- ISO 27002: 5.34, 5.12, 5.33, 8.10
- GDPR: Article 5, Article 6, Article 7, Article 9, Article 12, Article 13, Article 14, Article 15, Article 16, Article 17, Article 18, Article 19, Article 20, Article 21, Article 22, Article 25, Article 28, Article 30, Article 32, Article 33, Article 34, Article 35, Article 36, Article 44, Article 48, Article 49
- CIS Controls v8: 3.7
- NIST CSF: PR.DS-01, PR.DS

## Template

### Purpose

This procedure implements [Privacy Policy](privacy-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Approve and record 100% of processing activities before they start or materially change.
- Respond to 100% of data subject requests within the applicable Article 12 period.
- Assess and record 100% of personal data breaches, including decisions against notification.
- Meet 100% of applicable breach notification deadlines.

The ISMS Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers all personal data processed by the organization, including employee, customer, supplier, and applicant data.
It covers controller and processor duties, rights requests, processors, transfers, retention, and personal data breaches.

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The ISMS Manager is the Process Owner and the Document Owner of this procedure. The CISO approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. The ISMS Manager names a verifier independent of the executor.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Approve processing and controller decisions | Process Owner | Top Management | Legal Counsel; DPO | CISO |
| Maintain records and coordinate rights requests | ISMS Manager | Top Management | Process Owner; DPO; Legal Counsel | Requester |
| Assess and coordinate breach response | Incident Manager | CISO | DPO; Legal Counsel | Top Management |
| Implement protection and deletion | System Owner | Process Owner | IT Operations Manager; DPO | ISMS Manager |

### Prerequisites & Inputs

- The requirements in [Privacy Policy](privacy-policy.md).
- The activity purpose, data categories, data subjects, systems, recipients, and approved retention period.
- The legal requirements register in [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md).
- Incident evidence under [Information Security Incident Response Procedure](information-security-incident-response-procedure.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Assign Accountability

1. The organization remains accountable as controller. Top Management shall ensure resources and decisions demonstrate compliance.
2. The Data Protection Officer (DPO) advises independently, monitors compliance, and reports directly to Top Management.
3. Do not require the DPO to approve processing, accept business risk, or perform duties that create a conflict of interests.
4. The Chief Information Security Officer (CISO) approves this procedure. Legal Counsel advises on legal decisions.

#### Record and Protect Processing

Apply [Information Labelling Procedure](information-labelling-procedure.md) to personal data. Its default label is Confidential.

1. Each Process Owner shall maintain the record of processing activities before processing begins and after each material change.
2. Record purposes, controller details, data categories, subjects, recipients, transfers, retention periods, and technical and organisational measures.
3. Document an Article 6 basis. For special categories, also document an applicable Article 9 condition before processing.
4. For legitimate interests, record the interest, necessity, and balancing assessment. Do not assume this basis always applies.
5. Provide the applicable Articles 13 and 14 information. Apply the timing and content rules in [Privacy Policy](privacy-policy.md).
6. Limit collection, access, sharing, and retention to the stated purpose. Configure privacy-protective defaults under Article 25.
7. Record consent wording, version, time, and collection method when consent is used. Do not use pre-ticked consent.
8. Make withdrawal as easy as consent. Stop consent-based processing after withdrawal unless another valid basis applies.
9. Screen new or changed processing for likely high risk. Complete an Article 35 DPIA before such processing starts.
10. Seek DPO advice on the DPIA. If high residual risk remains, consult the authority under Article 36 before processing.
11. Apply access controls, encryption, restoration, and testing appropriate to the risk under Article 32.

#### Handle Rights Requests

1. The ISMS Manager shall log requests on receipt, including receipt date, scope, applicable right, owner, and due date.
2. Respond without undue delay and within one calendar month of receipt. This is not a fixed 30-day period.
3. An extension of up to two further months needs necessity based on request complexity and number.
4. Notify the requester of the extension and its reasons within the first month. Record the revised due date.
5. Verify identity proportionately. Seek additional information only where reasonable doubts exist. Do not collect unnecessary identity documents.
6. Apply the conditions for access, rectification, erasure, restriction, portability, objection, and automated decision rights in [Privacy Policy](privacy-policy.md).
7. Assess Article 17 grounds and exceptions. Do not promise unconditional deletion when a legal retention requirement applies.
8. Communicate rectification, erasure, or restriction to recipients under Article 19, unless impossible or disproportionate.
9. Inform the data subject about those recipients on request.
10. If refusing action, give reasons within one month. Explain the right to complain and seek a judicial remedy.
11. Use [Information Deletion Procedure](information-deletion-procedure.md) for approved erasure. Record retained-copy restrictions, deletion dates, and the response given.
12. Keep requests, identity-check results, decisions, correspondence, delivery evidence, and due dates in the restricted service case register.

#### Assess and Notify Breaches

1. Personnel shall report suspected breaches immediately through [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md). Inform the Incident Manager and DPO without delay.
2. Record when the organization becomes aware of a personal data breach. Start the Article 33 clock at that time.
3. As controller, notify the competent authority without undue delay and, where feasible, within 72 hours of awareness.
4. Authority notification is not required where the breach is unlikely to result in a risk to individuals' rights and freedoms.
5. Record the risk assessment and reasons for either notification decision. Explain delays beyond 72 hours to the authority.
6. Give the breach nature, data and subject categories and approximate numbers, contact point, likely effects, and protective measures.
7. Submit available information first if necessary. Provide remaining information in phases without undue further delay.
8. Notify individuals without undue delay when the breach is likely to result in a high risk to their rights and freedoms.
9. Apply an Article 34(3) exception only after a documented legal assessment. Record the grounds and measures.
10. As processor, notify the controller without undue delay after awareness. Follow the contract and support the controller's duties.
11. The Incident Manager shall record every breach, effects, remedial actions, notifications, and non-notification reasons in the restricted incident register.

#### Control Processors and Transfers

1. Before processing, Legal Counsel shall verify an Article 28 agreement, processor guarantees, subprocessor rules, and assistance obligations.
2. Apply [Supplier Management Policy](supplier-management-policy.md). Record processing instructions, deletion or return duties, audit rights, and breach contacts.
3. Before a third-country transfer, the Process Owner shall record the applicable Chapter V mechanism and seek Legal Counsel advice.
4. Verify an applicable adequacy decision or safeguards. Assess transfer conditions and supplementary measures where required.
5. Use Article 49 derogations narrowly. Do not use them for systematic transfers without grounds.
6. Assess foreign authority demands under Article 48 before disclosure. Consult Legal Counsel and the DPO.
7. Review processing records annually and after material changes. Recheck transfer safeguards when circumstances change.
8. Document legal retention and holds. Restrict retained data to the lawful purpose and delete it when that purpose ends.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
The request shall state the affected population, compensating controls, Risk Owner, expiry, and treatment plan.
Acceptance does not waive applicable law or extend a statutory deadline. Expired acceptance needs a new decision.
Report suspected compromise or disclosure immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The ISMS Manager checks the objective targets monthly using the outputs below. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and test results of [Legal Compliance Verification](legal-compliance-verification.md). Its control measures remain authoritative.
The ISMS Manager owns this procedure and reviews it at least annually, after material incidents, and after relevant legal or technical changes.
The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The CISO approves changes. These company review intervals are not statutory intervals.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Processing inventory, lawful basis, consent, DPIA, processor agreement, and transfer decision | Restricted processing activity register and linked assessments | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Requests, deadline calculations, identity-check results, decisions, and response delivery | Restricted service case register | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Awareness time, risk assessment, breach facts, decisions, notifications, and remediation | Restricted incident register under [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Approved erasure evidence | [Results of Deletion](results-of-deletion.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, review, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
