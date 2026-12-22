# Results of Information Security Risk Assessments

- Type: record
- Requirement: required
- PDCA phase: do
- Artefact ID: ART-6330D349

This record holds the results of the information security risk assessments of the organization.

## Framework mapping

- ISO 27001: 6.1.2, 8.2
- CIS Controls v8: 2
- NIS2: Article 21(2)(a), Article 20, Article 21(4)
- NIST CSF: ID.AM, ID.RA, ID.RA-03, ID.RA-04, ID.RA-05, GV.RR, ID.RA-06
- SOC 2: CC3.2, CC3.3

## Template

### Purpose

This record holds the results of the information security risk assessments of the organization. It is the documented information that ISO/IEC 27001:2022 8.2 requires the organization to retain.

Each assessment identifies the risks and their Risk Owners. It analyses consequences and likelihood, determines the risk levels, and prioritises the risks for treatment (ISO/IEC 27001:2022 6.1.2 c to e). The method comes from the [Risk Assessment Criteria](risk-assessment-criteria.md). The [Risk Management Policy](risk-management-policy.md) sets the requirements for the risk process.

### Scope

This record covers all assessments of risks to the confidentiality, integrity, and availability of information within the [Scope of the ISMS](scope-of-the-isms.md). This includes the annual reassessment and each event-driven assessment that the [Risk Assessment Criteria](risk-assessment-criteria.md) define.

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Perform and record an assessment | ISMS Manager | Risk Owner | Assessors and subject-matter experts, Asset Owners, System Owners, Control Owners | Chief Information Security Officer (CISO) |
| Validate scenario, impact, and current risk | Risk Owner | Risk Owner | Control Owners | ISMS Manager |
| Maintain the risk register and this record | ISMS Manager | CISO | None | None |
| Approve the risk register before each management review | ISMS Manager | CISO | None | None |

The first two rows come from the [Risk Assessment Criteria](risk-assessment-criteria.md). The last two rows apply the rule for ISMS registers and records in [Roles and Responsibilities](roles-and-responsibilities.md), which defines the roles.

### Assessment Information

| Field | Entry |
|---|---|
| Assessment ID | [Unique identifier] |
| Assessment type and trigger | [Annual reassessment, or the trigger from the Risk Assessment Criteria] |
| Assessment date and horizon | [Date and period considered] |
| Previous assessment | [Assessment ID and date, or N/A for the first assessment] |
| Criteria version | [Risk Assessment Criteria](risk-assessment-criteria.md) version [x] |
| Catalogue version | [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md) version [x] |
| Participants | [Roles, including subject-matter experts] |
| Assumptions and limitations | [Material uncertainty or evidence that is not available] |

### Risk Register

Record one row for each assessed risk. The Risk ID is the instance identifier. The RS ID is the scenario identifier from the [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md). An instance identifier refines a catalogue identifier and does not replace it.

