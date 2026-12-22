# Project Documentation

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-1CDC00D9

This record captures security integration artefacts for the organization projects: gate sign-off evidence, DPIA decisions, DPA scope, continuity validation, open findings, risk acceptance, and lessons learned.

## Framework mapping

- ISO 27002: 5.8
- ISO 27001: 6.1.2
- NIST CSF: PR.PS-06
- SOC 2: CC3.4, CC8.1

## Template

### Record Purpose

This record captures security integration artefacts for the organization projects: gate sign-off evidence, DPIA decisions, DPA scope, continuity validation, open findings, risk acceptance, and lessons learned. It is the primary evidence record for [Information Security Integration in Project Management](information-security-integration-in-project-management.md).

Record Owner: ISMS Manager. Approver: Chief Information Security Officer (CISO).

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain project security record | ISMS Manager | CISO | Project team; Risk Owner | Top Management |
| Security gate assessment | ISMS Manager | Business Function Head or Process Owner | Project team; Control Owners | CISO |
| DPIA conduct and sign-off | Business Function Head or Process Owner | Business Function Head or Process Owner | Data Protection Officer (DPO) (advises independently); Legal Counsel; Project team | Top Management |
| Risk acceptance | Risk Owner | Per [Risk Acceptance Criteria](risk-acceptance-criteria.md) | ISMS Manager | CISO; Top Management |

### Project Security Gate Register

Each gate requires completed, verified evidence before sign-off. An approved plan, work in progress, or stated intent is not sufficient evidence of completion.

#### Project Identification

| Field | Value |
|---|---|
| ProjectID | |
| Record version | |
| Project name | |
| Business Function Head / Process Owner | |
| Project team contact | |

#### Gates

| Gate | Gate name | Required evidence (completed) | Gate approver | Evidence reference | Verifier | Sign-off date | Open findings ref | Acceptance ref / decision date / expiry | Status |
|---|---|---|---|---|---|---|---|---|---|
| G0 | Security requirements | Approved security requirements; threat model initiated; DPIA screening complete | ISMS Manager | | | | | | [TEMPLATE — complete before use] |
| G1 | Design review | Approved architecture; data flow diagram; DPIA complete or documented screening-out decision; required processing agreement executed — processing shall not begin before the agreement is signed | ISMS Manager | | | | | | [TEMPLATE — complete before use] |
| G2 | Pre-deployment | Penetration test or SAST results (completed, not planned); open findings accepted or remediated; continuity validation completed | CISO | | | | | | [TEMPLATE — complete before use] |
| G3 | Go-live | All G2 findings resolved or accepted per [Risk Acceptance Criteria](risk-acceptance-criteria.md); continuity test passed before go-live | CISO | | | | | | [TEMPLATE — complete before use] |
| G4 | Post-go-live review | Lessons learned captured; residual findings tracked; monitoring confirmed active; decommission and handover record confirmed | ISMS Manager | | | | | | [TEMPLATE — complete before use] |

### DPIA Screening

A DPIA is required when processing is **likely to result in a high risk to the rights and freedoms of natural persons** (GDPR Article 35). The assessment is contextual. Indicators that a DPIA may be required include, but are not limited to:

- Systematic and extensive automated decision-making or profiling with significant effect on individuals
- Large-scale processing of special-category data or data relating to criminal convictions and offences
- Systematic monitoring of publicly accessible areas at large scale
- Processing that may result in denial of access to services, financial harm, discrimination, or reputational damage
- Novel or changed processing contexts where the risk to data subjects has not yet been assessed — the use of new technology does not automatically trigger a DPIA; the determination is whether processing is likely to result in high risk
- Matching or combining datasets in ways data subjects would not reasonably expect

The trigger criterion is "likely to result in a high risk" assessed in context. The applicable supervisory authority's published list of processing types that require or are exempt from a DPIA shall be consulted. Rationale for the screening decision, including DPO advice, shall be documented. The controller, through the Business Function Head or Process Owner, is responsible for conducting and deciding the DPIA. The DPO advises independently and does not conduct or sign off the controller's DPIA.

| Project | Processing activity | Trigger criteria identified | Rationale | DPIA required? | DPIA reference | DPO advice | Business Function Head or Process Owner decision | Date |
|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] Project Alpha [EXAMPLE] | Employee productivity monitoring via endpoint agent [EXAMPLE] | Systematic monitoring; automated profiling with employment effect [EXAMPLE] | Both criteria present at organisational scale; assessed likely high risk to employment rights [EXAMPLE] | Yes | DPIA-2026-001 [EXAMPLE] | DPO recommends DPIA [EXAMPLE] | Approved — [Business Function Head] [EXAMPLE] | [EXAMPLE] |

### Data Processing Agreement (DPA) Scope

A data processing agreement or equivalent instrument is required in two scenarios:

1. **The organization as controller engaging a processor**: Before engaging any supplier that processes personal data on the organization's behalf, the organization shall execute a controller-to-processor agreement. The data relationship shall be confirmed and the agreement executed before processing begins — a draft is not sufficient.
2. **The organization as processor or sub-processor**: Where the organization processes personal data on behalf of a controller, an executed agreement shall be in place before the organization begins processing. Sub-processor engagements additionally require prior written authorisation from the controller and an executed agreement between the organization and the sub-processor.

A DPA or similar instrument is not required solely because a third-party supplier or partner is involved in the project. The nature of the data relationship shall be determined for each relevant party before processing begins.

