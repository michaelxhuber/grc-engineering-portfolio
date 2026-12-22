# Access and Identity Security Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-990C7F2A

Ensure that every human and non-person identity is authorised, attributable, lifecycle-managed, reconciled, and removed when no longer valid, so that orphaned or unauthorised access does not persist.

## Framework mapping

- ISO 27002: 5.15, 5.16, 5.17, 5.18
- NIS2: Article 21(2)(i), Article 21(2)(j)
- NIST CSF: PR.AA
- CIS Controls v8: 6
- PCI DSS: 7.2, 7.3, 8.2, 8.3
- GDPR: Article 32
- SOC 2: CC6.1, CC6.2, CC6.3

## Template

### Control Objective

Ensure that every human and non-person identity is authorised, attributable, lifecycle-managed, reconciled, and removed when no longer valid, so that orphaned or unauthorised access does not persist.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | HR Manager (authoritative joiner, mover, and leaver events); Line Manager or sponsor (identity ownership and business need); Asset Owners and System Owners (access approval and review); IT Operations Manager (provisioning, revocation, and reconciliation) |
| Nature | Preventive and detective; automated where integrations exist, otherwise hybrid |
| Trigger / frequency | Every joiner, mover, leaver, owner change, expiry, and compromise event; reconciliation at a documented risk-based frequency |
| Coverage | Authoritative identity sources and all in-scope target systems, including privileged and non-person identities |
| Required mechanism | Authoritative lifecycle event, unique identity, approval workflow, managed provisioning, expiry, revocation, reconciliation, and exception escalation |
| Key dependencies | HR or sponsor data, identity inventory, entitlement catalogue, target-system connectors, authentication services, and logging |

### Control Operation

1. Create identities only from an approved authoritative event and assign a stable unique identifier.
2. Require a Line Manager or sponsor for every human identity and a System Owner for every non-person identity.
3. Provision rights only through an approved request linked to [Access Control Rules](access-control-rules.md).
4. Process mover events by reviewing and removing prior-role rights before or with new assignments.
5. Disable leaver and compromised identities according to the risk-based service level in [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md).
6. Reconcile authoritative identities, [Identity Management Records](identity-management-records.md), approved assignments, and target-system accounts.
7. Investigate orphaned, dormant, duplicate, default, expired, shared, unowned, or out-of-band identities and rights.
8. Escalate failed lifecycle events, connector failures, and material reconciliation differences.

### Evidence

- Authoritative joiner, mover, leaver, owner, and expiry events.
- [Identity Management Records](identity-management-records.md) and [Access Rights Records](access-rights-records.md).
- Workflow approvals and provisioning or revocation logs.
- Reconciliation reports and target-system extracts.
- Exception, incident, escalation, and remediation records.
- Metrics showing processing timeliness, failures, and unresolved discrepancies.

### Test Procedure

1. Confirm that all in-scope systems and identity populations are included in the control inventory.
2. Select a risk-based sample of joiners, movers, leavers, privileged identities, suppliers, and non-person identities from the period.
3. Trace each sample from authoritative event through approval, implementation, target-system state, and evidence.
4. Independently extract target accounts and reconcile them to valid identities and approved assignments.
5. Inspect failed events, manual overrides, orphaned accounts, overdue revocations, and exceptions.
6. Reperform selected reconciliation logic and verify remediation closure.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Authoritative identity sources and all in-scope target systems, including privileged and non-person identities |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Every joiner, mover, leaver, owner change, expiry, and compromise event; reconciliation at a documented risk-based frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled identities have valid authoritative status, ownership, approval, and attributable accounts.
- Sampled rights match approved entitlements and lifecycle dates.
- Leaver, expiry, and compromise events meet approved service levels.
- Reconciliation covers the defined population and discrepancies are resolved or formally accepted.
- No active orphaned, default, unauthorised, or unexplained privileged identity remains without immediate containment and escalation.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Leaver access revoked within the agreed service level | Reconcile HR termination events against IAM revocation logs | At least 99% within 24 hours of the termination event; no exception older than 5 working days |
| Scheduled access reviews completed | Review campaign status export | At least 95% of campaigns closed within 10 working days of the due date |
| Orphaned and dormant accounts | Reconcile target-system accounts to authoritative identities | Zero orphaned privileged accounts; dormant accounts (90 days without use) below 1% of the population |

**Measured:** Quarterly. **Evaluated by:** Control Owner (IT Operations Manager), reported to the CISO.

Thresholds implement the monitoring requirement of [Access Management Policy](access-management-policy.md).

### Exceptions and Remediation

Record each exception with affected systems and identities, cause, risk, compensating control, owner, approval, due date, and evidence. Material lifecycle or reconciliation failures shall trigger incident assessment and increased monitoring until corrected.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
