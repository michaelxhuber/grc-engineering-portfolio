# Inspecting Incoming Deliveries Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-7134F5C4

This procedure implements the delivery and loading rules of ISO/IEC 27002 7.2 (physical entry) for the organization.

## Framework mapping

- ISO 27002: 7.4, 7.2, 5.9, 7.10
- NIS2: Article 21(2)(i)
- CIS Controls v8: 1.1, 1.2
- NIST CSF: ID.AM-01, ID.RA-09, PR.AA-06, PR.AT-02
- SOC 2: CC6.4

## Template

### Purpose

This procedure implements the delivery and loading rules of ISO/IEC 27002 7.2 (physical entry) for the organization. It sets how the organization receives and inspects deliveries of hardware, media, and equipment, and how it accepts them into the asset inventory or rejects them. The inspection checks the integrity, the authenticity, and the signs of tampering of each delivery before acceptance. [Physical Entry Security Control](physical-entry-security-control.md) requires this inspection.

### Objective

- Inspect 100% of deliveries in scope before acceptance, as given in Phase 4.
- Register 100% of accepted assets in [Information and Asset Inventory](information-and-asset-inventory.md) within 2 business days after acceptance.
- Quarantine 100% of suspect deliveries and report each one as an information security event on the same day.

**Measure of achievement.** This procedure meets its objective in a period when these three conditions are true:

- 100% of executions produce every applicable output in Outputs & Records. The record of an execution states why an output does not apply.
- At least 95% of executions complete within the timescales in Procedure.
- No execution is missing its evidence.

The IT Asset Manager records each shortfall as a deviation. The IT Asset Manager raises a recurring shortfall as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure applies to deliveries of IT hardware, network equipment, storage media, mobile devices, and physical access tokens, for example smart cards and hardware tokens, at all sites of the organization. It applies to all personnel who receive deliveries.

Other deliveries, for example office supplies, go through the delivery area under the [Physical Entry Security Control](physical-entry-security-control.md), but they do not need the asset steps of this procedure.

### Roles & Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Announce an expected delivery | Requestor (the person who placed the order) | IT Asset Manager | None | Authorised recipient |
| Keep the list of authorised recipients | IT Asset Manager | IT Manager | Facilities Manager | ISMS Manager |
| Check the packaging and receive the delivery | Authorised recipient | IT Asset Manager | Facilities Manager | ISMS Manager |
| Inspect the seals and serial numbers before acceptance | IT Asset Manager | IT Asset Manager | ISMS Manager | Requestor |
| Quarantine a suspect delivery and decide on it | ISMS Manager | ISMS Manager | IT Asset Manager; Facilities Manager | Chief Information Security Officer (CISO); Requestor |
| Tag and register the asset | IT Asset Manager | IT Manager | Asset Owner | Requestor |
| Accept or reject the delivery and return rejected items | IT Asset Manager | IT Manager | ISMS Manager | Requestor; supplier |

[Roles and Responsibilities](roles-and-responsibilities.md) defines each role. The IT Asset Manager is the Process Owner and the Document Owner of this procedure. An authorised recipient is a person on the list of authorised recipients that the IT Asset Manager keeps.

### Prerequisites & Inputs

- The purchase order and the delivery note.
- The list of authorised recipients.
- The pending delivery entry in the asset management system.
- The delivery area and the locked quarantine area that the Facilities Manager provides under [Physical Entry Security Control](physical-entry-security-control.md).

### Procedure

#### Phase 1: Announce and Prepare

1.1 The requestor tells the IT Asset Manager about each expected delivery at least 1 business day before it arrives. The notice states the supplier, the purchase order number, the items and their quantity, the serial numbers where known, and the expected date.

1.2 The IT Asset Manager creates a pending delivery entry in the asset management system and names an authorised recipient.

1.3 High-risk items need two-person receipt. High-risk items are network equipment, security devices, cryptographic devices, hardware security modules (HSMs), and hardware tokens.

#### Two States: Receipt and Acceptance

A delivery has two states. Receipt is the physical handover from the courier, after the packaging check in Phase 3. Acceptance is the final decision of the IT Asset Manager, after the inspection in Phase 4 and, where needed, the quarantine decision in Phase 5. Only an accepted item is tagged, registered, and released for use.

#### Phase 2: Receive

2.1 Deliveries are received only in the delivery area. Couriers do not enter secure areas.

2.2 Only an authorised recipient receives a delivery. The authorised recipient checks the identity of the courier and the delivery documents.

2.3 An unannounced delivery is received only when the IT Asset Manager confirms the order at once. Otherwise, the authorised recipient refuses it.