| Project | Supplier / Party | The organization role | Counterparty role | Agreement required? | Agreement reference | Status |
|---|---|---|---|---|---|---|
| [EXAMPLE] Project Alpha [EXAMPLE] | Example Cloud GmbH [EXAMPLE] | Controller [EXAMPLE] | Processor [EXAMPLE] | Yes — controller-to-processor DPA | DPA-2026-003 [EXAMPLE] | Signed [EXAMPLE] |
| [EXAMPLE] Project Beta [EXAMPLE] | Example Partner AG [EXAMPLE] | Joint controller [EXAMPLE] | Joint controller [EXAMPLE] | Joint controller agreement — not DPA [EXAMPLE] | JCA-2026-001 [EXAMPLE] | Draft — processing shall not begin until executed [EXAMPLE] |

### Continuity Validation

Continuity requirements shall be identified, validated, and tested **before go-live**. A go-live gate shall not be approved with continuity validation deferred to post-launch.

| Project | Critical activities covered | RTO / RPO defined | Test performed | Test date | Result | Validated before go-live? |
|---|---|---|---|---|---|---|
| [EXAMPLE] Project Alpha [EXAMPLE] | Order processing, payment [EXAMPLE] | RTO 4 h / RPO 1 h [EXAMPLE] | Failover drill [EXAMPLE] | [EXAMPLE] | Pass [EXAMPLE] | Yes [EXAMPLE] |

### Open Findings and Risk Acceptance

All unresolved findings remain visible. No finding may be silently closed without a recorded resolution or accepted risk. Risk acceptance follows [Risk Acceptance Criteria](risk-acceptance-criteria.md):

| Risk level | Score | Required signatories | Max period |
|---|---|---|---|
| Low | 1–4 | Risk Owner | 24 months |
| Medium | 5–9 | Risk Owner + Business Function Head | 12 months |
| High | 10–16 | Risk Owner + CISO + Accountable Executive | 6 months |
| Critical | 17–25 | Top Management + Risk Owner; written CISO recommendation required; recorded in Steering Committee minutes (normally not accepted) | 90 days |

The CISO shall not accept High risk alone. Critical risk acceptance requires a separate written CISO recommendation and is recorded in Steering Committee minutes. Risk acceptance is a risk governance decision, not an approval of this record.

| Finding ID | Project | Description | Inherent score | Residual score | Risk band | Acceptance signatories | Expiry | Status |
|---|---|---|---|---|---|---|---|---|
| F-2026-001 [EXAMPLE] | Project Alpha [EXAMPLE] | Unpatched OS component — test environment [EXAMPLE] | 3×3=9 Medium | 1×3=3 Low | Low | Risk Owner [EXAMPLE] | 2027-04-01 [EXAMPLE] | Open [EXAMPLE] |

### Lessons Learned

| Project | Lesson | Category | Action | Owner | Due | Status |
|---|---|---|---|---|---|---|
| [EXAMPLE] Project Alpha [EXAMPLE] | DPIA screening delayed gate G1 by three weeks [EXAMPLE] | Process | Add DPIA screening to project kick-off checklist | ISMS Manager [EXAMPLE] | [EXAMPLE] | Open [EXAMPLE] |

### Record Administration

#### Review and Update

This record shall be reviewed at least annually by the ISMS Manager and updated immediately on any of the following events: project gate completed or rejected; DPIA screening decision made or revised; processing agreement executed or withdrawn; finding status changed; risk accepted, expired, or withdrawn; lessons learned captured; project closed or decommissioned.

#### Retention

| Purpose | Retention period | Basis |
|---|---|---|
| Gate sign-off evidence | Internal baseline: 5 years after project closure, subject to the approved retention schedule per [Documents and Records Policy](documents-and-records-policy.md) — record approved period, start trigger, and basis on instantiation | ISO 27001 audit evidence; legal limitation periods |
| DPIA records | Duration of processing, subject to applicable data protection law; post-processing period per approved retention schedule — record period and basis on instantiation per [Documents and Records Policy](documents-and-records-policy.md) | GDPR accountability; supervisory authority examination |
| Processing agreements (DPA / JCA) | Duration of agreement; post-agreement period per approved retention schedule — record period and basis on instantiation per [Documents and Records Policy](documents-and-records-policy.md) | Contractual obligation; legal proceedings |
| Risk acceptance records | Duration of acceptance period; post-period per approved retention schedule — record period and basis on instantiation per [Documents and Records Policy](documents-and-records-policy.md) | Risk audit trail |
| Lessons learned | Internal baseline: 5 years after project closure, subject to the approved retention schedule per [Documents and Records Policy](documents-and-records-policy.md) — record approved period and basis on instantiation | Organisational learning; audit |

Legal hold, investigation, litigation, or regulatory request suspends all routine disposal until the hold is lifted in writing.

On instantiation, the owner shall record the approved retention period, start trigger, and approval basis for each row. Entries left with no approved period shall not be accepted on instantiation.

#### Access and Custody

Access is restricted to personnel with a project security, risk, or audit role. The ISMS Manager is the evidence custodian. Entries shall not be silently overwritten. Corrections shall be traceable: record the original value, reason for change, and the identity and date of the person making the change.

#### Disposal

Disposal after retention expiry requires ISMS Manager authorisation and shall be recorded. Disposal method shall be appropriate to the classification of the record. Records under active legal hold are not eligible for disposal regardless of retention period.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
