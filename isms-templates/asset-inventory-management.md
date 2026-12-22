# Asset Inventory Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-C1323F7A

Ensure the organization maintains a complete, accurate, current inventory of information and associated assets with assigned owners — and recovers assets on termination — so that everything requiring protection is known and accountable.

## Framework mapping

- ISO 27002: 5.9, 5.11
- NIS2: Article 21(2)(i)
- NIST CSF: ID.AM
- CIS Controls v8: 1
- SOC 2: CC2.1, CC3.2, CC6.1

## Template

### Control Objective

Ensure the organization maintains a complete, accurate, current inventory of information and associated assets with assigned owners — and recovers assets on termination — so that everything requiring protection is known and accountable. You cannot protect what you do not know you have.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Asset Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Asset Manager (inventory, discovery, and reconciliation); Asset Owners (accuracy of their assets); HR Manager (leaver events for the return of assets) |
| Nature | Preventive (ownership, accountability) and detective (reconciliation, discovery); hybrid |
| Trigger / frequency | On asset acquisition, change, and disposal; inventory reconciliation at a defined frequency; asset return on every termination/role change |
| Coverage | Information and associated assets in the ISMS scope: hardware, software, information/data, services, and (by reference) facilities |
| Required mechanism | Asset inventory with required attributes and assigned owners, discovery/reconciliation against the live estate, and asset-return process on personnel exit |
| Key dependencies | [Asset Management Policy](asset-management-policy.md), [Information and Asset Inventory](information-and-asset-inventory.md) (record), [Return of Assets Records](return-of-assets-records.md), [Information Classification and Labelling Control](information-classification-and-labelling-control.md), discovery tooling/CMDB |

### Control Operation

1. Maintain an asset inventory recording, per asset, the required attributes (identifier, type, owner, department, location/addressing as applicable, classification, network-connection approval status).
2. Assign an owner to every asset accountable for its protection and lifecycle.
3. Update the inventory on acquisition, change, and disposal; reconcile against the live estate using discovery tooling/CMDB at a defined frequency.
4. Investigate and resolve discrepancies (untracked, ghost, or misattributed assets) found in reconciliation.
5. Recover assets on termination or role change per [Return of Assets Records](return-of-assets-records.md); reconcile returns against issued assets.
6. Link the inventory to classification so protection requirements follow the asset.
7. Report inventory completeness/accuracy metrics and unrecovered assets to management.

### Evidence

- Asset inventory with required attributes and owners ([Information and Asset Inventory](information-and-asset-inventory.md)).
- Reconciliation/discovery results against the live estate.
- Discrepancy investigations and resolutions.
- [Return of Assets Records](return-of-assets-records.md) reconciled to issued assets.
- Inventory completeness/accuracy metrics.

### Test Procedure

1. Sample assets from the inventory and confirm required attributes and an assigned owner.
2. Reconcile a discovery/CMDB extract against the inventory; investigate untracked or ghost assets.
3. Sample recent acquisitions/disposals and confirm timely inventory updates.
4. For sampled leavers, verify asset return was recorded and reconciled.
5. Confirm classification linkage drives protection for sampled assets.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Information and associated assets in the ISMS scope: hardware, software, information/data, services, and (by reference) facilities |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On asset acquisition, change, and disposal; inventory reconciliation at a defined frequency; asset return on every termination/role change) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled assets are inventoried with required attributes and owners.
- Reconciliation shows the inventory matches the live estate; discrepancies are resolved.
- Acquisitions/disposals are reflected promptly.
- Leaver assets are recovered and reconciled.
- Classification linkage is present and drives protection.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Inventory completeness | Reconcile automated discovery output against the asset inventory | At least 98% of discovered assets recorded with an owner and a classification |
| Inventory accuracy | Physical and logical verification of a sample drawn per the control test specification | At least 95% of sampled records match the verified state |
| Assets returned at exit | Reconcile leaver records against asset return receipts | 100% returned or formally written off within 5 working days of the exit date |

**Measured:** Quarterly. **Evaluated by:** IT Asset Manager, reported to the ISMS Manager.

| Version | Release Date | Author | Description of Changes |
| ------- | ------------ | ------ | ---------------------- |
| 0.9     |              |        |                        |
| 1.0     |              |        | Release                |
| 1.1     |              |        |                        |

Thresholds implement the monitoring requirement of [Asset Management Policy](asset-management-policy.md).

### Exceptions and Remediation

Assets that cannot be auto-discovered (air-gapped, OT, certain cloud constructs) require a documented manual-tracking exception with an owner and reconciliation method. An unowned asset or a material untracked population is never an acceptable standing state — assign ownership or onboard into the inventory within the service level. Unrecovered assets from leavers shall be pursued and, where they hold information, assessed for exposure via the [Incident Management Policy](incident-management-policy.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
