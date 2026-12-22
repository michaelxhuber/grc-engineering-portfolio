# Risk Acceptance Criteria

- Type: record
- Requirement: required
- PDCA phase: plan
- Artefact ID: ART-A2EA5787

This record defines when the organization can accept information security risk, who must sign, and which risks require treatment or escalation.

## Framework mapping

- ISO 27001: 6.1.3, 8.3
- NIST RMF: Prepare, Authorize
- SOC 2: CC3.1, CC5.1

## Template

### Purpose

This record defines when the organization can accept information security risk, who must sign, and which risks require treatment or escalation. Acceptance is a conscious business decision, not the absence of a treatment action.

It supports ISO/IEC 27001:2022 6.1.3 f (Risk Owners approve the risk treatment plan and accept residual risk) and 8.3 (retain the results of risk treatment). [Roles and Responsibilities](roles-and-responsibilities.md) defines the roles.

### Scope

Apply these criteria to all risks assessed under the [Risk Management Policy](risk-management-policy.md) and the [Risk Assessment Criteria](risk-assessment-criteria.md), including project, supplier, change, system, exception, and incident-related risks.

### Ownership and Responsibilities

| Role | Responsibilities |
|---|---|
| Top Management (CEO and CFO) | Approve risk appetite in the ISMS Steering Committee. Sign Critical acceptance. |
| Chief Information Security Officer (CISO) | Approve these criteria. Sign High acceptance. Recommend in writing on each Critical request. Report ISMS performance, including aggregate accepted exposure, to Top Management in the ISMS Steering Committee (clause 5.3 b). |
| ISMS Manager | Maintain these criteria. Prepare each acceptance request and record the decision in the risk register. Challenge unsupported acceptance. |
| Risk Owner | Approve the risk treatment plan. Request acceptance and sign it at every risk level. |
| Business Function Head; Accountable Executive | Sign acceptance at the risk levels in the authority table. |
| Legal Counsel; Compliance Officer; Data Protection Officer (DPO) | Identify legal, regulatory, contractual, and data protection obligations that prevent acceptance. |
| Control Owners and Action Owners | Provide treatment feasibility, status, and evidence. |

### Risk Appetite Principles
The organization:

- Has no appetite for knowingly violating law, regulation, binding contractual obligations, or approved ethical commitments.
- Has very low appetite for risks that could cause severe harm to individuals, critical services, or organisational viability.
- May accept limited operational risk where exposure is understood, proportionate to business value, and monitored.
- Prefers sustainable risk reduction over temporary acceptance of recurring control failure.
- Does not treat insurance, outsourcing, or contractual transfer as removal of accountability.

### Acceptance Authority

Risk levels and scores come from the [Risk Assessment Criteria](risk-assessment-criteria.md). CVSS does not set the risk level or the acceptance authority. A vulnerability exception uses the risk level of the vulnerability in context.

The ISMS Manager (R) prepares each acceptance request and records it in the risk register. The risk register is kept in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md). Each role joined by **and** must sign.

| Risk Level | Score | Required Signers (A) | Maximum Acceptance Period | Minimum Review Frequency |
|---|---|---|---|---|
| Low | 1–4 | Risk Owner | 24 months | Annually |
| Medium | 5–9 | Risk Owner **and** Business Function Head | 12 months | Semi-annually |
| High | 10–16 | Risk Owner **and** CISO **and** Accountable Executive | 6 months | Quarterly |
| Critical | 17–25 | Top Management, recorded in ISMS Steering Committee minutes, **and** Risk Owner. Normally not accepted. | 90 days | Monthly |

The risk acceptance RACI in [Roles and Responsibilities](roles-and-responsibilities.md) lists the roles that the ISMS Manager consults (C) and informs (I) for each risk level.

