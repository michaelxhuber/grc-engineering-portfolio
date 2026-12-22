# ICT Continuity Readiness Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-2C7A1559

Ensure ICT services can be recovered within the recovery time and recovery point objectives (RTO/RPO) derived from the business impact analysis — the technology readiness that makes business continuity commitments achievable.

## Framework mapping

- ISO 27002: 5.30
- NIS2: Article 21(2)(c)
- SOC 2: CC9.1, A1.2, A1.3

## Template

### Control Objective

Ensure ICT services can be recovered within the recovery time and recovery point objectives (RTO/RPO) derived from the business impact analysis — the technology readiness that makes business continuity commitments achievable.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Manager. The Business Continuity Manager confirms alignment with the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md). The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Manager (ICT continuity plans, ICT recovery capability, and coordination of ICT recovery, as given in [Business Continuity Policy](business-continuity-policy.md) and [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md)); IT Operations Manager (platform and network recovery); System Owners (application recovery); Business Continuity Manager (BCMS alignment and exercises) |
| Nature | Preventive (recovery architecture, plans) and detective (readiness testing); hybrid |
| Trigger / frequency | Plans updated on BIA or architecture change; recovery testing per the exercise programme with every critical ICT service tested within its defined cycle |
| Coverage | ICT services supporting prioritized activities from the BIA: infrastructure, platforms, applications, data, network, and dependent cloud/supplier services |
| Required mechanism | Service-level RTO/RPO targets traced to the BIA, documented [ICT Continuity Plans](ict-continuity-plans.md), recovery infrastructure sized to targets, tested failover and restore, defined invocation and escalation |
| Key dependencies | [Business Impact Analysis (BIA)](business-impact-analysis-bia.md) outputs, [Backup Policy](backup-policy.md) and [Information Backup Verification](information-backup-verification.md), [Redundancy for Information Processing Facilities](redundancy-for-information-processing-facilities.md), [Business Continuity Exercise Programme](business-continuity-exercise-programme.md), supplier continuity commitments |

### Control Operation

1. Derive RTO/RPO per ICT service from the current BIA; record them with the System Owner and keep them traceable to the business activities they serve.
2. Maintain [ICT Continuity Plans](ict-continuity-plans.md) per critical service: recovery sequence, dependencies, technical steps, roles, invocation criteria, and communication.
3. Implement recovery capability sized to the targets (replication, standby capacity, backup/restore paths, alternative connectivity); validate supplier and cloud services support the targets contractually and technically.
4. Test recovery per the exercise cycle: restore from backup, failover, and where feasible full-service recovery; measure achieved RTO/RPO against targets.
5. Track readiness gaps (targets not met, untested services, expired capacity assumptions) as risks with owners and remediation dates.
6. Update plans and capability after material change (architecture, provider, BIA revision) and after every invocation or test finding.
7. Report readiness status — coverage, last-test dates, achieved vs. target RTO/RPO — to the Business Continuity Manager and management review.

### Evidence

- RTO/RPO register per ICT service traced to BIA activities.
- Current ICT continuity plans with version history.
- Recovery test records: scope, achieved RTO/RPO, deviations, sign-off.
- Capacity and replication configuration supporting the targets.
- Supplier continuity commitments for dependent services.
- Readiness gap register with remediation tracking.

### Test Procedure

1. Reconcile prioritized BIA activities to ICT services with assigned RTO/RPO; investigate services without targets or targets without BIA basis.
2. Sample critical services and inspect their continuity plans for currency, dependency completeness, and executable technical detail.
3. Review recovery test results for the sample: achieved vs. target RTO/RPO, deviations, and remediation.
4. Witness or re-perform a restore/failover for a sampled service where feasible.
5. Verify supplier-dependent services have contractual continuity commitments consistent with the targets.
6. Check the readiness gap register: known gaps owned, dated, and progressing.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | ICT services supporting prioritized activities from the BIA: infrastructure, platforms, applications, data, network, and dependent cloud/supplier services |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Plans updated on BIA or architecture change; recovery testing per the exercise programme with every critical ICT service tested within its defined cycle) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Every prioritized activity's ICT services carry BIA-traceable RTO/RPO targets.
- Sampled plans are current and executable by someone other than their author.
- Tests within the cycle demonstrate targets met, or gaps are registered with owned remediation.
- Witnessed recovery achieves the documented objectives.
- Supplier commitments cover dependent services at the required levels.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Continuity coverage | Reconcile critical processes against current BIA and plan versions | 100% of critical processes hold a BIA and plan reviewed within 12 months |
| Exercise programme | Exercise schedule and reports | At least one exercise per critical process per year; at least 90% of exercise actions closed within 60 days |
| Recovery objectives | Compare exercise and incident results against agreed RTO and RPO | At least 90% of exercises meet the agreed RTO and RPO; any miss raises a corrective action |

**Measured:** Quarterly, and after every exercise or activation. **Evaluated by:** Business Continuity Manager, reported to Top Management.

Thresholds implement the monitoring requirement of [Business Continuity Policy](business-continuity-policy.md).

### Exceptions and Remediation

Services whose recovery capability cannot yet meet targets require a registered gap with interim workaround, risk acceptance under [Risk Acceptance Criteria](risk-acceptance-criteria.md), and a funded remediation date — silent divergence between promised and achievable recovery is never acceptable. A failed recovery test shall be remediated and re-tested within the defined service level; if the target itself is unachievable, trigger a BIA/strategy review rather than quietly relaxing the target.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
