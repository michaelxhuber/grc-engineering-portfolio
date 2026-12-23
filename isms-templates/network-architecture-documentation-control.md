# Network Architecture Documentation Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-9C2BE983

Ensure network architecture diagrams and supporting system documentation accurately reflect the current network structure, segmentation, and connections — including all connections between trusted and untrusted networks — so that security decisions, change assessments, and audits rely on a correct picture of the environment.

## Framework mapping

- ISO 27002: 8.20
- PCI DSS: 1.2.3, 1.2.4
- NIST CSF: ID.AM-03
- SOC 2: CC2.1, CC6.1, CC6.6

## Template

### Control Objective

Ensure network architecture diagrams and supporting system documentation accurately reflect the current network structure, segmentation, and connections — including all connections between trusted and untrusted networks — so that security decisions, change assessments, and audits rely on a correct picture of the environment.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager |
| Nature | Preventive and detective; manual documentation maintained through automated discovery support where available (hybrid) |
| Trigger / frequency | Update on every significant network or enterprise change via change management; full review and reapproval at least annually |
| Coverage | Network diagrams, data-flow diagrams, segmentation and zone definitions, external and supplier connections, cloud network topology, and remote-access paths for all in-scope environments |
| Required mechanism | Version-controlled diagrams and documents, change-management linkage, discovery-based verification, named document owner, and documented review sign-off |
| Key dependencies | [Hardening Policy](hardening-policy.md), change management, asset inventory, network discovery or CMDB tooling, and document control per the [Documents and Records Policy](documents-and-records-policy.md) |

### Control Operation

1. Maintain authoritative network architecture diagrams and data-flow documentation in a version-controlled repository with a named owner per document.
2. Update affected diagrams and documents as part of every significant network change; the change record shall reference the documentation update before closure.
3. Show segmentation boundaries, security zones, all connections between internal and external or untrusted networks, supplier connections, and remote-access paths.
4. Verify documentation against the live environment using discovery tools, configuration exports, or sampled inspection at a risk-based frequency.
5. Review and reapprove all network documentation at least annually; record reviewer, date, and outcome.
6. Restrict access to network documentation according to its classification and record distribution outside the operating teams.
7. Track identified discrepancies to correction and investigate undocumented connections as potential security events.

### Evidence

- Version history of diagrams and documents with authors, dates, and approvals.
- Change records referencing documentation updates.
- Annual review sign-offs with reviewer and outcome.
- Discovery or configuration-export comparisons and reconciliation results.
- Discrepancy findings, corrections, and investigations of undocumented connections.

### Test Procedure

1. Obtain the current diagrams and documentation and confirm version control, ownership, and the latest annual review sign-off.
2. Sample significant network changes from the period and verify each is reflected in the documentation before change closure.
3. Compare the documented topology against live evidence (discovery output, firewall and routing configuration, cloud network exports) for a risk-based sample of zones and external connections.
4. Verify all external, supplier, and remote-access connections found in the environment appear in the documentation.
5. Trace previously identified discrepancies to correction and review the handling of any undocumented connection.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Network diagrams, data-flow diagrams, segmentation and zone definitions, external and supplier connections, cloud network topology, and remote-access paths for all in-scope environments |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Update on every significant network or enterprise change via change management; full review and reapproval at least annually) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Documentation is current, version-controlled, owned, and reviewed within the last 12 months.
- Sampled changes are reflected in the documentation as part of the change, not retrospectively discovered.
- Live-environment comparison finds no material undocumented segment, connection, or data flow.
- Discovered discrepancies are corrected within service levels, and undocumented connections are investigated.

### Exceptions and Remediation

Environments that cannot be fully documented (legacy, mid-migration, or third-party-managed) require a documented exception with scope, risk, compensating verification, owner, approval, and expiry. Material discrepancies between documentation and the live environment shall be corrected within the approved service level; undocumented external connections shall be escalated immediately to the control owner and treated as potential security events.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
