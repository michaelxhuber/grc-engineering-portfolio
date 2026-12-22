# Configuration Management Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-387A6D6B

Ensure hardware, software, services, and networks are configured to secure baselines and that configuration is established, documented, monitored for drift, and corrected — so systems stay in a known, hardened state over time.

## Framework mapping

- ISO 27002: 8.9
- NIS2: Article 21(2)(e)
- PCI DSS: 2.2
- NIST CSF: PR.PS-01
- SOC 2: CC5.2, CC7.1, CC8.1

## Template

### Control Objective

Ensure hardware, software, services, and networks are configured to secure baselines and that configuration is established, documented, monitored for drift, and corrected — so systems stay in a known, hardened state over time.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (configuration templates, records, and drift monitoring, with configuration management tooling); System Owners (configuration of their systems); Change Manager (changes to approved baselines) |
| Nature | Preventive (baselines, enforced configuration) and detective (drift monitoring); automated where tooling exists, hybrid |
| Trigger / frequency | At provisioning and change; continuous or scheduled drift monitoring; baseline review at a defined frequency |
| Coverage | Servers, endpoints, network devices, cloud resources, and services in the ISMS scope |
| Required mechanism | Secure configuration baselines/templates ([Standard Configuration Templates](standard-configuration-templates.md)), enforcement via configuration management, drift detection and correction, baseline currency review |
| Key dependencies | [Change and Configuration Management Policy](change-and-configuration-management-policy.md), [Hardening Policy](hardening-policy.md), [Standard Configuration Templates](standard-configuration-templates.md) (record), [Configuration Logs](configuration-logs.md), [Change Management Oversight](change-management-oversight.md), configuration management/IaC tooling |

### Control Operation

1. Maintain secure configuration baselines/templates per asset class, derived from the [Hardening Policy](hardening-policy.md) and recognized benchmarks.
2. Apply baselines at provisioning through standard builds, golden images, or infrastructure-as-code.
3. Enforce configuration through configuration management tooling; changes to configuration go through [Change Management Oversight](change-management-oversight.md).
4. Monitor for configuration drift (continuous or scheduled) and alert on deviations from baseline.
5. Correct drift within risk-based service levels; investigate unexplained drift as a potential unauthorized change or compromise.
6. Record configuration state and changes in [Configuration Logs](configuration-logs.md).
7. Review and update baselines at a defined frequency against new threats, vulnerabilities, and technology changes.

### Evidence

- Secure baselines/templates per asset class ([Standard Configuration Templates](standard-configuration-templates.md)).
- Build/IaC evidence applying baselines at provisioning.
- Drift monitoring output and alerts.
- Drift-correction records and investigations of unexplained drift.
- Baseline review/update history.

### Test Procedure

1. For a sample of asset classes, obtain the baseline and compare a sample of live assets' configuration against it.
2. Verify baselines are applied at provisioning (build/IaC evidence).
3. Inspect drift monitoring: deviations detected and alerted for the period.
4. Trace sampled drift to correction within service levels; verify unexplained drift was investigated.
5. Confirm baselines were reviewed/updated within the cycle against current threats.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Servers, endpoints, network devices, cloud resources, and services in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At provisioning and change; continuous or scheduled drift monitoring; baseline review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled live assets conform to their secure baselines; deviations are documented exceptions.
- Baselines are applied at provisioning.
- Drift is detected, alerted, and corrected within service levels.
- Unexplained drift is investigated.
- Baselines are current against evolving threats.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Baseline coverage | Reconcile in-scope system types against approved baselines | 100% of in-scope system types have an approved, version-controlled baseline |
| Baseline compliance | Automated configuration scan | At least 95% of systems compliant with their baseline; critical deviations remediated within 14 days |
| Exception control | Review of approved hardening exceptions | Zero exceptions beyond their approved expiry date |

**Measured:** Monthly. **Evaluated by:** IT Operations Manager, verified by the ISMS Manager.

Thresholds implement the monitoring requirement of [Hardening Policy](hardening-policy.md).

### Exceptions and Remediation

A justified baseline deviation (application requirement, vendor constraint) requires a documented exception with compensating controls, owner, approval, and expiry. Production systems running off-baseline without an exception, or unexplained drift on a security-relevant configuration, are not acceptable standing states — correct within the service level for the asset's criticality and investigate unexplained drift as a potential unauthorized change via [Change Management Oversight](change-management-oversight.md) and, if warranted, the [Incident Management Policy](incident-management-policy.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
