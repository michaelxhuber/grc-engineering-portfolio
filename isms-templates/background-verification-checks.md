# Background Verification Checks

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-E013971E

This record provides evidence that background verification of personnel was performed lawfully, proportionately, and before employment or sensitive access, in accordance with Personnel Screening Procedure and Human Resources Security Policy.

## Framework mapping

- ISO 27002: 6.1, 5.34
- SOC 2: CC1.4

## Template

### Purpose

This record provides evidence that background verification of personnel was performed lawfully, proportionately, and before employment or sensitive access, in accordance with [Personnel Screening Procedure](personnel-screening-procedure.md) and [Human Resources Security Policy](human-resources-security-policy.md). It is an output of [Personnel Screening Procedure](personnel-screening-procedure.md).

This record holds completion status and authorised conditions only. Raw screening reports, detailed adverse findings, and candidate source data are held in the restricted HR case file with need-to-know access. This register does not substitute for that restricted file.

### Scope

The register covers all employees, applicants, temporary personnel, and contractors with access to information or systems within the ISMS scope. It applies before engagement and before sensitive-role moves, and for periodic re-verification of critical roles.

### Ownership and Responsibilities

Record Owner: HR Manager. Template Approver: Chief Information Security Officer (CISO). Operational decisions follow the governing procedure.

Review interval: Reviewed at least annually and after any material change to employment law, screening methods, or applicable data protection obligations.

Triggered updates: Each new screening event, each re-verification, each change of role requiring screening, and each change in legal basis shall prompt a record update. Record the decision and status before using screening outcomes to clear engagement or access.

| Role | Responsibilities |
|---|---|
| HR Manager | Record Owner. Commission checks. Confirm lawful basis, purpose, and proportionality. Assess results. Record completion status. Enforce retention and access restrictions. |
| Line Manager | Specify role duties and access needs. Confirm why each check is necessary. Receive only completion status and authorised access conditions from the HR Manager. |
| Legal Counsel | Confirm jurisdiction, lawful basis, and data protection limits before collection. Assess adverse-decision grounds. |
| Data Protection Officer (DPO) | Provide independent data protection advice. Review screening methods for GDPR compliance. |
| CISO | Define security-sensitive roles requiring enhanced or periodic screening. Approver of this record template per [Documents and Records Policy](documents-and-records-policy.md). Residual risk acceptance for exceptions uses all canonical signers under [Risk Acceptance Criteria](risk-acceptance-criteria.md); the CISO does not unilaterally approve exception risk acceptance. |
| System Owner | Receive completion status from HR Manager before provisioning sensitive access. Do not receive raw screening results. |

### Background Verification Register

Record completion status and conditions only. Do not record detailed adverse findings, raw report content, or source documents here. Those stay in the restricted HR case file.

| Screening ID | Person ID | Role | Role Sensitivity Basis | Jurisdiction | Checks Authorised | Lawful Basis Confirmed | Candidate Notice Given (date) | Checks Completed | Provider | Screening Date | Outcome | Access Conditions | Completion Status Sent to System Owner (date) | Suitability Review Due Date | Restricted Case File Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | |

**Required field notes:**

