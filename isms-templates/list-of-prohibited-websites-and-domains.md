# List of Prohibited Websites and Domains

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-25D3283F

This record is the authorised register of website categories and specific domains blocked on the organization managed devices and network egress points.

## Framework mapping

- ISO 27002: 8.23, 5.10
- CIS Controls v8: 9.2, 9.3
- NIST CSF: PR.IR-01
- SOC 2: CC6.6

## Template

### Purpose

This record is the authorised register of website categories and specific domains blocked on the organization managed devices and network egress points. It supports [Web Filtering Control](web-filtering-control.md) and [IT Security Policy](it-security-policy.md) by providing an auditable baseline of content restrictions and the processes governing additions, removals, and exemptions.

### Scope

This register applies to all the organization managed endpoints and servers, corporate network egress points, and all remote and roaming devices within the managed scope. It covers all employees, contractors, and third-party users operating on the organization managed infrastructure, on-network and off-network.

> **DNS wildcard note.** A wildcard DNS block (e.g. `*.blocked.example`) suppresses DNS resolution only. It is not a URL-layer or protocol-layer block. Each entry in this register shall identify whether the enforcement mechanism operates at DNS, URL, or protocol layer. Do not record a DNS wildcard as a URL or protocol block.

### Ownership and Responsibilities

| Role | Duty |
|---|---|
| IT Operations Manager | Record Owner; implements and maintains blocking configuration per [Change Control Procedure](change-control-procedure.md) |
| Chief Information Security Officer (CISO) | Approves this ISMS record template and category-level policy decisions |
| SOC Lead | Validates threat-intelligence entries against approved feeds before authorisation |
| Change Manager | Coordinates actual change authorisation per [Change Control Procedure](change-control-procedure.md) |

Actual authorisers, change classifications, and approved catalogue limits come only from [Change Control Procedure](change-control-procedure.md). Automated threat-feed updates may use a recorded approved feed or catalogue authority with execution evidence; manual approval per every IOC is not required unless [Change Control Procedure](change-control-procedure.md) requires it for the entry type. Residual risk acceptance for exemptions follows [Risk Acceptance Criteria](risk-acceptance-criteria.md) exactly.

### Enforcement Mechanism

Complete this section on instantiation before the register is approved.

| Attribute | Required Entry |
|---|---|
| Filtering vendor and product | [Exact vendor name and product — e.g. Cisco Umbrella DNS-layer + URL filtering; Zscaler Internet Access; Palo Alto URL Filtering] |
| Enforcement points | [Gateway proxy, endpoint agent, or both — specify] |
| On-network enforcement | [Mechanism and confirmation that all managed-device traffic is covered] |
| Off-network / roaming enforcement | [Record the actual mechanism and evidence of blocking coverage off the corporate network] |
| Servers covered | [Confirm server egress is included or state the separate mechanism] |
| Threat-feed integration | [Named feed(s), update frequency, and responsible operator] |
| Logging | [Confirm allow/block decisions are logged with device and user attribution] |

### Blocked Categories and Domains Register

**Completion rules:**
- **Category**: Use the filtering vendor's exact taxonomy label. Record the vendor name alongside the category.
- **Domain / Pattern**: Record the exact domain, wildcard pattern (DNS-layer), URL pattern, or vendor category name applied in the tool.
- **Block Type**: Select DNS-layer block, URL/category block, or Protocol block. Do not combine DNS-layer with URL/protocol without a separate row.
- **Block Reason**: State the policy or risk basis. Do not add a category block without an approved policy basis.
- **Added By**: Record the role that *authorised* the block, not only the implementer.
- **Review Date**: Record the approved control frequency, next review date, and applicable expiry. Review exemptions before expiry.

**Illustrative examples only — not verified indicators or current operational facts. Replace with actual approved entries on instantiation.**

Lifecycle Status is Pending, Active, Expired, or Removed. Expired does not prove removal. Record Removed only after actual removal and independent verification.

