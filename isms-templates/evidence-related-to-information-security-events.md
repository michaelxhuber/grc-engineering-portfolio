# Evidence Related to Information Security Events

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-99CCDBB6

This record documents the collection, preservation, and chain of custody of evidence related to information security events and incidents at the organization.

## Framework mapping

- ISO 27002: 5.28, 8.15, 5.33
- CIS Controls v8: 17
- NIST CSF: RS.AN-06, RS.AN-07
- SOC 2: CC7.4

## Template

### Purpose

This record documents the collection, preservation, and chain of custody of evidence related to information security events and incidents at the organization. It is itself the evidence-handling method referred to by the Information Security Incident Response Procedure. It supports forensic integrity, lawful chain of custody, and potential legal, regulatory, or disciplinary proceedings in accordance with **ISO 27002:2022 5.28** (Collection of evidence).

### Scope

All information security events and incidents for which evidence is collected, where legal relevance, internal investigation, or a regulatory reporting obligation exists or may arise, regardless of severity. This record is classified as confidential. Access is restricted on a need-to-know basis; individuals are granted access only to cases they are assigned to and where a legitimate need exists. Access is not granted automatically by role. Each access grant requires approval from the Record Owner (Incident Manager). The Chief Information Security Officer (CISO), Legal Counsel, Data Protection Officer (DPO) (for independent advice only), and authorised investigators may be approved as appropriate to each case. All digital evidence is stored encrypted and access-controlled in the approved evidence repository; any paper or physical evidence is stored in a physically secured location. All access events and custody changes are logged. Repository references are recorded here; raw evidence content and secrets are not.

### Ownership and Responsibilities

**Record Owner:** Incident Manager. Accountable for completeness, accuracy, access control, and annual review and review after material change.

**Approver:** CISO (Chief Information Security Officer). This template is approved by the CISO as an ISMS register and record. Operational approval of individual evidence collection actions and signing authority for legal or regulatory submissions are separate authorities recorded per entry.

**DPO (Data Protection Officer):** Provides independent advice on lawfulness of collection, data minimisation, and regulatory obligations. The DPO is not a default collector or custodian.

**Competent collectors and custodians** shall be named per entry. Only persons with documented competence in forensic evidence handling shall collect or transfer evidence. Competence records are held in the personnel file repository; references are linked per entry where relevant.

**Legal Counsel:** Advises on holds, lawful collection authority, and scope. Issues and releases scoped legal holds in writing. Incident closure does not authorise disposal of evidence subject to a legal hold.

### Evidence Entries

Create one entry per item of evidence collected. Where a single incident generates multiple items, each item has its own Evidence ID. Use linked evidence cases (see Mandatory Linked Evidence Case below) for full transfer and access detail.

---

#### Entry Template

##### Identification

| Field | Value |
|---|---|
| Evidence ID | *(unique identifier, e.g. EVD-YYYY-NNN)* |
| Parent Event / Incident ID | *(cross-reference to incident management register)* |
| Entry created by | *(role and name)* |
| Entry created at | *(YYYY-MM-DD HH:MM ±HH:MM, timezone and UTC offset)* |

##### Source and Provenance

| Field | Value |
|---|---|
| Source system / device | *(name, hostname, IP, asset ID)* |
| Source owner / operator | *(role or team)* |
| Evidence type | *(e.g. log file, disk image, network capture, email export, screenshot, memory dump)* |
| Description | *(brief factual description of what the evidence contains)* |
| Volatile evidence consideration | *(state whether volatile; action taken or reason action was not taken before containment)* |

##### Lawful Basis and Authority

| Field | Value |
|---|---|
| Lawful purpose | *(e.g. internal investigation, regulatory obligation — cite applicable law or policy)* |
| Collection authority | *(role authorising collection; separate from operational collector)* |
| Scope constraints | *(any limitations on what may be collected, processed, or disclosed)* |
| Legal hold reference | *(reference to written legal hold issued by Legal Counsel, if applicable; or "None")* |

##### Collection Detail

| Field | Value |
|---|---|
| Collector name and role | *(named competent individual)* |
| Collection start | *(YYYY-MM-DD HH:MM ±HH:MM; clock offset from authoritative source stated)* |
| Collection end | *(YYYY-MM-DD HH:MM ±HH:MM)* |
| Collection method | *(describe procedure used)* |
| Tool name and version | *(exact version; or "manual" with justification)* |
| Write protection applied | *(Yes / No / Not applicable — if No or N/A, state justification)* |
| Original evidence identifier | *(media label, file name, log reference — sufficient to locate the original)* |
| Original storage location | *(repository path or physical location reference — no raw content here)* |
| Original classification | *(per Information Classification and Labelling Control)* |
| Working copy identifier | *(label or path of working copy, if created)* |
| Working copy location | *(repository reference)* |

##### Integrity Verification — Collection

| Field | Value |
|---|---|
| Hash algorithm | *(e.g. SHA-256; or state technical limitation and alternative proof — see note)* |
| Hash value — original | *(hex string; or "see limitation" with reference)* |
| Hash value — working copy | *(hex string; or "N/A — no working copy")* |
| Verification result | *(Match / Mismatch / Not performed — state reason if not performed)* |
| Verification time | *(YYYY-MM-DD HH:MM ±HH:MM)* |
| Verification actor | *(named individual and role)* |
| Technical limitation | *(if hashing was not possible, state reason and alternative authenticated-source proof used; note that hash verification does not guarantee lawfulness or admissibility)* |

##### Custody Transfers

Record each transfer separately. Access events are recorded in the access log below, not here.

###### Transfer 1

