# Privileged Utility Program Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-1F6D9382

Prevent unauthorised use of utility programs and diagnostic tools that can bypass application, operating-system, database, network, or security controls.

## Framework mapping

- ISO 27002: 8.18
- SOC 2: CC6.1, CC6.8

## Template

### Control Objective

Prevent unauthorised use of utility programs and diagnostic tools that can bypass application, operating-system, database, network, or security controls.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (inventory, restriction, and logging of privileged utilities); System Owners (approval of use on their systems) |
| Nature | Preventive and detective; hybrid |
| Trigger / frequency | Installation, enablement, use, change, and removal; inventory and access review at a risk-based frequency |
| Coverage | Debuggers, shells, database utilities, packet tools, recovery tools, vendor diagnostics, security tools, and other control-bypass utilities |
| Required mechanism | Approved inventory, restricted installation and execution, task-specific authorisation, isolated access path, logging, and review |
| Key dependencies | Asset inventory, software allowlisting, privileged access, change management, endpoint controls, and logging |

### Control Operation

1. Identify utility programs capable of bypassing normal controls and record owner, purpose, platform, approved users, location, and risk.
2. Remove or disable unnecessary utilities in production and other sensitive environments.
3. Restrict installation, storage, execution, and network access to authorised administrators through technical controls where feasible.
4. Require a change, incident, maintenance, or task reference for ad hoc or high-risk use.
5. Separate utility access from ordinary application use and production business processing where feasible.
6. Log who used the utility, when, where, for what task, and what privileged actions or changes resulted.
7. Review inventory, access, use, and exceptions; investigate unauthorised or unexplained execution.

### Evidence

- Approved utility inventory and risk classification.
- Installation, allowlisting, package-management, and endpoint configuration.
- Privileged access assignments and task approvals.
- Execution, command, session, network, and change logs.
- Review results, alerts, investigations, and removal evidence.

### Test Procedure

1. Compare discovered utilities on a risk-based sample of systems with the approved inventory.
2. Verify that unnecessary utilities are absent or disabled and approved utilities are access-restricted.
3. Sample utility executions and trace each to an authorised user, task, time window, and resulting change.
4. Test whether an ordinary user can install or execute selected high-risk utilities.
5. Review alerts and logs for unapproved, unexplained, or control-bypass use.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Debuggers, shells, database utilities, packet tools, recovery tools, vendor diagnostics, security tools, and other control-bypass utilities |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Installation, enablement, use, change, and removal; inventory and access review at a risk-based frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- High-risk utilities are inventoried, owned, necessary, and technically restricted.
- Sampled use is attributable, authorised, task-linked, and logged.
- Unapproved utilities or executions are detected, contained, investigated, and remediated.
- Production utility use does not bypass change, incident, or privileged-access accountability.

### Exceptions and Remediation

Where technical restriction is infeasible, apply compensating isolation, enhanced logging, approval, and post-use review. Exceptions require an owner, risk approval, expiry, and remediation plan.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