Each entry requires: unique Rule ID, exact vendor selector or enforcement layer, policy or feed or risk reference, population, authoriser, implementation time or config reference, effective times, review or expiry date, and verification evidence or status. Where a single table is too wide, split into focused sub-tables (e.g. threat-feed entries, category blocks, specific URL blocks).

| Rule ID | Category | Domain / Pattern | Block Reason (policy / feed / risk reference) | Block Type | Enforcement Layer / Vendor Selector / Config Item | Population | Effective Times | Added Date | Change Ticket Reference | Authoriser (per [Change Control Procedure](change-control-procedure.md)) | Feed or Catalogue Authority | Review / Expiry | Exemption Permitted? | Implementation Evidence | Verification Evidence / Status | Lifecycle Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] R-001 | Threat-feed IOC — illustrative | `malware-c2.reserved.example` (IETF reserved .example TLD — not a real indicator) | Illustrative threat-feed match — approved policy basis placeholder (EXAMPLE) | DNS-layer block (EXAMPLE — DNS only; not a URL or protocol block) | [Exact vendor selector and config item name] (EXAMPLE) | All managed devices (EXAMPLE) | [Effective from / to if applicable] (EXAMPLE) | [EXAMPLE] | [Change ticket ref] (EXAMPLE) | [Authoriser per [Change Control Procedure](change-control-procedure.md)] (EXAMPLE) | [Named feed or catalogue authority] (EXAMPLE) | [Approved control frequency / next review due] (EXAMPLE) | [Policy decision reference or blank] (EXAMPLE) | [Config export ref and date] (EXAMPLE) | [Verifier identity, method, date] (EXAMPLE) | [EXAMPLE — record actual status] |
| [EXAMPLE] R-002 | Category block — illustrative | [Vendor category name, e.g. vendor-label:known-malware] (EXAMPLE) | Illustrative category block — approved policy basis placeholder (EXAMPLE) | URL/category block (EXAMPLE — URL layer only; separate row required for any DNS component) | [Exact vendor selector and config item name] (EXAMPLE) | All managed devices (EXAMPLE) | [Effective from / to if applicable] (EXAMPLE) | [EXAMPLE] | [Change ticket ref] (EXAMPLE) | [Authoriser per [Change Control Procedure](change-control-procedure.md)] (EXAMPLE) | [Named catalogue authority] (EXAMPLE) | [Approved control frequency / next review due] (EXAMPLE) | [Policy decision reference or blank] (EXAMPLE) | [Config export ref and date] (EXAMPLE) | [Verifier identity, method, date] (EXAMPLE) | [EXAMPLE — record actual status] |

> **Category-block policy note.** Do not add a category block (e.g. Adult Content, Gambling, Social Media) to this register unless the [IT Security Policy](it-security-policy.md) or an approved topic-specific policy provides an explicit basis for that restriction. If the basis exists, record the policy reference in the Block Reason column. Blocks without an approved policy basis shall not be added.

### Required Gates Before Adding or Removing an Entry