1. Critical risk is normally not accepted. An exceptional acceptance lasts no more than 90 days and needs an active reduction plan.
2. Top Management and the Risk Owner sign Critical acceptance. The ISMS Manager records the decision in ISMS Steering Committee minutes.
3. A higher authority can accept a lower risk. A lower authority cannot accept a higher risk.
4. Acceptance ends when its period ends. A new acceptance needs a new decision.
5. Review each accepted risk at least at the minimum review frequency for its risk level.
6. The ISMS Manager reports all open acceptances at each management review under clause 9.3.

These factors can raise the required authority to that of a higher risk level: legal exposure, concentration or cumulative risk, customer commitments, low assessment confidence, or potential severe impact.

### Acceptance Conditions
A risk can be accepted only when:

1. The scenario, affected objectives, inherent risk, current controls, and residual exposure are documented.
2. The assessment uses the approved criteria and is current.
3. The Risk Owner has approved the risk treatment plan (ISO/IEC 27001 6.1.3 f).
4. Treatment alternatives, cost, feasibility, and expected benefit are documented.
5. Legal Counsel, the Compliance Officer, or the DPO, as relevant, has reviewed the applicable obligations.
6. Each signer has the required authority and no conflict of interest in the risk (see [Segregation of Duties Control](segregation-of-duties-control.md)).
7. Monitoring indicators, review date, and expiry are defined. Each material assumption behind the decision is recorded with the date and evidence of its last confirmation and the event that invalidates it.
8. Each compensating control or temporary action has an owner and evidence.
9. Related risks do not create unacceptable aggregate exposure.

### Risks Not Eligible for Routine Acceptance
- Deliberate or continuing violation of law or binding contract.
- Critical risk without an active reduction plan and Top Management acceptance.
- Risk with no accountable Risk Owner.
- Risk based on knowingly false, stale, or materially incomplete information.
- A control exception shown as accepted when the underlying business risk is not assessed.
- Repeated renewal used to avoid a feasible permanent treatment.

### Acceptance Record
| Field | Required Entry |
|---|---|
| Risk ID and scenario | [Reference, scenario, affected objectives or assets] |
| RS ID | [Required. RS-xx from the [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md)] |
| Current and residual risk | [Likelihood, impact, score, risk level, confidence] |
| Controls | [Existing and compensating controls; effectiveness] |
| Alternatives and rationale | [Modify, avoid, share, retain; why residual exposure is justified] |
| Treatment plan approval | [Risk Owner, date] |
| Obligations reviewed | [Law, regulation, contract, privacy, safety; reviewer] |
| Consulted and informed | [Roles, dates] |
| Assumptions | [For each material assumption: the assumption; last confirmed (date and evidence); invalidated by (named event, for example a new access path, a change of signer, or a new tool, connector, or model version for an AI system)] |
| Monitoring and expiry | [Indicators, expiry, next review] |
| Signers | [Name, role, and decision date of each required signer] |
| Recorded by | [ISMS Manager, date] |

### Completion Instructions

1. Record the acceptance after the assessment and before the organization knowingly operates with exposure above routine tolerance. Routine tolerance is the Low risk level (1–4), which the Risk Owner can accept alone.
2. Link the supporting analysis and approvals.
3. Record the decision in the risk register and in the [Results of Risk Treatment Process](results-of-risk-treatment-process.md) (ISO/IEC 27001 8.3).
4. On expiry, reassess the risk. Do not renew the previous decision automatically.
5. When an invalidating event in the Assumptions row occurs, reassess the risk before the next scheduled review. Record which assumption no longer holds.

### Retention and Protection

Retain decisions, supporting assessments, approvals, review evidence, and superseded decisions as results of risk treatment (ISO/IEC 27001 8.3). Keep them for the risk lifecycle plus the applicable audit and limitation period. Restrict sensitive technical or personal information.

### Exceptions

A departure from these criteria requires Top Management approval in the ISMS Steering Committee. When binding obligations can be affected, Legal Counsel, the Compliance Officer, and the DPO review it first.

The ISMS Manager owns and maintains this record. The CISO approves it. The ISMS Manager reviews it at least annually and after a change to risk appetite or the [Risk Assessment Criteria](risk-assessment-criteria.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
