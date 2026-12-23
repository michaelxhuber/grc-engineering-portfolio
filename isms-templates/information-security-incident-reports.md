# Information Security Incident Reports

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-A241B6AF

This record captures all information security events and incidents within the ISMS scope of the organization, including every event assessed and found not to meet the incident threshold.

## Framework mapping

- ISO 27002: 5.26, 5.27, 5.28
- NIS2: Article 23
- CIS Controls v8: 17.3, 17.8
- NIST CSF: RS.AN, RS.AN-03, RS.MA-01
- GDPR: Article 33, Article 34
- SOC 2: CC7.3, CC7.4, CC7.5

## Template

### Purpose

This record captures all information security events and incidents within the ISMS scope of the organization, including every event assessed and found not to meet the incident threshold. It supports effective response, post-incident review, lessons learned, and regulatory reporting under ISO 27002:2022 clauses 5.26–5.28.

### Scope

All security events affecting systems, data, or persons within the ISMS scope, whether detected internally or reported by a third party. Every P1–P4 incident is fully documented. Events assessed as non-incidents are recorded with classification rationale. P1 and P2 incidents require post-incident review within 10 working days of closure.

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Log event, assign ID, record receipt time | SOC Lead | Incident Manager | — | Chief Information Security Officer (CISO) |
| Classify severity and record rationale | SOC Lead | Incident Manager | System Owner | CISO |
| Coordinate response, evidence, and actions | Incident Manager | CISO | IT Operations Manager; Legal Counsel | Top Management |
| Assess every legal and regulatory notification duty | Legal Counsel | CISO | Data Protection Officer (DPO); Compliance Officer | Incident Manager |
| Advise independently on personal data breaches | DPO | DPO | Legal Counsel | Incident Manager |
| Restore and release service | IT Operations Manager | System Owner | Incident Manager | CISO |
| Maintain this record; review annually and after material change | Incident Manager | CISO | ISMS Manager | — |
| Approve template/changes | CISO | CISO | — | — |
| Operational closure authority | Incident Manager | Incident Manager | — | — |
| P1/P2 post-incident review and corrective actions | ISMS Manager | Incident Manager | SOC Lead; affected System Owners | CISO |

The Incident Manager is the sole Record Owner and holds operational authority to close this record. The CISO approves the incident report template and any changes to it; the CISO does not approve each individual report instance. Operational authority to release services rests with the System Owner. The CISO authorises external disclosures; this authorisation shall never delay a mandatory statutory deadline. The Incident Manager coordinates submissions with Legal Counsel. Legal Counsel signs or submits where legally required in accordance with [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) and applicable statutory deadlines.

### Governing Severity Table

This table implements [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) which remains authoritative; this record mirrors it and does not supersede it. Initial response starts from receipt or detection, whichever is earlier. Reclassification does not reset an existing response or legal notification clock.

| Priority | Severity Label | Incident Criteria | Initial Response Target | Escalation |
|---|---|---|---|---|
| P1 | Critical | Active attack; confirmed exfiltration; ransomware; critical service outage | Within 15 minutes | Incident Manager and CISO immediately; Top Management within 1 hour |
| P2 | High | Credible compromise; privileged account compromise; major service disruption | Within 1 hour | Incident Manager within 1 hour; CISO within 2 hours |
| P3 | Medium | Suspected limited compromise or policy violation with possible data exposure | Within 4 hours | SOC Lead and assigned System Owner |
| P4 | Low | Anomaly without evidence of compromise or material service impact | Within 1 business day | SOC Lead |

### Incident Report Template

Complete one section per incident. Non-incident assessments use only sections 1–3 plus the classification rationale field.

---

#### Section 1 — Identification

| Field | Entry |
|---|---|
| Incident ID | INC-{YYYY}-{NNN} |
| SOC intake — actual receipt timestamp | {YYYY-MM-DD HH:MM Z} |
| SOC intake — actual detection timestamp | {YYYY-MM-DD HH:MM Z} |
| Earliest of receipt / detection (clock anchor) | {YYYY-MM-DD HH:MM Z — autopopulated from earlier of above two fields} |
| Detection timestamp (if distinct from receipt) | {YYYY-MM-DD HH:MM Z} |
| Reported by | {Role; channel} |
| Assigned Incident Manager | {Canonical role name} |
| Initial response clock start | {YYYY-MM-DD HH:MM Z — receipt or detection, state which} |

#### Section 2 — Classification