| Gate | Condition | Authority and Evidence Required |
|---|---|---|
| Addition — threat-feed | IOC confirmed in approved threat feed; SOC Lead validates intel | Feed name, IOC reference, SOC Lead validation record, change ticket per [Change Control Procedure](change-control-procedure.md), implementation timestamp, verification evidence |
| Addition — category block | Approved policy basis exists; CISO approves category-level decision | Policy name and clause; CISO written authorisation; change ticket per [Change Control Procedure](change-control-procedure.md); implementation and verification evidence |
| Addition — specific URL (non-threat-feed) | Business risk assessed; change authorised per [Change Control Procedure](change-control-procedure.md) | Risk classification; authoriser per [Change Control Procedure](change-control-procedure.md); change ticket reference; implementation and verification evidence |
| Removal — threat-feed expiry or withdrawal | IOC expired or withdrawn by feed provider; entry status set to Expired until actual removal is confirmed | Feed withdrawal record or expiry date; change ticket per [Change Control Procedure](change-control-procedure.md); actual removal confirmed with config export and independent verification before status set to Removed |
| Removal — verified false positive or corrected indicator | Confirmed through [Change Control Procedure](change-control-procedure.md); removal of a policy protection requires residual risk acceptance at the appropriate level per [Risk Acceptance Criteria](risk-acceptance-criteria.md); System Owner names independent verifier before closure | False-positive assessment; authorisation per [Change Control Procedure](change-control-procedure.md); implementation evidence; independent verification evidence; risk acceptance record where applicable |
| Removal — category block | Approved policy change removes the restriction, or a scoped exception has valid residual risk acceptance per [Risk Acceptance Criteria](risk-acceptance-criteria.md) | Approved policy change reference or scoped acceptance with required signers, expiry, and limitations; separate change authorisation per [Change Control Procedure](change-control-procedure.md); implementation and independent verification evidence |
| Removal verification | Entry confirmed absent in filtering tool by a verifier independent of the implementer per [Change Control Procedure](change-control-procedure.md) | Config export or screenshot with date; verifier identity; reason and authorisation recorded; status set to Removed only after this step |

### Exception Request Process

1. The requester submits a Web Filtering Exception Request to `[contact removed]`, providing: the domain or category, business purpose, user or device scope, and requested duration.
2. The requester's line manager counter-signs the request.
3. The IT Operations Manager classifies the risk using [Risk Assessment Criteria](risk-assessment-criteria.md) (Likelihood × Impact, 1–5 each).
4. Acceptance authority and maximum period follow [Risk Acceptance Criteria](risk-acceptance-criteria.md) exactly, including required signers, maximum periods, minimum review frequencies, consultation and notification duties, and the rule that Critical risk is normally not accepted. Operational change approval and residual risk acceptance are separate decisions; the change authoriser under [Change Control Procedure](change-control-procedure.md) shall not self-approve the associated risk acceptance. The System Owner names an independent verifier per [Change Control Procedure](change-control-procedure.md) before closure of any change.
5. The ISMS Manager records accepted exceptions in the Exemptions sub-register and sets the expiry date to the approved maximum or earlier.
6. No exception is granted for categories or domains where the approved policy decision prohibits exemption. Record the policy decision reference or leave the Exemption Permitted field blank where no decision has been made.
7. Blanket disablement of filtering for a device or user population is never an acceptable exception (see [Web Filtering Control](web-filtering-control.md)).

#### Exemptions Sub-Register

| Exemption ID | Granted To (role or named individual) | Domain / Category | Business Purpose | Risk Score and Level | Accepted By (per [Risk Acceptance Criteria](risk-acceptance-criteria.md)) | Grant Date | Expiry Date | Removal Verified (date and verifier) | Status |
|---|---|---|---|---|---|---|---|---|---|
| [EXAMPLE — illustrative only; not an assessed risk or current operational fact] EX-001 | Security Analyst role (EXAMPLE) | `research-tool.reserved.example` (IETF reserved .example TLD — not a real domain) (EXAMPLE) | Vulnerability research — illustrative purpose (EXAMPLE) | [EXAMPLE — complete a real assessment on instantiation; illustrative: L2 × I3 = 6, Medium] | Risk Owner and Business Function Head (EXAMPLE — required signers for Medium per [Risk Acceptance Criteria](risk-acceptance-criteria.md); assessment reference placeholder) | [EXAMPLE] | [EXAMPLE — per [Risk Acceptance Criteria](risk-acceptance-criteria.md) maximum for assessed risk level] | [EXAMPLE] | Active / Expired / Removed |

**Expiry and removal procedure:**

