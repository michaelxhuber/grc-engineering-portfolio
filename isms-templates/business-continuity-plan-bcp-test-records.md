# Business Continuity Plan (BCP) Test Records

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-EF3B2E6F

This record documents the planning, execution, and outcomes of all Business Continuity Plan (BCP) and Disaster Recovery Plan (DRP) exercises and disruptions for the organization, supporting continual improvement of business continuity capabilities under ISO 22301:2019 Clause 8.5.

## Framework mapping

- ISO 22301: 8.5, 9.1, 10.1
- ISO 27002: 5.29, 5.30, 8.13, 8.14
- NIS2: Article 21(2)(c)
- SOC 2: CC7.5, A1.3

## Template

### Purpose

This record documents the planning, execution, and outcomes of all Business Continuity Plan (BCP) and Disaster Recovery Plan (DRP) exercises and disruptions for the organization, supporting continual improvement of business continuity capabilities under ISO 22301:2019 Clause 8.5.

### Scope

This record covers all BCP and DRP exercises within the scope of the organization's Business Continuity Management System (BCMS), including every business function and dependency identified as critical in the Business Impact Analysis (BIA). All exercise types — structured walkthrough, tabletop, simulation, full failover, and channel/access tests — are captured here.

### Roles and Responsibilities

The Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations used throughout this record.

**Record Owner:** Business Continuity Manager. Reviews this record at least annually and after each material change.

**Approver:** CISO (ISMS register/record type per [Documents and Records Policy](documents-and-records-policy.md) and ISMS Roles and Terminology).

Exercise programme design and completion is approved by the Business Continuity Manager. Actual BCP activation and stand-down authority rests with the CEO or authorised substitute per [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md). IT Manager coordinates ICT response during activation. System Owner verifies restoration and security before systems are returned to service. Process Owner confirms MBCO is met before resuming processes. Business Function Head approves actual business resumption after all checks are complete. Legal signing authority is separate from ISMS record approval.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Design and schedule exercises | Business Continuity Manager | Business Continuity Manager | IT Manager, Process Owner, independent facilitator where feasible | Business Function Head / Top Management |
| Facilitate exercise execution | Named exercise facilitator (assigned per exercise) | Business Continuity Manager | Participants | IT Manager |
| Record exercise timeline and observations | Named exercise recorder (assigned per exercise) | Business Continuity Manager | Participants | IT Manager |
| Produce post-exercise report | Business Continuity Manager | Business Continuity Manager | IT Operations Manager, Exercise participants | Business Function Head / Top Management |
| Track and close corrective actions | Business Continuity Manager | Business Continuity Manager | IT Manager, Process Owner / System Owner | Business Function Head / Top Management |
| Approve completed exercise record | Business Continuity Manager | Business Continuity Manager | Process Owner/System Owner | Exercise participants |

### Exercise Types

| Type | Description | Minimum Frequency | Technical Restoration Evidence? |
|---|---|---|---|
| Structured Walkthrough | Step-by-step review of procedures by responsible staff; no live activation | Per approved multi-year escalating exercise programme; every critical plan exercised at minimum annually | No |
| Tabletop Exercise | Discussion-based scenario; no live systems activated | Per approved multi-year escalating exercise programme; every critical plan exercised at minimum annually | No — a tabletop does not demonstrate actual RTO, RPO, or data recoverability |
| Simulation | Scripted live activation with real or representative systems; clearly labelled as a simulation; no false external notices issued | Per approved multi-year programme | Yes, within simulation scope |
| Full Failover | Complete live activation of recovery to alternate site or fallback platform | Per approved multi-year programme | Yes |
| Offline Access / Protected Distribution / Fallback Communication Test | Test that plan copies, contacts, and alternate channels are accessible and functional when primary ICT or channels are unavailable; channel test confirms accessibility and functionality only and does not constitute evidence of actual system or data restoration | Quarterly | No — a positive channel test result alone cannot prove actual technical restoration of systems or data; separate technical recovery evidence is required to demonstrate RTO/RPO achievement |

Note: An exercise type that does not activate live systems cannot provide evidence of actual technical restoration time or data recoverability. A tabletop or walkthrough finding cannot be recorded as a passed RTO or RPO unless supported by a simulation or full-failover result. Failed or untested dependencies must be recorded as failed or not-tested and may not be counted as passed.

### Multi-Year Exercise Programme

The Business Continuity Manager maintains and approves a multi-year exercise programme that:

- Covers every critical plan, response team structure, warning and communication procedure, ICT recovery procedure, and key supplier dependency.
- Escalates exercise realism over successive cycles (walkthrough → tabletop → simulation → full failover).
- Ensures every critical plan is exercised at least once in each 12-month period and after any material organisational, system, or strategy change.
- Schedules quarterly offline access, protected distribution, and fallback communication channel tests independently of full exercises.
- Documents the scenario, scope, objectives, participants, facilitator (independent of the team being exercised where feasible), applicable authority, safety/abort conditions, and real-incident handover criteria before each exercise.
- Defines re-exercise of material failures after remediation rather than deferring to the next scheduled cycle.

