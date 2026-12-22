# Results of Risk Treatment Process

- Type: record
- Requirement: required
- PDCA phase: check
- Artefact ID: ART-03CCD7F1

This record holds the results of the information security risk treatment of the organization.

## Framework mapping

- ISO 27001: 8.3, 6.1.3, 9.1
- NIS2: Article 21(2)(a), Article 20, Article 21(1), Article 21(4)
- NIST CSF: ID.RA-06, RS.MI, GV.RR, GV.PO, DE.CM
- NIST RMF: Select
- SOC 2: CC5.1

## Template

### Purpose

This record holds the results of the information security risk treatment of the organization. It is the documented information that ISO/IEC 27001:2022 8.3 requires the organization to retain.

For each treated risk, the record shows the treatment option, the controls, the implementation status, the verified residual risk, and the acceptance decision. The [Risk Treatment Plan](risk-treatment-plan.md) holds the planned actions (6.1.3 e). This record holds what the treatment achieved.

The record also supports 6.1.3 f (the Risk Owner approves the plan and accepts the residual risk) and 9.1 (evaluate whether the treatment is effective).

### Scope

This record covers each risk in [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) with the decision Treat, Avoid, Share, or Accept. It applies to all risks within the [Scope of the ISMS](scope-of-the-isms.md).

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain this record | ISMS Manager | Chief Information Security Officer (CISO) | None | None |
| Approve this record before each management review | ISMS Manager | CISO | None | None |
| Report treatment status and effectiveness evidence | Action Owner | Risk Owner | Control Owner | ISMS Manager |
| Accept residual risk (6.1.3 f) | ISMS Manager | Signers in the [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the residual risk level | As in the risk acceptance RACI | As in the risk acceptance RACI |

[Roles and Responsibilities](roles-and-responsibilities.md) defines the roles. The first two rows apply its rule for ISMS registers and records. The last row applies its risk acceptance RACI. The CISO does not accept a risk alone at any level.

### Treatment Options

The [Risk Treatment Plan](risk-treatment-plan.md) defines the four options: Modify, Avoid, Share, and Retain. Share does not remove the accountability of the organization. Retain is an acceptance and needs the signers for the risk level.

### Treatment Results

Record one row for each treated risk. Use the Risk ID and the RS ID from [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md). Use the risk levels and the scores of the [Risk Assessment Criteria](risk-assessment-criteria.md). Cite only controls that are applicable in the [Statement of Applicability (SoA)](statement-of-applicability-soa.md).

| Risk ID | RS ID | Current Risk | Option | Rationale | Annex A Controls | Action Owner | Status and Date | Verified Residual Risk | Effectiveness Evidence | Accepted By | Acceptance Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [R-###] | [RS-xx] | [L×I = score, level] | [Modify / Avoid / Share / Retain] | [Why this option] | [A.x.y] | [Role] | [Planned / Active / Blocked / Complete; date] | [L×I = score, level, or Not verified] | [Evidence and test result] | [Signers for the residual risk level] | [Date] |
| Example | RS-01 | 3×5 = 15, High | Modify | MFA for all administrator accounts is feasible and reduces the likelihood of credential compromise. | A.5.17, A.8.5 | IT Manager | Complete; [Date] | 1×5 = 5, Medium | MFA coverage report shows 100% of administrator accounts | Risk Owner and Business Function Head | [Date], max. 12 months |
| Example | RS-25 | 1×4 = 4, Low | Retain | Networks security (A.8.20) and network segregation (A.8.22) are Implemented and limit lateral movement. More treatment costs more than its benefit. | A.8.20, A.8.22 | N/A | Complete; [Date] | 1×4 = 4, Low | Firewall rule review report and network segment diagram | Risk Owner | [Date], max. 24 months |
| Example | RS-10 | 3×4 = 12, High | Modify | Offline backups and endpoint protection limit ransomware damage. | A.8.7, A.8.13 | IT Operations Manager | Complete; [Date] | 2×4 = 8, Medium | Restore test and EDR coverage report | Risk Owner and Business Function Head | [Date], max. 12 months |
| Example | RS-04 | 4×3 = 12, High | Modify | Awareness training and web filtering reduce phishing success. | A.6.3, A.8.23 | ISMS Manager | Complete; [Date] | 2×3 = 6, Medium | Phishing simulation click rate against the baseline | Risk Owner and Business Function Head | [Date], max. 12 months |
| Example | RS-05 | 3×3 = 9, Medium | Share | Contract security clauses and supplier reviews move part of the impact to the supplier. | A.5.19, A.5.20 | Legal Counsel | Active; [Date] | Not verified | Pending: signed contract clauses | N/A until verified | N/A |
| Example | RS-19 | 2×4 = 8, Medium | Modify | Badge access to the server room reduces unauthorised entry. | A.7.2, A.7.3 | Facilities Manager | Complete; [Date] | 1×4 = 4, Low | Badge log review | Risk Owner | [Date], max. 24 months |
| Example | RS-24 | 2×2 = 4, Low | Retain | The implemented endpoint controls keep the risk Low. More treatment costs more than its benefit. | A.8.1 | N/A | Complete; [Date] | 2×2 = 4, Low | MDM compliance report | Risk Owner | [Date], max. 24 months |

The rows labelled Example are not treatment results. Delete them on instantiation.

#### Column Rules

1. **Current Risk.** Copy the current risk from [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md).
2. **Annex A Controls.** Cite controls that the [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md) lists for the RS ID. For Retain, cite only controls with the SoA status Implemented.
3. **Verified Residual Risk.** Reassess the risk after the treatment is complete. Do not subtract control values automatically. Until the evidence confirms the effect, write Not verified.
4. **Accepted By.** The [Risk Acceptance Criteria](risk-acceptance-criteria.md) set the signers, the maximum period, and the review frequency for the residual risk level. A higher authority can accept a lower risk. A lower authority cannot accept a higher risk.
5. **Critical residual risk.** Critical risk is normally not accepted. Escalate it to Top Management at once, as the [Risk Acceptance Criteria](risk-acceptance-criteria.md) require.

### Residual Risk Summary

Count each treated risk once, at its verified residual risk level. Count a risk that is not verified under Awaiting Verification. Leave the counts blank until instantiation. Do not count Example rows.

| Risk Level | Score | Count | Accepted | Awaiting Acceptance | Treatment Overdue |
|---|---|---:|---:|---:|---:|
| Critical | 17–25 | | | | |
| High | 10–16 | | | | |
| Medium | 5–9 | | | | |
| Low | 1–4 | | | | |
| Awaiting Verification | N/A | | N/A | N/A | |
| **Total** | | | | | |

### Monitoring and Evaluation

The ISMS Manager updates the status of each row when an action is complete or late. The Risk Owner confirms that the effectiveness evidence supports the verified residual risk (9.1).

The Monitoring Specification in [ISMS Review and Monitoring](isms-review-and-monitoring.md) sets the indicators, the method, the frequency, and the thresholds for treatment progress and acceptance discipline. This record supplies the data.

The ISMS Manager gives the approved results to the [Management Review Procedure](management-review-procedure.md) (ISO/IEC 27001:2022 9.3.2). The input includes the residual risk summary, the overdue treatments, and all open acceptances.

### Completion Instructions

1. Add a row when the [Risk Treatment Plan](risk-treatment-plan.md) starts a treatment, or when the Risk Owner decides to retain a risk.
2. Update the row at each status change.
3. Record the verified residual risk only after the effectiveness evidence is available.
4. Link the acceptance record. The [Risk Acceptance Criteria](risk-acceptance-criteria.md) define its fields.
5. Use N/A with a reason where a field does not apply.

### Retention and Protection

Store the completed record in the approved ISMS repository. Keep superseded versions, because each acceptance uses the results that were current at that time. Retain them according to the records retention requirements of the organization and the applicable legal, regulatory, and contractual obligations. Restrict access according to the classification of this record.

### Exceptions

If an action cannot be complete by its target date, the Action Owner tells the Risk Owner and the ISMS Manager. The Risk Owner records the cause and the compensating measures in the [Risk Treatment Plan](risk-treatment-plan.md). The current risk stays open until the action is complete. Approval of the treatment plan is not risk acceptance. Exposure above routine tolerance needs acceptance before the exposure starts. The signers for its current risk level in the [Risk Acceptance Criteria](risk-acceptance-criteria.md) sign this acceptance. The acceptance is valid until its expiry or the target date, whichever is first. Each extension needs a new acceptance decision. The CISO cannot approve this exception alone.

### Review and Approval

The ISMS Manager reviews this record at least quarterly and after each change to the [Risk Treatment Plan](risk-treatment-plan.md). The CISO approves the record before each management review.

| Role | Duty | Name | Date | Signature |
|---|---|---|---|---|
| ISMS Manager | Prepares the record | | {Today's Date} | |
| CISO | Approves the record | | {Today's Date} | |

This block does not record risk acceptance. The signers that the [Risk Acceptance Criteria](risk-acceptance-criteria.md) require sign each acceptance record, and this record links it.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
