# Information Security Continuity Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-10B56D76

Maintain information security at an appropriate level during disruptions — so that emergency operations, workarounds, and recovery do not suspend confidentiality, integrity, or access discipline at exactly the moment attackers and errors are most likely.

## Framework mapping

- ISO 27002: 5.29
- NIS2: Article 21(2)(c)
- SOC 2: CC7.5, CC9.1

## Template

### Control Objective

Maintain information security at an appropriate level during disruptions — so that emergency operations, workarounds, and recovery do not suspend confidentiality, integrity, or access discipline at exactly the moment attackers and errors are most likely.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The Business Continuity Manager is consulted. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Response and recovery teams under the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md); SOC team, coordinated by the SOC Lead (monitoring during disruption) |
| Nature | Preventive (security requirements embedded in continuity plans) and detective (verification during exercises and real events); hybrid |
| Trigger / frequency | On every BCP/ICT plan creation or change; verified in every relevant exercise; reviewed after every real disruption |
| Coverage | All plans of the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) family, ICT recovery environments, emergency procedures, temporary workarounds, and alternate sites/channels |
| Required mechanism | Security requirements defined per disruption scenario, compensating controls catalogue for degraded modes, security gates in recovery procedures, post-disruption security review |
| Key dependencies | [Business Continuity Policy](business-continuity-policy.md), [Incident Management Policy](incident-management-policy.md) (security events during disruption), [Access Management Policy](access-management-policy.md) (emergency access), [Backup Policy](backup-policy.md) (restore integrity), [Business Continuity Exercise Programme](business-continuity-exercise-programme.md) |

### Control Operation

1. Define, for each continuity scenario, which security controls must continue unchanged, which may degrade, and which compensating controls then apply — approved by the CISO.
2. Embed these requirements in the BCP and ICT continuity plans: emergency access via the controlled break-glass process (never shared anonymous accounts), maintained logging on recovery systems, data protection on alternate sites and channels.
3. Require recovery environments to meet the security baseline of the primary environment before resuming sensitive processing; document any approved temporary deviation with expiry.
4. Keep authentication, authorisation, and incident reporting operational in degraded modes; pre-stage offline alternatives where dependencies could fail.
5. Verify security behaviour as an explicit objective in continuity exercises (e.g., was emergency access attributable, did logging persist).
6. After a real disruption, review security during the event: emergency accesses used, deviations taken, evidence preserved; revert all temporary measures and recertify access.
7. Feed exercise and event findings back into the compensating-controls catalogue and plans.

### Evidence

- Per-scenario security requirements and approved compensating controls.
- BCP/ICT plan sections embedding the requirements, with CISO sign-off.
- Exercise reports covering the security objectives.
- Emergency access activations with retrospective review.
- Post-disruption security reviews including reversion of temporary measures.
- Baseline verification of recovery environments.

### Test Procedure

1. Inspect sampled continuity plans for embedded security requirements and CISO approval.
2. Verify the compensating-controls catalogue exists, is current, and matches the scenarios in the plans.
3. Review sampled exercises for explicit security objectives and their outcomes.
4. Sample emergency access events (exercise or real) and trace attribution, logging, expiry, and retrospective review.
5. Compare a recovery environment's configuration against the primary security baseline.
6. For any real disruption in the period, inspect the post-event security review and the reversion of temporary measures.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All plans of the [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) family, ICT recovery environments, emergency procedures, temporary workarounds, and alternate sites/channels |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On every BCP/ICT plan creation or change; verified in every relevant exercise; reviewed after every real disruption) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Every sampled plan embeds approved, scenario-specific security requirements.
- Exercises demonstrate attributable emergency access, persistent logging, and operating compensating controls.
- Recovery environments meet the baseline or carry approved, time-limited deviations.
- Real disruptions show a completed security review with all temporary measures reverted and access recertified.
- Findings demonstrably updated the catalogue and plans.

### Exceptions and Remediation

Scenario-specific control relaxations are acceptable only when pre-approved in the compensating-controls catalogue with defined scope and automatic expiry at recovery completion. Suspending attribution (shared emergency accounts without logging) or disabling security event reporting is never an acceptable degraded mode. Security deviations discovered after a disruption that were not pre-approved shall be handled as nonconformities with corrective action; if information was exposed, invoke the [Incident Management Policy](incident-management-policy.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
