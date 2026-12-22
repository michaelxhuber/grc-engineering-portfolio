# Software Installation Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-07CBCF8A

Ensure software installed on operational systems is authorized, controlled, and from trusted sources — so that unauthorized, unpatched, or malicious software does not enter the operational estate.

## Framework mapping

- ISO 27002: 8.19
- NIS2: Article 21(2)(e)
- SOC 2: CC6.8

## Template

### Control Objective

Ensure software installed on operational systems is authorized, controlled, and from trusted sources — so that unauthorized, unpatched, or malicious software does not enter the operational estate.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (endpoint restriction and approved software); Change Manager (changes to approved software) |
| Nature | Preventive (authorization, allowlisting) and detective (installed-software reconciliation); hybrid |
| Trigger / frequency | At each installation/update; installed-software reconciliation at a defined frequency; continuous where allowlisting is enforced |
| Coverage | Software on operational systems — servers, endpoints, and infrastructure in the ISMS scope |
| Required mechanism | Authorization for installations via change management, restriction of who can install, allowlisting/least-privilege on endpoints, trusted sources, testing before deployment, installed-software reconciliation |
| Key dependencies | [Change and Configuration Management Policy](change-and-configuration-management-policy.md), [Software Installation Procedure](software-installation-procedure.md), [Configuration Management Control](configuration-management-control.md), [Endpoint Device Security Control](endpoint-device-security-control.md) (endpoint restriction), [Asset Inventory Management](asset-inventory-management.md), [Malware Protection Control](malware-protection-control.md) |

### Control Operation

1. Authorize software installations and updates on operational systems through change management; record approval.
2. Restrict installation rights to authorized administrators; prevent ordinary users from installing software on managed endpoints (least privilege / allowlisting).
3. Obtain software only from trusted, approved sources; verify integrity (signatures/hashes) before installation.
4. Test installations and updates in a controlled environment before operational deployment where feasible.
5. Maintain a record of authorized/installed software reconciled against the asset inventory; detect and investigate unauthorized software.
6. Control retention of previous versions and configuration to support rollback.
7. Remove or remediate unauthorized, unsupported, or vulnerable software within risk-based service levels.

### Evidence

- Change records authorizing installations/updates.
- Installation-rights configuration (allowlisting/least privilege).
- Trusted-source and integrity-verification evidence.
- Pre-deployment test records.
- Installed-software reconciliation against inventory and unauthorized-software investigations.

### Test Procedure

1. Sample software installations/updates and confirm each had an approved change record.
2. Verify ordinary users cannot install software on sampled managed endpoints.
3. Confirm software came from trusted sources with integrity verification for the sample.
4. Verify testing before deployment for sampled changes.
5. Reconcile installed software against authorized inventory; investigate unauthorized software found.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Software on operational systems — servers, endpoints, and infrastructure in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At each installation/update; installed-software reconciliation at a defined frequency; continuous where allowlisting is enforced) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled installations were authorized via change management.
- Endpoint installation is restricted to authorized administrators.
- Software came from trusted, integrity-verified sources.
- Installations were tested before deployment where feasible.
- Unauthorized software is detected, investigated, and remediated.

### Exceptions and Remediation

A developer or power-user role requiring local install rights requires a documented exception with compensating controls (enhanced monitoring, allowlisting, separate device) — broad standing local-admin rights across the estate are not acceptable. Unauthorized software on operational systems shall be removed or formally approved within the service level; software from untrusted sources or failing integrity checks shall be blocked and treated as a potential malware vector via [Malware Protection Control](malware-protection-control.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
