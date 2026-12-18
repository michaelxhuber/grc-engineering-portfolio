# Information Security Risk Scenario Catalogue

- Type: record
- Requirement: required
- PDCA phase: plan
- Artefact ID: ART-6FAE12B1

This record lists the information security risk scenarios that the organization uses to identify risks and to select controls.

## Framework mapping

- ISO 27001: 6.1.2, 6.1.3, 8.2
- NIST CSF: ID.RA
- NIST RMF: Select

## Template

### Purpose

This record lists the information security risk scenarios that the organization uses to identify risks and to select controls. Each scenario has a stable identifier (RS-xx). Controls and procedures cite these identifiers in their `risk_ref` field to show which risk they treat.

The catalogue supports ISO/IEC 27001:2022 6.1.2 c (identify the risks to the confidentiality, integrity, and availability of information), 6.1.3 b and c (determine the necessary controls and compare them with Annex A), and 8.2 (risk assessment at planned intervals and on significant change).

The catalogue does not assess risk. An assessment gives the likelihood, impact, risk level, Risk Owner, and review date for one organisation at one time. [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) holds the assessments, so this catalogue has no scores, no owners, and no dates.

The catalogue makes control selection in the [Statement of Applicability (SoA)](statement-of-applicability-soa.md) traceable. Each applicable control answers a scenario, except the five controls that operate the management system (see the table of controls without a scenario below). Each scenario has at least one control.

### Scope

The catalogue covers risks to all information assets, systems, processes, and personnel in the ISMS boundary that the [Scope of the ISMS](scope-of-the-isms.md) defines. It maps each scenario to ISO/IEC 27001:2022 Annex A, so that coverage shows in both directions. Each scenario is specific enough to select a control against it, but it is not a single finding.

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain the catalogue; add or retire a scenario | ISMS Manager | Chief Information Security Officer (CISO) | None | None |
| Confirm the control-to-scenario mapping | Control Owner | CISO | ISMS Manager | None |
| Review coverage at least annually and after a reassessment trigger | ISMS Manager | CISO | None | None |

[Roles and Responsibilities](roles-and-responsibilities.md) defines the roles. The catalogue is an ISMS record, so the record rule in its documentation ownership table applies: the ISMS Manager maintains, the CISO approves, and no role is consulted or informed. A Control Owner who confirms a mapping consults the ISMS Manager, because the ISMS Manager owns the catalogue. The [Risk Assessment Criteria](risk-assessment-criteria.md) assign the roles that assess each scenario and identify its Risk Owner (6.1.2 c).

### How to Use This Catalogue

1. **Select a control.** Record the identifiers of the scenarios that the control reduces in its `risk_ref` field. If a control treats no scenario, the control is not necessary or a scenario is missing. Decide which before you publish the control.
2. **Assess the risks.** Assess each applicable scenario against the [Risk Assessment Criteria](risk-assessment-criteria.md), and confirm its affected properties. Record the result in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) with an instance identifier and the RS identifier. An instance identifier refines a catalogue identifier and does not replace it, so `risk_ref` can hold both.
3. **Treat a risk.** Each [Risk Treatment Plan](risk-treatment-plan.md) entry cites the instance identifier. The instance identifier leads to the scenario, and the scenario leads to the controls that cite it in `risk_ref`. This chain makes the treatment decision auditable.
4. **Handle a nonconformity.** A finding under the [Corrective Action Procedure](corrective-action-procedure.md) cites the affected control. The `risk_ref` of the control shows which risk the failure exposed.

### Risk Scenario Catalogue

