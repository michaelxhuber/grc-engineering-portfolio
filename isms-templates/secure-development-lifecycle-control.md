# Secure Development Lifecycle Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-416475C9

Ensure software and system development follows a defined secure development lifecycle (SDLC) — security is built in across all phases from requirements through release, rather than depending on any single downstream check.

## Framework mapping

- ISO 27002: 8.25
- NIS2: Article 21(2)(e)
- NIST CSF: PR.PS-06
- CIS Controls v8: 16
- PCI DSS: 6.2, 6.5
- SOC 2: CC5.2, CC8.1

## Template

### Control Objective

Ensure software and system development follows a defined secure development lifecycle (SDLC) — security is built in across all phases from requirements through release, rather than depending on any single downstream check.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | System Owner of each application in development. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Development teams (secure design, coding, and testing); ISMS Manager (security requirements and testing gates, as given in [Secure Development Policy](secure-development-policy.md)); System Owners (release acceptance) |
| Nature | Preventive (lifecycle governance) and detective (phase-gate and audit); hybrid |
| Trigger / frequency | Per project/product across lifecycle phases; release gating per deployment; SDLC process review at a defined frequency |
| Coverage | In-scope in-house software and system development, including significant changes and new versions |
| Required mechanism | Defined SDLC with security activities per phase (requirements, design/threat modeling, coding, testing, release, maintenance), phase gates, and traceable security deliverables |
| Key dependencies | [Secure Development Policy](secure-development-policy.md), and the phase-specific controls it orchestrates — [Secure System Engineering Control](secure-system-engineering-control.md) (design), [Secure Coding Control](secure-coding-control.md) (build), [Secure Development and Testing Control](secure-development-and-testing-control.md) (test), [Application Security Control](application-security-control.md) (requirements/release), [Environment Segregation Control](environment-segregation-control.md) |

### Control Operation

1. Maintain a defined SDLC that specifies the required security activities and deliverables for each phase and the gates between them.
2. Apply security activities per phase: security requirements (initiation), threat modeling and secure design (design), secure coding (build), security testing (test), release authorization (release), and maintenance/patching (operate).
3. Gate phase transitions on completion of the required security activities proportionate to the product's risk.
4. Maintain traceability of security deliverables across phases (requirement → design mitigation → test case → release evidence).
5. Apply the SDLC to significant changes and new versions, not only greenfield development.
6. Govern third-party/open-source component use and developer competence as standing SDLC requirements.
7. Review and update the SDLC against evolving threats, technology, and lessons from incidents and findings at a defined frequency.

### Evidence

- Documented SDLC with per-phase security activities and gate criteria.
- Per-project phase-gate records and security deliverables.
- Traceability from requirements through release for sampled products.
- Component governance and developer training evidence.
- SDLC review/update history.

### Test Procedure

1. Verify a defined SDLC exists with security activities and gates per phase.
2. Sample projects/products and confirm each phase's required security activities were performed and gated, proportionate to risk.
3. Trace security deliverables across phases for a sample (requirements → design → test → release).
4. Confirm the SDLC was applied to significant changes, not just new builds.
5. Verify the SDLC was reviewed/updated within the defined cycle, incorporating lessons learned.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | In-scope in-house software and system development, including significant changes and new versions |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Per project/product across lifecycle phases; release gating per deployment; SDLC process review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- A risk-proportionate SDLC defines security activities and gates for every phase.
- Sampled projects completed and gated the required activities per phase.
- Security deliverables are traceable across the lifecycle.
- Significant changes followed the SDLC.
- The SDLC is reviewed and current against evolving threats.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Security testing coverage | Pipeline records for static and dynamic analysis | 100% of production releases pass required security testing gates |
| Finding remediation | Findings tracker by severity | 100% of critical and high findings resolved before release; at least 90% of medium findings within 30 days |
| Developer competence | Training completion for personnel with commit access | At least 95% complete secure-coding training within the last 12 months |

**Measured:** Per release, summarised quarterly. **Evaluated by:** ISMS Manager, reported to the CISO.

Thresholds implement the monitoring requirement of [Secure Development Policy](secure-development-policy.md).

### Exceptions and Remediation

Skipping or deferring a phase activity (e.g., abbreviated threat modeling for a low-risk change) is acceptable only under a documented, risk-based tailoring of the SDLC with approval — bypassing security gates for a high-risk product is never acceptable. Products found to have skipped required SDLC activities shall undergo retrospective security assessment before continued release, and the process gap that allowed the bypass shall be remediated. This control governs the lifecycle as a whole; phase specifics live in the linked controls.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