| Field | Entry |
|---|---|
| Severity | P1 / P2 / P3 / P4 / Non-incident |
| Classification rationale | {State criteria met from governing table; include facts available at time of classification} |
| Reclassification history | {Prior severity; new severity; reason; actor; timestamp with zone; authority} |
| Note on reclassification | Reclassification does not reset response or legal notification clocks. |

#### Section 3 — Affected Assets and Initial Evidence

| Field | Entry |
|---|---|
| Affected systems / assets | {Asset IDs; data categories; locations} |
| Initial evidence items | {Reference to evidence log in [Evidence Related to Information Security Events](evidence-related-to-information-security-events.md); hashes; custody chain start} |
| Evidence collection limitations | {Record any evidence that urgent containment prevented collecting; reason; actor; time} |

#### Section 4 — Action Timeline

Record every action in sequence. Each row is mandatory.

| Timestamp (with zone) | Actor name — Actor role | Action | Authority | Result |
|---|---|---|---|---|
| | | | | |

Include: detection; escalation; each containment step; evidence preservation; credential revocations; service isolations; communications; legal notifications; restoration; monitoring end; review; closure.

#### Section 5 — Escalation and Notification Log

| Step | Target Response / Escalation Time | Actual Time (with zone) | Recipients | Method | Outcome |
|---|---|---|---|---|---|
| Initial response start | Per governing severity table | | | | |
| Incident Manager notified | Per severity | | | | |
| CISO notified | Per severity | | | | |
| Top Management notified (P1) | Within 1 hour of earliest receipt or detection timestamp (clock anchor above) — never from classification | | | | |
| DPO informed (if personal data breach suspected) | Without delay on suspicion | | | | |
| Legal Counsel informed | Every incident | | | | |

#### Section 6 — Containment and Eradication

| Field | Entry |
|---|---|
| Containment actions | {Each action; actor; time; authority; affected service; result — cross-reference Section 4 rows} |
| Urgent containment trade-offs | {Any evidence not preserved due to urgency; compensating record} |
| Lateral movement and related systems assessed | Yes / No / Ongoing — {findings} |
| Root cause | {Established cause; if not yet known, state interim cause and date of update} |
| Eradication actions | {Malware removed; exploitable paths closed; unauthorised accounts removed; credential replacements via [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md); key replacements via [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md)} |
| Retained-data key preservation | {Confirm decryption capability for lawfully retained data preserved before key replacement; or state N/A with reason} |
| Deferred eradication and compensating controls | {Any items not yet eradicated; compensating control; accepted risk reference; expiry} |
| Emergency change references | {[Change Control Procedure](change-control-procedure.md) ticket IDs} |

#### Section 7 — Recovery and Verification

| Field | Entry |
|---|---|
| Restore method | {Clean backup restore / trusted rebuild — reference backup or build record} |
| Security verification evidence | {Each check: method used; actor name and role; timestamp; result — linked to mandatory case/field reference} |
| Actual restore time (service usable) | {YYYY-MM-DD HH:MM Z — mandatory; linked to case/field reference confirming service usability} |
| Incident Manager security confirmation | {Confirmation statement; actor; timestamp with zone} |
| System Owner written service release | {Written approval; System Owner role; timestamp with zone} |
| Enhanced monitoring start | {Timestamp with zone} |
| Enhanced monitoring end (minimum 48 h after restore) | {Timestamp with zone; extended if residual indicators present — state reason} |
| Outstanding actions at restoration | {Reference to Section 9 action items} |

#### Section 8 — Legal, Regulatory, and Contractual Duties

Legal Counsel assesses every incident independently of severity. Complete one sub-section per applicable duty. A nil-assessment is a complete entry with rationale. For every applicable duty, record at minimum: jurisdiction, recipient authority or category, notification threshold, date/time of distinct awareness, calculated deadline, decision and rationale, actual submission reference or evidence of submission, and any delay reasons or phased-notification details. Mandatory deadlines do not restart on new information. Key defaults where applicable law does not specify otherwise: GDPR supervisory authority — without undue delay and where feasible within 72 hours of awareness unless the breach is unlikely to result in risk to individuals; GDPR affected individuals — without undue delay if the breach is likely to result in high risk, subject to documented Article 34 exceptions. For full legal logic delegate to [Information Security Incident Response Procedure](information-security-incident-response-procedure.md).

##### 8a — GDPR Personal Data Breach