| Risk ID | Risk Scenario | Affected Asset Class | Primary Annex A Controls | Properties |
|---|---|---|---|---|
| RS-01 | Privileged credential compromise gives an attacker administrative reach over systems and data | Identities and access management | A.5.15, A.5.16, A.5.17, A.5.18, A.8.2, A.8.3, A.8.5, A.8.18 | C, I, A |
| RS-02 | Access rights persist past entitlement because a leaver or mover event is not processed | Identities and access management | A.5.11, A.5.16, A.5.18, A.6.5, A.8.3 | C, I |
| RS-03 | A person misuses legitimate access, deliberately or through negligence | People | A.5.3, A.5.10, A.6.1, A.6.2, A.6.4, A.6.6 | C, I, A |
| RS-04 | Social engineering deceives a person into acting against the organisation's interest | People | A.6.3, A.8.7, A.8.23 | C, I |
| RS-05 | A supplier or service provider is compromised and the effect cascades inward | Supplier relationships | A.5.19, A.5.20, A.5.22 | C, I, A |
| RS-06 | The software or model supply chain is subverted through a dependency, build pipeline, or ICT component | Software and development | A.5.21, A.8.4, A.8.19, A.8.28, A.8.30 | C, I, A |
| RS-07 | A cloud service misconfiguration exposes data or the management plane | Cloud services | A.5.23, A.8.9 | C, I, A |
| RS-08 | An unknown or unsanctioned service holds organisational information | Information assets | A.5.9, A.5.10, A.5.23 | C |
| RS-09 | An unpatched technical vulnerability is exploited on an exposed system | Infrastructure | A.5.7, A.8.8, A.8.9 | C, I, A |
| RS-10 | Malware or ransomware encrypts, exfiltrates, and disrupts operations | Infrastructure and information | A.5.29, A.8.7, A.8.13, A.8.16 | C, I, A |
| RS-11 | Information is disclosed in transfer, or sent to the wrong party | Information assets | A.5.12, A.5.13, A.5.14, A.8.12, A.8.24 | C |
| RS-12 | Personal data is processed unlawfully or beyond its stated purpose | Personal data | A.5.34, A.8.11, A.8.33 | C, I |
| RS-13 | Information is retained beyond its lawful period, or destroyed while still required | Information and media | A.5.33, A.7.10, A.7.14, A.8.10 | C, A |
| RS-14 | A critical service or facility becomes unavailable | Facilities and services | A.5.29, A.5.30, A.7.5, A.7.11, A.7.12 | A |
| RS-15 | Recovery fails at the moment it is needed, because backups are incomplete or untested | Information and services | A.5.30, A.8.13, A.8.14 | I, A |
| RS-16 | Capacity exhaustion degrades or denies critical services | Infrastructure | A.8.6 | A |
| RS-17 | An unauthorised or defective change destabilises production or removes a control | Systems and configuration | A.8.9, A.8.31, A.8.32 | I, A |
| RS-18 | Insecure development ships an exploitable defect into production | Software and development | A.5.8, A.8.25, A.8.26, A.8.27, A.8.28, A.8.29, A.8.33 | C, I, A |
| RS-19 | Unauthorised physical access is gained to premises, equipment, or media | Facilities and equipment | A.7.1, A.7.2, A.7.3, A.7.4, A.7.6, A.7.7, A.7.8, A.7.13 | C, I, A |
| RS-20 | Security events go undetected or unactioned because monitoring or logging is incomplete | Detection capability | A.5.25, A.8.15, A.8.16, A.8.17 | C, I, A |
| RS-21 | Legal, statutory, regulatory, or contractual obligations are breached | Compliance obligations | A.5.31, A.5.32, A.5.35, A.5.36 | C, I, A |
| RS-22 | Incident response fails, or a mandatory notification deadline is missed | Incident response capability | A.5.5, A.5.6, A.5.24, A.5.26, A.5.27, A.5.28, A.6.8 | C, I, A |
| RS-23 | An autonomous or agentic system takes action beyond its authorisation | AI and automation | A.5.36, A.8.2, A.8.16 | C, I, A |
| RS-24 | Assets operate outside controlled premises, beyond the reach of physical and network controls | Endpoints and remote work | A.6.7, A.7.9, A.8.1 | C, I, A |
| RS-25 | A single compromise moves laterally because the network is insufficiently segregated | Network | A.8.20, A.8.21, A.8.22, A.8.23 | C, I, A |
| RS-26 | A person with management authority overrides, bypasses, or approves a control for their own benefit | Governance and approval processes | A.5.3, A.5.18, A.5.35, A.5.36, A.8.15 | C, I |
| RS-27 | A privileged user misuses access to create, change, or approve transactions or data for personal gain | Identities and access management | A.5.3, A.5.18, A.6.4, A.8.2, A.8.16, A.8.18 | C, I |
| RS-28 | A forged request, for example business email compromise, diverts a payment or changes supplier bank details | Payment and supplier processes | A.5.3, A.5.14, A.6.3, A.8.5 | I |
| RS-29 | A person changes or deletes records or logs to hide a fraud | Records and logs | A.5.28, A.5.33, A.8.15, A.8.16, A.8.17 | I |

