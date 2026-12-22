# Cabling Security Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-7CC6D0D1

Protect power, data, and supporting-service cabling from interception, interference, and damage — so that information in transit and the availability of services cannot be compromised at the physical cable layer.

## Framework mapping

- ISO 27002: 7.12
- SOC 2: CC6.4, A1.2

## Template

### Control Objective

Protect power, data, and supporting-service cabling from interception, interference, and damage — so that information in transit and the availability of services cannot be compromised at the physical cable layer.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Facilities Manager (Physical Security Policy). The IT Operations Manager is consulted on network cabling. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Facilities Manager and cabling contractors; IT Operations Manager for sensitive network runs |
| Nature | Preventive (protected routing, segregation) and detective (inspection, sweeps); hybrid |
| Trigger / frequency | At installation and change; physical inspection on a defined schedule; technical sweeps for high-sensitivity areas at a risk-based frequency |
| Coverage | Power, data, and supporting-service cabling in the organization facilities, with enhanced measures for cabling serving sensitive or critical systems |
| Required mechanism | Protected/segregated cable routing, controlled access to patch panels and cable rooms, labeling, inspection and (where justified) technical sweeps, enhanced protection for high-sensitivity runs |
| Key dependencies | [Physical Security Policy](physical-security-policy.md), [Network Architecture Documentation Control](network-architecture-documentation-control.md), [Secure Area Access and Activity Control](secure-area-access-and-activity-control.md) (cable rooms), facilities/building management |

### Control Operation

1. Route cabling underground or within protected conduit/trunking; where above-ground routing is unavoidable, protect it from damage and access.
2. Segregate power from communications cabling to prevent interference, per recognized installation standards.
3. Control physical access to patch panels, cable rooms, and distribution points as secure areas.
4. Apply enhanced measures to cabling serving sensitive or critical systems where justified: armored conduit, locked enclosures, alarms at inspection/termination points, electromagnetic shielding, or fiber.
5. Label cabling at both ends with source/destination to support inspection and prevent error; protect labeling from disclosing sensitive routing to unauthorized viewers.
6. Inspect cabling and termination points on a defined schedule; conduct technical sweeps for unauthorized devices on high-sensitivity runs at a risk-based frequency.
7. Record findings and remediate damage, unauthorized taps, or unmanaged changes; treat suspected interception as a security event.

### Evidence

- Cabling inventory/diagrams with routes and protection measures (linked to network documentation).
- Installation records showing segregation and protection standards.
- Access-control records for cable rooms and patch panels.
- Inspection and technical-sweep records with findings.
- Remediation records and any security events raised.

### Test Procedure

1. Sample cable routes (from documentation) and physically verify protection, segregation, and labeling.
2. Verify access controls on a sample of patch panels and cable rooms.
3. Inspect the inspection/sweep schedule and sample completed records for high-sensitivity runs.
4. Trace a sample of findings to remediation and, where applicable, security-event handling.
5. For a sensitive run, verify the enhanced measures claimed in documentation are physically present.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Power, data, and supporting-service cabling in the organization facilities, with enhanced measures for cabling serving sensitive or critical systems |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At installation and change; physical inspection on a defined schedule; technical sweeps for high-sensitivity areas at a risk-based frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled cabling is protected and segregated per standard, with correct labeling.
- Cable rooms and patch panels enforce controlled access.
- Inspections and sweeps occurred on schedule for the sampled scope.
- Enhanced measures for sensitive runs are physically verified.
- Findings were remediated within service levels; suspected interception was handled as a security event.

### Exceptions and Remediation

Legacy buildings where ideal routing or full segregation is infeasible require a documented exception with compensating measures (conduit, access control, increased inspection), owner, approval, and expiry tied to the next refurbishment. Unprotected exposed cabling serving sensitive systems, or an unexplained device found on a cable, is never an acceptable standing state — isolate, investigate as a potential interception incident, and remediate before relying on the affected path.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
