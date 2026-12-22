# Personnel Screening Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-A65626D1

This procedure implements Human Resources Security Policy for the organization.

## Framework mapping

- ISO 27002: 6.1, 6.2, 5.34
- NIS2: Article 21(2)(i)
- GDPR: Article 13, Article 14, Article 10
- NIST CSF: PR.AA-01, PR.AA-02
- PCI DSS: 12.7
- SOC 2: CC1.4

## Template

### Purpose

This procedure implements [Human Resources Security Policy](human-resources-security-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Complete 100% of required lawful screening before employment or engagement and before sensitive access.
- Record purpose, lawful basis, notice, outcome, and retention for 100% of screenings.
- Reconcile 100% of new joiners and sensitive-role moves against screening evidence monthly.
- Review critical-role suitability at least every 3 years, using only lawful and necessary checks.

The HR Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers employees, applicants, interns, temporary personnel, and contractors through supplier agreements.
It applies before engagement, sensitive-role changes, and justified re-screening. It does not authorise checks that applicable law prohibits.

### Roles & Responsibilities

The HR Manager is the Process Owner and the Document Owner of this procedure. The CEO approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Specify role and necessary checks | Line Manager | HR Manager | Chief Information Security Officer (CISO); Legal Counsel | Candidate |
| Confirm lawful basis and limits | HR Manager | HR Manager | Legal Counsel; Data Protection Officer (DPO) | Line Manager |
| Commission checks and protect data | HR Manager | HR Manager | Supplier relationship Process Owner | Candidate |
| Assess results and hear corrections | HR Manager | HR Manager | Line Manager; Legal Counsel | Candidate |
| Decide role suitability and access conditions | Line Manager | HR Manager | CISO; System Owner | IT Operations Manager |

### Prerequisites & Inputs

- The requirements in [Human Resources Security Policy](human-resources-security-policy.md).
- The role, access needs, sensitivity, employment jurisdiction, and contract.
- Screening evidence in [Background Verification Checks](background-verification-checks.md) and security terms under [Employment Agreement Control](employment-agreement-control.md).
- Privacy requirements under [Protection of PII Procedure](protection-of-pii-procedure.md) and supplier controls under [Supplier Management Policy](supplier-management-policy.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Define Lawful Checks

The Chief Information Security Officer (CISO) defines security-sensitive roles. The Data Protection Officer (DPO) gives independent data protection advice.

1. The Line Manager shall request screening before a start or sensitive-role move. Record role duties and why each check is necessary.
2. The HR Manager shall confirm the jurisdiction, purpose, lawful basis, source, recipients, scope, and retention before collecting data.
3. Legal Counsel shall assess applicable employment and data protection law. Do not assume that employment consent is freely given.
4. If consent is the lawful basis, verify genuine choice, document consent, and explain withdrawal. Do not make refusal an automatic rejection.
5. Criminal conviction or offence data needs official-authority control or specific Union or Member State law authorisation with safeguards.
6. Consent alone does not satisfy GDPR Article 10. Legal Counsel shall confirm the legal route before any criminal-record check.
7. Do not treat credit, sanctions, PEP, social-media, or authority vetting as mandatory checks for every sensitive role.
8. Perform enhanced checks only where necessary, proportionate, relevant, and lawfully authorised. Record excluded checks and the legal reason.

#### Inform and Verify

1. Give the candidate the applicable Article 13 or 14 notice, including purpose, basis, sources, recipients, retention, and rights.
2. Give direct-collection notices when collecting data. Apply the Article 14 timing rules to indirect sources under [Privacy Policy](privacy-policy.md).
3. Verify identity, relevant qualifications, employment history, and references to the scope approved for the role.
4. Record the result and verification source. Keep document copies only when necessary and lawful.
5. Check contractors to the equivalent role standard through supplier attestations and assurance evidence. Do not accept an unsupported completion claim.
6. Restrict source reports and findings to authorised personnel with a need to know. Do not put detailed results in general access tickets.
7. Protect screening data under [Protection of PII Procedure](protection-of-pii-procedure.md). Record and enforce the justified retention and deletion date.

#### Evaluate and Decide

1. The HR Manager shall assess findings for accuracy, relevance, timing, and the actual role. Seek Legal Counsel advice for adverse decisions.
2. Give the candidate an opportunity to correct disputed facts and explain relevant findings before an adverse decision.
3. Record the facts, response, rationale, conditions, and decision. Do not make an adverse decision solely through automated scoring.
4. Complete lawful required checks before engagement and sensitive access. Delayed screening means delayed engagement or sensitive access, not automatic conditional clearance.
5. A legally prohibited check is not an unfinished required check. Record the lawful checks completed and approved compensating safeguards.
6. Use closer supervision or limited rights where appropriate. Never grant sensitive access before the required lawful screening is complete.
7. The HR Manager shall send only completion status and authorised conditions to [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md).
8. Obtain acceptance of security terms before first access through [Employment Agreement Control](employment-agreement-control.md).

#### Re-screen and Review Coverage

1. Review critical-role suitability at least every 3 years. Recheck before a move that increases access or responsibility.
2. Reassess necessity and legal basis before each repeat check. A periodic review does not authorise unlimited repeated background checks.
3. Legal Counsel shall assess for-cause checks before collection. Document facts and proportionality; suspicion alone does not permit unrestricted investigation.
4. The HR Manager shall reconcile joiners, contractor attestations, and sensitive-role moves with screening records monthly.
5. Escalate missing evidence to the HR Manager and System Owner immediately. Restrict sensitive access until lawful screening is confirmed.
6. Review screening methods and provider access annually and after legal changes. Record fairness, errors, and process improvements.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
Record the scope, compensating controls, Risk Owner, expiry, and treatment plan before knowingly continuing an accepted exposure.
Operational authorisation does not replace residual risk acceptance. Acceptance does not waive law or extend statutory deadlines.
Report suspected compromise immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The HR Manager checks the objective targets monthly using the output records. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and tests of [Personnel Screening and Verification Control](personnel-screening-and-verification-control.md). Its control measures remain authoritative.
The HR Manager owns this procedure and reviews it at least annually and after material incidents, legal changes, or process changes.
The HR Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The CEO approves changes. Company targets and review intervals do not replace legal requirements.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Role need, legal basis, notices, limited findings, candidate response, and suitability decision | [Background Verification Checks](background-verification-checks.md) and restricted HR case evidence | Per the justified HR schedule under [Documents and Records Policy](documents-and-records-policy.md) |
| Supplier attestations, coverage reconciliation, and re-screen dates | [Background Verification Checks](background-verification-checks.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Accepted employment security terms | [Employment Contractual Agreements](employment-contractual-agreements.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, reviews, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect records against unauthorised access and alteration. Apply legal holds before record disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