Properties shows the properties that a scenario normally affects (6.1.2 c): C is confidentiality, I is integrity, and A is availability.

RS-23 goes beyond ISO/IEC 27001:2022, so its Annex A mapping is small. The [AI Agent Governance Control](ai-agent-governance-control.md) and the [AI Supply Chain Security Control](ai-supply-chain-security-control.md) treat it directly. Select the control against the risk, not against the clause.

RS-26 to RS-29 are fraud scenarios. The fraud risk step in the [Risk Assessment Criteria](risk-assessment-criteria.md) uses them to assess the fraud factors and management override of controls. RS-26, RS-27, and RS-28 cite A.5.3, which [Segregation of Duties Control](segregation-of-duties-control.md) implements. These scenarios cite only controls that other scenarios already cite, so the coverage count below does not change.

### Control Set Coverage

This section compares the necessary controls with Annex A, so that no necessary control is omitted (6.1.3 c).

The catalogue covers **88 of the 93 ISO/IEC 27001:2022 Annex A controls**. Five controls have no scenario on purpose. They make up the management system that selects, operates, and reviews all other controls:

| Control | Name | Why it carries no scenario |
|---|---|---|
| A.5.1 | Policies for information security | Sets the governance framework. Clause 5.2 requires it for all risks. |
| A.5.2 | Information security roles and responsibilities | Assigns accountability for the ISMS. Each risk treatment needs it first. |
| A.5.4 | Management responsibilities | Does the leadership duties of clause 5.1. |
| A.5.37 | Documented operating procedures | Makes the operation of all controls repeatable. It does not reduce one exposure. |
| A.8.34 | Protection of information systems during audit testing | Controls how audit testing is done. |

`.kb/scripts/check-isms-standards-semantics.py` checks the coverage against the [Statement of Applicability (SoA)](statement-of-applicability-soa.md). The check fails if an applicable control outside these five has no scenario, or if a scenario cites a control that is not applicable in the SoA.

### Completion Instructions

Use the catalogue as published. On instantiation, do not change the scenario text to describe assessed exposure. Assess each scenario against the [Risk Assessment Criteria](risk-assessment-criteria.md) and record the result in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md).

1. Review the catalogue at least annually, before the annual risk reassessment (8.2).
2. Also review the catalogue after each reassessment trigger in the [Risk Assessment Criteria](risk-assessment-criteria.md).
3. In each review, record whether the catalogue still supports effective control selection.
4. Add a scenario only when an exposure has no scenario here. Give it the next free identifier.
5. Retire a scenario only when its activity or asset class has left the ISMS scope. To mark the row as retired, start the scenario text with "Retired:" and set the Properties cell to "—". Keep the Annex A controls in the row. Do not delete the row or reuse the identifier. The identifier stays valid for `risk_ref`, because other artefacts cite it.
6. Record the reason for each change in the change history.

### Retention and Protection

Keep the catalogue in the approved ISMS repository under change control. Restrict access according to its classification. Keep superseded versions for the period in the records retention requirements of the organization, because each control selection uses the catalogue version that was current at that time. [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) retains the results of each risk assessment (8.2).

### Exceptions

A control or procedure without `risk_ref` is a nonconformity, unless it operates the management system and does not treat a risk. Only these seven artefacts are exempt: four controls and three procedures. The four controls are [Management Responsibilities Control](management-responsibilities-control.md) (A.5.4), [Documented Procedures Control](documented-procedures-control.md) (A.5.37), [Audit Testing Security Control](audit-testing-security-control.md) (A.8.34), and [ISMS Review and Monitoring](isms-review-and-monitoring.md). The three procedures are [Internal Audit Procedure](internal-audit-procedure.md), [Management Review Procedure](management-review-procedure.md), and [Corrective Action Procedure](corrective-action-procedure.md). `.kb/scripts/check-isms-standards-semantics.py` holds this fixed list.

A scenario with no applicable control is an accepted risk or a gap in the [Statement of Applicability (SoA)](statement-of-applicability-soa.md). Record an accepted risk with its rationale and expiry in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md). Acceptance cannot cover a deliberate or continuing violation of law or a binding contract, as given in [Risk Acceptance Criteria](risk-acceptance-criteria.md). The SoA applies the same limit to an exclusion. The [Risk Acceptance Criteria](risk-acceptance-criteria.md) set the acceptance authority, the maximum period, and the review frequency. Resolve each case before the next SoA review.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
