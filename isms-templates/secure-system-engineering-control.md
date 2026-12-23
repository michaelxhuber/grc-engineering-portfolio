# Secure System Engineering Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-890F013A

Ensure systems are designed and built on established secure engineering principles — security by design, defense in depth, least privilege, zero trust, fail-safe defaults — so that security is architected in, not retrofitted.

## Framework mapping

- ISO 27002: 8.27
- NIS2: Article 21(2)(e)
- SOC 2: CC8.1

## Template

### Control Objective

Ensure systems are designed and built on established secure engineering principles — security by design, defense in depth, least privilege, zero trust, fail-safe defaults — so that security is architected in, not retrofitted.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | System Owner of each system in design or change. The ISMS Manager advises on security architecture. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Solution architects; engineers; ISMS Manager (security architecture advice) |
| Nature | Preventive (design principles, architecture review) and detective (design review, audit); hybrid |
| Trigger / frequency | At system design and significant architectural change; architecture/design review per project gate; principles review at a defined frequency |
| Coverage | Architecture and design of in-scope information systems — applications, platforms, infrastructure, and integrations |
| Required mechanism | Documented secure engineering principles, threat modeling at design, security architecture review at design gates, principles applied across all tiers (presentation, application, data, infrastructure) |
| Key dependencies | [Secure Development Policy](secure-development-policy.md), [Secure Development Lifecycle Control](secure-development-lifecycle-control.md) (design phase), [Hardening Policy](hardening-policy.md), [Access Management Policy](access-management-policy.md) (least privilege), [Network Segregation Control](network-segregation-control.md), [Application Security Control](application-security-control.md) |

### Control Operation

1. Maintain documented secure system engineering principles (security by design, defense in depth, least privilege, zero trust, fail-safe defaults, minimal attack surface, secure failure) appropriate to the technology landscape.
2. Apply the principles during design across all architectural tiers; document how each significant design realizes them.
3. Conduct threat modeling at design to identify and mitigate architectural risks before build.
4. Perform security architecture review at design gates for in-scope systems; review proportionate to risk and exposure.
5. Apply the principles to integrations, third-party components, and infrastructure-as-code, not just application code.
6. Re-review architecture on significant change (new trust boundaries, new data flows, new exposure).
7. Review and update the principles against evolving threats and technology (e.g., cloud, identity-centric, AI components) at a defined frequency.

### Evidence

- Documented secure engineering principles with review history.
- Design documentation showing principle application per system.
- Threat models with identified risks and mitigations.
- Security architecture review records at design gates.
- Re-review records for significant architectural changes.

### Test Procedure

1. Verify documented secure engineering principles exist and are current.
2. Sample system designs and assess whether principles (least privilege, defense in depth, zero trust, fail-safe defaults) are demonstrably applied across tiers.
3. Confirm threat modeling occurred at design for sampled systems, with mitigations tracked.
4. Verify security architecture review happened at design gates proportionate to risk.
5. Check that significant architectural changes triggered re-review.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Architecture and design of in-scope information systems — applications, platforms, infrastructure, and integrations |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At system design and significant architectural change; architecture/design review per project gate; principles review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Secure engineering principles are documented, current, and technology-appropriate.
- Sampled designs demonstrably apply the principles across architectural tiers.
- Threat modeling at design identified and mitigated architectural risks.
- Security architecture review occurred at design gates for in-scope systems.
- Significant architectural changes were re-reviewed.

### Exceptions and Remediation

A design that cannot fully realize a principle (legacy integration, vendor constraint) requires a documented exception with the residual risk, compensating controls, owner, approval, and a remediation/roadmap target. Deploying a new internet-facing or sensitive system without threat modeling or architecture review is never acceptable. Architectural weaknesses discovered in production shall feed remediation roadmaps and update the engineering principles where a systemic gap is revealed.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
