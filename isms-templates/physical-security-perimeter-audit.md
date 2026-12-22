# Physical Security Perimeter Audit

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-4A84623F

Ensure physical security perimeters protecting areas that hold information and information processing facilities are defined, sound, and verified — so the outer boundary that everything else depends on is actually intact.

## Framework mapping

- ISO 27002: 7.1
- NIS2: Article 21(2)(i)
- SOC 2: CC6.4

## Template

### Control Objective

Ensure physical security perimeters protecting areas that hold information and information processing facilities are defined, sound, and verified — so the outer boundary that everything else depends on is actually intact.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Facilities Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Facilities Manager (perimeter inspections and guarding) |
| Nature | Preventive (defined sound perimeters) and detective (inspection/audit); hybrid |
| Trigger / frequency | Perimeter inspection/audit on a defined schedule and after changes or incidents; continuous integrity monitoring where instrumented |
| Coverage | Physical perimeters (fences, walls, doors, barriers, windows) of all facilities holding information or information processing facilities, scaled to area sensitivity |
| Required mechanism | Defined perimeters per site, physically sound construction without exploitable gaps, integrity inspection/audit, deficiency remediation, correlation with surveillance and entry controls |
| Key dependencies | [Physical Security Policy](physical-security-policy.md), [Physical Entry Security Control](physical-entry-security-control.md), [Physical Security Monitoring Control](physical-security-monitoring-control.md), [Secure Facility Management](secure-facility-management.md), facilities maintenance |

### Control Operation

1. Define physical security perimeters for each facility, scaled to the sensitivity of what they protect; document them and their construction.
2. Ensure perimeters are physically sound — no gaps, weak points, or unsecured openings (doors, windows, roof, walls) that allow bypass.
3. Inspect/audit perimeter integrity on a defined schedule and after construction, incidents, or layout changes.
4. Correlate audit findings with surveillance and entry-control evidence to confirm the perimeter is both intact and monitored.
5. Record deficiencies (damage, propped points, vegetation/obstruction defeating sightlines) with risk-based remediation dates.
6. Remediate deficiencies within service levels for the area's sensitivity; apply interim measures (guarding, temporary barriers) until closed.
7. Escalate breaches and significant or overdue deficiencies to the Facilities Manager.

### Evidence

- Perimeter definitions and construction documentation per site.
- Perimeter inspection/audit records with findings.
- Maintenance records for barriers, doors, locks, and windows.
- Deficiency register with risk-based remediation tracking.
- Correlation with surveillance/entry logs for the audit period.

### Test Procedure

1. Obtain perimeter definitions for a sample of sites and physically inspect for soundness and gaps.
2. Review the inspection/audit schedule and sample completed audits for coverage and findings.
3. Trace a sample of deficiencies to remediation within service levels (and interim measures meanwhile).
4. Correlate a period's surveillance/entry evidence against the perimeter to confirm intact and monitored.
5. Verify post-change/post-incident audits occurred where applicable.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Physical perimeters (fences, walls, doors, barriers, windows) of all facilities holding information or information processing facilities, scaled to area sensitivity |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Perimeter inspection/audit on a defined schedule and after changes or incidents; continuous integrity monitoring where instrumented) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Perimeters are defined per site and physically sound in the sampled inspection.
- Audits occurred on schedule with documented findings.
- Deficiencies are remediated within service levels, with interim measures applied meanwhile.
- Surveillance and entry evidence confirm the perimeter is monitored, not just present.
- Post-change/post-incident audits were performed.

### Exceptions and Remediation

A perimeter weakness pending capital remediation (e.g., wall or fence replacement) requires a documented exception with compensating controls (guarding, temporary barrier, enhanced surveillance), owner, approval, and a funded remediation date. An unsecured opening into an area holding sensitive information is never an acceptable standing state and shall be remediated or compensated immediately. A perimeter breach shall be handled as a security incident, including assessment of what lay inside the breached boundary.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