1. The IT Operations Manager is accountable for scheduling exemption review before each expiry date. Review must be completed before the expiry date; no silent extension is permitted.
2. If the business purpose no longer applies or renewal is not sought, the exemption is removed from the filtering tool before the expiry date.
3. The System Owner names a verifier independent of the implementer. The verifier records the config extract or screenshot, verification date and time, method, and identity.
4. If renewal is sought, the requester submits a new request. The previous decision does not carry over. A new risk assessment and acceptance decision are required.
5. Expired exemptions are recorded as Expired in the Status column. An entry is marked Removed only after actual removal from the filtering tool has been confirmed by a verifier independent of the implementer, with a config export or screenshot and the verifier identity and date recorded. If removal fails, the entry remains Expired with an immediate escalation record, a containment action, an action owner, and a due date; no automatic extension is permitted.

### Evidence Tables

#### Register Completeness Evidence

| Check | Frequency | Evidence Item | Last Checked | Checked By |
|---|---|---|---|---|
| All active blocks reconciled against filtering tool configuration | Per approved control frequency — record next due date on instantiation | Config export reconciliation record | | |
| Threat-feed entries reviewed before expiry | Per approved control frequency — record next due date on instantiation | Review log with feed reference | | |
| Category blocks reviewed at the documented frequency | Per approved control frequency — record next due date | Review sign-off | | |
| New entries reviewed before review or expiry date | Per entry review or expiry date | Entry review record | | |
| Exemptions reviewed before expiry | Per exemption expiry — review before expiry date; no silent extension | Exemption review log | | |
| Expired exemptions removed and removal independently verified | On expiry | Removal verification record with verifier identity and config export | | |
| Roaming / off-network enforcement confirmed active | Per approved control frequency — record next due date on instantiation | Enforcement coverage evidence reconciled to device inventory | | |

#### Correction History

The IT Operations Manager, as Record Owner, authorises each evidence correction before the record is updated. Prior values are preserved. This table is subject to the approved retention schedule and erasure requirements in [Documents and Records Policy](documents-and-records-policy.md) and [Privacy Policy](privacy-policy.md); it is not indefinitely append-only personal data. Legal holds suspend disposal. Access is restricted to personnel with an assigned duty that requires it.

| Date and Time | Entry Affected | Prior Value | Corrected Value | Reason | Corrected By | Approved By (named role and name) |
|---|---|---|---|---|---|---|
| | | | | | | |

### Retention and Protection

This register and all exemption records shall be retained per the approved schedule in [Documents and Records Policy](documents-and-records-policy.md). For each record class, the Record Owner records the approved schedule ID, purpose, jurisdiction, start trigger, approved period or deletion date, approval reference, and disposal evidence. No fixed retention period is imposed by this template. Legal hold, investigation, or regulatory request suspends routine disposal until Legal Counsel confirms the affected hold release in writing.

Disposal requires IT Operations Manager authorisation and shall be recorded. Disposal method shall match the record's classification.

**Disposal evidence:** Record the date, authoriser, method, and confirmation that no legal hold was active at the time of disposal.

Access is restricted to IT Operations, the SOC Lead, the ISMS Manager, and the CISO within assigned systems and cases. A listed role does not receive access to all entries.

### Review Interval and Triggered Updates

- **Annual review:** The IT Operations Manager reviews this register in full at least once per year, before the management review cycle.
- **Triggered updates:** Record each block addition, removal, exemption grant, exemption removal, or verification event with its actual timestamp and evidence when it occurs.
- **Triggered full review:** Reassess the full register after any material change to the filtering vendor, enforcement mechanism, ISMS scope, or [IT Security Policy](it-security-policy.md).

### Exceptions

Document omissions, overdue updates, unavailable evidence, and other deviations below. Assign an owner and target closure date. Escalate material exceptions to the Record Owner and ISMS Manager.

| Exception ID | Description | Owner | Target Date | Status |
|---|---|---|---|---|
| | | | | |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
