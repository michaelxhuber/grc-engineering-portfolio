# ISMS Review and Monitoring

- Type: control
- Requirement: required
- PDCA phase: check
- Artefact ID: ART-67572178

To provide timely, reliable evidence that the ISMS remains suitable, adequate, effective, aligned with business objectives, and responsive to changes in risk and obligations.

## Framework mapping

- ISO 27001: 9.1, 9.3, 10.1, 10.2
- NIS2: Article 21(2)(a), Article 21(2)(f), Article 21(2)(g), Article 21(4)
- PCI DSS: 12.4
- NIST RMF: Monitor
- NIST CSF: GV.OV
- SOC 2: CC1.2, CC4.1, CC4.2

## Template

### Control Objective

To provide timely, reliable evidence that the ISMS remains suitable, adequate, effective, aligned with business objectives, and responsive to changes in risk and obligations.

### Control Specification

The ISMS Manager owns this control. The Chief Information Security Officer (CISO) approves it.

#### Monitoring Framework
The ISMS Manager shall maintain a monitoring framework covering:

- Progress against [Information Security Objectives](information-security-objectives.md).
- Material risks, risk movement, acceptance expiry, and overdue treatment.
- Control design, operating effectiveness, failures, and remediation.
- Incidents, near misses, vulnerabilities, and threat changes.
- Audit findings, nonconformities, corrective actions, and improvement opportunities.
- Policy exceptions and repeated noncompliance.
- Supplier and cloud assurance for material dependencies.
- Competence, awareness, resources, and capacity.
- Changes to scope, interested parties, legal obligations, technology, and business context.

Each measure shall have one owner, a purpose, a data source, a method, one frequency, a target or threshold, an audience, and an escalation rule. When another artefact already defines a measure, this framework links that artefact and does not define the measure a second time. Vanity metrics or measures that cannot influence a decision shall not be retained merely for reporting volume.

#### Data Quality
Monitoring data shall be:

- Traceable to an authoritative source.
- Collected consistently and at the defined frequency.
- Complete enough for the intended decision.
- Protected from unauthorised alteration.
- Accompanied by limitations, assumptions, or confidence where material.

Manual adjustments shall be documented. Known data-quality failures shall be reported with the metric rather than concealed.

#### Review Cadence
| Review | Frequency | Owner | Required Output |
|---|---|---|---|
| Operational control review | The operating frequency in each control | Control Owner | Exceptions, evidence gaps, corrective actions |
| Risk and treatment review | Quarterly | Risk Owner | Risk movement, overdue treatment, acceptances near expiry |
| Objective review | Quarterly | Action Owner | Measure, target status, and trend of each objective in [Information Security Objectives](information-security-objectives.md) |
| Supplier assurance review | The triggers in [Supplier Security Control](supplier-security-control.md) | Control Owner of [Supplier Security Control](supplier-security-control.md) | Assurance conclusion and actions |
| Internal audit | The risk-based [Audit Programme](audit-programme.md) | Internal ISMS Auditor | Findings and conclusion |
| Management review | The ISO/IEC 27001:2022 clause 9.3 review in 2 of the 4 quarterly ISMS Steering Committee meetings | Top Management | Decisions, resource commitments, improvement actions |

The Risk Owner reviews each risk that the Risk Owner owns. [Risk Acceptance Criteria](risk-acceptance-criteria.md) give the signers and the minimum review frequency of each accepted risk.

Material failures shall be escalated outside the routine cadence.

#### Management Review Inputs
Management review shall consider, as applicable:

- Status of previous actions.
- Changes in external and internal issues and interested-party requirements.
- ISMS performance, including trends in nonconformities, monitoring results, audit results, and objective achievement.
- Risk assessment and treatment status.
- Resource adequacy.
- Relevant stakeholder feedback.
- Opportunities for continual improvement.

#### Management Review Outputs
Outputs shall include decisions and actions concerning:

- Improvement opportunities.
- Necessary ISMS changes.
- Resource needs and priorities.
- Risk-treatment decisions, and risk acceptance decisions that need Top Management under [Risk Acceptance Criteria](risk-acceptance-criteria.md).
- Owners, deadlines, and follow-up arrangements.

### Control Operation