- **Person ID**: Unique HR identifier. Prefix EMP (employee) or EXT (contractor). Not a national ID number.
- **Role Sensitivity Basis**: Record the CISO-approved role-specific sensitivity basis and reference. This is separate from the risk bands in [Risk Assessment Criteria](risk-assessment-criteria.md).
- **Checks Authorised**: Reference the restricted case list of checks that are lawful and necessary for this role and jurisdiction. Criminal record checks and credit checks require a confirmed legal route confirmed by Legal Counsel and may not be applied universally. Where a check is legally prohibited, record the excluded check and the legal reason in the restricted HR case file; record here only completion status and the authorised conditions.
- **Lawful Basis Confirmed**: Record confirmation and the restricted case reference. Keep the actual Article 6 basis and jurisdiction-specific route confirmed by Legal Counsel in that restricted case. Consent requires genuine choice and withdrawal; refusal does not cause automatic rejection. Do not make an adverse decision solely through automated scoring; consent alone does not satisfy GDPR Article 10 for criminal data. Criminal conviction or offence data requires official-authority control or specific Union or Member State law authorisation with safeguards; record the confirmed legal route in the restricted case. Record No only as an escalation flag requiring resolution before engagement.
- **Candidate Notice Given**: For direct data collection, record the date the GDPR Article 13 notice was provided at collection. For data obtained from indirect sources, apply the Article 14 timing rules as set out in [Privacy Policy](privacy-policy.md); do not demand an Article 14 notice before direct collection from the candidate.
- **Checks Completed**: Reference the restricted case checklist. Record completed or pending status here. A legally prohibited check is not an unfinished required check; see Outcome.
- **Outcome**: Pending / Completed / Completed with Approved Safeguards / Not Suitable. Only the HR Manager makes the human suitability decision after required lawful checks finish. Completed with Approved Safeguards cannot clear pending checks. The HR Manager consults the Line Manager and Legal Counsel as the procedure requires. Do not record adverse detail here.
- **Access Conditions**: Conditions placed on access as a result of completed lawful screening (e.g., enhanced supervision, limited scope). Blank if none. Pending required checks delay engagement and sensitive access; do not record a condition permitting conditional clearance while required lawful checks remain incomplete. Lawfully excluded checks are not unfinished required checks; record completed lawful screening and approved compensating safeguards.
- **Completion Status Sent to System Owner**: Date the HR Manager sent only the completion status and authorised conditions to [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md). System Owners do not receive raw screening reports or detailed findings.
- **Suitability Review Due Date**: For critical roles, record the date of the next suitability review, at least every 3 years per [Personnel Screening Procedure](personnel-screening-procedure.md). Before a move that increases trust or access, record the required screening date. For cause-based checks, Legal Counsel assesses necessity before collection. Necessity of repeat checks is reassessed before each re-verification; a periodic review cycle does not authorise unlimited repeated background checks. This is a suitability review date, not a report validity date. The two are not equivalent.
- **Restricted Case File Reference**: Reference to the restricted HR case file that holds source reports, candidate responses, adverse findings, and detailed evidence. Access is need-to-know only.

### Restricted HR Case Evidence

Use one restricted case file per screening event. Record only status and authorised conditions in the general register. The HR Manager completes this checklist with evidence references. Keep personal data necessary for the decision only.

| Evidence Item | Restricted Case Entry / Evidence Reference | Completed By | Date and Time |
|---|---|---|---|
| Purpose, role duties, necessity, scope, sensitivity basis, and jurisdiction | | | |
| Actual Article 6 basis and Legal Counsel confirmation of limits | | | |
| Article 10 route and safeguards where criminal data is lawful; consent alone is insufficient | | | |
| Approved checks, sources, recipients, and provider access scope | | | |
| Article 13 notice at direct collection, or Article 14 notice timing for indirect sources | | | |
| Freely given consent and withdrawal evidence where consent applies; refusal is not automatic rejection | | | |
| Required lawful checks completed, source verification, and legally excluded checks with legal reasons | | | |
| Contractor attestation and underlying assurance evidence for the equivalent role scope | | | |
| Candidate correction or response opportunity, disputed facts, and assessment | | | |
| Human HR Manager suitability decision, rationale, conditions, and decision timestamp | | | |
| Authoritative engagement and sensitive-access gate times, event references, and proof of prior completion | | | |
| Approved retention schedule, justified deletion date, and scoped hold evidence | | | |

Do not make adverse decisions solely through automated scoring. The HR Manager sends only completion status and authorised conditions to the System Owner. Raw reports and detailed findings remain in this restricted case file.

### Re-verification Register

Track periodic re-verification for critical roles and role moves that increase access or responsibility.

| Re-verification ID | Person ID | Role | Reason (periodic / role move / for cause) | Prior Screening ID | Necessity Reassessment (basis and Legal Counsel reference) | Checks Authorised | Lawful Basis Reconfirmed | Checks Completed | Outcome | Next Review Date | Restricted Case File Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | |

Before each re-verification, the HR Manager shall reassess necessity and legal basis. A periodic review cycle does not authorise unlimited repeated background checks. Legal Counsel confirms the legal route before any criminal-record or credit check at re-verification. For cause-based checks, Legal Counsel assesses the facts and proportionality before collection; suspicion alone does not permit unrestricted investigation.

