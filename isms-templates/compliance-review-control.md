# Compliance Review Control

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-A79B1368

Ensure regular review confirms that information processing and procedures comply with the organization's information security policies, rules, and standards — so policy is demonstrably followed in practice, not just published.

## Framework mapping

- ISO 27002: 5.36
- NIS2: Article 21(2)(f)
- SOC 2: CC4.1, CC4.2

## Template

### Control Objective

Ensure regular review confirms that information processing and procedures comply with the organization's information security policies, rules, and standards — so policy is demonstrably followed in practice, not just published.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | ISMS Manager (compliance reviews, as given in [Compliance Management Policy](compliance-management-policy.md)); Control Owners and System Owners (self-assessment); Compliance Officer (legal and regulatory requirements input); automated compliance tooling |
| Nature | Detective (compliance review) and corrective (remediation); automated where tooling exists, otherwise manual |
| Trigger / frequency | Scheduled compliance reviews at a defined frequency per policy area; continuous automated checks where available; on significant change |
| Coverage | The information security policy and topic-specific policies, rules, and standards, applied to systems, processes, and personnel in the ISMS scope |
| Required mechanism | Defined review schedule and method per policy area, automated compliance measurement where feasible, recorded findings, corrective-action tracking, trend analysis |
| Key dependencies | [Compliance Management Policy](compliance-management-policy.md), [Information Security Policy](information-security-policy.md), [ISMS Review and Monitoring](isms-review-and-monitoring.md), [Audit Programme](audit-programme.md) (independent assurance), [Legal Compliance Verification](legal-compliance-verification.md) |

### Control Operation

1. Maintain a schedule and method for reviewing compliance with each policy/standard area, by self-assessment, technical compliance checks, or independent review as appropriate.
2. Use automated compliance measurement (configuration baselines, policy-as-code, tooling dashboards) where feasible to increase coverage and reduce manual effort.
3. Conduct the reviews on schedule and on significant change; record compliance status and instances of non-compliance.
4. Analyze non-compliance for trends and recurring/systemic causes rather than treating each instance in isolation.
5. Assign corrective actions for non-compliance with owners and risk-based due dates; verify effectiveness on closure.
6. Escalate material or repeated non-compliance to management via [ISMS Review and Monitoring](isms-review-and-monitoring.md).
7. Feed results into policy improvement where non-compliance indicates an impractical or unclear requirement.

### Evidence

- Compliance review schedule and method per policy area.
- Automated compliance check outputs where applicable.
- Review records with compliance status and non-compliances.
- Corrective-action tracking with effectiveness verification.
- Trend analysis and escalations to management.

### Test Procedure

1. Verify a compliance review schedule and method exist covering the policy set.
2. Confirm reviews ran on schedule for a sample of policy areas, with recorded status.
3. Sample non-compliances and trace corrective actions to closure and effectiveness verification.
4. Assess whether automated compliance tooling is used where feasible and its results acted upon.
5. Confirm material/recurring non-compliance was escalated to management and, where relevant, drove policy improvement.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | The information security policy and topic-specific policies, rules, and standards, applied to systems, processes, and personnel in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Scheduled compliance reviews at a defined frequency per policy area; continuous automated checks where available; on significant change) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Compliance reviews cover the policy set and ran on schedule.
- Non-compliances are recorded, corrected, and effectiveness-verified.
- Automated measurement is used where feasible and acted upon.
- Trends/systemic causes are analyzed, not just point instances.
- Material non-compliance reaches management and improves policy where warranted.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Obligation register currency | Review the legal, regulatory and contractual register | 100% of entries reviewed within 12 months; new obligations assessed within 30 days of becoming known |
| Open deviations | Deviation and exception register review | Zero overdue critical deviations; no more than 3 overdue non-critical deviations |
| Assurance coverage | Map obligations to the controls and tests that evidence them | At least 95% of obligations trace to at least one tested control |

**Measured:** Quarterly. **Evaluated by:** ISMS Manager, reported to the CISO.

Thresholds implement the monitoring requirement of [Compliance Management Policy](compliance-management-policy.md).

### Exceptions and Remediation

A delayed review (resourcing, reorganization) requires documented approval and a revised date within a defined maximum; a policy area shall not go unreviewed beyond its maximum interval. Known material non-compliance left without a corrective action and owner is never acceptable. Where non-compliance is widespread because a requirement is impractical, the corrective action may be to revise the policy via [Compliance Management Policy](compliance-management-policy.md) — but only through controlled change, not silent non-enforcement.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
