# Sensitive Information Access Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-A8767683

Ensure access to sensitive information and associated assets is restricted to those authorized on a need-to-know basis and enforced at the information/application layer — so classification-based restrictions are actually applied, not just declared.

## Framework mapping

- ISO 27002: 8.3
- NIS2: Article 21(2)(i), Article 21(3)
- SOC 2: CC6.1, CC6.3, C1.1

## Template

### Control Objective

Ensure access to sensitive information and associated assets is restricted to those authorized on a need-to-know basis and enforced at the information/application layer — so classification-based restrictions are actually applied, not just declared.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. Asset Owners define the need-to-know access model for their information. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (provisioning to the access model); System Owners (enforcement in each application and system) |
| Nature | Preventive (access restriction) and detective (access verification); hybrid |
| Trigger / frequency | At access grant and change; continuous enforcement; access verification aligned to the access-review cycle |
| Coverage | Systems, applications, repositories, and datasets holding sensitive/classified information in the ISMS scope |
| Required mechanism | Need-to-know access restriction driven by classification, enforced via access control lists/entitlements, dynamic/attribute-based restriction where warranted, and verification against an authoritative access model |
| Key dependencies | [Asset Management Policy](asset-management-policy.md), [Access Management Policy](access-management-policy.md) (authorization), [Information Classification and Labelling Control](information-classification-and-labelling-control.md) (what is sensitive), [Access Control Rules](access-control-rules.md), [Access Rights Review Procedure](access-rights-review-procedure.md) (verification) |

### Control Operation

1. Restrict access to sensitive information based on classification and need-to-know; access is granted only through the authorized process in the [Access Management Policy](access-management-policy.md).
2. Enforce restriction at the information/application layer (ACLs, entitlements, row/field-level controls, rights management) appropriate to the system.
3. Apply dynamic or attribute-based restriction (context, location, device posture) where the sensitivity and risk warrant.
4. Maintain the authoritative access model (who should have what) in [Access Control Rules](access-control-rules.md); provision strictly to it.
5. Verify actual access against the authoritative model via the access-review cycle ([Access Rights Review Procedure](access-rights-review-procedure.md)); remove access exceeding need.
6. Monitor access to highly sensitive datasets for anomalous patterns via [Anomalous Activity Monitoring Control](anomalous-activity-monitoring-control.md).
7. Investigate and remediate unauthorized access or restriction failures as security events.

### Evidence

- Classification-driven access model in [Access Control Rules](access-control-rules.md).
- Entitlement/ACL configuration for sampled sensitive systems.
- Access-review results reconciling actual access to the model.
- Monitoring of access to highly sensitive datasets.
- Remediation records for restriction failures.

### Test Procedure

1. For a sample of sensitive systems/datasets, obtain the authoritative access model and the live entitlements.
2. Reconcile live access against the model; identify access exceeding need-to-know.
3. Verify enforcement mechanism (ACL/entitlement/field-level) actually restricts a test unauthorized access.
4. Confirm access reviews covered the sampled sensitive systems and removed excess access.
5. Trace any restriction failures/unauthorized access to remediation as security events.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Systems, applications, repositories, and datasets holding sensitive/classified information in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At access grant and change; continuous enforcement; access verification aligned to the access-review cycle) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Live access to sampled sensitive systems matches the need-to-know model.
- Enforcement mechanisms block test unauthorized access.
- Access reviews covered sensitive systems and removed excess access.
- Highly sensitive datasets are monitored for anomalous access.
- Restriction failures were remediated as security events.

### Exceptions and Remediation

Broad access required by an operational role (e.g., a DBA) shall be minimized, justified, monitored, and reviewed at enhanced frequency rather than treated as unrestricted — standing broad access to sensitive data without compensating monitoring is not acceptable. Access found exceeding need-to-know shall be removed within the service level. Unauthorized access to sensitive information shall be handled via the [Incident Management Policy](incident-management-policy.md) including exposure assessment.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
