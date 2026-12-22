# Network Security Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-736F5EFF

Ensure networks and network devices are securely configured, managed, and monitored so information in transit and connected services are protected from unauthorised access, interception, and disruption.

## Framework mapping

- ISO 27002: 8.20
- PCI DSS: 1.2.2, 1.2.7
- NIST CSF: PR.IR-01
- GDPR: Article 32
- SOC 2: CC6.1, CC6.6

## Template

### Control Objective

Ensure networks and network devices are securely configured, managed, and monitored so information in transit and connected services are protected from unauthorised access, interception, and disruption.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager |
| Nature | Preventive (hardened configuration, controlled change) and detective (configuration and traffic monitoring); hybrid |
| Trigger / frequency | On every network change; configuration compliance checks and ruleset reviews at a documented frequency (at least every six months for security rulesets) |
| Coverage | Routers, switches, firewalls, wireless, load balancers, VPN concentrators, virtualized/software-defined networks, and cloud network constructs in the ISMS scope |
| Required mechanism | Hardening baselines per the [Hardening Policy](hardening-policy.md), authenticated and encrypted device administration, change-managed configuration, ruleset review, configuration backup, and monitoring per the [Logging and Monitoring Policy](logging-and-monitoring-policy.md) |
| Key dependencies | [Network Architecture Documentation Control](network-architecture-documentation-control.md), [Change and Configuration Management Policy](change-and-configuration-management-policy.md), [Privileged Access Rights Management](privileged-access-rights-management.md) (device admin access), [Network Segregation Control](network-segregation-control.md), [Network Services Security](network-services-security.md) |

### Control Operation

1. Apply documented hardening baselines to every network device class: disable unused services and ports, change default credentials, approved firmware levels, secure management protocols only.
2. Administer devices only over encrypted, authenticated channels from designated management networks, with individual administrator accounts and MFA per the [Access Management Policy](access-management-policy.md).
3. Change network configuration only through change management; the device's running configuration shall match the approved configuration of record.
4. Review firewall and access rulesets at the documented frequency: remove unused, shadowed, or overly permissive rules; every rule has an owner and business justification.
5. Back up device configurations automatically; alert on unauthorised configuration drift.
6. Separate network operation duties from ICT system operation where the [IT Security Policy](it-security-policy.md) requires segregation.
7. Monitor device health, configuration changes, and security events; route anomalies to the SOC Lead.
8. Verify virtualized and cloud network controls (security groups, NACLs, SDN policies) against the same baseline and review discipline.

### Evidence

- Hardening baselines per device class and approval history.
- Configuration-of-record repository, automated backups, and drift alerts.
- Change records linked to configuration changes.
- Ruleset review results with rule ownership and removals.
- Device administration access lists and authentication configuration.
- Monitoring alerts on network devices and their handling.

### Test Procedure

1. Sample devices per class and compare running configuration against the hardening baseline and the configuration of record.
2. Verify management-plane controls: encrypted protocols only, management network restriction, individual accounts, MFA.
3. Sample configuration changes from the period and trace each to an approved change record.
4. Inspect the latest ruleset review: completeness, rule justification, removals executed; re-perform the review for a sampled rule subset.
5. Review drift alerts and trace sampled alerts to investigation and correction.
6. Verify cloud/virtual network constructs in the sample follow the same baseline and review cadence.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Routers, switches, firewalls, wireless, load balancers, VPN concentrators, virtualized/software-defined networks, and cloud network constructs in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On every network change; configuration compliance checks and ruleset reviews at a documented frequency (at least every six months for security rulesets)) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled devices conform to baselines; deviations are documented, time-limited exceptions.
- No unmanaged configuration change: every sampled change maps to an approved change record, and drift alerts were investigated.
- Ruleset reviews ran on schedule; no unjustified, shadowed, or expired rules remain in the sample.
- Device administration is restricted, individually attributable, and MFA-protected.
- Cloud and virtualized network controls meet the same standard as physical devices.

### Exceptions and Remediation

Devices that cannot meet a baseline element (vendor limitations, legacy firmware) require a documented exception with compensating controls (isolation, enhanced monitoring), owner, approval, expiry, and a replacement or upgrade plan. Default credentials, unencrypted management protocols on production devices, and rules without an owner are never acceptable exceptions. Unauthorised configuration changes shall be treated as security events; baseline deviations shall be corrected within the service level for the device's criticality.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
