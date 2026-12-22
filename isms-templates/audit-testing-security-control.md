# Audit Testing Security Control

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-A563739D

Ensure audit and assessment testing of operational information systems is planned and conducted so it does not disrupt operations, expose data, or itself become an attack path — balancing assurance with operational integrity and confidentiality.

## Framework mapping

- ISO 27002: 8.34
- NIST RMF: Assess
- ISO 27001: 9.2
- SOC 2: CC4.1

## Template

### Control Objective

Ensure audit and assessment testing of operational information systems is planned and conducted so it does not disrupt operations, expose data, or itself become an attack path — balancing assurance with operational integrity and confidentiality.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. System Owners approve audit and test access to their systems. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Internal ISMS Auditor and external auditors or assessors (planned tests); System Owners (approval and monitoring of test access); IT Operations Manager (technical access and restoration) |
| Nature | Preventive (scoped, agreed, controlled testing) and detective (access logging review); hybrid |
| Trigger / frequency | Per audit/assessment/penetration test against operational systems; control review at a defined frequency |
| Coverage | Audit and assessment activities accessing operational information systems, including internal audits, external assessments, and technical testing |
| Required mechanism | Agreed scope and access between assessor and management, least-privilege/read-only or isolated-copy access, secured assessor devices, logging and monitoring of assessor access, timing to minimize operational impact |
| Key dependencies | [Hardening Policy](hardening-policy.md) (governing), [Audit Programme](audit-programme.md), [Access Management Policy](access-management-policy.md) (assessor access), [Logging Management](logging-management.md), [Results of Vulnerability Assessments or Penetration Tests](results-of-vulnerability-assessments-or-penetration-tests.md) |

### Control Operation

1. Agree audit/assessment scope, systems, data, access level, and timing with management before testing begins; document the agreement.
2. Grant assessors least-privilege access — read-only or isolated copies of data/systems where feasible; avoid granting standing or excessive privilege.
3. Require assessor devices to meet security requirements (patching, malware protection) before connecting to the organization systems.
4. Schedule resource-intensive or intrusive testing to minimize operational impact; require change/approval for tests that could affect availability.
5. Log and monitor assessor access to systems and data for the testing window; revoke access promptly at completion.
6. Protect assessment outputs (findings, extracted data) as classified information; control their handling and retention.
7. Review adherence after each engagement; treat scope or access deviations as exceptions/incidents.

### Evidence

- Agreed scope/access documents per engagement.
- Assessor access grants showing least privilege and time-bounding.
- Assessor device security verification.
- Access logs for the testing window and revocation evidence.
- Handling/protection of assessment outputs.

### Test Procedure

1. Sample audits/assessments against operational systems and verify a documented scope/access agreement preceded testing.
2. Verify assessor access was least-privilege (read-only/isolated copies) and time-bounded, then revoked at completion.
3. Confirm assessor device security requirements were met.
4. Review access logs for the testing window; confirm monitoring and no out-of-scope access.
5. Verify assessment outputs were handled per their classification.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Audit and assessment activities accessing operational information systems, including internal audits, external assessments, and technical testing |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Per audit/assessment/penetration test against operational systems; control review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled engagements had pre-agreed scope and access.
- Assessor access was least-privilege, time-bounded, logged, and revoked at completion.
- Assessor devices met security requirements.
- No out-of-scope access occurred; deviations were handled as exceptions/incidents.
- Assessment outputs were protected per classification.

### Exceptions and Remediation

Testing that genuinely requires elevated or write access (e.g., authenticated penetration testing) requires documented risk-based approval, tighter monitoring, and a rollback plan — never standing or unmonitored privileged access for assessors. Out-of-scope access or operational disruption from testing is a control failure: contain, investigate, and tighten the scope/access agreement and pre-test approval. Assessment outputs leaking outside controlled handling shall be treated as a data incident.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
