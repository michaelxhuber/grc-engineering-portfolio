# Disciplinary Measures Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-13024A65

This procedure implements Human Resources Security Policy for the organization.

## Framework mapping

- ISO 27002: 6.4, 6.2, 6.3, 5.36, 6.8
- NIS2: Article 21(2)(i)
- NIST CSF: GV.RR-04
- SOC 2: CC1.1, CC1.5

## Template

### Purpose

This procedure implements [Human Resources Security Policy](human-resources-security-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Record facts, an opportunity to respond, rationale, and lawful authority for 100% of disciplinary decisions.
- Check applicable legal deadlines at the start of 100% of formal cases.
- Assign an independent reviewer to 100% of internal appeals.
- Review anonymised case trends and consistency at least quarterly.

The HR Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers alleged information security policy violations by employees and contractual responses for contractors.
It also covers a fraud or conduct case that the Compliance Officer or the Vertrauensanwalt sends to the HR Manager after the assessment in the whistleblower route of [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).
It separates protective access restrictions, fair investigation, disciplinary decisions, internal review, and legal remedies.

### Roles & Responsibilities

The HR Manager is the Process Owner and the Document Owner of this procedure. The CEO approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Receive and assess allegation (a fraud or conduct case only after the assessment by the Compliance Officer or the Vertrauensanwalt) | HR Manager | HR Manager | ISMS Manager; Legal Counsel | Chief Information Security Officer (CISO) |
| Investigate facts | Investigator (a named person independent of the allegation) | HR Manager | Legal Counsel; System Owner | Subject |
| Hear response and decide | HR Manager | HR Manager | Legal Counsel; Line Manager | Subject |
| Implement protective access changes | IT Operations Manager | System Owner | HR Manager; Incident Manager | CISO |
| Review internal appeal | Reviewer (independent of investigation and initial decision) | Top Management member independent of the case | Legal Counsel | Subject |

### Prerequisites & Inputs

- The requirements in [Human Resources Security Policy](human-resources-security-policy.md).
- The alleged conduct, applicable policy or contract, training history, and available evidence.
- Incident handling under [Information Security Incident Response Procedure](information-security-incident-response-procedure.md).
- Privacy safeguards under [Protection of PII Procedure](protection-of-pii-procedure.md) and employment terms in [Employment Contractual Agreements](employment-contractual-agreements.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Receive and Protect

The Chief Information Security Officer (CISO) receives material security findings. The HR Manager owns fair employment-case handling.

1. Report suspected violations through [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md). Report a suspected fraud or a suspected breach of the Standards of Conduct to the whistleblower channel in that procedure.
2. The HR Manager receives a fraud or conduct case only after the assessment by the Compliance Officer or the Vertrauensanwalt. The case contains no identity of the reporter and no information that identifies the reporter. The exception is a legal basis that Legal Counsel confirms (in a conflict case, the Vertrauensanwalt), or the reporter's consent in text form for this hand-over. Get the consent before each separate hand-over. Hand over only the information that is necessary for the purpose.
3. Protect good-faith reporters against retaliation. Preserve anonymity where applicable and do not promise absolute confidentiality where law requires disclosure.
4. The HR Manager shall acknowledge an identified case report within 1 business day unless a shorter applicable duty takes precedence.
5. Start a preliminary assessment within 3 business days. Distinguish misconduct from error, inadequate training, unclear policy, or technical failure.
6. Legal Counsel shall identify applicable deadlines and required staff-representation involvement immediately at case opening.
7. Do not let internal investigation or appeal targets delay statutory action or remove statutory rights.
8. Protective access restrictions are not a finding of guilt. Record necessity, scope, authorisation, review date, and service safeguards.
9. Coordinate access restrictions with [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md) without exposing unnecessary HR details.

#### Investigate Fairly

1. The HR Manager shall name a competent investigator independent of the allegation. Record conflicts and use another person if necessary.
2. Preserve relevant evidence through [Evidence Related to Information Security Events](evidence-related-to-information-security-events.md). Limit collection to lawful, necessary sources.
3. Consult the Data Protection Officer (DPO) on personal data safeguards. The DPO does not decide disciplinary sanctions.
4. Record the allegations, applicable rules, known facts, training, intent, impact, repetition, and comparable cases.
5. Inform the subject and give a reasonable opportunity to respond before a disciplinary decision, subject to lawful investigation safeguards.
6. Record disputed facts and the subject's response. A refusal to sign minutes does not prove misconduct.
7. Target investigation completion within 20 business days. Record justified extensions and inform the subject as legally appropriate.
8. This internal target does not postpone a shorter legal deadline. Legal Counsel shall check urgent dismissal requirements before any delay.
9. Where a works council exists, complete the applicable statutory participation before dismissal. Do not treat consultation as optional.
10. Coordinate suspected crime with Legal Counsel. Criminal investigation does not automatically stop employment-law deadlines or protective action.

#### Decide Proportionately

1. The HR Manager shall decide measures within documented authority after Legal Counsel reviews the legal grounds and process.
2. Escalate decisions outside that authority to Top Management. A person involved in the allegation shall not decide their own case.
3. Consider gravity, intent, actual harm, repetition, training, consistency, and mitigating facts. Correct control or training failures as well.
4. Measures can include coaching, training, a lawful warning, role restriction, or lawful termination. Do not apply an automatic warning sequence.
5. Suspension or dismissal needs a lawful basis and applicable approvals. The security procedure does not create an employment-law power.
6. Communicate the decision, reasons, measures, internal review route, and relevant deadlines in writing.
7. For contractors, use lawful contractual remedies through [Supplier Management Policy](supplier-management-policy.md). Do not apply employee sanctions to a supplier by analogy.
8. Align restrictions and termination times with access revocation. Preserve records and retained operational data during departure.

#### Review and Improve

1. Permit an internal appeal within 10 business days after the decision. Explain that statutory remedies and deadlines remain unaffected.
2. Top Management shall appoint a reviewer independent of the investigation and initial decision, with delegated authority to change the decision.
3. A member involved in the case shall not approve the appeal outcome. Use another independent member or authorised external reviewer.
4. The initial decision-maker has no veto over the appeal decision.
5. Target a reasoned internal review within 20 business days. Record extensions without limiting external legal remedies.
6. The reviewer shall consider the evidence, subject's response, consistency, and proportionality. Record whether the decision is upheld or changed.
7. Internal review is not a final judicial ruling and does not remove the right to seek external remedies.
8. Store detailed case evidence in restricted HR records. Put only necessary references and security actions in the incident register.
9. Review anonymised trends quarterly for fairness, training gaps, and repeated control failures. Feed findings into [Awareness Management Policy](awareness-management-policy.md).
10. Track systemic improvements through [Corrective Action Procedure](corrective-action-procedure.md). Do not substitute discipline for correction of an unsafe system.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
Record the scope, compensating controls, Risk Owner, expiry, and treatment plan before knowingly continuing an accepted exposure.
Operational authorisation does not replace residual risk acceptance. Acceptance does not waive law or extend statutory deadlines.
Report suspected compromise immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The HR Manager checks the objective targets monthly using the output records. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and tests of [Disciplinary Process Control](disciplinary-process-control.md). Its control measures remain authoritative.
The HR Manager owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The HR Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The CEO approves changes. Company targets and review intervals do not replace legal requirements.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Allegations, legal deadlines, evidence, response, decision, and appeal | Restricted HR case register | Per the justified HR schedule under [Documents and Records Policy](documents-and-records-policy.md) |
| Security actions and restricted case reference | [Information Security Incident Reports](information-security-incident-reports.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Evidence integrity and custody | [Evidence Related to Information Security Events](evidence-related-to-information-security-events.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Anonymised trends and corrective actions | [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect records against unauthorised access and alteration. Apply legal holds before record disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
