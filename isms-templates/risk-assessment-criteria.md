# Risk Assessment Criteria

- Type: record
- Requirement: required
- PDCA phase: plan
- Artefact ID: ART-A23009DC

This record defines the approved method to identify, analyse, and evaluate information security risk at the organization.

## Framework mapping

- ISO 27001: 6.1.2, 8.2
- NIST RMF: Prepare
- SOC 2: CC3.1, CC3.2, CC3.3

## Template

### Purpose

This record defines the approved method to identify, analyse, and evaluate information security risk at the organization. It sets the criteria for performing risk assessments and links to the [Risk Acceptance Criteria](risk-acceptance-criteria.md). Repeated assessments shall produce consistent, valid, and comparable results. The method does not treat uncertain risk estimates as exact.

### Scope

Use these criteria for all risks to the confidentiality, integrity, and availability of information within the [Scope of the ISMS](scope-of-the-isms.md). This includes ISMS-wide, system, project, supplier, change, and event-driven risk assessments.

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain the method and lead calibration | ISMS Manager | Chief Information Security Officer (CISO) | Risk Owners, Control Owners | Top Management |
| Approve the method and changes to it | ISMS Manager | CISO | Risk Owners, Legal Counsel and DPO where relevant | Top Management |
| Perform and record an assessment | ISMS Manager | Risk Owner | Assessors and subject-matter experts, Asset Owners, System Owners, Control Owners | CISO |
| Validate scenario, impact, and current risk | Risk Owner | Risk Owner | Control Owners | ISMS Manager |
| Provide control evidence | Control Owner | Control Owner | System Owner or Asset Owner | ISMS Manager |
| Decide risk appetite and disputed Critical assessments in the ISMS Steering Committee; record the decision in its minutes | CISO (prepares the proposal) | Top Management | ISMS Manager | Risk Owners |

The ISMS Manager shall challenge inconsistent assessments.

### Assessment Frequency and Triggers

Perform risk assessments at planned intervals and when significant changes are proposed or occur (ISO/IEC 27001 8.2).

1. Reassess all risks at least annually, before the management review.
2. Review each risk at the frequency that the [Risk Acceptance Criteria](risk-acceptance-criteria.md) set for its risk level.
3. Reassess the affected risks after these triggers:
   - A change to the ISMS scope, services, locations, technology, or suppliers.
   - A significant incident, near miss, or audit finding.
   - A new vulnerability or threat intelligence that affects an assessed scenario.
   - A new or changed legal, regulatory, or contractual obligation.
   - A control failure, an overdue treatment, or an acceptance that expires.

### Risk Identification

Identify risks associated with the loss of confidentiality, integrity, or availability of information within the ISMS scope. Use the [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md) as the starting point. Add a scenario when an exposure is not in the catalogue.

