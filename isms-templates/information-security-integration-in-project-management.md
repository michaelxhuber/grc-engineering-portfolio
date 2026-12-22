# Information Security Integration in Project Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-48EAD700

Ensure information security is integrated into project management for all project types — so that security risks are identified and treated early and throughout the project lifecycle, not bolted on at the end or missed entirely.

## Framework mapping

- ISO 27002: 5.8
- SOC 2: CC3.4, CC8.1

## Template

### Control Objective

Ensure information security is integrated into project management for all project types — so that security risks are identified and treated early and throughout the project lifecycle, not bolted on at the end or missed entirely.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Project teams (security requirements and gates in their projects); ISMS Manager (security advice and gate assessments); Process Owners (acceptance for their processes) |
| Nature | Preventive (security embedded in project gates) and detective (gate review, audit); hybrid |
| Trigger / frequency | At each project stage gate (initiation, planning, execution, closure); portfolio review at a defined frequency |
| Coverage | All projects affecting information or information systems — development, infrastructure, change, M&A, and business projects with information security implications |
| Required mechanism | Security requirements in the project methodology, security risk assessment at defined stages, defined security roles in projects, stage-gate security sign-off |
| Key dependencies | [Secure Development Policy](secure-development-policy.md), [Risk Management Policy](risk-management-policy.md), project management methodology, [Information Security Policy](information-security-policy.md), relevant technical controls (development, access, supplier) |

### Control Operation

1. Embed information security requirements and checkpoints into the organization's project management methodology and stage gates.
2. Require an information security risk assessment early in each in-scope project and update it as the project evolves.
3. Treat identified security risks within the project (secure design, secure communication during execution, data protection) and track them to closure or accepted residual.
4. Define information security roles and responsibilities within the project structure; involve Information Security at the appropriate gates.
5. Apply security sign-off at stage gates proportionate to project risk; a project shall not pass a gate with unaddressed material security risks.
6. Address closure security activities: secure decommissioning of project resources, handover of controls to operational owners, and lessons learned.
7. Review project security integration across the portfolio at a defined frequency; feed gaps back into the methodology.

### Evidence

- Project methodology showing embedded security checkpoints and gate criteria.
- Project security risk assessments with update history.
- Stage-gate security sign-offs.
- Defined security roles/responsibilities in project documentation.
- Closure records: control handover, resource decommissioning, lessons learned.

### Test Procedure

1. Verify the project methodology embeds information security requirements at defined stages.
2. Sample projects across types and stages; confirm a security risk assessment was performed early and maintained.
3. Verify security risks in sampled projects were treated and tracked, and that security sign-off occurred at gates.
4. Confirm security roles/responsibilities were defined and Information Security was involved at appropriate points.
5. For closed projects, verify control handover to operations and secure decommissioning of project resources.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All projects affecting information or information systems — development, infrastructure, change, M&A, and business projects with information security implications |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At each project stage gate (initiation, planning, execution, closure); portfolio review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- The methodology embeds security checkpoints; sampled projects followed them.
- Sampled projects have early, maintained security risk assessments with treated risks.
- Security sign-off occurred at gates; no sampled project passed a gate with unaddressed material security risk.
- Security roles were defined and Information Security engaged appropriately.
- Closed projects handed controls to operational owners and decommissioned resources securely.

### Exceptions and Remediation

A fast-tracked or emergency project may defer non-critical security activities only with documented approval, a defined catch-up plan, and Information Security awareness — material security risks shall still be assessed before go-live. Passing a stage gate with an unaddressed material security risk and no risk acceptance is never acceptable. Projects found to have bypassed security integration shall trigger a retrospective risk assessment and remediation before or immediately after go-live, with the methodology gap corrected.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