1. The ISMS Manager operates the monitoring framework above. The owner of each measure collects it from its authoritative source at its defined frequency. The ISMS Manager compares each result with its target or threshold and sends the result to its audience. The ISMS Manager records the results in [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md).
2. Control Owners, Risk Owners, and Action Owners do their reviews at the frequency in the Review Cadence table. Each owner records exceptions, evidence gaps, and corrective actions.
3. Threshold breaches and material adverse trends are escalated outside the routine cadence to the accountable owner and, where material, to Top Management.
4. The Internal ISMS Auditor carries out the risk-based [Audit Programme](audit-programme.md) independently of the functions audited. Findings and nonconformities go into [Corrective Action Procedure](corrective-action-procedure.md).
5. Top Management holds the ISO/IEC 27001:2022 clause 9.3 management review in 2 of the 4 quarterly ISMS Steering Committee meetings, and on significant change. The 2 meetings together cover the inputs. The ISMS Manager records the decisions, owners, resources, and deadlines as outputs.
6. Corrective and improvement actions are tracked to closure in a single action tracker and assessed for effectiveness before closure.
7. Changes to ISMS scope, context, interested-party requirements, obligations, or risk that the monitoring surfaces are fed back into the risk assessment, SoA, and objectives.

### Evidence

- Monitoring catalogue with per-measure definitions (owner, source, method, frequency, threshold, audience, escalation).
- The monitoring results for the period in [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md), with their authoritative source evidence.
- Review records of Control Owners, Risk Owners, and Action Owners.
- Internal audit programme, reports, and finding closure ([Audit Programme](audit-programme.md), [Audit Reports](audit-reports.md)).
- Management review inputs, minutes, decisions, and the action tracker ([Results of Management Reviews](results-of-management-reviews.md), [Management Reports](management-reports.md)).
- Escalation records for threshold breaches and material risk.
- Records of ISMS changes triggered by monitoring (scope, objectives, risk treatment).

Authoritative source: the ISMS monitoring registers that the ISMS Manager maintains. Retention follows the [Documents and Records Policy](documents-and-records-policy.md). The ISMS Manager reviews the evidence during operation. Top Management reviews it in the management review.

### Test Procedure

#### Evidence
- Current monitoring catalogue and metric definitions.
- KPI and KRI results in [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md) and their source evidence for a representative period.
- Review records of Control Owners, Risk Owners, and Action Owners.
- Internal audit programme and reports.
- Management review agenda, inputs, minutes, decisions, and action tracker.
- Exceptions, corrective actions, and evidence of escalation.

#### Analysis
1. Confirm that monitoring covers the material components of the ISMS and maps to actual decisions.
2. Sample measures and verify source, calculation, owner, frequency, threshold, and escalation.
3. Trace significant adverse trends to risk updates, corrective action, or management decisions.
4. Confirm that management review received the required inputs and produced explicit outputs.
5. Verify that actions are tracked to closure and effectiveness is assessed.
6. Check that known data-quality limitations were disclosed.

#### Output
- Effectiveness conclusion for the monitoring and review process.
- List of missing, unreliable, stale, or non-actionable measures.
- Traceability matrix from adverse results to decisions and actions.
- Overdue management-review actions and escalation status.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | The full in-scope population defined in Control Specification |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Material ISMS risks, controls, objectives, obligations, and changes are monitored at defined intervals.
- Measures are decision-relevant, reproducible, owned, and supported by reliable evidence.
- Threshold breaches and adverse trends result in timely escalation or action.
- Management review includes required inputs and records explicit decisions, owners, resources, and deadlines.
- Previous actions are followed through and checked for effectiveness.
- No material ISMS weakness is knowingly omitted from reporting.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Assessment currency | Risk register age report from [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) | All risks reassessed at least annually, as [Risk Assessment Criteria](risk-assessment-criteria.md) require. Each risk reviewed at the frequency in [Risk Acceptance Criteria](risk-acceptance-criteria.md). This control does not add a tolerance |
| Treatment progress | Overdue actions by risk level in the [Risk Treatment Plan](risk-treatment-plan.md) | Zero overdue treatment actions for High and Critical risks |
| Acceptance discipline | Review of accepted risks in [Results of Risk Treatment Process](results-of-risk-treatment-process.md) against their expiry dates | Zero risk acceptances in force beyond their approved expiry |

**Measured:** Quarterly. **Analysed by:** ISMS Manager. **Evaluated by:** CISO.

The ISMS Manager analyses these indicators each quarter. The CISO evaluates the results each quarter. Top Management receives the result through the clause 9.3 review. [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md) stores the results. The [Risk Treatment Plan](risk-treatment-plan.md) measures treatment progress each month. This control does not change that monthly measure.

Thresholds implement the monitoring requirement of [Risk Management Policy](risk-management-policy.md).

### Exceptions and Remediation

Missing or unreliable monitoring shall be recorded as a control deficiency with an owner, risk assessment, compensating review where feasible, and target date. Failure to conduct management review or escalate material risk shall be reported directly to Top Management.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