Use the [Principal Service Commitments and System Requirements](requirements-of-interested-parties.md#principal-service-commitments-and-system-requirements) as an input. Identify the risks to each service commitment. Name its `SC-##` identifier in the Affected Asset or Objective column of [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md).

Record each risk with this statement:

> Because of **[threat, condition, vulnerability, or dependency]**, **[event]** may occur, leading to **[business consequence]** for **[objective, service, information, or interested party]**.

Each assessment shall identify the affected assets or objectives and the affected property (confidentiality, integrity, or availability). It shall also identify the Risk Owner, existing controls, assumptions, evidence sources, and the assessment date.

#### Fraud Risk

Each assessment shall consider the potential for fraud. Fraud is a deliberate act that gets money, assets, information, or another advantage by deception. It includes the misuse of assets, false records, bribery, and the concealment of these acts.

Perform the fraud risk step in each annual reassessment and after each trigger in "Assessment Frequency and Triggers". After a trigger, limit the step to the affected processes. The ISMS Manager performs and records the step. The Risk Owner of each fraud risk is accountable for it, as for each other risk. The ISMS Manager consults the HR Manager, the Process Owners of payment and approval processes, Legal Counsel as Compliance Officer, and the Control Owners of [Segregation of Duties Control](segregation-of-duties-control.md).

1. Identify the processes where a person can get an advantage by deception or hide a wrongful act. Include payments, invoices, supplier bank details, payroll, access administration, change approval, risk acceptance, and logs.
2. For each process, assess the three fraud factors:
   - **Pressures and incentives**: targets, bonuses, personal financial difficulty, or pressure to meet a deadline or a commitment.
   - **Opportunities**: incompatible duties, privileged access without independent review, weak approval, or records that one person can change.
   - **Attitudes and rationalisations**: tolerance of policy exceptions, repeated control bypasses, or deviations from the Standards of Conduct in [Human Resources Security Policy](human-resources-security-policy.md).
3. Assess management override of controls. Identify each control that the CEO, the CFO, or another role with authority can bypass, change, or approve for their own benefit. Include payment approvals, access exceptions, risk acceptances, changes to records, and log deletion. A role does not assess the override of its own authority.
4. Compare the opportunities with the conflict matrix of [Segregation of Duties Control](segregation-of-duties-control.md). Record each conflict that has no compensating control.
5. Record each fraud risk with the risk statement above. Use the fraud scenarios RS-26 to RS-29 in the [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md) as the starting point. Score each fraud risk with the scales in this record.
6. If the step finds an indication of an actual fraud, do not assess it as a risk. Report it to the whistleblower channel that the Compliance Officer runs, as given in [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md). A case that involves Top Management also goes to the external ombudsperson (Vertrauensanwalt).

The step produces these records in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md):

- One risk register row for each fraud risk, with its RS identifier. The Existing Controls column names the controls that management can override.
- The processes covered, the fraud factors found, the management override results, the conflicts without a compensating control, and the consulted roles, recorded in the Fraud Risk Results section.

The ISMS Manager gives the management override results to the Internal ISMS Auditor. They are part of the current risk assessment, which is an input to the [Internal Audit Procedure](internal-audit-procedure.md) and the risk-based [Audit Programme](audit-programme.md).

### Assessment States
| State | Meaning |
|---|---|
| Inherent Risk | Exposure assuming relevant controls are absent or ineffective. |
| Current Risk | Exposure considering existing controls and their evidenced effectiveness. |
| Target Residual Risk | Expected exposure after planned treatment is completed and verified. |

### Likelihood Scale
Assess the probability that the scenario occurs within the stated assessment horizon. Use the most relevant evidence, including incidents, threat intelligence, exposure, control reliability, change rate, and expert judgment.

| Score | Label | Frequency Guide | Decision Description |
|---|---|---|---|
| 1 | Rare | Less than once in 10 years | Conceivable but requires an unusual combination of conditions; no relevant occurrence or strong threat activity. |
| 2 | Unlikely | Once in 5–10 years | Plausible but limited exposure, capability, or opportunity; controls are generally reliable. |
| 3 | Possible | Once in 2–5 years | Credible scenario with known exposure or precedent; controls reduce but do not remove opportunity. |
| 4 | Likely | At least annually | Expected under current conditions; active threats, recurring failures, or material control weakness exist. |
| 5 | Almost Certain | Multiple times per year | Ongoing or imminent exposure; event is recurring, actively exploited, or controls are substantially ineffective. |

Frequency guides are calibration aids, not automatic scores. Record the assessment horizon and material assumptions.

### Impact Scale
Assess the highest credible consequence across the impact dimensions below. When several lower impacts combine into a materially greater consequence for the organization, document the aggregation.

| Score | Label | Business Consequence |
|---|---|---|
| 1 | Negligible | Local inconvenience; no material service, legal, financial, safety, privacy, or reputational consequence. |
| 2 | Minor | Limited disruption or loss managed within normal operations; minor contractual or internal reporting consequence. |
| 3 | Moderate | Material service degradation, reportable privacy or contractual issue, significant rework, or limited external impact. |
| 4 | Major | Prolonged critical-service disruption, serious legal/regulatory exposure, substantial financial loss, customer harm, or sustained reputational damage. |
| 5 | Severe | Threat to organisational viability, life or safety, licence to operate, systemic critical-service failure, or catastrophic legal, financial, or societal harm. |