No deferral may cause any critical plan to miss annual coverage. No deferral may cause quarterly channel coverage to lapse. Deferral requires written approval from the Business Continuity Manager with a specific revised date; deferral approval does not constitute exercise approval.

#### Annual Exercise Coverage Matrix

Complete at each annual review. A plan not yet exercised in the current 12-month period must have a confirmed planned date.

| Plan / Procedure | BIA Priority | Last Exercise Date | Exercise Type | Outcome | Planned Next Date | Notes |
|---|---|---|---|---|---|---|
| | | | | Pass / Fail / Partial / Not Tested | | |

**Summary totals:**

| Total critical plans in scope | Exercised in period | Failed or partial | Not yet tested | Planned corrective exercise dates |
|---|---|---|---|---|
| | | | | |

#### Quarterly Channel and Access Test Matrix

Complete each quarter.

| Year and Quarter | Offline Plan Access Test | Protected Distribution Test | Fallback Communication Channel Test | Outcome | Issues Identified | Actions Raised |
|---|---|---|---|---|---|---|
| Q1 | | | | Pass / Fail / Partial | | |
| Q2 | | | | Pass / Fail / Partial | | |
| Q3 | | | | Pass / Fail / Partial | | |
| Q4 | | | | Pass / Fail / Partial | | |

### BIA / RTO / RPO / MBCO Reference

Record the approved BIA objectives for each exercised plan and the actual observed performance. Do not infer a pass from an untested or failed dependency.

| Plan | BIA Priority | Approved RTO | Approved RPO | Approved MBCO | Approved Dependencies | Exercise Ref | Actual RTO Observed | Actual RPO Observed | Actual MBCO Observed | Dependency Status | Pass / Fail / Partial / Not Tested | Rationale |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | Passed / Failed / Not tested | | |

### Exercise Planning Record

Complete one record per exercise before execution. Link to the post-exercise report on closure.

| Field | Value |
|---|---|
| Exercise reference | |
| Plan(s) covered | |
| Exercise type | |
| Scenario description | |
| Scope | |
| Objectives and success criteria | |
| Participants (names and roles) | |
| Exercise Director | |
| Independent facilitator (name and organisation, or documented reason if not feasible) | |
| Exercise Recorder | |
| Date, start time, end time, time zone | |
| Location or remote platform | |
| Announced or unannounced | |
| Applicable authority for activation during exercise | |
| Safety and abort conditions | |
| Real-incident handover criteria and procedure | |
| Simulation label confirmed (simulations only) | |
| Pre-exercise approval (Business Continuity Manager, date) | |
| Simulation boundary confirmation | This exercise is a simulation only. If a real incident is identified or declared at any point, the exercise must stop immediately, simulation activities must cease, and the live incident response plan must be activated. Exercise evidence (scenarios, inject logs, simulated communications) must be retained separately and clearly labelled as exercise material; it must not be included in or mistaken for live incident records. No notifications generated as part of the exercise scenario may be issued to external parties or systems as if they were live. |

### Exercise Log

| Exercise Ref | Date | Type | Plan(s) Covered | Scenario Summary | Participants (roles) | Independent Facilitator | Objectives Met | Issues Identified | Actions Raised | Debrief Held | Report Reference | Report Completed (within 10 business days) | Sign-off (Business Continuity Manager, date) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | Y/N or name | Y / N / Partial | | | Y/N, date | | Y/N, actual date | |

### Disruption Record

Capture each real disruption that falls within scope regardless of whether the BCP was activated. Record the activation or non-activation decision with reference to the decision authority. A disruption record follows the same 10-business-day review requirement.

| Disruption Ref | Date/Time of Onset | Date/Time of Stand-Down | Plans Activated | Actual RTO | Actual RPO | Actual MBCO | Objectives Met | Deviations | Report Reference | Review Completed (within 10 business days) |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | Y / N / Partial | | | Y/N, actual date |

### Post-Exercise and Post-Disruption Report Requirements

The Business Continuity Manager shall produce a written report within 10 business days of each exercise or disruption. The report shall cover:

1. Exercise or disruption reference, date, type, plans covered, and participants.
2. Objectives and whether each was met; where not met, the specific failure.
3. Actual versus approved RTO, RPO, and MBCO for each exercised activity.
4. Dependency status: each dependency recorded as passed (with evidence), failed, or not tested. Failed and not-tested dependencies are not treated as passed.
5. Exercise report — mandatory fields:
   - **Actual start date/time with time zone** (distinct from planned start)
   - **Actual end date/time with time zone** (distinct from planned end)
   - **Attendance evidence:** Named attendees, roles, and sign-in or equivalent confirmation method
   - **Action timeline:** For each significant action — actor name and role, actual date/time with time zone, action taken, and observations
   - **Result and evidence per objective:** For each stated exercise objective, the actual result achieved and the evidence referenced
   - **Debrief actual date/time with time zone** and reference to this report
   - **Observations and timeline deviations** (retained as previously required)

   Owner actions must be verified as effective before the exercise record is closed. Planned times must be recorded and retained distinctly from actual times.