| Field | Value |
|---|---|
| Transfer sequence | 1 |
| From (name, role) | *(named individual)* |
| To (name, role) | *(named individual)* |
| Date and time | *(YYYY-MM-DD HH:MM ±HH:MM)* |
| Purpose | *(reason for transfer)* |
| Authority | *(who authorised the transfer)* |
| Transfer method | *(physical handover / encrypted transmission / courier — describe)* |
| Location at transfer | *(physical or logical location)* |
| Seal reference | *(tamper-evident seal number or equivalent; or "Not applicable")* |
| Hash at transfer | *(confirm hash value matches collection hash; or state exception)* |
| Receipt reference | *(reference to signed receipt or acknowledgement)* |
| Verified exception | *(if any discrepancy — describe honestly; do not fabricate custody to conceal gaps)* |

*Add further Transfer sections as required.*

##### Access Log

Record each access to evidence that does not constitute a custody transfer.

| Access # | Accessor (name, role) | Date / Time (±HH:MM) | Purpose | Authority | Location | Notes |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

##### Retention and Disposal

| Field | Value |
|---|---|
| Retention schedule reference | *(cite approved retention schedule and applicable jurisdiction; do not state a fixed period without a schedule reference)* |
| Retention start trigger | *(e.g. date of incident closure; date of final regulatory decision — state the specific event)* |
| Calculated retention end | *(YYYY-MM-DD; or "Pending legal hold release")* |
| Retention approved by | *(role and reference)* |
| Legal hold status | *(Active — reference / Released — written release reference from Legal Counsel / None)* |
| Disposal authorisation | *(role and date of authorisation when disposal is due)* |
| Actual disposal date | *(YYYY-MM-DD; or "Not yet disposed")* |
| Disposal evidence reference | *(reference to disposal record; or "Pending")* |

##### Gaps and Limitations

Record all collection gaps, custody gaps, unavailable evidence, or deviations from standard method honestly. Assign an owner and target resolution date. Escalate material gaps to the Incident Manager and CISO.

| # | Description of gap or limitation | Owner | Target date | Status |
|---|---|---|---|---|
| 1 | | | | |

##### Corrections

Corrections require explicit authorisation from the Record Owner (Incident Manager) before they are applied. Each correction record must retain the prior value, the corrected value, the reason for correction, the actor making the correction, the timestamp, and the authorisation reference. Silent overwriting is not permitted. Prior values are retained in accordance with approved lawful retention and erasure obligations; there is no unconditional rule that prior values are retained permanently.

| # | Field corrected | Prior value | Corrected value | Reason | Actor (name, role) | Time of correction (±HH:MM) | Approval |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |

---

### Completion Guidance

| Field | Guidance |
|---|---|
| Evidence ID | Assign on creation. Unique across all events. |
| Parent Event / Incident ID | Cross-reference the incident management register entry. |
| Volatile evidence | State whether the item was volatile. Where practical, preserve volatile evidence before any alteration or containment action. Where urgent containment was necessary and could not wait without increasing harm, containment must not be delayed; record what volatile evidence was not collected, the reason, and any limitations this creates for the investigation. |
| Lawful purpose and authority | State the specific legal, regulatory, or policy basis. Collection without lawful basis is not authorised. |
| Collection constraints | Record any restrictions on scope, processing, or onward disclosure imposed by law, contract, or the authorising authority. |
| Legal hold | Reference the written legal hold document issued by Legal Counsel, including its unique identifier and date. Incident closure does not authorise disposal when a legal hold is active, and does not authorise disposal of any scoped evidence at any time while the hold remains in force. Release of a scoped hold requires a written release authorisation from Legal Counsel, which must be recorded here before any disposal proceeds. |
| Collector | Name a competent individual. The DPO provides independent advice and is not a default collector or custodian. |
| Clock offset | State the offset of the collecting system's clock from an authoritative time source at the time of collection. |
| Write protection | If write protection was not applied, justify. |
| Hash | Use SHA-256 or stronger. If technically not possible, state the specific limitation and the alternative authenticated-source proof used. A hash confirms integrity at a point in time; it does not guarantee lawfulness or admissibility. |
| Custody transfers | Record every handover. Capture: actual hash algorithm and hash value (or a named source and hash reference), actual verification timestamp, named verifier, and verification result. If a hash mismatch occurs or an alternative proof of integrity is used, record the detail and any limitation. If a custody gap exists, record it honestly. Do not conflate access to evidence with a custody transfer. Do not fabricate custody entries to conceal gaps. Mandatory linked fields per transfer: case ID, evidence item ID, transferring party, receiving party, verification algorithm/hash or hash reference, verification time, verifier name, result. |
| Access log | Record accesses that are not transfers. Keep separate from transfer records. |
| Repository references | Record the path or location reference. Do not record raw evidence content, credentials, or sensitive personal data in this register. |
| Retention schedule | Each evidence item must record: the purpose for retention, the applicable jurisdiction, the retention schedule ID, the start trigger event, the approved retention period, and the calculated deletion date derived from those fields. Approval authority for the schedule must be recorded. When disposal occurs, record the actual disposal proof (method, date, actor, authorisation). Incident closure alone never authorises disposal, including while any hold is active. |
| Disposal | Authorised disposal shall be recorded. Disposal evidence shall be retained per the schedule. |
| Corrections | Authorised in writing by the Record Owner (Incident Manager) before application. Record: prior value, corrected value, reason, actor, timestamp, and authorisation reference. Corrections do not authorise erasure of lawfully retained history. Retention of prior values is subject to the applicable approved retention and erasure schedule, not an unconditional permanent rule. |

### Exceptions

Document omissions, overdue entries, unavailable evidence, and other deviations. Assign an owner and target resolution date. Escalate material exceptions to the Incident Manager and CISO. Exceptions do not waive legal obligations, mandatory regulatory gates, or constitute successful evidence of compliance.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
