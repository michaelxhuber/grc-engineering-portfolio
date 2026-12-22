# Authority Contact Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-7E4D5294

Ensure the organization maintains and uses appropriate contacts with relevant authorities (regulators, law enforcement, supervisory and data-protection authorities, CERTs) so that legal and regulatory notification obligations are met on time during incidents and disruptions.

## Framework mapping

- ISO 27002: 5.5
- SOC 2: CC2.3, CC7.4

## Template

### Control Objective

Ensure the organization maintains and uses appropriate contacts with relevant authorities (regulators, law enforcement, supervisory and data-protection authorities, CERTs) so that legal and regulatory notification obligations are met on time during incidents and disruptions.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager (authority contact register). The Chief Information Security Officer (CISO) is accountable for authority notifications |
| Operator | Legal Counsel (decides whether a notification duty applies); Incident Manager (makes the notifications per [Communication Plan](communication-plan.md)); Data Protection Officer (DPO) where personal data is involved (assesses the breach and acts as the contact point for the supervisory authority) |
| Nature | Preventive (maintained contacts, defined triggers) and detective (post-incident verification); hybrid |
| Trigger / frequency | On incidents/events meeting notification criteria; contact-list and obligation review at a defined frequency |
| Coverage | Relevant authorities for the organization's jurisdictions and sectors: data-protection authorities, sector regulators (e.g., NIS2 competent authority/CSIRT), law enforcement, and emergency services |
| Required mechanism | Maintained authority contact register, defined notification triggers and timelines per obligation, pre-defined notification responsibilities, records of contacts made |
| Key dependencies | [Incident Management Policy](incident-management-policy.md), [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md), [Compliance Management Policy](compliance-management-policy.md), Legal Counsel and DPO, [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) |

### Control Operation

1. Maintain a register of relevant authorities with current contact details, the obligations they relate to, and the applicable notification triggers and deadlines (e.g., GDPR 72-hour breach notification, NIS2 incident reporting timelines).
2. Define, per obligation, who decides a notification is required, who makes contact, and within what timeline. Contact with law enforcement requires prior authorisation by the CISO and Legal Counsel, per [Incident Management Policy](incident-management-policy.md).
3. Establish contacts proactively (CERT/CSIRT registration, regulator portals) before they are needed in an incident.
4. On a qualifying incident, Legal Counsel decides promptly whether a notification duty applies. The DPO assesses each suspected personal data breach. The Incident Manager notifies the relevant authority within the required timeline.
5. Record each authority contact: what was reported, to whom, when, and by whom.
6. Review the contact register and obligation set at a defined frequency and on regulatory or jurisdictional change.
7. Verify, after incidents, that required notifications were made correctly and on time; treat missed/late notifications as findings.

### Evidence

- Authority contact register with obligations, triggers, and deadlines.
- Notification decision records per qualifying incident.
- Records of contacts/notifications made to authorities (content, recipient, timestamp).
- Register review records and updates after regulatory change.
- Post-incident verification of notification timeliness.

### Test Procedure

1. Verify the authority contact register is current and maps to the organization's actual obligations and jurisdictions.
2. Sample qualifying incidents from the period and verify that Legal Counsel decided on the notification duty, with the DPO for personal data breaches.
3. For incidents requiring notification, verify the relevant authority was notified within the required timeline, with records.
4. Confirm proactive registrations (CERT/CSIRT, regulator portals) exist where applicable.
5. Verify the register was reviewed within the cycle and after any regulatory change.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Relevant authorities for the organization's jurisdictions and sectors: data-protection authorities, sector regulators (e.g., NIS2 competent authority/CSIRT), law enforcement, and emergency services |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On incidents/events meeting notification criteria; contact-list and obligation review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- The contact register is current and complete for the organization's obligations.
- Sampled qualifying incidents had timely notification assessments.
- Required notifications were made within statutory/regulatory timelines, with records.
- Proactive authority contacts are established before they are needed.
- The register and obligations are reviewed on cycle and on change.

### Exceptions and Remediation

A jurisdiction or obligation pending legal clarification may carry a documented interim position with Legal Counsel sign-off, but no qualifying incident shall go un-assessed for notification. Missing or late mandatory notification is never an acceptable standing state — it is a compliance failure requiring immediate notification where still possible, root-cause analysis, and remediation of the trigger/decision gap. Regulatory changes affecting obligations shall update the register promptly.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
