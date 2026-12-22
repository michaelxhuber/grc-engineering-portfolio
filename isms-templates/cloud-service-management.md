# Cloud Service Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-C426793E

Ensure cloud services are acquired, used, managed, and exited in line with the organization's information security requirements — so cloud adoption does not move data and workloads outside the reach of the ISMS.

## Framework mapping

- ISO 27002: 5.23
- NIS2: Article 21(2)(d)
- SOC 2: CC9.2

## Template

### Control Objective

Ensure cloud services are acquired, used, managed, and exited in line with the organization's information security requirements — so cloud adoption does not move data and workloads outside the reach of the ISMS.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | System Owners (each cloud service: register entry, approval request, provider assurance review, exit plan); IT Operations Manager (cloud platform operation and configuration); supplier relationship owners (cloud contracts) |
| Nature | Preventive (selection criteria, secure config, exit planning) and detective (posture and compliance review); hybrid |
| Trigger / frequency | At cloud-service acquisition and change; posture/compliance review at a defined frequency; on exit |
| Coverage | IaaS, PaaS, and SaaS services holding or processing the organization information in the ISMS scope |
| Required mechanism | Cloud selection/approval criteria, defined shared-responsibility and security configuration, monitoring of cloud security posture, provider assurance review, and exit/portability planning |
| Key dependencies | [Cloud Services Policy](cloud-services-policy.md), [Supplier Management Policy](supplier-management-policy.md) / [Supplier Security Control](supplier-security-control.md) (provider assurance), [Hardening Policy](hardening-policy.md) (cloud config), [Information Deletion Verification](information-deletion-verification.md) (exit deletion), [Capacity Management Oversight](capacity-management-oversight.md) |

### Control Operation

1. Acquire cloud services only against approved selection criteria (security, compliance, data residency, exit) with documented approval and defined usage scope.
2. Define and apply the shared-responsibility split and secure configuration baselines for each service (identity, network, encryption, logging) per the [Hardening Policy](hardening-policy.md).
3. Monitor cloud security posture (misconfiguration, exposure, drift) using cloud-native or third-party tooling; remediate findings within service levels.
4. Review provider assurance (certifications, SOC/C5/ISO reports) per the [Supplier Management Policy](supplier-management-policy.md); track findings affecting consumed services.
5. Manage information security incidents in cloud per the [Incident Management Policy](incident-management-policy.md), accounting for shared responsibility and provider notification.
6. Maintain exit/portability plans: data extraction, secure deletion at exit ([Information Deletion Verification](information-deletion-verification.md)), and avoidance of unacceptable lock-in for critical services.
7. Review cloud services against criteria and scope at a defined frequency; decommission shadow or non-compliant services.

### Evidence

- Cloud service inventory with approval, scope, and selection-criteria assessment.
- Shared-responsibility and secure-configuration baselines per service.
- Posture-monitoring findings and remediation.
- Provider assurance reviews and findings tracking.
- Exit/portability plans and exit deletion evidence.

### Test Procedure

1. Sample cloud services and confirm approval against selection criteria with defined scope.
2. Verify secure configuration baselines are applied (identity, network, encryption, logging) for the sample.
3. Review posture-monitoring findings and trace remediation within service levels.
4. Confirm provider assurance was reviewed and findings tracked.
5. Verify exit/portability plans exist for critical services and that exit deletion is evidenced where services were terminated.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | IaaS, PaaS, and SaaS services holding or processing the organization information in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At cloud-service acquisition and change; posture/compliance review at a defined frequency; on exit) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled cloud services were approved against criteria with defined scope.
- Secure configuration baselines are applied and posture findings remediated.
- Provider assurance is current and reviewed.
- Cloud incidents are handled accounting for shared responsibility.
- Exit/portability and exit-deletion are planned and evidenced.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Registration before use | Reconcile the cloud service register against expenditure and network telemetry | 100% of cloud services in use are registered and risk-assessed; any unsanctioned service is withdrawn or approved within 10 working days |
| Configuration posture | Cloud security posture benchmark scan | At least 95% of benchmark checks pass; critical misconfigurations remediated within 7 days |
| Exit and portability | Contract and exit-plan review for critical services | 100% of critical cloud services hold a tested exit plan reviewed within 12 months |

**Measured:** Quarterly. **Evaluated by:** ISMS Manager, reported to the CISO.

Thresholds implement the monitoring requirement of [Cloud Services Policy](cloud-services-policy.md).

### Exceptions and Remediation

A business-critical cloud service with residual risk (e.g., limited exit options) requires documented risk acceptance with compensating controls and a roadmap. Shadow cloud services (unapproved, holding the organization data) are never acceptable — discover, risk-assess, and either onboard with controls or decommission within the service level. Cloud misconfigurations exposing data shall be remediated within service levels and treated as incidents where exposure occurred.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