| Risk ID | RS ID | Risk Scenario | Affected Asset or Objective | Property | Existing Controls and Effectiveness | Inherent Risk | Current Risk | Target Residual Risk | Confidence | Risk Owner | Decision | Acceptance Record and Expiry | Next Review |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [R-###] | [RS-xx] | Because of [condition], [event] may occur, leading to [consequence] for [objective]. | [Asset, service, or objective] | [C, I, A] | [Controls; Effective / Partially Effective / Ineffective / Not Assessed] | [L×I = score, level] | [L×I = score, level] | [L×I = score, level] | [High / Moderate / Low] | [Role] | [Treat / Accept / Avoid / Share] | [Reference and expiry date, or N/A] | [Date] |
| Example | RS-01 | Because of incomplete multi-factor authentication for administrator accounts, a privileged credential may be compromised, leading to unauthorised change and disclosure of customer data. | Identity platform; customer data | C, I, A | Multi-factor authentication: Partially Effective; privileged access review: Effective | 4×5 = 20, Critical | 3×5 = 15, High | 1×5 = 5, Medium | Moderate | [Role with authority over the identity platform] | Treat | N/A | [Date, quarterly for High] |

The row labelled Example is not an assessment result. Delete it on instantiation.

#### Column Rules

1. **Property.** Confirm the catalogue properties for the instance: C (confidentiality), I (integrity), or A (availability).
2. **Risk states.** Use the assessment states and the risk matrix of the [Risk Assessment Criteria](risk-assessment-criteria.md). Use only the risk levels Low (1–4), Medium (5–9), High (10–16), and Critical (17–25).
3. **Confidence.** Record confidence as High, Moderate, or Low, as the [Risk Assessment Criteria](risk-assessment-criteria.md) define. Confidence is not a risk level.
4. **Decision.** Record one decision for each risk:
   - **Treat** (modify), **Avoid**, or **Share**: record the actions in the [Risk Treatment Plan](risk-treatment-plan.md). Sharing does not remove accountability.
   - **Accept** (retain): the [Risk Acceptance Criteria](risk-acceptance-criteria.md) set the signers, the maximum period, and the review frequency for each risk level. Record the acceptance reference and the expiry date.
5. **Next Review.** Review each risk at the frequency that the [Risk Acceptance Criteria](risk-acceptance-criteria.md) set for its risk level.

### Fraud Risk Results

Record the results of the fraud risk step of the [Risk Assessment Criteria](risk-assessment-criteria.md) here. Record each fraud risk as one row in the risk register above, with its RS identifier.

| Field | Entry |
|---|---|
| Processes covered | [Processes in the step, or the affected processes after a trigger] |
| Fraud factors found | [Pressures and incentives, opportunities, and attitudes and rationalisations for each process] |
| Management override of controls | [Each control that a role with authority can bypass, change, or approve for their own benefit, and that role] |
| Conflicts without a compensating control | [Each conflict in the conflict matrix of [Segregation of Duties Control](segregation-of-duties-control.md) with no compensating control, or None] |
| Fraud risks recorded | [Risk ID and RS ID of each fraud risk in the risk register] |
| Consulted roles | [Roles that the ISMS Manager consulted in the step] |
| Given to the Internal ISMS Auditor | [Date when the ISMS Manager gave the management override results] |

### Evaluation and Prioritisation

Compare the current and target residual risk of each row with the [Risk Acceptance Criteria](risk-acceptance-criteria.md). Prioritise treatment by risk level, then by score. Within the same score, apply the factors in the [Risk Assessment Criteria](risk-assessment-criteria.md).

Escalate each Critical risk to Top Management at once, as the [Risk Assessment Criteria](risk-assessment-criteria.md) require.

#### Summary Statistics

Count each risk once, at its current risk level.

| Risk Level | Score | Count | Change Since Previous Assessment | Treat | Accept | Avoid or Share | Review Overdue |
|---|---|---:|---:|---:|---:|---:|---:|
| Critical | 17–25 | | | | | | |
| High | 10–16 | | | | | | |
| Medium | 5–9 | | | | | | |
| Low | 1–4 | | | | | | |
| **Total** | | | | | | | |

#### Significant Changes

| Risk ID | RS ID | Previous Risk Level (Score) | Current Risk Level (Score) | Reason for Change |
|---|---|---|---|---|
| [R-###] | [RS-xx] | [Level (score), or New] | [Level (score), or Closed] | [Incident, control change, new threat, scope change, or recalibration] |

### Management Review Input

The ISMS Manager gives the approved results to the [Management Review Procedure](management-review-procedure.md) (ISO/IEC 27001:2022 9.3.2). The input includes the summary statistics, the significant changes, the High and Critical risks, and all open acceptances.

### Completion Instructions

1. Complete the assessment information before you score a risk.
2. Select the scenario from the catalogue. If no scenario fits, ask the ISMS Manager to add one.
3. Score each assessment state separately. Record the evidence and the assumptions.
4. Ask the Risk Owner to validate the scenario, the impact, and the current risk.
5. Record the decision and link the treatment or acceptance record.
6. Use N/A with a reason where a field does not apply.

### Retention and Protection

Store each completed assessment in the approved ISMS repository. Keep superseded assessments for comparison. Retain them according to the records retention requirements of the organization and the applicable legal, regulatory, and contractual obligations. Restrict access to threat and vulnerability details according to the classification of this record.

### Exceptions

An assessor can adjust a score when new context, such as threat intelligence, changes the likelihood or the impact. Record the adjustment, the reason, and the approver in the register. The Risk Owner approves the adjustment.

When an assessor and a Risk Owner disagree, record both positions. Escalate the dispute to the acceptance authority for the risk level. Top Management decides a disputed Critical assessment in the ISMS Steering Committee, as the [Risk Assessment Criteria](risk-assessment-criteria.md) require.

### Review and Approval

The ISMS Manager reassesses all risks at least annually, before the management review. The ISMS Manager also reassesses the affected risks after each trigger in the [Risk Assessment Criteria](risk-assessment-criteria.md). The CISO approves the register before each management review.

| Role | Duty | Name | Date | Signature |
|---|---|---|---|---|
| ISMS Manager | Prepares the register | | {Today's Date} | |
| CISO | Approves the register | | {Today's Date} | |

This block does not record risk acceptance. The signers that the [Risk Acceptance Criteria](risk-acceptance-criteria.md) require sign each acceptance record, and the register links it.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
