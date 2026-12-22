# Equipment Security and Protection

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-9BEB2D8C

Ensure equipment is sited and protected to reduce risks from physical and environmental threats, unauthorized access, and information leakage — so that hardware loss, damage, or proximity exposure does not compromise the information it holds or processes.

## Framework mapping

- ISO 27002: 7.8
- SOC 2: CC6.4, A1.2

## Template

### Control Objective

Ensure equipment is sited and protected to reduce risks from physical and environmental threats, unauthorized access, and information leakage — so that hardware loss, damage, or proximity exposure does not compromise the information it holds or processes.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Facilities Manager (Physical Security Policy). The IT Operations Manager is consulted on IT equipment. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Facilities Manager; IT Operations Manager |
| Nature | Preventive (siting, protection) and detective (environmental monitoring, inspection); hybrid |
| Trigger / frequency | At equipment installation and relocation; environmental monitoring continuous for critical areas; siting/protection review on a defined schedule |
| Coverage | Information processing equipment in the organization facilities — servers, network, storage, endpoints in sensitive locations, and supporting hardware |
| Required mechanism | Risk-based siting, environmental controls and monitoring (temperature, humidity, fire, water), physical protection against threats, screen/positioning measures against overlooking, access control to equipment areas |
| Key dependencies | [Physical Security Policy](physical-security-policy.md), [Utility Protection and Resilience](utility-protection-and-resilience.md), [Asset Inventory Management](asset-inventory-management.md), [Secure Facility Management](secure-facility-management.md), environmental monitoring systems |

### Control Operation

1. Site equipment to minimize unnecessary access and exposure; place sensitive equipment away from public/overlooked areas and uncontrolled through-traffic.
2. Provide environmental protection appropriate to criticality: fire detection/suppression, water detection, temperature and humidity control, and protection against power anomalies via [Utility Protection and Resilience](utility-protection-and-resilience.md).
3. Monitor environmental conditions in critical equipment areas and alert on out-of-range values.
4. Protect against physical threats relevant to the location (flood, lightning, vibration, dust) per a risk assessment of the site.
5. Position screens and devices handling sensitive information to prevent overlooking; apply privacy measures in shared/public-facing locations.
6. Control physical access to equipment areas consistent with [Secure Area Access and Activity Control](secure-area-access-and-activity-control.md).
7. Inspect siting and protection on a defined schedule and after incidents or relocations; record and remediate deficiencies.

### Evidence

- Equipment inventory cross-referenced to locations/floor plans.
- Environmental monitoring data and alerts for critical areas with resolution.
- Fire, water, and environmental protection installation and maintenance records.
- Site risk assessments informing protection measures.
- Inspection records of siting and protection with findings and remediation.

### Test Procedure

1. Reconcile a sample of equipment against documented locations; verify siting matches sensitivity (no sensitive equipment in exposed/uncontrolled areas).
2. Inspect environmental protection and monitoring for a sample of critical areas; verify alerts function and were resolved.
3. Review maintenance records for fire/water/environmental systems against schedule.
4. Verify screen positioning and privacy measures where sensitive information is handled in shared spaces.
5. Trace sampled inspection findings to remediation.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Information processing equipment in the organization facilities — servers, network, storage, endpoints in sensitive locations, and supporting hardware |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At equipment installation and relocation; environmental monitoring continuous for critical areas; siting/protection review on a defined schedule) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled equipment is sited consistent with its sensitivity and protected against location-relevant threats.
- Environmental monitoring is active and alerts were resolved within service levels for critical areas.
- Protection systems are maintained on schedule.
- Sensitive information is not exposed to overlooking in sampled locations.
- Inspection findings were remediated within service levels.

### Exceptions and Remediation

Equipment that must be sited in a sub-optimal location (space constraints, legacy facilities) requires a documented exception with compensating controls (additional access control, enclosure, enhanced monitoring), owner, approval, and expiry. Sensitive equipment in an unmonitored area lacking fire/water protection, or screens exposing classified information to the public, are never acceptable standing states and shall be remediated within the service level for the equipment's criticality. Environmental excursions that threaten equipment shall be treated as availability incidents.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