Before operational use, the organization shall define quantitative thresholds for its revenue, service commitments, data volumes, safety context, and regulatory environment.

#### Impact Dimensions
- Service availability and operational delivery.
- Confidentiality, privacy, and harm to individuals.
- Integrity of data, decisions, financial reporting, or products.
- Legal, regulatory, and contractual obligations.
- Financial loss, fraud, liability, and recovery cost.
- Safety, environmental, or societal impact where applicable.
- Customer trust, market position, and reputation.
- Strategic objectives and organisational resilience.

### Risk Matrix
Risk score = Likelihood × Impact. Both scales use values from 1 to 5.

| Likelihood ↓ / Impact → | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| 5 | 5 | 10 | 15 | 20 | 25 |
| 4 | 4 | 8 | 12 | 16 | 20 |
| 3 | 3 | 6 | 9 | 12 | 15 |
| 2 | 2 | 4 | 6 | 8 | 10 |
| 1 | 1 | 2 | 3 | 4 | 5 |

#### Risk Levels

| Score | Risk Level | Default Response |
|---|---|---|
| 1–4 | Low | Manage through routine control operation; monitor for change. |
| 5–9 | Medium | Assign treatment or documented acceptance. |
| 10–16 | High | Formal treatment and management escalation required. |
| 17–25 | Critical | Immediate escalation to Top Management; reduce exposure or stop the activity unless explicitly authorised. |

Use only the risk levels Low, Medium, High, and Critical. Asset classification, incident severity, and Business Impact Analysis (BIA) ratings are separate scales. CVSS measures vulnerability severity and sets remediation deadlines only. CVSS does not set the risk level or the acceptance authority. Assess a vulnerability as a risk scenario in its context.

### Risk Evaluation and Prioritisation
Compare the current and target residual risk with the [Risk Acceptance Criteria](risk-acceptance-criteria.md). Prioritise treatment by risk level, then by score. Within the same score, consider velocity, correlated exposure, legal or contractual limits, effects on critical services, and treatment lead time.

The acceptance authority follows the [Risk Acceptance Criteria](risk-acceptance-criteria.md). [Roles and Responsibilities](roles-and-responsibilities.md) defines the roles. A lower authority cannot accept a higher risk.

### Control Effectiveness
Assess control effectiveness separately from the risk score:

| Rating | Criteria |
|---|---|
| Effective | Suitably designed, implemented, evidenced, and consistently operating; no material exceptions. |
| Partially Effective | Generally designed and operating but with limited gaps, inconsistent evidence, or reduced coverage. |
| Ineffective | Material design or operating failure; objective is not reliably achieved. |
| Not Assessed | Evidence is insufficient. Do not assume effectiveness. |

### Confidence
Record assessment confidence as High, Moderate, or Low. Base it on evidence quality, scenario uncertainty, and agreement among relevant experts. This confidence scale is separate from the risk levels. If a High or Critical risk has Low confidence, do not reduce the risk only because evidence is incomplete.

### Completion Instructions

1. Define the scenario, the affected property, and the assessment horizon before scoring.
2. Score likelihood and impact independently with the scales in this record.
3. Document evidence, assumptions, existing controls, and control effectiveness.
4. Calculate inherent, current, and target residual risk without mixing assessment states.
5. Apply the [Risk Acceptance Criteria](risk-acceptance-criteria.md) and record the required authority.
6. Reassess after treatment. Do not subtract control values automatically.
7. Record the results in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md), with the version of these criteria.

The ISMS Manager shall calibrate scores across assessments at least annually, so that results stay consistent and comparable.

### Retention and Protection

Retain the approved criteria and superseded versions for at least the certification cycle plus one additional cycle. Retain the results of each risk assessment as documented information in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md). Keep them according to legal, contractual, audit, and risk-management needs. Protect the integrity of assessments and restrict sensitive threat or vulnerability details.

### Exceptions

An alternative method requires a documented mapping to these risk levels. The ISMS Manager prepares the mapping and the CISO approves it. For a dispute, record both positions and escalate to the acceptance authority for the risk level.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
