# Supplier Security Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-FD19AAC9

Ensure suppliers and the ICT supply chain meet the organization's information security requirements throughout the relationship — assessed before onboarding, bound by contract, and monitored over time — so that third-party and supply-chain risk is managed, not inherited blindly.

## Framework mapping

- ISO 27002: 5.19, 5.20, 5.21, 5.22
- NIS2: Article 21(2)(d)
- NIST CSF: GV.SC
- CIS Controls v8: 15
- GDPR: Article 32
- SOC 2: CC9.2

## Template

### Control Objective

Ensure suppliers and the ICT supply chain meet the organization's information security requirements throughout the relationship — assessed before onboarding, bound by contract, and monitored over time — so that third-party and supply-chain risk is managed, not inherited blindly.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. Supplier relationship owners manage their suppliers, as given in [Supplier Management Policy](supplier-management-policy.md). The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Supplier relationship owners (agreements and monitoring of their suppliers); ISMS Manager (security assessment, as given in [Supplier Management Policy](supplier-management-policy.md)) |
| Nature | Preventive (assessment, contractual requirements) and detective (ongoing monitoring); hybrid |
| Trigger / frequency | At onboarding and contract renewal; ongoing monitoring at a risk-based frequency; on supplier security incident |
| Coverage | Suppliers and service providers with access to the organization information/systems or in the ICT supply chain, tiered by risk |
| Required mechanism | Risk-based supplier security assessment, contractual security requirements, ICT supply-chain risk consideration, and ongoing monitoring/review of supplier security and service changes |
| Key dependencies | [Supplier Management Policy](supplier-management-policy.md), [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md), [Outsourced Development Oversight](outsourced-development-oversight.md), [Confidentiality Agreement Control](confidentiality-agreement-control.md), [Incident Management Policy](incident-management-policy.md) (supplier incidents), [Legal Compliance Verification](legal-compliance-verification.md) |

### Control Operation

1. Assess supplier information security before onboarding, scaled to the risk of the access/service (questionnaire, certifications, audit for high-risk suppliers).
2. Define information security requirements in supplier agreements (controls, incident notification, audit/assurance rights, sub-processor/supply-chain obligations, data handling and return/deletion at exit).
3. Consider ICT supply-chain risk — sub-suppliers, components, and concentration — for critical services. For critical software, request the supplier's memory-safety roadmap: memory-safe languages for new code and a plan for existing memory-unsafe code. Record a missing or weak roadmap as a supplier risk.
4. Maintain a supplier register tiered by risk with the agreements and assurance status ([Register of Agreements with External Parties](register-of-agreements-with-external-parties.md)).
5. Monitor supplier security through the relationship: review assurance evidence (certifications, SOC/C5/ISO reports), service and security changes, and incidents at a risk-based frequency.
6. Handle supplier security incidents and non-compliance per the agreement and [Incident Management Policy](incident-management-policy.md); track to resolution.
7. Manage exit: data return/deletion, access revocation, and confirmation of obligations surviving termination.

### Evidence

- Pre-onboarding supplier security assessments.
- Memory-safety roadmaps, or the recorded risk where none exists, for suppliers of critical software.
- Agreements with security clauses and assurance/audit rights.
- Supplier register tiered by risk with assurance status.
- Ongoing monitoring records (assurance reviews, change/incident tracking).
- Incident/non-compliance handling and exit (return/deletion) evidence.

### Test Procedure

1. Sample suppliers (across risk tiers) and verify pre-onboarding security assessment proportionate to risk.
2. Confirm agreements contain the required security clauses (controls, notification, audit rights, supply-chain, exit).
3. Verify the supplier register is current and risk-tiered. For sampled suppliers of critical software, confirm a memory-safety roadmap was requested and assessed, or the gap was recorded as a risk.
4. Review ongoing monitoring for sampled suppliers (assurance reviews, change/incident handling) at the risk-based frequency.
5. For terminated suppliers, verify data return/deletion and access revocation.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Suppliers and service providers with access to the organization information/systems or in the ICT supply chain, tiered by risk |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At onboarding and contract renewal; ongoing monitoring at a risk-based frequency; on supplier security incident) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled suppliers were risk-assessed before onboarding.
- Agreements contain the required security and supply-chain obligations.
- The supplier register is current and risk-tiered.
- Suppliers of critical software were asked for a memory-safety roadmap, and a missing or weak roadmap is recorded as a risk.
- Ongoing monitoring occurred at the risk-based frequency.
- Supplier incidents/non-compliance and exits were handled per agreement.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Assessment coverage | Reconcile the supplier register against completed risk assessments | 100% of critical suppliers and at least 95% of all suppliers hold an assessment within 12 months |
| Contractual protection | Contract review for security and data protection clauses | 100% of suppliers processing organisational data are covered by security clauses and, where applicable, a data processing agreement |
| Performance review | Supplier review meeting and evidence records | At least 95% of scheduled supplier reviews held on time; every material finding tracked to closure |

**Measured:** Quarterly. **Evaluated by:** ISMS Manager, reported to the CISO.

Thresholds implement the monitoring requirement of [Supplier Management Policy](supplier-management-policy.md).

### Exceptions and Remediation

Onboarding a supplier before assessment completes (urgent business need) requires documented risk-based approval, restricted access, and assessment within a defined window. A high-risk supplier with material unaddressed security gaps and no compensating controls is never an acceptable standing state — remediate, compensate, or replace. Supplier security incidents shall be managed per the agreement's notification terms and [Incident Management Policy](incident-management-policy.md); concentration risk in critical supply chains shall be raised in risk management.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
