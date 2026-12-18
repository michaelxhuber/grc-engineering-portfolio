# Intellectual Property Rights Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-F818537B

Ensure the organization respects intellectual property rights — using only properly licensed software and content and protecting its own IP — so that license violations, copyright infringement, and IP loss do not create legal and financial exposure.

## Framework mapping

- ISO 27002: 5.32

## Template

### Control Objective

Ensure the organization respects intellectual property rights — using only properly licensed software and content and protecting its own IP — so that license violations, copyright infringement, and IP loss do not create legal and financial exposure.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Compliance Officer. Legal Counsel advises. The IT Asset Manager keeps the licence records. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Asset Manager (software licence records); supplier relationship owners (purchase of licences); Legal Counsel (legal advice); Asset Owners (use of their assets) |
| Nature | Preventive (licensing controls, awareness) and detective (license reconciliation, usage monitoring); hybrid |
| Trigger / frequency | On software/content acquisition and deployment; license reconciliation at a defined frequency; on audit demand |
| Coverage | Licensed software, third-party content, open-source components, and the organization's own intellectual property assets |
| Required mechanism | Software/content inventory and license register, deployment limited to licensed/approved items, open-source license compliance, protection of the organization IP, awareness of IP obligations |
| Key dependencies | [Asset Inventory Management](asset-inventory-management.md), [Software Installation Management](software-installation-management.md) (approved software), [Secure Coding Control](secure-coding-control.md) (open-source components), [Employment Agreement Control](employment-agreement-control.md) (IP clauses), Legal Counsel |

### Control Operation

1. Maintain an inventory of software, content, and components in use with their licenses and ownership proofs; reconcile deployed instances against entitlements.
2. Permit installation/use of only licensed and approved software and content per [Software Installation Management](software-installation-management.md); prevent unlicensed or prohibited installations through technical controls where feasible.
3. Manage open-source component licenses (permitted license types, attribution, copyleft obligations) within development per [Secure Coding Control](secure-coding-control.md).
4. Protect the organization's own IP: mark and handle proprietary information per classification, and bind personnel to IP obligations via [Employment Agreement Control](employment-agreement-control.md).
5. Monitor for unauthorized copying, use, or transfer of licensed and proprietary assets.
6. Reconcile licenses periodically and before vendor audits; remediate over-deployment (acquire licenses or remove).
7. Train personnel on IP obligations (licensing, copyright, use of third-party material).

### Evidence

- Software/content/component inventory with license and ownership records.
- License reconciliation results (entitlements vs. deployments).
- Open-source license compliance records (SBOM, approvals).
- IP protection measures and personnel IP-obligation acknowledgments.
- Remediation records for over-deployment or infringement.

### Test Procedure

1. Reconcile a sample of deployed software/content against license entitlements; investigate over-deployment.
2. Verify technical controls prevent unlicensed/prohibited installation for sampled endpoints.
3. Review open-source component license compliance for sampled products (permitted licenses, obligations met).
4. Confirm the organization IP is marked/handled per classification and personnel are bound to IP obligations.
5. Trace any infringement/over-deployment findings to remediation.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Licensed software, third-party content, open-source components, and the organization's own intellectual property assets |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On software/content acquisition and deployment; license reconciliation at a defined frequency; on audit demand) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled deployments are within license entitlements; over-deployment was remediated.
- Unlicensed/prohibited software is prevented or detected and removed.
- Open-source license obligations are met for sampled products.
- The organization IP is protected and personnel are contractually bound.
- Findings were remediated.

### Exceptions and Remediation

A short-term over-deployment pending license acquisition requires a documented exception with a procurement date and risk acceptance — knowingly running unlicensed software as a standing state is never acceptable and carries direct legal exposure. Open-source components with incompatible licenses (e.g., copyleft in proprietary distribution) shall be removed or the obligation met before release. Detected infringement of third-party IP shall be remediated and reviewed with Legal; loss of the organization IP is handled via the [Incident Management Policy](incident-management-policy.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
