# Information from Special Interest Groups

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-A4E481E2

This record documents the organization's memberships in information security special interest groups, forums, and intelligence-sharing communities, and tracks the intelligence received, actions taken, and membership value.

## Framework mapping

- ISO 27002: 5.5, 5.6, 5.7
- NIS2: Article 21(2)(a)
- NIST CSF: ID.RA-02
- SOC 2: CC2.3, CC3.2

## Template

### Purpose

This record documents the organization's memberships in information security special interest groups, forums, and intelligence-sharing communities, and tracks the intelligence received, actions taken, and membership value. It supports [Engagement with Special Interest Groups](engagement-with-special-interest-groups.md).

### Scope

All memberships and forum participations used by the organization or its staff in an official ISMS capacity. Updated within 30 days of any change and reviewed annually.

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain this register | ISMS Manager | Chief Information Security Officer (CISO) | SOC Lead | IT Director |
| Approve new memberships; exits determined by membership value review outcome per [Engagement with Special Interest Groups](engagement-with-special-interest-groups.md) | ISMS Manager | CISO | Legal Counsel | Top Management |
| Route intelligence to risk and vulnerability processes | SOC Lead; ISMS Manager | CISO | Risk Owners | Top Management |
| Annual value assessment | ISMS Manager | CISO | Business Function Heads | Top Management |

Record Owner: ISMS Manager. Approver: CISO.

### Membership Register

> **[EXAMPLE]** All rows below are illustrative. No real organisation membership is asserted. Insert actual memberships on instantiation.

| ID | Organisation | Membership type | Representative | Topics covered | Source confidence | Renewal date | Value | Status |
|---|---|---|---|---|---|---|---|---|
| [EXAMPLE] SIG-001 | [Fictional national CERT] | Free subscriber — public bulletins | ISMS Manager | Vulnerability disclosures, sector alerts, coordinated disclosure | Published government source; high reliability for disclosed CVEs; attribution claims require corroboration before acting | Ongoing | High | Active |
| [EXAMPLE] SIG-002 | [Fictional sector ISAC] | Paid member — anonymised peer sharing | CISO | Sector-specific threats, fraud trends, anonymised incident data | Peer-reported; confidence varies by contributor and corroboration level | 2027-03-31 | High | Active |
| [EXAMPLE] SIG-003 | [Fictional professional association] | Corporate member | CISO | Governance, risk management, audit, professional development | Standards body; authoritative for published frameworks and guidance | 2027-06-30 | Medium | Active |
| [EXAMPLE] SIG-004 | [Fictional open security community] | Community member — free | IT Manager | Web and application vulnerabilities, testing guides, secure development | Community-maintained; cross-check against authoritative advisories before acting | Ongoing | Medium | Active |

### TLP 2.0 Handling Rules

TLP 2.0 is defined by FIRST at https://www.first.org/tlp/. TLP is a disclosure-scope label applied by the originator. It is **separate** from the organization's information classification (Public / Internal / Confidential / Restricted). There is no fixed mapping between TLP labels and the organization classification levels; apply both to each item independently as warranted.

| TLP label | Permitted recipients | Key handling rule |
|---|---|---|
| TLP:CLEAR | No restriction on disclosure | Subject to copyright and source attribution restrictions stated by the originator |
| TLP:GREEN | Any participant in the relevant security community | Do not release beyond the community. Do not post publicly. |
| TLP:AMBER | The organization personnel with a need to know, and the organization's clients where they need the information to protect themselves | Do not share with other organisations without explicit originator permission |
| TLP:AMBER+STRICT | The organization personnel with a need to know only — not clients or any external party | Do not share outside the organization; within the organization, restrict to identified need-to-know personnel only; distinct from TLP:RED, which is limited to named individual recipients even within the organization |
| TLP:RED | Named individual recipients only | Do not share beyond named recipients, including within the organization, without the sender's explicit authorisation |