| Field | Entry |
|---|---|
| Personal data breach suspected | Yes / No — {state basis} |
| DPO informed without delay | {Timestamp with zone; confirm advice received independently} |
| DPO independent advice summary | {Summary — DPO is advisory; decision authority is not delegated to DPO} |
| Article 33 awareness timestamp (controller) | {YYYY-MM-DD HH:MM Z} |
| 72-hour notification deadline | {YYYY-MM-DD HH:MM Z} |
| Risk to individuals assessment | Unlikely / Possible / Likely high |
| Authority notification decision and rationale | {Notify / Not notify — Legal Counsel rationale; risk basis; without undue delay applies within any applicable 24-hour or 72-hour statutory ceiling} |
| GDPR initial notification (if applicable) | {Submitted promptly on available information; subsequent phases submitted without undue further delay as additional information becomes available} |
| Actual recipient of each notification | {Authority name, role, submission method, timestamp — one row per duty} |
| Notification submitted | {Timestamp with zone; reference number; evidence reference} |
| Reason for delay if beyond 72 h | {Stated reason; phases of supplementary information with timestamps} |
| Article 34 individual notification | Required / Not required — {legal assessment; Article 34 exception if applicable} |
| Individual notification action | {Timestamp or N/A with exception statement} |
| Processor-to-controller notification (if the organization is processor) | {Notified without delay after awareness — timestamp; controller details} |
| All breaches recorded including non-notified | {Confirm; reasons for non-notification recorded} |

##### 8b — NIS2 Article 23

| Field | Entry |
|---|---|
| NIS2 applicability confirmed by Legal Counsel | Yes / No / Under assessment — {national law reference; entity type; Legal Counsel name; date} |
| Significant incident criteria met | Yes / No — {severe operational disruption or financial loss; or considerable material OR non-material damage to others — state specific basis and which limb applies} |
| If ongoing at final-report date | Progress report issued; final report due within 1 month after handling ends |
| Actual handling-end date (if applicable) | {YYYY-MM-DD — date incident handling concluded} |
| Final-report deadline (if applicable) | {YYYY-MM-DD — calculated as handling-end date + 1 month} |
| NIS2 awareness timestamp | {YYYY-MM-DD HH:MM Z — start of clock; do not delay for classification or root-cause completion} |
| Early warning deadline (24 h from awareness) | {YYYY-MM-DD HH:MM Z} |
| Early warning submitted | {Timestamp with zone; suspected malicious cause stated; possible cross-border effects stated; evidence reference} |
| Incident notification deadline (72 h from awareness; 24 h for applicable trust services) | {YYYY-MM-DD HH:MM Z} |
| Incident notification submitted | {Timestamp with zone; severity; impact; indicators of compromise; evidence reference} |
| Intermediate report requested by CSIRT/authority | {Yes / No; submitted timestamp if applicable} |
| Incident ongoing at 1-month mark | Yes / No |
| Final report deadline (1 month after incident notification, not after closure) | {YYYY-MM-DD} |
| Final report submitted (or progress report if ongoing) | {Timestamp; content summary: severity, impact, likely cause, mitigation, cross-border effects} |
| Actual notification recipient(s) | {Name and role of each authority or body notified per applicable legal duty} |
| Service recipient notification | {Notified without undue delay / N/A — state basis} |
| Significant cyber-threat protective measures shared | {Yes / N/A — basis} |

##### 8c — Other Duties

| Jurisdiction / Instrument | Threshold | Awareness Timestamp | Deadline | Decision Rationale | Submission Evidence | Delay Reasons |
|---|---|---|---|---|---|---|
| | | | | | | |

##### 8d — Authorisation

| Field | Entry |
|---|---|
| CISO authorisation for external disclosure | {Timestamp with zone — shall not delay a mandatory deadline} |
| Law enforcement contact authorised | {CISO and Legal Counsel authorisation; timestamp; mandatory legal duty noted if applicable} |
| Media enquiries | Handled exclusively by CISO-authorised persons in accordance with [Information Security Incident Response Procedure](information-security-incident-response-procedure.md) — technical staff and general corporate communications staff do not respond unless explicitly authorised by the CISO |

#### Section 9 — Post-Incident Review and Corrective Actions

| Field | Entry |
|---|---|
| Review applicable | P1/P2 — within 10 working days of closure; P3/P4 — monthly trend |
| Review completed | {YYYY-MM-DD; actor} |
| Timeline accuracy verified | Yes / No — {notes} |
| Control failures or absences | {Each control; failure mode} |
| Lessons learned | {Specific and actionable; avoid generic statements} |

| Action ID | Action Description | Owner (role) | Due Date | Effectiveness Criterion | Closed Date | Effective |
|---|---|---|---|---|---|---|
| | | | | | | |

