# Information Security Policy Control

- Type: control
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-40234F84

Ensure the Information Security Policy and its topic-specific policies are current, approved at the correct level, communicated, acknowledged, and independently reviewed — so the policy framework remains authoritative and actually reflects the organization's risks and obligations.

## Framework mapping

- ISO 27002: 5.1, 5.2, 5.35
- NIS2: Article 21(2)(a), Article 21(2)(d), Article 21(2)(f), Article 21(2)(i)
- SOC 2: CC2.2, CC5.3

## Template

### Control Objective

Ensure the Information Security Policy and its topic-specific policies are current, approved at the correct level, communicated, acknowledged, and independently reviewed — so the policy framework remains authoritative and actually reflects the organization's risks and obligations. Top Management approves the Information Security Policy. The Chief Information Security Officer (CISO) approves the topic-specific policies.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The CISO is accountable for the ISMS and its processes |
| Operator | ISMS Manager (policy register, communication, acknowledgement tracking); Document Owners (review of their topic-specific policies); Line Managers (acknowledgement by their personnel); Internal ISMS Auditor (independent review under 5.35) |
| Nature | Preventive (approval, communication) and detective (review, acknowledgement tracking); hybrid |
| Trigger / frequency | Review of the Information Security Policy at least annually, review of each topic-specific policy at its planned interval, and review of both on significant change; acknowledgement on issue of a new or changed policy, within 30 days of hire, and at least every 12 months; independent review per audit programme |
| Coverage | The Information Security Policy and all topic-specific policies in the ISMS |
| Required mechanism | Policy register with versions and review dates, Top Management approval of the Information Security Policy, CISO approval of topic-specific policies, communication and acknowledgement tracking, independent review of information security |
| Key dependencies | [Information Security Policy](information-security-policy.md), [Documents and Records Policy](documents-and-records-policy.md) (version control), [Awareness Management Policy](awareness-management-policy.md) (communication), [Audit Programme](audit-programme.md), [ISMS Review and Monitoring](isms-review-and-monitoring.md) |

### Control Operation

1. Maintain a policy register listing the Information Security Policy and all topic-specific policies with owner, version, approval, and next-review date.
2. Review each policy at its planned interval and on significant change (business strategy, regulation, risk, threat landscape); record the review and outcome.
3. Obtain documented Top Management approval for the Information Security Policy and its material changes. Obtain documented CISO approval for each topic-specific policy and its material changes.
4. Communicate policies to relevant personnel and interested parties. Track acknowledgement on issue of a new or changed policy, within 30 days of hire, and at least every 12 months, per [Awareness Management Policy](awareness-management-policy.md). Line Managers make sure that their personnel give the acknowledgement.
5. Maintain version control and ensure superseded versions are withdrawn from use per [Documents and Records Policy](documents-and-records-policy.md).
6. Arrange independent review of the organization's approach to information security (Internal ISMS Auditor or another independent function) at planned intervals (5.35) and act on findings.
7. Track overdue reviews, missing approvals, and low acknowledgement rates as deficiencies.

### Evidence

- Policy register with versions, approvals, and review dates.
- Policy review records and approval evidence (Top Management for the Information Security Policy; CISO for topic-specific policies).
- Communication and acknowledgement tracking, with person, policy, version, and date for each acknowledgement.
- Independent review reports and resulting actions.
- Version-control records and withdrawal of superseded versions.

### Test Procedure

1. Verify the policy register is complete and current for the ISP and topic-specific policies.
2. Sample policies and confirm review within the planned interval, with recorded outcome and approval at the correct level (Top Management for the Information Security Policy; CISO for topic-specific policies).
3. Verify communication and sample acknowledgement records against the current applicable policy versions, including for recent joiners within 30 days of hire, after a new or changed policy, and for the 12-month renewal.
4. Confirm independent review of information security occurred per the audit programme and findings were actioned.
5. Confirm in-use policies are the current approved versions; superseded versions withdrawn.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

The independent tester is independent of the Control Owner and the operators. For test step 4, the tester is not the Internal ISMS Auditor who performed the independent review.

| Parameter | Specification |
|---|---|
| Population | The Information Security Policy and all topic-specific policies in the ISMS |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Review of the Information Security Policy at least annually, review of each topic-specific policy at its planned interval, and review of both on significant change; acknowledgement on issue of a new or changed policy, within 30 days of hire, and at least every 12 months; independent review per audit programme) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- All policies are registered, current, and reviewed within their planned interval.
- The Information Security Policy and its material changes carry documented Top Management approval. Topic-specific policies and their material changes carry documented CISO approval.
- Policies are communicated and acknowledged on issue of a new or changed policy, by new joiners within 30 days of hire, and at least every 12 months.
- Independent review of information security occurred and findings were actioned.
- Only current approved versions are in use.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation. Where it reflects a failure of the policy rather than of a single instance, it is raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Objective achievement | Progress against the documented information security objectives | At least 80% of objectives on track; any objective off track carries a dated recovery plan |
| Control effectiveness | Aggregate results of control testing | At least 95% of tested controls pass; every failure raises a nonconformity |
| Corrective action currency | Corrective action tracker review | Zero overdue corrective actions arising from critical findings |
| Policy acknowledgement rate | The communication and acknowledgement tracking of this control (person, policy, version, date), compared with the list of in-scope personnel and with the current applicable version of each policy in the policy register | 100% of in-scope personnel acknowledged the current applicable version of each policy for their role: on issue of a new or changed policy, within 30 days of hire, and within 12 months of their last acknowledgement. An acknowledgement of a superseded version counts as open until the person acknowledges the current version. Each missing acknowledgement has a dated follow-up by the Line Manager |

**Measured:** Quarterly. **Evaluated by:** ISMS Manager. **Accountable:** CISO, who reports the results to Top Management through management review.

Thresholds implement the monitoring requirement of [Information Security Policy](information-security-policy.md).

### Exceptions and Remediation

A policy review delayed by a pending reorganization or regulatory change may carry a documented extension with a revised date. The approver of that policy approves the extension: Top Management for the Information Security Policy, the CISO for a topic-specific policy. The extension does not accept residual risk. No policy shall exceed its maximum review interval. An unapproved or uncommunicated policy in force, or operating on a superseded version, is never an acceptable standing state. Low acknowledgement rates shall trigger targeted follow-up via [Awareness Management Policy](awareness-management-policy.md); independent-review findings shall be remediated through corrective action and reported into [ISMS Review and Monitoring](isms-review-and-monitoring.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
