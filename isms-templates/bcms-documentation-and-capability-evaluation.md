# BCMS Documentation and Capability Evaluation

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-A33F9773

Ensure business continuity documentation and capabilities are evaluated at planned intervals and after disruptions, exercises, and significant change — so the BCMS reflects reality and continuity capability is demonstrably maintained, not merely documented once.

## Framework mapping

- ISO 22301: 8.6
- SOC 2: CC4.1, A1.3

## Template

### Control Objective

Ensure business continuity documentation and capabilities are evaluated at planned intervals and after disruptions, exercises, and significant change — so the BCMS reflects reality and continuity capability is demonstrably maintained, not merely documented once.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Business Continuity Manager |
| Operator | BC coordinators, plan and strategy owners, supplier-relationship owners |
| Nature | Detective (evaluation) and corrective (drives update); manual, cyclical |
| Trigger / frequency | At planned review intervals (at least annually per artefact); additionally after exercises, incidents, activations, and significant organizational, supplier, or regulatory change |
| Coverage | BIA, risk assessment, strategies, solutions, plans, and procedures of the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) family, plus the continuity capability of relevant partners and suppliers |
| Required mechanism | Documentation review schedule, evaluation against legal/regulatory/contractual and internal requirements, supplier capability assessment, recorded findings, tracked updates |
| Key dependencies | [Business Continuity Policy](business-continuity-policy.md), [Documents and Records Policy](documents-and-records-policy.md), [Supplier Management Policy](supplier-management-policy.md) (partner/supplier capability), [Business Continuity Exercise Programme](business-continuity-exercise-programme.md), [Compliance Management Policy](compliance-management-policy.md) |

### Control Operation

1. Maintain a review schedule for all BC documentation (BIA, RA, strategies, solutions, plans, procedures) with defined intervals and owners.
2. Evaluate each artefact at its interval and after triggering events for currency, accuracy, and continued fitness against the organization's requirements.
3. Evaluate the continuity capability of relevant partners and suppliers (attestations, their test results, contractual recovery commitments) per the [Supplier Management Policy](supplier-management-policy.md).
4. Check documentation against applicable legal, regulatory, contractual, and internal policy requirements; record compliance gaps.
5. Record evaluation findings (reviews, analyses, exercise and test results, post-incident reports, performance evaluations) with assigned corrective actions and due dates.
6. Update documentation and procedures promptly after evaluations, incidents, activations, and significant change; maintain version control per the [Documents and Records Policy](documents-and-records-policy.md).
7. Report evaluation status, supplier capability concerns, and overdue updates to management review.

### Evidence

- Documentation review schedule with intervals and owners.
- Completed evaluation records for the period (reviews, post-incident reports, performance evaluations).
- Supplier/partner capability evaluation evidence.
- Compliance checks against legal, regulatory, and internal requirements.
- Update log linking findings to documentation changes with dates.
- Management reporting of evaluation outcomes.

### Test Procedure

1. Verify the review schedule covers all BC documentation with defined intervals and owners.
2. Sample artefacts and confirm they were evaluated at their interval and after relevant triggering events.
3. Inspect supplier/partner capability evaluations for the critical dependencies; verify currency and findings handling.
4. Review a sample of findings and trace them to documentation updates within the defined timeframe.
5. Check the compliance evaluation against current legal/regulatory requirements and verify gaps are owned and remediated.
6. Confirm evaluation outcomes and overdue items reached management review.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | BIA, risk assessment, strategies, solutions, plans, and procedures of the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) family, plus the continuity capability of relevant partners and suppliers |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At planned review intervals (at least annually per artefact); additionally after exercises, incidents, activations, and significant organizational, supplier, or regulatory change) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- All BC documentation was evaluated at its planned interval and after triggering events; lapses are documented exceptions.
- Critical supplier/partner continuity capability is evaluated and current.
- Findings are linked to timely documentation updates under version control.
- Compliance gaps are identified, owned, and remediated.
- Evaluation status, including overdue updates, is visible to management review.

### Exceptions and Remediation

A delayed review (resource constraint, pending reorganization) requires documented approval, a revised date within a defined maximum, and shall not let a critical artefact exceed its maximum review interval. Operating on continuity documentation known to be outdated after a significant change is never an acceptable standing state. A supplier found unable to meet its continuity commitment shall trigger risk treatment via the [Supplier Management Policy](supplier-management-policy.md) and a [Business Continuity Strategy Review](business-continuity-strategy-review.md) where the dependency is critical.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
