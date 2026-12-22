# Results of any Corrective Action

- Type: record
- Requirement: required
- PDCA phase: act
- Artefact ID: ART-6C910784

This record gives the results of each corrective action in the Information Security Management System (ISMS) of the organization.

## Framework mapping

- ISO 27001: 9.2, 9.3.2, 7.5, 10.2
- NIS2: Article 21(4), Article 20, Article 20(1), Article 23
- NIST CSF: DE.AE, GV.PO, ID.IM, ID.IM-01
- ISO 22301: 10.1
- SOC 2: CC4.2

## Template

### Purpose

This record gives the results of each corrective action in the Information Security Management System (ISMS) of the organization. It is the documented information that ISO/IEC 27001:2022 clause 10.2 g) requires. [Nature of Nonconformities and any Subsequent Actions Taken](nature-of-nonconformities-and-any-subsequent-actions-taken.md) holds the nature of each nonconformity and the subsequent actions (clause 10.2 f). This record is the evidence for the effectiveness review in [Corrective Action Procedure](corrective-action-procedure.md) Phase 6 (clause 10.2 d).

In ISO/IEC 27001:2022, clause 10.2 covers nonconformity and corrective action, and clause 10.1 covers continual improvement.

### Scope

This record applies to each corrective action (CA) for an entry in [Nature of Nonconformities and any Subsequent Actions Taken](nature-of-nonconformities-and-any-subsequent-actions-taken.md). It also applies to the verification of a "no action beyond the correction" result, as given in [Corrective Action Procedure](corrective-action-procedure.md) step 6.4.

The verification of an improvement action from Phase 8 does not go into this record. The verifier records it in the ISMS action tracker.

### Ownership and Responsibilities

The ISMS Manager is the Record Owner of this record. The Chief Information Security Officer (CISO) approves it.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Implement the corrective action and record the evidence | Action Owner | Process Owner | ISMS Manager | None |
| Verify effectiveness and record the result | Internal ISMS Auditor (internal audit findings); ISMS Manager (other sources) | CISO | Process Owner | Action Owner |
| Close the register entry and update the ISMS | ISMS Manager | CISO | Process Owner; Risk Owner | Top Management |
| Escalate an overdue or not effective action | ISMS Manager | CISO | Process Owner | Top Management |

If the ISMS Manager is the Action Owner of a nonconformity from a source other than internal audit, the CISO verifies. The verifier is never the Action Owner. [Corrective Action Procedure](corrective-action-procedure.md) Phase 6 gives these rules.

### Closure Criteria

A corrective action is closed only when all of these criteria are true:

1. **Correction complete:** the correction and the action on the consequences are complete and have evidence.
2. **Corrective action implemented:** the action that removes the root cause is complete. The Implemented column gives the date.
3. **Evidence of effectiveness:** objective evidence shows that the root cause is eliminated, for example a configuration export, an audit sample, or a measurement.
4. **No recurrence:** the nonconformity did not occur again during the verification period. The verification period is given in [Corrective Action Procedure](corrective-action-procedure.md) step 6.4: at least 30 calendar days after implementation, or one full operating cycle of the control if that is longer.
5. **Verifier result:** the verifier recorded the result "Effective". The ISMS Manager closes the register entry only after this result.

### Effectiveness Verification Table

The rows are examples. They show the record on 2026-03-16, the same date as the examples in [Nature of Nonconformities and any Subsequent Actions Taken](nature-of-nonconformities-and-any-subsequent-actions-taken.md). NC-2026-002 and NC-2026-003 have no approved plan on that date. Thus they have no CA yet.

| CA ID | NC ID | Action taken | Implemented | Verification basis (method and evidence) | Verification date | Result | Verifier |
|---|---|---|---|---|---|---|---|
| CA-2025-001 (Example) | NC-2025-001 | Conditional Access rule enforces MFA. Monthly MFA compliance report. | 2025-03-20 | Export of the MFA compliance report. Sample of 5 administrator accounts checked for MFA. No recurrence in 31 days. | 2025-04-20 | Effective: all privileged accounts have MFA. | Internal ISMS Auditor |
| CA-2025-002 (Example) | NC-2025-002 | Quarterly restore tests in the operations calendar. Automatic reminder and escalation when a test is missed. | 2025-07-04 | Operations calendar reviewed. Logs of the restore tests on 2025-07-15 and 2025-10-02 checked. No missed test in one full quarterly cycle. | 2025-10-06 | Effective: the restore test was on time and recorded. | Internal ISMS Auditor |
| CA-2025-003 (Example) | NC-2025-003 | Security annex added to all contract templates. Supplier onboarding checks the annex. | Not yet | Planned: supplier onboarding walkthrough. The next 2 new supplier contracts checked for the annex. | Not yet | Pending | Internal ISMS Auditor (planned) |
| CA-2026-001 (Example) | NC-2026-001 | Automatic training assignment in the HR system for all new starters. Onboarding checklist updated. | Not yet | Planned: 3 new starters checked for training completion within 2 weeks. Phishing simulation 60 days after implementation. | Not yet | Pending | ISMS Manager (planned) |

### Closure Status Summary

The summary counts the rows of the Effectiveness Verification Table.

| Result | Count | Share |
|---|---|---|
| Effective | 2 | 50% |
| Pending | 2 | 50% |
| Not effective | 0 | 0% |
| **Total** | **4** | **100%** |

### Not Effective Actions

When the verification shows that a corrective action did not eliminate the root cause, follow [Corrective Action Procedure](corrective-action-procedure.md) steps 6.5 and 7.1 and the section "Exceptions and Escalation":

1. The verifier records the result "Not effective" and reopens the nonconformity.
2. The Action Owner repeats Phases 3 to 5 with a revised plan and a new due date.
3. The ISMS Manager escalates an overdue action to the CISO. The ISMS Manager also escalates an action that is not effective after its second verification.
4. The CISO reports each unresolved escalation to Top Management in the ISMS Steering Committee.
5. The ISMS Manager determines whether the nonconformity needs a change to the ISMS (clause 10.2 e).

### Completion Instructions

1. Complete all fields that apply. Write `N/A` and a reason when a field does not apply.
2. Give the verification basis: the method and the evidence. Link or name the evidence.
3. Give the verifier as a role. Do not give the Action Owner as the verifier.
4. Identify the preparer and the reviewer, and record approval where it is necessary.

### Retention and Protection

Keep this record in the approved ISMS repository. Give access that agrees with its classification. Retain it as [Documents and Records Policy](documents-and-records-policy.md) and the applicable legal, regulatory, and contractual obligations require.

### Exceptions

Operational constraints can stop the verification at the end of the verification period. In that case, the ISMS Manager records the reason and sets a revised verification date. The CISO approves the revised date.

This record is updated upon each CA closure or status change and presented at every management review as a mandatory input per Cl. 9.3.2. The ISMS Manager is responsible for maintaining the register.

| Role | Name | Date | Signature |
|---|---|---|---|
| ISMS Manager | | {Today's Date} | |
| CISO | | {Today's Date} | |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
