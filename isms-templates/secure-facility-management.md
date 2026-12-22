# Secure Facility Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-72E6DE47

Ensure offices, rooms, and facilities are designed and managed to protect against unauthorized access and against physical and environmental threats (fire, flood, explosion, civil unrest, natural hazards) — so the spaces housing information and processing are both secure and resilient.

## Framework mapping

- ISO 27002: 7.3, 7.5
- SOC 2: CC6.4, A1.2

## Template

### Control Objective

Ensure offices, rooms, and facilities are designed and managed to protect against unauthorized access and against physical and environmental threats (fire, flood, explosion, civil unrest, natural hazards) — so the spaces housing information and processing are both secure and resilient.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Facilities Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Facilities Manager (facility protection and physical security); System Owners (requirements for areas that hold their systems) |
| Nature | Preventive (secure design, environmental protection) and detective (audit, testing); hybrid |
| Trigger / frequency | At facility design/fit-out and change; environmental protection tested/maintained on schedule; facility security audit on a defined cycle |
| Coverage | Offices, rooms, and facilities housing information or information processing, including protection against site-relevant physical and environmental threats |
| Required mechanism | Secure facility design (discreet siting, controlled directories/signage), environmental threat protection (fire detection/suppression, flood/water protection, hazard mitigation), maintenance and testing, facility security audit |
| Key dependencies | [Physical Security Policy](physical-security-policy.md), [Physical Security Perimeter Audit](physical-security-perimeter-audit.md), [Equipment Security and Protection](equipment-security-and-protection.md), [Utility Protection and Resilience](utility-protection-and-resilience.md), [Business Continuity Policy](business-continuity-policy.md) (site loss), local building/safety codes |

### Control Operation

1. Design and configure facilities to avoid advertising sensitive functions: discreet siting, minimal external signage, directories that do not reveal sensitive areas.
2. Protect against site-relevant physical and environmental threats: fire detection and suppression, water/flood detection and mitigation, and protection from hazards identified for the site (natural disaster, nearby industrial risk, civil unrest).
3. Locate critical facilities to reduce exposure (e.g., not in basements prone to flooding or against external walls where avoidable).
4. Maintain and test environmental protection systems (fire suppression, detection) on a defined schedule with records.
5. Coordinate environmental protection with safety/evacuation so security and life-safety do not conflict.
6. Audit facility security and environmental protection on a defined cycle and after incidents or changes; record findings.
7. Feed site-threat changes and incidents into facility measures and into [Business Continuity Policy](business-continuity-policy.md) site-loss planning.

### Evidence

- Facility security/design documentation including environmental threat assessment.
- Fire/water/environmental protection installation, maintenance, and test records.
- Facility security audit records with findings and remediation.
- Siting/signage decisions for sensitive facilities.
- Incident records involving environmental threats and resulting changes.

### Test Procedure

1. Review facility design/threat assessment for a sample of sites; verify environmental threats relevant to each site are addressed.
2. Inspect fire and water protection in sampled critical facilities; verify maintenance/testing occurred on schedule.
3. Assess siting and signage of sensitive facilities for discretion.
4. Review the latest facility security audit and trace findings to remediation.
5. Verify environmental protection and life-safety provisions coexist without defeating each other.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Offices, rooms, and facilities housing information or information processing, including protection against site-relevant physical and environmental threats |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At facility design/fit-out and change; environmental protection tested/maintained on schedule; facility security audit on a defined cycle) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled facilities address their site-relevant physical and environmental threats.
- Fire/water/environmental protection is maintained and tested on schedule.
- Sensitive facilities are sited and signed discreetly.
- Facility security audits occurred on cycle with findings remediated.
- Security and life-safety provisions coexist correctly.

### Exceptions and Remediation

A facility with a known environmental exposure pending remediation (e.g., flood risk awaiting mitigation works) requires a documented exception with compensating measures (water detection, relocation of critical equipment, BCP site-loss readiness), owner, approval, and a funded date. Housing critical processing in a facility lacking fire detection/suppression is never an acceptable standing state. An environmental event affecting a facility shall be handled as an incident and feed back into both facility measures and business continuity planning.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
