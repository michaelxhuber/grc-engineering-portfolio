# Employment Agreement Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-F2EAD980

Ensure employment and contractual agreements state the information security responsibilities of personnel and the organization — so security obligations are contractually binding from the start of the relationship.

## Framework mapping

- ISO 27002: 6.2
- NIS2: Article 21(2)(i)
- SOC 2: CC1.1, CC1.4

## Template

### Control Objective

Ensure employment and contractual agreements state the information security responsibilities of personnel and the organization — so security obligations are contractually binding from the start of the relationship.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | HR Manager (Human Resources Security Policy). Legal Counsel reviews the clauses. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | HR Manager (employees); System Owner or Process Owner of the supplier relationship (contractors and third parties); Legal Counsel (clauses) |
| Nature | Preventive (contractual obligations) and detective (coverage verification); hybrid |
| Trigger / frequency | At hiring/engagement; on contract template change; coverage review at a defined frequency |
| Coverage | Employment contracts of employees and contractual agreements of contractors and third parties within the ISMS scope |
| Required mechanism | Information security clauses in employment/contractual templates (responsibilities, classification handling, legal obligations, consequences), captured at engagement, coverage tracking |
| Key dependencies | [Human Resources Security Policy](human-resources-security-policy.md), [Employment Contractual Agreements](employment-contractual-agreements.md) (record), [Confidentiality Agreement Control](confidentiality-agreement-control.md), [Disciplinary Process Control](disciplinary-process-control.md), [Supplier Management Policy](supplier-management-policy.md) (third parties) |

### Control Operation

1. Maintain employment and contractual templates that state information security responsibilities. These responsibilities are adherence to policies, information classification and handling duties, legal/regulatory responsibilities, and the consequences of non-compliance. The policies include the Standards of Conduct section of the [Human Resources Security Policy](human-resources-security-policy.md).
2. Ensure agreements are in place and signed at the start of the employment/engagement relationship.
3. Extend equivalent contractual security obligations to contractors and third parties through their agreements per the [Supplier Management Policy](supplier-management-policy.md). That policy states how the standards of conduct reach contractors and supplier staff. It also gives the adherence checks and the contractual remedies.
4. Track coverage so every in-scope person/party has an agreement containing the required security terms.
5. Update agreements when the template's security terms change materially; capture acceptance.
6. Retain agreements as records ([Employment Contractual Agreements](employment-contractual-agreements.md)) per retention requirements.
7. Reconcile agreement security terms with actual obligations and link to [Disciplinary Process Control](disciplinary-process-control.md) for enforcement.

### Evidence

- Employment/contractual templates with information security clauses (review history).
- Signed agreements per individual/party ([Employment Contractual Agreements](employment-contractual-agreements.md)).
- Coverage report: in-scope population vs. agreements with security terms.
- Records of updates following material clause changes.
- Linkage to disciplinary outcomes for non-compliance.

### Test Procedure

1. Verify employment/contractual templates contain the required information security responsibilities.
2. Sample employees, contractors, and third parties; confirm signed agreements with the security terms exist from engagement start.
3. Reconcile the in-scope population against agreement coverage; investigate gaps.
4. Confirm material clause changes drove agreement updates/acceptance.
5. Verify enforcement linkage: non-compliance handled via the disciplinary process.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Employment contracts of employees and contractual agreements of contractors and third parties within the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At hiring/engagement; on contract template change; coverage review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Templates include comprehensive information security responsibilities.
- Sampled personnel/parties have signed agreements with security terms from the start.
- Coverage reconciliation shows no unaddressed in-scope person without security terms.
- Material clause changes were propagated.
- Non-compliance is enforceable and enforced via the disciplinary process.

### Exceptions and Remediation

Pre-existing contracts that predate current security clauses require a remediation plan (addendum or renewal-cycle update) with an owner and target — they are documented exceptions, not permanent gaps. Granting a person access to the organization information with no contractual security obligations is never acceptable. Coverage gaps shall be closed by addendum or access removal within the service level; third-party gaps are routed through [Supplier Management Policy](supplier-management-policy.md) remediation.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