2.4 Deliveries outside business hours are not received. The ISMS Manager can approve an out-of-hours delivery in writing in advance. The Facilities Manager then provides a person who stays with the delivery until the inspection is complete.

2.5 The delivery area is covered by the physical security monitoring of [Physical Security Monitoring Control](physical-security-monitoring-control.md).

#### Phase 3: Check the Packaging

3.1 Before receipt, the authorised recipient checks the outer packaging for signs of tampering:

- damage, cuts, tears, or moisture
- broken or missing seals and security tape
- signs of resealing, discolouration, or removed adhesive
- differences on the shipping label, such as the address, the sender, or the weight

3.2 The authorised recipient compares the shipping markings with the delivery note and the purchase order.

3.3 A package that can contain hazardous material, for example a leaking or smelling package, is not opened or moved into the building. The Facilities Manager handles it under the site emergency arrangements.

3.4 The authorised recipient reports each difference or suspicious finding to the ISMS Manager at once. The delivery is not received until the ISMS Manager decides.

3.5 At receipt, the authorised recipient signs the delivery note "received, subject to inspection" and hands the items to the IT Asset Manager. The items stay in the delivery area or in a locked store until acceptance.

#### Phase 4: Inspect Before Acceptance

4.1 After receipt and before acceptance, the IT Asset Manager checks the inner packaging for manufacturer seals and authenticity marks.

4.2 The IT Asset Manager matches the serial numbers and the models with the purchase order before the inner packaging is opened.

4.3 For high-risk items, the IT Asset Manager takes photographs before and after opening and attaches them to the delivery log entry.

4.4 For HSMs and hardware tokens, two persons follow the manufacturer verification protocol for the device before acceptance. No deviation from this protocol is permitted.

#### Phase 5: Quarantine a Suspect Delivery

5.1 A delivery with suspected tampering, damage, or a mismatch goes to the locked quarantine area. It is not connected to any system of the organization. Nobody uses it until the ISMS Manager releases it.

5.2 The IT Asset Manager reports the suspect delivery as an information security event on the same day, as given in the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md). The IT Asset Manager also tells the supplier.

5.3 The ISMS Manager decides whether a specialist examines the item, for example with a firmware check. The ISMS Manager then releases the item for acceptance or rejects it.

#### Phase 6: Accept or Reject

6.1 Acceptance: the IT Asset Manager accepts the delivery only when the checks of Phase 4 pass and, for a suspect delivery, the ISMS Manager released it. The IT Asset Manager creates a delivery log entry with the date, the recipient, the inspection result, and the observations.

6.2 Rejection: the IT Asset Manager rejects a delivery when a defect or a security concern cannot be resolved. The IT Asset Manager states the reason in writing, tells the supplier in writing, and starts the return.

#### Phase 7: Tag and Register

7.1 The IT Asset Manager gives each accepted item a unique asset label, for example a barcode, a QR code, or an RFID tag.

7.2 The IT Asset Manager registers each accepted item in [Information and Asset Inventory](information-and-asset-inventory.md) within 2 business days after acceptance. The record states the asset ID, the description, the serial number, the manufacturer, the model, the purchase date, the supplier, the location, the Asset Owner, and the classification.

7.3 The IT Asset Manager links the licences and documents of the item to the asset record.

7.4 Storage media and items that are not registered are not connected to any system of the organization.

#### Phase 8: Train Authorised Recipients

8.1 Each authorised recipient completes training on this procedure before the first receipt and at least every 12 months, as given in the [Awareness Management Policy](awareness-management-policy.md).

8.2 The IT Asset Manager removes from the list each authorised recipient whose training is overdue.

#### Exceptions and Escalation

Each exception to this procedure shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. No exception applies to the protocol for HSMs and hardware tokens in step 4.4.

The ISMS Manager escalates each confirmed tampering to the CISO at once.

#### Review

The IT Asset Manager owns this procedure and reviews it at least annually. The IT Asset Manager also reviews it after a delivery-related incident, a change to the delivery areas, or an audit finding. The IT Director approves it.

Each review uses the delivery log, the quarantine decisions, and the results of the tests of [Physical Entry Security Control](physical-entry-security-control.md).

Each review shall judge whether this procedure is still effective and whether it can be improved. The IT Asset Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Delivery log entries with inspection results and photographs | Delivery log in the asset management system | At least 3 years |
| Rejection notices and return records | Delivery log in the asset management system | At least 3 years |
| Asset records of accepted items | [Information and Asset Inventory](information-and-asset-inventory.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Reports of suspect deliveries | [Information Security Incident Reports](information-security-incident-reports.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Training records of authorised recipients | [Information Security Awareness, Training and Education Participation Records](information-security-awareness-training-and-education-participation-records.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions and their acceptance | Risk register and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
