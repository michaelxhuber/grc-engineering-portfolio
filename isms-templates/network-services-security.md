# Network Services Security

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-2E18B6BC

Ensure that security mechanisms, service levels, and security requirements of network services — internal and supplier-provided (connectivity, DNS, VPN, proxy, CDN, managed network services) — are identified, contractually anchored where external, implemented, and monitored.

## Framework mapping

- ISO 27002: 8.21
- NIS2: Article 21(2)(e)
- SOC 2: CC6.6, CC9.2

## Template

### Control Objective

Ensure that security mechanisms, service levels, and security requirements of network services — internal and supplier-provided (connectivity, DNS, VPN, proxy, CDN, managed network services) — are identified, contractually anchored where external, implemented, and monitored.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager; ISMS Manager (supplier security assessment, [Supplier Management Policy](supplier-management-policy.md)) for external service providers |
| Nature | Preventive (defined requirements, usage rules) and detective (service monitoring, attestation review); hybrid |
| Trigger / frequency | At service onboarding and change; service performance and security monitoring continuous; provider attestation review at least at each attestation cycle |
| Coverage | All network services used by the organization: internal services (DNS, DHCP, VPN, proxy) and external services (carrier connectivity, managed network, CDN, cloud network services) in the ISMS scope |
| Required mechanism | Network service inventory with security requirements per service, contractual security and service levels for external providers, authentication and usage rules, monitoring against agreed levels, attestation or audit-right verification |
| Key dependencies | [Supplier Management Policy](supplier-management-policy.md) and [Supplier Security Control](supplier-security-control.md) (external providers), [Network Security Control](network-security-control.md), [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md), monitoring platform |

### Control Operation

1. Maintain an inventory of network services with owner, provider (internal/external), security mechanisms (encryption, authentication, filtering), and required service levels.
2. Define security requirements per service from information classification and availability needs before onboarding; record them in the service entry and, for external providers, in the agreement.
3. Anchor external services contractually: security obligations, service levels, incident notification, audit or attestation rights, per the [Supplier Management Policy](supplier-management-policy.md).
4. Enforce usage and authentication rules for service access (who may connect, from where, with what authentication) consistent with the [Access Management Policy](access-management-policy.md).
5. Monitor service availability, performance against agreed levels, and security events; route deviations to the System Owner and the SOC Lead as applicable.
6. Review provider attestations (e.g., ISO 27001 certificates, SOC/C5 reports) at each cycle; track findings affecting the consumed service to closure.
7. Reassess service security requirements at contract renewal, material service change, or after incidents involving the service.

### Evidence

- Network service inventory with security requirements and owners.
- Agreements with security clauses and service levels for external services.
- Service monitoring dashboards/reports against agreed levels.
- Provider attestation reviews with findings tracking.
- Usage and authentication rule configuration for service access.
- Incident and deviation records involving network services.

### Test Procedure

1. Verify the inventory is complete: discover network services in use (configuration, traffic, contracts) and reconcile against the inventory.
2. Sample services across internal and external providers; verify documented security requirements exist and match the implemented mechanisms.
3. For sampled external services, inspect agreements for security obligations, service levels, and audit/attestation rights; verify the latest attestation was reviewed and findings dispositioned.
4. Review monitoring evidence for sampled services: measurement against agreed levels and handling of deviations.
5. Test access and authentication rules for a sampled service (authorised) — verify unauthorized use is prevented.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All network services used by the organization: internal services (DNS, DHCP, VPN, proxy) and external services (carrier connectivity, managed network, CDN, cloud network services) in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At service onboarding and change; service performance and security monitoring continuous; provider attestation review at least at each attestation cycle) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Every network service in use is inventoried with an owner and documented security requirements.
- Sampled implementations match their documented mechanisms; external services have contractual security anchoring.
- Provider attestations are current, reviewed, and findings tracked.
- Monitoring covers agreed service levels, and sampled deviations were handled within service levels.
- No sampled service permits unauthenticated or unauthorized use.

### Exceptions and Remediation

Services consumed without contractual security anchoring (legacy contracts, urgent onboarding) require a documented exception with risk assessment, compensating monitoring, owner, approval, and a remediation date tied to the next contract action. Unknown network services discovered in use ("shadow" services) shall be investigated, risk-assessed, and either onboarded into the inventory with requirements or decommissioned within the defined service level.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