6. Lessons learned and root causes of failures.
7. Corrective actions with owner, due date, and effectiveness criteria. Actions must be verified as effective before closure. Material failures must trigger re-exercise after remediation is complete. Where findings indicate the current strategy cannot meet continuity objectives, initiate [Business Continuity Strategy Review](business-continuity-strategy-review.md). Repeated deferral of actions or live-exercise abort must be escalated to Top Management.
8. Whether a material failure requires re-exercise after remediation (and the planned re-exercise date).
9. Report approved by: Business Continuity Manager (signature and date).

### Corrective Actions Register

| Action Ref | Source Ref (exercise or disruption) | Issue Description | Root Cause | Action Required | Owner | Due Date | Status | Closed Date | Effectiveness Evidence | Re-exercise Required | Re-exercise Planned Date | Re-exercise Outcome |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BCP-ACT- | | | | | | | Open / In Progress / Closed | | | Y/N | | |

### Training Record

Response personnel shall be trained before assignment. All affected personnel shall receive continuity training at least annually. Record attendance and competence checks.

| Personnel (role) | Training Type | Date Completed | Trainer / Facilitator | Competence Check Outcome | Next Due Date |
|---|---|---|---|---|---|
| | | | | Pass / Fail / Pending | |

### Exceptions

An exercise may be deferred only with written approval from the Business Continuity Manager, documenting the reason, specific revised date, and residual risk. Deferral approval is separate from exercise execution approval. No deferral may cause any critical plan to miss annual coverage. No deferral may cause quarterly channel coverage to lapse. Repeated deferral of the same plan escalates to Top Management.

Risk acceptance does not convert a failed or untested objective into a passed result. Risk acceptance does not waive legal or regulatory obligations. Where acceptance is applied, record the revised exercise date, approver, residual risk, and expiry; no retroactive on-time claims are permitted.

Applicable risk-score thresholds, acceptance authority, and maximum acceptance periods are defined in [Business Continuity Plan (BCP)](business-continuity-plan-bcp.md) and [Risk Acceptance Criteria](risk-acceptance-criteria.md).

### Retention and Disposal

Retain this record and all linked evidence (exercise planning records, attendance, reports, corrective action closure, re-exercise results) in accordance with the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md) and applicable legal, regulatory, and contractual obligations.

**Retention start trigger:** As determined by the approved retention schedule referenced below. The following mandatory fields govern each retention case and must be completed at record creation:

- **Purpose:** Stated purpose for which this record is retained
- **Jurisdiction:** Applicable legal/regulatory jurisdiction(s)
- **Schedule ID:** Identifier of the approved retention schedule authorising this record class
- **Approved trigger:** The specific trigger event defined in the approved schedule (e.g., exercise closure date, incident closure date, contract end) — not a default creation date
- **Retention period / Calculated deletion date:** Period as stated in the approved schedule, and the resulting calculated deletion date once the trigger has occurred
- **Schedule approval:** Reference to the approval authority and version of the schedule relied upon
- **Actual disposal proof:** To be recorded when disposal occurs — method, date, actor, and confirmation reference

Legal holds override calculated deletion dates; a record subject to a legal hold must not be disposed of until the hold is formally lifted and documented.
**Retention period or deletion date:** Per the approved purpose- and jurisdiction-based schedule referenced in [Documents and Records Policy](documents-and-records-policy.md). No fixed period is stated here; the schedule is authoritative.
**Disposal approval:** Record disposal approval and actual disposal date and method when disposal occurs.
**Legal hold:** Any scoped legal hold suspends routine disposal and requires written release from Legal Counsel before disposal proceeds.

Store this record in the approved ISMS repository. Access is need-to-know; access is granted per assigned case, not by role class alone. The Business Continuity Manager authorises access assignments to specific cases. Do not record raw secrets, credentials, or sensitive HR information in this register.

### Corrections

Corrections to completed entries shall preserve the prior value, corrected value, reason for correction, actor (name and role), actual date and time with time zone, and approval. The Business Continuity Manager must authorise all corrections. Correction history follows the retention and erasure schedule applicable to the parent record, including lawful erasure when that schedule requires it.

| Record Ref | Field Corrected | Prior Value | Corrected Value | Reason | Actor (name, role) | Date/Time (with time zone) | Approved By |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Review

**Record Owner:** Business Continuity Manager.
**Review frequency:** At least annually and after each material change (including material exercise failure, significant organisational or technical change, or disruption revealing a plan gap).
**Approver of record changes:** CISO.

At each annual review, the Business Continuity Manager shall:

1. Confirm the annual coverage matrix is complete and every critical plan has been exercised within the past 12 months. A planned imminent date does not satisfy annual coverage; any critical plan not yet exercised within the period must be recorded as a missed-coverage deviation, and the annual denominator must include all critical plans whether exercised, failed, or untested.
2. Confirm the quarterly channel matrix shows no lapsed quarter.
3. Confirm all corrective actions are tracked, and material failures have a confirmed re-exercise date or closed re-exercise result.
4. Record at least one improvement judgement, including when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
