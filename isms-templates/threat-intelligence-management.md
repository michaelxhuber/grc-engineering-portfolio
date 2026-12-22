# Threat Intelligence Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-EE9EFB62

Ensure threat intelligence is collected, analyzed, and used at strategic, tactical, and operational levels — so that the organization's defenses, risk decisions, and detection are informed by the actual evolving threat landscape rather than assumptions.

## Framework mapping

- ISO 27002: 5.7
- NIS2: Article 21(2)(a)
- SOC 2: CC3.2, CC3.4, CC7.1

## Template

### Control Objective

Ensure threat intelligence is collected, analyzed, and used at strategic, tactical, and operational levels — so that the organization's defenses, risk decisions, and detection are informed by the actual evolving threat landscape rather than assumptions.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | SOC Lead. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | SOC team, coordinated by the SOC Lead (collection, analysis, detection integration); ISMS Manager (strategic intelligence into the risk assessment) |
| Nature | Detective (intelligence collection/analysis) feeding preventive action; hybrid |
| Trigger / frequency | Continuous collection; analysis and dissemination on a defined cadence and on significant threats; source review at a defined frequency |
| Coverage | Strategic (trends, threat actors), tactical (TTPs), and operational (indicators) intelligence relevant to the organization's sector and technology |
| Required mechanism | Curated internal/external intelligence sources, analysis for relevance and actionability, and integration into risk management, detection, vulnerability prioritization, and response |
| Key dependencies | [Hardening Policy](hardening-policy.md) (governing), [Risk Management Policy](risk-management-policy.md) (risk input), [Anomalous Activity Monitoring Control](anomalous-activity-monitoring-control.md) / [Logging Management](logging-management.md) (detection integration), [Vulnerability Management Control](vulnerability-management-control.md) (prioritization), [Engagement with Special Interest Groups](engagement-with-special-interest-groups.md) (sources) |

### Control Operation

1. Maintain curated threat intelligence sources spanning strategic, tactical, and operational levels (commercial feeds, ISACs/communities via [Engagement with Special Interest Groups](engagement-with-special-interest-groups.md), government advisories, internal telemetry).
2. Analyze intelligence for relevance to the organization's sector, technology, and exposure — filtering noise to what is actionable and contextual.
3. Integrate operational indicators into detection ([Anomalous Activity Monitoring Control](anomalous-activity-monitoring-control.md)) and blocking where appropriate.
4. Feed tactical intelligence (attacker TTPs) into detection engineering, threat hunting, and control hardening.
5. Feed strategic intelligence into [Risk Management Policy](risk-management-policy.md) (emerging threats reshaping risk) and security strategy.
6. Use intelligence to prioritize vulnerability remediation ([Vulnerability Management Control](vulnerability-management-control.md)) by active exploitation.
7. Disseminate relevant intelligence to the right audiences on a defined cadence; review source value and coverage at a defined frequency.

### Evidence

- Curated source list across intelligence levels.
- Analysis/intelligence products with relevance and actionability.
- Integration evidence: indicators in detection, TTPs in hunting/hardening.
- Risk-management and vulnerability-prioritization inputs from intelligence.
- Dissemination records and source-review results.

### Test Procedure

1. Verify sources cover strategic, tactical, and operational intelligence relevant to the organization.
2. Sample intelligence products and assess relevance, context, and actionability (not raw feed dumps).
3. Confirm operational indicators are integrated into detection and tactical intelligence into hunting/hardening.
4. Verify strategic intelligence informed risk management and intelligence informed vulnerability prioritization.
5. Review dissemination cadence and the last source-value review.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Strategic (trends, threat actors), tactical (TTPs), and operational (indicators) intelligence relevant to the organization's sector and technology |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous collection; analysis and dissemination on a defined cadence and on significant threats; source review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sources cover all three intelligence levels and are relevant to the organization.
- Intelligence products are relevant, contextual, and actionable.
- Operational/tactical intelligence is integrated into detection and hardening.
- Strategic intelligence informs risk decisions; intelligence drives vulnerability prioritization.
- Intelligence reaches the right audiences and sources are reviewed for value.

### Exceptions and Remediation

A gap in a desired intelligence level (e.g., no tactical feed for a relevant threat actor) requires a documented plan to acquire or compensate — collecting feeds that are never analyzed or actioned is the failure mode to avoid (intelligence theatre). Where actionable intelligence indicates active exploitation of a vulnerability relevant to the organization, it shall drive expedited remediation via [Vulnerability Management Control](vulnerability-management-control.md) rather than waiting for the routine cycle. Sources providing no actionable value over a review period shall be replaced.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