When a TLP label is absent or unclear, do not assign or infer a TLP label; record the source restriction as unknown, apply the most restrictive handling warranted, restrict sharing to known named recipients only, and seek clarification from the originator before any redistribution.

### Intelligence Log

Route actionable intelligence immediately; do not defer to a routine review cycle. Source intelligence is not verified fact; record confidence basis and corroboration status before acting.

| Log ID | Membership ID | Date received | TLP label | Source confidence | Content summary | Relevant to the organization? | Action taken | Action owner | Action due / expiry | Evidence reference |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |

Notify the SOC Lead or ISMS Manager immediately when received intelligence indicates active exploitation of an in-scope system or requires urgent control action.

### Action Log

| Action ID | Log ID | Action type | Description | Owner | Due date | Status | Closed date | Evidence |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Annual Value Assessment

| Period | Membership ID | Value achieved | Recommendation | Approved by | Date |
|---|---|---|---|---|---|
| | | | | | |

Memberships with no demonstrated value over a review cycle shall be discontinued or specifically justified in writing.

### Completion Instructions

- Record source confidence separately from TLP label; they are independent attributes.
- Do not treat source intelligence as verified fact. Note corroboration basis before routing to risk or vulnerability processes.
- Actionable vulnerability advisories and active-threat intelligence require immediate routing; do not wait for a scheduled review.
- Handle each item according to its TLP label and any additional originator or contractual restrictions. TLP:AMBER permits sharing with the organization's clients where they need the information to protect themselves — record the authorisation basis when relying on this permission. TLP:AMBER+STRICT and TLP:RED items require explicit originator authorisation for any external disclosure.
- Brief all nominated representatives on TLP 2.0 obligations before participation.
- Mark actions closed only when verified evidence of completion exists; record expired items without confirmed outcome separately.
- New memberships require CISO approval before joining. Exits are determined through the membership value review and coverage process defined in [Engagement with Special Interest Groups](engagement-with-special-interest-groups.md); record the review outcome and authorised membership decision evidence in the Annual Value Assessment. Register within 30 days of any membership change.

### Retention, Protection, and Holds

| Artefact | Retention basis | Minimum period | Legal hold |
|---|---|---|---|
| This register and superseded versions | ISMS documented information; ISO 27001 7.5 | Per the approved purpose-based schedule in [Documents and Records Policy](documents-and-records-policy.md); holds suspend disposal | Hold on audit or dispute |
| Intelligence log and action records | Security operational evidence; control traceability | Per [Documents and Records Policy](documents-and-records-policy.md) purpose-based schedule | Hold on incident investigation or legal proceeding |
| TLP:AMBER and above items | Originating community rules; operational security | Per originator requirements; review before deletion | Hold if subject to an active authority or legal enquiry |
| Value assessment records | ISMS management review evidence | Per [Documents and Records Policy](documents-and-records-policy.md) | Hold on audit |

Access to this register and intelligence log is restricted to ISMS Manager, CISO, SOC Lead, and nominated representatives. TLP:AMBER+STRICT material is restricted to the organization personnel with an identified need to know only; TLP:RED material is restricted to named individual recipients only and may not be shared with any wider group, including within the organization, without the sender's explicit authorisation. Each item in the intelligence log shall have its TLP handling and, independently, its applicable the organization classification (Public, Internal, Confidential, or Restricted) recorded. Items without a TLP label shall have source restrictions recorded as unknown per the TLP 2.0 Handling Rules above and shall have their the organization classification applied independently; no TLP label shall be invented or inferred.

### Corrections History

| Correction ID | Date | Field corrected | Prior value | Corrected value | Corrected by | Approved by |
|---|---|---|---|---|---|---|
| | | | | | | |

### Exceptions

Breaches of TLP handling rules, unapproved memberships, and overdue assessments are exceptions. Document each with owner and target date. Escalate to ISMS Manager and CISO.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
