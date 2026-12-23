# Change Management Oversight

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-85141CBF

Ensure changes to information processing facilities and systems follow change management — planned, impact-assessed, authorized, tested, and reversible — so changes do not introduce security weaknesses or outages.

## Framework mapping

- ISO 27002: 8.32
- NIS2: Article 21(2)(e)
- SOC 2: CC8.1

## Template

### Control Objective

Ensure changes to information processing facilities and systems follow change management — planned, impact-assessed, authorized, tested, and reversible — so changes do not introduce security weaknesses or outages.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Change Manager (Change and Configuration Management Policy). The ISMS Manager advises on security-relevant changes. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Change requesters, change approvers (CAB where applicable), implementers |
| Nature | Preventive (authorization, testing) and detective (post-implementation and unauthorized-change review); hybrid |
| Trigger / frequency | Per change; emergency-change handling as needed; change-process review at a defined frequency |
| Coverage | Changes to information processing facilities, systems, applications, and infrastructure in the ISMS scope |
| Required mechanism | Change records with planning, security impact assessment, authorization, testing, implementation, fallback, and post-implementation review; emergency-change path; detection of unauthorized change |
| Key dependencies | [Change and Configuration Management Policy](change-and-configuration-management-policy.md), [Change Control Procedure](change-control-procedure.md), [Configuration Management Control](configuration-management-control.md) (drift), [Environment Segregation Control](environment-segregation-control.md), [Secure Development and Testing Control](secure-development-and-testing-control.md), [ICT Continuity Plans](ict-continuity-plans.md) (updates) |

### Control Operation

1. Require a change record for every change, capturing planning, security impact assessment, authorization, testing, implementation steps, and fallback/rollback.
2. Authorize changes at the level appropriate to risk (CAB or delegated authority for standard/low-risk changes).
3. Test changes before production where feasible (in a separated environment per [Environment Segregation Control](environment-segregation-control.md)); record results.
4. Communicate changes to affected parties and update operating documentation and [ICT Continuity Plans](ict-continuity-plans.md) where impacted.
5. Provide an emergency-change path with expedited approval and mandatory retrospective documentation and review.
6. Conduct post-implementation review for significant changes; confirm intended outcome and no adverse security impact.
7. Detect unauthorized changes (via [Configuration Management Control](configuration-management-control.md) drift detection) and investigate as security events.

### Evidence

- Change records with planning, impact assessment, authorization, testing, fallback.
- Authorization/CAB records.
- Test results pre-production.
- Emergency-change records with retrospective review.
- Post-implementation reviews and unauthorized-change investigations.

### Test Procedure

1. Sample changes (standard, major, emergency) and verify each has a complete change record with security impact assessment, authorization, testing, and fallback.
2. Confirm authorization was at the appropriate level for the change's risk.
3. Verify testing occurred before production for sampled changes.
4. For sampled emergency changes, confirm expedited approval and retrospective documentation/review.
5. Confirm significant changes had post-implementation review; trace any detected unauthorized changes to investigation.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Changes to information processing facilities, systems, applications, and infrastructure in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Per change; emergency-change handling as needed; change-process review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled changes have complete, authorized, tested, reversible change records.
- Authorization matched change risk.
- Emergency changes were retrospectively documented and reviewed.
- Significant changes had post-implementation review.
- Unauthorized changes were detected and investigated.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Change authorisation | Change record review against production deployment logs | Zero unauthorised production changes; emergency changes at or below 5% of all changes and 100% retrospectively approved within 5 working days |
| Change success | Post-implementation review records | At least 95% of changes succeed without rollback or incident; 100% of failed changes have an executed rollback record |
| Configuration conformity | Automated baseline comparison | At least 98% of in-scope systems match their approved baseline; critical drift corrected within 14 days |

**Measured:** Monthly. **Evaluated by:** Change Manager, reported to the CISO.

Thresholds implement the monitoring requirement of [Change and Configuration Management Policy](change-and-configuration-management-policy.md).

### Exceptions and Remediation

Emergency changes are a defined path, not an exception — but bypassing change management for a non-emergency, or implementing without fallback for a high-impact change, is never acceptable. Unauthorized or undocumented production changes shall be treated as security/change-management violations with root-cause remediation. Operating documentation or continuity plans left un-updated after a material change is a finding requiring prompt correction.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