### Reconciliation Record

The HR Manager shall reconcile this register monthly against joiners, contractor attestations, and sensitive-role moves.

| Reconciliation Date | Population (joiners, movers, contractors) | Total Requiring Screening | Screening Confirmed | Outstanding | Action for Outstanding | Escalated To | Evidence Reference |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Missing evidence is escalated immediately to the HR Manager and System Owner. Do not grant sensitive access while required lawful checks are pending. Remove any sensitive access already granted until lawful screening and the HR Manager decision are confirmed. Pending required checks also delay engagement.

### Method and Provider Review Evidence

The HR Manager reviews screening methods and provider access annually and after legal changes, per [Personnel Screening Procedure](personnel-screening-procedure.md). Record fairness, errors, and process improvements. The monthly reconciliation above has separate evidence; it does not replace this review.

| Review Reference | Review Date | Methods / Provider Access Scope | Fairness and Error Findings Reference | Improvement Decision / Action Reference | HR Manager |
|---|---|---|---|---|---|
| | | | | | |

### Correction History

The Record Owner authorises evidence corrections. Record the approval reference, prior value, reason, correcting actor, and timestamp. Correction history follows the approved schedule, lawful erasure requirements, and scoped holds.

Protected fields (Lawful Basis Confirmed, Outcome, Completion Status Sent to System Owner) shall not be altered after entry without recording the correction authority, date, reason, and prior value.

| Correction ID | Screening ID | Field Corrected | Prior Value | Corrected Value | Reason | Correcting Authority | Correction Date and Time |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Retention and Protection

For each record class, the Record Owner records the approved schedule ID, purpose, jurisdiction, start trigger, approved period or deletion date, approval reference, and disposal evidence.

Purpose-based retention schedule: record the approved schedule ID, purpose/jurisdiction, start trigger, approved period or deletion date, and authorised disposal basis on instantiation per [Documents and Records Policy](documents-and-records-policy.md). The periods below are placeholders; replace with the approved schedule on instantiation.

| Record type | Retention period | Start trigger | Basis |
|---|---|---|---|
| Screening completion status entries | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record approved period, purpose/jurisdiction, and authorised disposal basis on instantiation | End of employment or engagement, or screening date if engagement did not start | HR accountability; audit; record the specific applicable basis on instantiation |
| Re-verification entries | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record approved period and basis on instantiation | Date of re-verification decision | HR accountability; record the specific applicable basis on instantiation |
| Reconciliation records | Per approved schedule under [Documents and Records Policy](documents-and-records-policy.md); record approved period and basis on instantiation | Run date | Audit trail |

Raw screening reports, restricted case evidence, candidate responses, and adverse findings are retained in the restricted HR case file under the justified HR schedule in [Documents and Records Policy](documents-and-records-policy.md). Legal Counsel confirms any legal hold release in writing before disposal resumes. Legal hold, investigation, or regulatory request suspends routine disposal.

Apply need-to-know within assigned cases; listed roles do not automatically receive access to all entries. Access is restricted to the HR Manager, Legal Counsel, and the CISO, and only to records relevant to their assigned duties. Records are stored in the secure HR system or equivalent restricted location, not in general shared drives. This register minimises personal data; detailed screening results, prohibited check records, and candidate correction/response records are not held here.

### Exceptions

Document missing screenings, delayed completions, and cases where sensitive access was granted before required lawful screening was complete. For legally prohibited checks, record the excluded check, the legal reason, and the approved compensating safeguards in the restricted HR case file; reference that file here. Assign an owner and due date. Escalate immediately to the HR Manager and CISO. The ISMS Manager records exceptions in the risk register and applies the acceptance authority in [Risk Acceptance Criteria](risk-acceptance-criteria.md). An exception shall not permit engagement or sensitive access before all required lawful checks are complete. Do not grant conditional sensitive access while checks remain pending. After lawful checks are complete, record any HR Manager-approved safeguards. Legally excluded checks are not unfinished required checks. Acceptance does not waive applicable law.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
