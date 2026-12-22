# Web Filtering Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-A320EF81

Reduce exposure to malicious and unauthorised web content by filtering outbound web access on all managed devices — blocking known-malicious destinations and the categories prohibited by the IT Security Policy — without creating unmanaged bypass paths.

## Framework mapping

- ISO 27002: 8.23
- SOC 2: CC6.6, CC6.8

## Template

### Control Objective

Reduce exposure to malicious and unauthorised web content by filtering outbound web access on all managed devices — blocking known-malicious destinations and the categories prohibited by the [IT Security Policy](it-security-policy.md) — without creating unmanaged bypass paths.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (enforcement points, categories, and exceptions, as given in [IT Security Policy](it-security-policy.md)); SOC team, coordinated by the SOC Lead (threat feeds and bypass alerts) |
| Nature | Preventive (blocking) and detective (logging, alerting); automated with managed exception workflow |
| Trigger / frequency | Continuous enforcement; threat-feed updates automatic; category and exception review at a documented frequency |
| Coverage | Web traffic from managed endpoints and servers on-network and off-network (roaming agents), and from the [List of Prohibited Websites and Domains](list-of-prohibited-websites-and-domains.md) |
| Required mechanism | Filtering at gateway and/or endpoint agent covering roaming use, current threat intelligence feeds, category policy aligned to the IT Security Policy, logged decisions, controlled exception process |
| Key dependencies | [IT Security Policy](it-security-policy.md) acceptable-use and category rules, [List of Prohibited Websites and Domains](list-of-prohibited-websites-and-domains.md), threat intelligence, [Malware Protection Control](malware-protection-control.md) (layered defence), [Logging Management](logging-management.md) |

### Control Operation

1. Enforce web filtering for all managed devices through gateway and/or endpoint agents; roaming devices remain filtered off-network.
2. Block known-malicious destinations from continuously updated threat feeds and the maintained [List of Prohibited Websites and Domains](list-of-prohibited-websites-and-domains.md).
3. Apply category blocking per the [IT Security Policy](it-security-policy.md); the category policy has an owner and documented rationale per blocked category.
4. Log filtering decisions (allow/block) with device and identity attribution, respecting applicable privacy requirements for the workforce.
5. Process unblock/exception requests through a defined workflow with risk evaluation, approval, scope (user/group, duration), and recording.
6. Alert on patterns indicating bypass attempts (alternate DNS, unauthorized proxies/VPNs) and investigate per the [Incident Management Policy](incident-management-policy.md).
7. Review category policy, exceptions, and bypass findings at the documented frequency; feed confirmed-malicious encounters into [Threat Intelligence Management](threat-intelligence-management.md).

### Evidence

- Filtering policy configuration (categories, feeds) and change history.
- Coverage report: managed devices with active filtering, on- and off-network.
- Block/allow logs and blocked-threat statistics.
- Exception requests with risk evaluation, approval, scope, and expiry.
- Bypass-attempt alerts and investigation outcomes.
- Periodic category and exception review records.

### Test Procedure

1. Reconcile filtering coverage against the managed-device inventory, including roaming devices.
2. Attempt (authorised) access to representative blocked categories and known-test-malicious URLs from on-network and roaming sampled devices; verify blocking and logging.
3. Test a common bypass vector (e.g., changing DNS or using an unauthorized proxy) on a sampled managed device; verify prevention or detection.
4. Sample exceptions for risk evaluation, approval, scope, and expiry; verify expired exceptions were removed.
5. Review bypass alerts from the period and trace sampled cases to investigation.
6. Verify threat-feed currency and the last category/exception review against the documented frequency.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Web traffic from managed endpoints and servers on-network and off-network (roaming agents), and from the [List of Prohibited Websites and Domains](list-of-prohibited-websites-and-domains.md) |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous enforcement; threat-feed updates automatic; category and exception review at a documented frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Filtering is active on all sampled managed devices, including off-network.
- Test accesses to blocked categories and malicious test URLs are blocked and logged in every sampled case.
- Bypass attempts are prevented or detected and investigated.
- All sampled exceptions are risk-assessed, approved, scoped, and unexpired.
- Reviews ran on schedule, and feeds are current.

### Exceptions and Remediation

Role-based unblocking (e.g., security research, marketing access to social platforms) is permissible through the exception workflow with named users, justification, and expiry — blanket disabling of filtering for a device or user population is never an acceptable exception. Detected deliberate bypass shall be handled per the [Incident Management Policy](incident-management-policy.md) and the disciplinary process where warranted; filtering gaps (uncovered devices, stale feeds) shall be remediated within the defined service level and verified by re-test.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