Actions tracked through [Corrective Action Procedure](corrective-action-procedure.md). Confirm effectiveness before marking closed. Record separately in [Results of Risk Treatment Process](results-of-risk-treatment-process.md) where risk reassessment is needed.

#### Section 10 — Impact Summary

| Field | Entry |
|---|---|
| Affected users / individuals | {Number; categories if personal data involved} |
| Data loss or exposure | {Categories; volume; confirmed / suspected} |
| Service disruption | {Services; duration; business impact} |
| Financial impact | {Estimated / confirmed; reference to financial record if separate} |

#### Section 11 — Closure

| Field | Entry |
|---|---|
| All legal duties assessed and recorded | Yes / Pending — {outstanding items} |
| All corrective actions assigned | Yes / Pending |
| Enhanced monitoring completed | Yes / Extended — {reason} |
| Exercise evidence (if this arose from simulation) | Reference to separate exercise record — not this report. Annual IR exercise records are maintained separately from live incident records, include supplier, authority and law enforcement scenarios conducted through agreed exercise channels (actual outside participation is not mandatory), must not generate false live notifications to authorities or affected parties, and must stop the simulation immediately and activate live response if a real incident begins during the exercise; exercise records created up to that point are preserved separately and are never automatically voided or erased. |
| Incident Manager closure confirmation | {Statement; role; timestamp with zone} |
| Closed date | {YYYY-MM-DD} |
| Closure decision (Incident Manager) | {Name; decision; timestamp with zone} |

---

### Record Correction Procedure

Owner-authorised corrections only. Silent overwriting is prohibited where auditability is required.

| Field | Entry |
|---|---|
| Prior value | {Exact text or data as recorded} |
| Corrected value | {New text or data} |
| Reason for correction | {Factual error; transcription error; updated evidence — state which} |
| Actor (role) | |
| Timestamp with zone | |
| Approved by | {Incident Manager or delegated authority; timestamp} |

Correction history follows the retention and erasure obligations of this record. Do not delete prior values within any active legal hold or retention period.

### Incident Register

Living document updated in real time. The register summarises all events; full detail is in each incident report section above.

| Incident ID | Date (receipt) | Severity | Brief Description | Affected Assets | Status | Legal / Regulatory Duties | Closed |
|---|---|---|---|---|---|---|---|

Operational closure and post-incident review are tracked separately. Operational closure is recorded when incident handling ends (see Incident Manager authority above). Post-incident review is due within 10 working days after operational closure and is recorded in a linked review record. Corrective actions remain open and tracked until individually completed; operational closure never erases or closes open actions. A row is not marked operationally closed solely because of severity level or absence of confirmed data loss.

### Retention and Disposal

Retain this record in accordance with the approved retention schedule referenced in [Documents and Records Policy](documents-and-records-policy.md). Retention period starts on the trigger event defined in the applicable schedule entry, not a universal closure date. Deletion requires Owner authorisation; actual disposal evidence shall be recorded. Scoped legal holds require written release from Legal Counsel before disposal. Do not retain indefinitely without a documented reason.

| Field | Entry |
|---|---|
| Retention schedule ID | {Schedule entry reference} |
| Severity classification | {Severity level — note: severity classification is not a risk-acceptance authority} |
| Retention purpose | {Legal / regulatory / operational — as defined in schedule} |
| Jurisdiction | {Applicable jurisdiction(s)} |
| Start trigger | {Trigger event per approved schedule, e.g. handling-end date, final authority notification, contract expiry} |
| Retention period / deletion date | {Period from trigger; calculated deletion date} |
| Schedule approval | {Approver name, role, date} |
| Actual disposal proof (when occurs) | {Method, actor, date, evidence reference — complete at time of disposal} |

Store in the approved ISMS repository. Access follows classification, business need, and least privilege under [Information Classification and Labelling Control](information-classification-and-labelling-control.md). Do not include raw credentials, sensitive HR proofing data, or other out-of-scope personal data in this register.

### Exceptions

Exceptions do not waive applicable law, mandatory notification gates, or fabricate successful compliance evidence. Each exception shall be documented, risk-assessed, and time-limited per [Information Security Incident Response Procedure](information-security-incident-response-procedure.md). Third-party incidents must be reported to the CISO without undue delay as required by contract.

### Review

The Incident Manager reviews this record at least annually and after any material incident or legal change. The CISO approves changes. At least one improvement judgement is recorded per review cycle even where no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
