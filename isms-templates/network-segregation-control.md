# Network Segregation Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-A840E797

Ensure networks are segregated into domains by trust level, sensitivity, and criticality, with inter-domain traffic restricted to explicitly approved flows — so a compromise in one domain (guest, office, internet-facing) cannot propagate to sensitive or critical domains.

## Framework mapping

- ISO 27002: 8.22
- PCI DSS: 1.3, 1.4
- SOC 2: CC6.1, CC6.6

## Template

### Control Objective

Ensure networks are segregated into domains by trust level, sensitivity, and criticality, with inter-domain traffic restricted to explicitly approved flows — so a compromise in one domain (guest, office, internet-facing) cannot propagate to sensitive or critical domains.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) approves the zone model. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager; System Owners of cloud services for virtual network constructs |
| Nature | Preventive (enforced boundaries) and detective (segmentation verification); hybrid |
| Trigger / frequency | On network design and change; segmentation verification at a documented frequency and after material changes |
| Coverage | On-premises networks, wireless (including guest), data center, OT where applicable, remote-access entry points, and cloud VPCs/VNets in the ISMS scope |
| Required mechanism | Approved zone model with trust levels, gateway enforcement (firewalls, ACLs, security groups) of documented allowed flows, default-deny between domains, segmentation testing |
| Key dependencies | [Network Architecture Documentation Control](network-architecture-documentation-control.md) (zone model and diagrams), [Network Security Control](network-security-control.md) (device hardening and ruleset review), [Hardening Policy](hardening-policy.md), change management |

### Control Operation

1. Maintain an approved zone model defining domains, their trust levels, the systems assigned to each, and the permitted inter-domain flows with business justification.
2. Enforce boundaries with gateways (firewalls, routing ACLs, cloud security groups) configured default-deny; permit only the documented flows.
3. Segregate guest and untrusted wireless from internal domains end-to-end; client isolation on guest networks where supported.
4. Place internet-facing services in dedicated zones (DMZ pattern) without direct paths to internal sensitive domains.
5. Route remote-access traffic through controlled entry points that apply the destination domain's access rules.
6. Assess every network change for segmentation impact through change management; update the zone model and diagrams together with the change.
7. Verify segmentation at the documented frequency: test that traffic between domains outside approved flows is blocked.
8. Investigate detected cross-domain traffic outside approved flows as a security event.

### Evidence

- Approved zone model with trust levels, assignments, and permitted flows.
- Gateway configurations enforcing the model; default-deny rule bases.
- Segmentation verification results (test reports, scan evidence).
- Change records with segmentation-impact assessment.
- Alerts and investigations of unauthorized cross-domain traffic.

### Test Procedure

1. Verify the zone model is current, approved, and consistent with the network documentation.
2. Sample inter-domain boundaries and compare gateway rules to the documented permitted flows; confirm default-deny.
3. Re-perform segmentation verification for sampled boundaries (authorised testing): attempt connections outside approved flows from representative domains, including guest wireless to internal.
4. Trace sampled network changes to segmentation-impact assessments and synchronized model/diagram updates.
5. Review alerts on cross-domain traffic and verify investigation and remediation of confirmed violations.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | On-premises networks, wireless (including guest), data center, OT where applicable, remote-access entry points, and cloud VPCs/VNets in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On network design and change; segmentation verification at a documented frequency and after material changes) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Every domain boundary in the sample enforces default-deny with only documented, justified flows permitted.
- Segmentation tests show no path between domains outside approved flows, including guest-to-internal.
- Internet-facing zones have no direct unmediated path to sensitive internal domains.
- Changes affecting segmentation carry impact assessments, and the model matches deployed reality.
- Detected violations were investigated as security events and closed.

### Exceptions and Remediation

Temporary cross-domain flows (migrations, integrations) require a documented exception with specific source/destination/port scope, compensating monitoring, owner, approval, and a removal date — broad "any-any" openings between trust levels are never an acceptable exception. Failed segmentation tests shall be treated as control failures: close the path within the service level for the affected domain's criticality, investigate how it arose, and re-test before closure.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
