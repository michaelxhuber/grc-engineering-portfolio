# Legal Compliance Verification

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-76A23A99

Ensure legal, statutory, regulatory, and contractual requirements relevant to information security are identified, documented, kept current, and translated into controls — so the organization knows its obligations and can demonstrate it meets them.

## Framework mapping

- ISO 27002: 5.31
- SOC 2: CC3.1

## Template

### Control Objective

Ensure legal, statutory, regulatory, and contractual requirements relevant to information security are identified, documented, kept current, and translated into controls — so the organization knows its obligations and can demonstrate it meets them.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Compliance Officer. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Legal Counsel (legal assessment of obligations); ISMS Manager (compliance reviews, as given in [Compliance Management Policy](compliance-management-policy.md)); Data Protection Officer (DPO) (privacy obligations); supplier relationship owners (contractual obligations) |
| Nature | Preventive (obligation register, control mapping) and detective (compliance verification); hybrid |
| Trigger / frequency | Obligation register review at a defined frequency; on legal/regulatory change, new jurisdictions, or new contracts; verification per cycle |
| Coverage | Information-security-relevant legal, statutory, regulatory (e.g., GDPR, NIS2, sector rules), and contractual requirements across the organization's jurisdictions |
| Required mechanism | Maintained obligations register mapping each requirement to owners and implementing controls, monitoring of legal/regulatory change, specialist consultation where needed (e.g., cryptography, cross-border transfer), verification of compliance |
| Key dependencies | [Compliance Management Policy](compliance-management-policy.md), [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md) (record), [Compliance Review Control](compliance-review-control.md), [Authority Contact Control](authority-contact-control.md), [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md), Legal/DPO |

### Control Operation

1. Maintain a register of information-security-relevant legal, statutory, regulatory, and contractual obligations, each mapped to an owner and the controls that satisfy it.
2. Monitor for legal/regulatory change and new obligations (new jurisdictions, services, or contracts); update the register promptly.
3. Obtain specialist legal advice for areas with specific complexity — use of cryptography, cross-border data transfers, sector-specific rules — and record it.
4. Translate obligations into implementing controls and verify those controls operate (in coordination with [Compliance Review Control](compliance-review-control.md)).
5. Track contractual security obligations from supplier agreements via the [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md). Track contractual security obligations from customer agreements via the [Commitments Register](requirements-of-interested-parties.md#commitments-register).
6. Verify compliance per cycle and on change; record gaps with risk-based remediation.
7. Report obligation status and material compliance gaps to management via [ISMS Review and Monitoring](isms-review-and-monitoring.md).

### Evidence

- Obligations register mapping requirements to owners and controls.
- Change-monitoring records and register updates.
- Specialist legal advice records (e.g., crypto, cross-border transfer).
- Verification of implementing controls and contractual obligation tracking.
- Gap register with remediation tracking and management reporting.

### Test Procedure

1. Verify the obligations register is current and covers the organization's jurisdictions, services, and contracts.
2. Sample obligations and confirm each maps to an owner and implementing control(s).
3. Verify recent legal/regulatory changes were captured and the register updated.
4. Confirm specialist advice was obtained for complex areas (cryptography, cross-border transfer).
5. For sampled obligations, verify the implementing controls operate; trace gaps to remediation.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Information-security-relevant legal, statutory, regulatory (e.g., GDPR, NIS2, sector rules), and contractual requirements across the organization's jurisdictions |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Obligation register review at a defined frequency; on legal/regulatory change, new jurisdictions, or new contracts; verification per cycle) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- The obligations register is current, comprehensive, and owner-mapped.
- Sampled obligations map to operating implementing controls.
- Legal/regulatory changes were captured promptly.
- Complex areas have documented specialist advice.
- Compliance gaps are remediated and reported to management.

### Monitoring Specification

Each indicator states how it is measured, how often, by whom, and the threshold that separates conformity from a finding. A breached threshold is recorded as a deviation and, where it reflects a failure of the policy rather than of a single instance, raised as a nonconformity.

| Indicator | Method | Threshold |
|---|---|---|
| Data subject requests | Request register with receipt and response timestamps | 100% answered within one month, or within a documented and communicated extension |
| Breach notification | Personal data breach register | 100% of notifiable breaches reported to the supervisory authority within 72 hours of awareness |
| Processing records | Review of the record of processing activities | 100% of processing activities reviewed within 12 months and after any material change |

**Measured:** Quarterly. **Evaluated by:** DPO, reported to the CISO and Top Management.

Thresholds implement the monitoring requirement of [Privacy Policy](privacy-policy.md).

### Exceptions and Remediation

A newly identified obligation not yet fully implemented requires a documented gap with risk acceptance, interim measures, and a remediation date, with Legal Counsel informed — operating in known non-compliance with a legal/regulatory requirement without a remediation plan is never acceptable. Where obligations conflict across jurisdictions, obtain direction from Legal Counsel and document the resolved position. Material legal/regulatory changes shall update the register and trigger control changes through normal change management, not retrofitting after an incident.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
