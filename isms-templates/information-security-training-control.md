# Information Security Training Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-703493C9

Ensure personnel receive information security awareness, education, and training appropriate to their role — so the human layer recognizes and resists threats (phishing, social engineering, mishandling) rather than being the weakest link.

## Framework mapping

- ISO 27002: 6.3
- NIS2: Article 21(2)(g), Article 21(2)(i), Article 20(2)
- NIST CSF: PR.AT
- PCI DSS: 12.6
- SOC 2: CC1.4, CC2.2

## Template

### Control Objective

Ensure personnel receive information security awareness, education, and training appropriate to their role — so the human layer recognizes and resists threats (phishing, social engineering, mishandling) rather than being the weakest link.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The HR Manager gives the joiner, mover, and leaver events. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | ISMS Manager (programme, content, and completion tracking, as given in [Awareness Management Policy](awareness-management-policy.md)); HR Manager (joiner, mover, and leaver events); Line Managers (completion by their teams) |
| Nature | Preventive (capability and awareness); manual with e-learning/phishing-simulation tooling |
| Trigger / frequency | At onboarding and on role change; refresher at least annually; ongoing reinforcement (campaigns, phishing simulations) |
| Coverage | All employees and relevant contractors, with role-specific content for higher-risk roles (privileged users, developers, finance) |
| Required mechanism | Awareness/training program covering policies and threats, role-specific modules, completion tracking, effectiveness measurement (assessments, phishing-simulation results) |
| Key dependencies | [Awareness Management Policy](awareness-management-policy.md), [Information Security Policy](information-security-policy.md), [Management Responsibilities Control](management-responsibilities-control.md), [Security Event Reporting Control](security-event-reporting-control.md) (reporting behaviour), HR records |

### Control Operation

1. Provide information security awareness and training covering the information security policy, topic-specific policies, common threats, and how/when to report ([Security Event Reporting Control](security-event-reporting-control.md)).
2. Deliver at onboarding and on role change, with refreshers at least annually.
3. Provide role-specific training for higher-risk roles (privileged users, developers — secure coding, finance — BEC/fraud).
4. Track completion against the population; follow up non-completion through managers.
5. Measure effectiveness via assessments and behavioural indicators (e.g., phishing-simulation click/report rates), not just completion.
6. Run ongoing reinforcement (campaigns, simulations, timely reminders) so awareness persists between formal sessions.
7. Feed recurring weaknesses (e.g., high phishing susceptibility) into targeted training and other controls.

### Evidence

- Training program content and role-specific modules.
- Completion tracking against the population.
- Assessment results and phishing-simulation metrics.
- Reinforcement campaign records.
- Follow-up of non-completion and targeted remediation.

### Test Procedure

1. Verify the program covers policies, threats, and reporting, with role-specific content for higher-risk roles.
2. Sample personnel (including recent joiners) and confirm completion within required timeframes.
3. Review effectiveness measures (assessment scores, phishing-simulation results) and trends.
4. Confirm non-completion is followed up through management.
5. Verify recurring weaknesses drove targeted training/control changes.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All employees and relevant contractors, with role-specific content for higher-risk roles (privileged users, developers, finance) |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At onboarding and on role change; refresher at least annually; ongoing reinforcement (campaigns, phishing simulations)) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Training covers policies, threats, and reporting, with role-specific depth.
- Sampled personnel completed training on time.
- Effectiveness measures (not just completion) are tracked and trending positively.
- Non-completion is followed up.
- Recurring weaknesses are addressed.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Mandatory training completion | Learning platform completion export against the in-scope population | At least 95% complete within 30 days of assignment; 100% before privileged access is granted |
| Phishing simulation outcome | Simulation campaign results | Click rate at or below 5% and report rate at or above 60%, measured across the trailing four campaigns |
| Comprehension | Post-training assessment scores | Average score at or above 80%, with any cohort below 70% retrained within 30 days |

**Measured:** Quarterly. **Evaluated by:** ISMS Manager, reported to Top Management annually.

Thresholds implement the monitoring requirement of [Awareness Management Policy](awareness-management-policy.md).

### Exceptions and Remediation

A new joiner within their onboarding window or a documented leave-related delay is an acceptable, time-bound exception; persistent non-completion, especially by privileged users, is never acceptable and shall escalate to Line Managers per [Management Responsibilities Control](management-responsibilities-control.md). Poor effectiveness (high phishing susceptibility) shall drive targeted intervention rather than being recorded and ignored — measured behaviour, not attendance, is the outcome this control exists for.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
