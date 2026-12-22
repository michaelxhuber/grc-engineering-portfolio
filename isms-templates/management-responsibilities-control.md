# Management Responsibilities Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-5199BA60

Ensure management actively requires and enables all personnel to apply information security per the established policies and procedures — so that security is a visible management expectation backed by direction, resources, and accountability, not an IT afterthought.

## Framework mapping

- ISO 27002: 5.4
- ISO 27001: 5.3
- SOC 2: CC1.1, CC1.3, CC1.5, CC2.2

## Template

### Control Objective

Ensure management actively requires and enables all personnel to apply information security per the established policies and procedures — so that security is a visible management expectation backed by direction, resources, and accountability, not an IT afterthought.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Top Management and each Line Manager; HR Manager and ISMS Manager in support |
| Nature | Preventive (direction, resourcing, expectations) and detective (compliance verification); hybrid |
| Trigger / frequency | Continuous management responsibility; verification each quarter in the ISMS Steering Committee and at onboarding/role change |
| Coverage | All managers and, through them, all employees and contractors within the ISMS scope |
| Required mechanism | Management endorsement and communication of expectations, role-specific security briefings, adequate resourcing, accessible reporting channels, and enforcement of accountability |
| Key dependencies | [Information Security Policy](information-security-policy.md), [Human Resources Security Policy](human-resources-security-policy.md), [Awareness Management Policy](awareness-management-policy.md) (training), [Disciplinary Process Control](disciplinary-process-control.md), [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md) |

### Control Operation

1. Top Management and each Line Manager visibly endorse and communicate the requirement to comply with information security policies and procedures. Top Management shows ethical conduct in its own decisions and actions, as the standards of conduct require (tone at the top).
2. Personnel are briefed on their information security roles and responsibilities before being granted access to sensitive information or systems, and on role change.
3. Personnel are provided guidelines stating the security expectations of their role and are motivated to meet them.
4. Management allocates adequate resources and time for implementing security processes and controls (so compliance is achievable, not just demanded).
5. Conformance to the policies, including the code of conduct, is required and supported. The code of conduct is the Standards of Conduct section of the [Human Resources Security Policy](human-resources-security-policy.md).
6. Confidential reporting channels for security concerns and policy violations are provided, communicated, and protected (no retaliation).
7. Non-compliance is addressed consistently via [Disciplinary Process Control](disciplinary-process-control.md). Each quarter, Top Management verifies adherence to the expectations, including the standards of conduct, in the ISMS Steering Committee. The ISMS Manager prepares the input: the acknowledgement rate, the anonymised disciplinary case trends from the HR Manager, and the reported policy violations. Top Management also reviews these results in each clause 9.3 management review as monitoring and measurement results, as given in the [Management Review Procedure](management-review-procedure.md).

### Evidence

- Management communications endorsing information security expectations.
- Role-based briefing/onboarding records for security responsibilities.
- Role security guidelines provided to staff.
- Resource/time allocation evidence for security processes.
- Confidential reporting channel documentation and usage.
- Records of action on non-compliance.
- ISMS Steering Committee minutes that record the quarterly adherence verification and its actions.

### Test Procedure

1. Review management communications for active, current endorsement of security expectations.
2. Sample personnel (including recent joiners/role changers) and verify they received security responsibility briefings and role guidelines.
3. Assess whether resources/time for security processes are adequate (interview/sample, not just assertion).
4. Verify confidential reporting channels exist, are communicated, accessible, and protected from retaliation.
5. Confirm non-compliance was addressed consistently via the disciplinary process for sampled cases.
6. Inspect the ISMS Steering Committee minutes of the test period. Confirm that Top Management verified adherence each quarter and that each action has an owner.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All managers and, through them, all employees and contractors within the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | Test at least once a year. Test again after any material change to the control, its systems, or its population. Review the operating evidence at the frequency of the control: each quarter in the ISMS Steering Committee, and at onboarding or role change. Management responsibility is continuous. |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Management endorsement of security expectations is active and communicated.
- Sampled personnel received role briefings and guidelines before/at access.
- Resources and time for security processes are adequate to make compliance achievable.
- Confidential, non-retaliatory reporting channels exist and are used.
- Non-compliance is addressed consistently.
- Top Management verified adherence in each quarterly ISMS Steering Committee meeting of the test period.

### Exceptions and Remediation

A temporary resourcing shortfall that impairs security compliance requires a documented risk acceptance by all signers for its risk level under [Risk Acceptance Criteria](risk-acceptance-criteria.md), with a remediation plan — demanding compliance while withholding the means to achieve it is a management failure, not an acceptable exception. Absent or retaliatory reporting channels are never acceptable. Patterns of unaddressed non-compliance shall escalate to Top Management and feed [ISMS Review and Monitoring](isms-review-and-monitoring.md); recurring resourcing gaps shall be raised at management review.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
