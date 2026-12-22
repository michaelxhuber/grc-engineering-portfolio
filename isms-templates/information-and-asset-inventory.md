# Information and Asset Inventory

- Type: record
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-AD286CA9

This record is the authoritative inventory of the organization's information and associated assets.

## Framework mapping

- ISO 27002: 5.9
- NIST RMF: Categorize
- PCI DSS: 12.5
- SOC 2: CC2.1, CC3.2, CC6.1

## Template

### Record Purpose

This record is the authoritative inventory of the organization's information and associated assets. The IT Asset Manager maintains it. Asset Owners review their asset entries at least annually.

Record Owner: IT Asset Manager. Approver: Chief Information Security Officer (CISO).

### Ownership and Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain inventory accuracy | IT Asset Manager | CISO | IT Operations Manager; Facilities Manager | Asset Owners |
| Classify and protect each asset | Asset Owner | Asset Owner | IT Asset Manager; ISMS Manager | CISO |
| Annual asset review | Asset Owner | CISO | IT Asset Manager | ISMS Manager |
| Approve disposal | Asset Owner | Asset Owner | IT Asset Manager; Legal Counsel (data assets) | ISMS Manager; CISO |

### Classification Scheme

#### Confidentiality Levels (per [Information Labelling Procedure](information-labelling-procedure.md))

| Level | Definition | Examples |
|---|---|---|
| Public | Approved for unrestricted external disclosure | Marketing materials; published policies |
| Internal | For the organization personnel; not for public release | Internal procedures; org charts; staff directories |
| Confidential | Sensitive business or personal data; restricted distribution | Customer contracts; financial reports; HR records |
| Restricted | Highest sensitivity; named individuals only | Cryptographic key material; CEO and CFO decisions; incident forensics |

#### Integrity and Availability Needs (independent of confidentiality)

| Dimension | Normal | High |
|---|---|---|
| Integrity need | Standard controls; errors detectable and recoverable within normal operations | Elevated controls as defined by approved [Business Impact Analysis (BIA)](business-impact-analysis-bia.md) and risk-assessed control selection; silent errors not tolerable |
| Availability need | Standard backup and recovery per approved [Business Impact Analysis (BIA)](business-impact-analysis-bia.md) recovery objectives; some downtime tolerable within agreed recovery objectives | Redundancy, failover, or recovery to approved [Business Impact Analysis (BIA)](business-impact-analysis-bia.md) objectives; business-critical or safety-relevant systems |

A High integrity or availability need requires additional controls beyond the confidentiality classification label alone.

### Asset Inventory

Retired and disposed assets remain in the inventory with lifecycle status updated. Lifecycle history is preserved for the applicable retention period or any legal hold. Authorised, documented disposal of a record entry after retention expiry is permitted; the disposal record itself is retained per the approved retention schedule.

The Accountable individual is the named person holding the Asset Owner role — not the technical Custodian. Use [Full name], [assigned role] format. Information and business-process assets are Primary; hardware, software, services, and cryptographic keys are Supporting in the primary/supporting asset model.

| Asset ID | Asset name | Asset type | Primary / Supporting | Category | Asset Owner | Accountable individual | Custodian | Conf. level | Integrity need | Availability need | Location | Key dependencies | Dependency direction | Licence / EOL / support | Lifecycle status | Retained until / disposal date | Acquisition / transfer / change date | Disposal record ref | Holds | Last reviewed | Next review due | Review evidence ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INF-001 [EXAMPLE] | Customer contract database [EXAMPLE] | Information | Primary | Information | [Role] [EXAMPLE] | [Full name], [Role] [EXAMPLE] | IT Operations Manager [EXAMPLE] | Confidential | High | High | [EXAMPLE] | CRM system; backup service [EXAMPLE] | Information depends on: CRM system; backup service [EXAMPLE] | N/A | Active | Per legal retention schedule [EXAMPLE] | [EXAMPLE] | — | None | [EXAMPLE] | [EXAMPLE] | [EXAMPLE] |
| INF-002 [EXAMPLE] | Employee personnel records [EXAMPLE] | Information | Primary | Information | HR Manager [EXAMPLE] | [Full name], HR Manager [EXAMPLE] | IT Operations Manager [EXAMPLE] | Restricted | High | Normal | HR system; offsite backup [EXAMPLE] | HR system; IdP [EXAMPLE] | Information depends on: HR system; IdP [EXAMPLE] | N/A | Active | Per employment law retention [EXAMPLE] | [EXAMPLE] | — | Legal hold if litigation [EXAMPLE] | [EXAMPLE] | [EXAMPLE] | [EXAMPLE] |
| HW-001 [EXAMPLE] | Application server cluster [EXAMPLE] | Hardware | Supporting | Technology | IT Director [EXAMPLE] | [Full name], IT Director [EXAMPLE] | IT Operations Manager [EXAMPLE] | Internal | High | High | Server room, Site A [EXAMPLE] | Power; network; cooling [EXAMPLE] | System depends on: power supply; network infrastructure; cooling [EXAMPLE] | EOL date: [date]; support contract: [ref] [EXAMPLE] | Active | [EXAMPLE] | [EXAMPLE] | — | None | [EXAMPLE] | [EXAMPLE] | [EXAMPLE] |
| SW-001 [EXAMPLE] | ERP system licence [EXAMPLE] | Software / licence | Supporting | Technology | IT Director [EXAMPLE] | [Full name], IT Director [EXAMPLE] | IT Operations Manager [EXAMPLE] | Internal | Normal | High | Cloud SaaS [EXAMPLE] | Internet connectivity; IdP [EXAMPLE] | System depends on: internet connectivity; IdP [EXAMPLE] | Licence expiry: [date]; vendor support: [date] [EXAMPLE] | Active | Licence expiry [EXAMPLE] | [EXAMPLE] | — | None | [EXAMPLE] | [EXAMPLE] | [EXAMPLE] |
| KEY-001 [EXAMPLE] | Backup encryption key [EXAMPLE] | Cryptographic key | Supporting | Security | CISO [EXAMPLE] | [Full name], CISO [EXAMPLE] | IT Operations Manager [EXAMPLE] | Restricted | High | High | HSM; off-site copy [EXAMPLE] | HSM; backup service [EXAMPLE] | Key depends on: HSM; backup service [EXAMPLE] | N/A | Active | Per [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md) [EXAMPLE] | [EXAMPLE] | — | Legal hold if incident [EXAMPLE] | [EXAMPLE] | [EXAMPLE] | [EXAMPLE] |
| SVC-001 [EXAMPLE] | Offsite backup service [EXAMPLE] | Service | Supporting | Technology | IT Director [EXAMPLE] | [Full name], IT Director [EXAMPLE] | IT Operations Manager [EXAMPLE] | Internal | High | High | Cloud provider region [EXAMPLE] | Internet; encryption keys [EXAMPLE] | Service depends on: internet connectivity; encryption keys [EXAMPLE] | Contract expiry: [date] [EXAMPLE] | Active | Per contract [EXAMPLE] | [EXAMPLE] | — | None | [EXAMPLE] | [EXAMPLE] | [EXAMPLE] |
| HW-002 [EXAMPLE] | Decommissioned file server [EXAMPLE] | Hardware | Supporting | Technology | IT Director [EXAMPLE] | [Full name], IT Director [EXAMPLE] | IT Operations Manager [EXAMPLE] | Internal | Normal | Normal | Secure disposal queue, Site A [EXAMPLE] | — | N/A | EOL — decommissioned [EXAMPLE] | Retired — awaiting disposal | [EXAMPLE] | [EXAMPLE] | [DIS record ref] [EXAMPLE] | None | [EXAMPLE] | [EXAMPLE] | [EXAMPLE] |

Asset types: Information, Hardware, Software / licence, Service, Facility, People (contractor / third-party), Cryptographic key.
Categories: Information, Technology, Facility, Service, People, Security.

### Cryptographic Keys and Data Holds

Where an asset is retired or disposed but retained data carries a legal hold, the associated cryptographic keys shall be preserved per [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md) until the hold expires. Record the hold and key reference in the Holds and Key dependencies columns above.

### Monitoring Specification

| Indicator | Threshold | Period | Evaluator |
|---|---|---|---|
| Assets without an Asset Owner | 0 | Quarterly | IT Asset Manager |
| Asset Owner annual review overdue | 0 | Quarterly | IT Asset Manager |
| Assets with no confidentiality classification | 0 | Quarterly | IT Asset Manager |
| Disposed assets with no disposal record | 0 | Quarterly | IT Asset Manager |
| Asset records disposed without authorisation or before retention expiry | 0 | Quarterly | IT Asset Manager |

### Record Administration

#### Review and Update

This record shall be reviewed at least annually. Asset Owners shall review their asset entries at least annually and record the review evidence reference and next review date. The record shall be updated immediately on any of the following events: asset acquired, transferred, changed, or decommissioned; classification changed; Asset Owner changed; legal hold applied or lifted; disposal authorised or completed.

#### Retention

| Purpose | Retention period | Basis |
|---|---|---|
| Active asset entries | While asset is active; per approved retention schedule — record expiry trigger on instantiation per [Documents and Records Policy](documents-and-records-policy.md) | Operational necessity |
| Retired and disposed asset entries | Per approved retention schedule; record period, start trigger, and approval basis on instantiation per [Documents and Records Policy](documents-and-records-policy.md) | Audit trail; legal limitation periods; incident investigation |
| Disposal records | Per approved retention schedule; record period, start trigger, and approval basis on instantiation per [Documents and Records Policy](documents-and-records-policy.md) | Legal and contractual accountability |
| Legal hold records | Duration of hold; post-hold period per approved retention schedule — record period and basis on instantiation per [Documents and Records Policy](documents-and-records-policy.md) | Legal proceedings |

Legal hold, investigation, litigation, or regulatory request suspends all routine disposal until the hold is lifted in writing.

On instantiation, the owner shall record the approved retention period, start trigger, and approval basis for each applicable row. Entries left with no approved period shall not be accepted on instantiation.

#### Access and Custody

Access is restricted to Asset Owners, the IT Asset Manager, and personnel with an audit or risk need. The IT Asset Manager is the evidence custodian. Entries shall not be silently overwritten. Corrections shall be traceable: record the original value, reason for change, and the identity and date of the person making the change.

#### Disposal

Disposal of a record entry after retention expiry requires IT Asset Manager authorisation and shall be recorded. Physical asset disposal shall use methods appropriate to the classification of the data the asset held. Records under active legal hold are not eligible for disposal regardless of retention period.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
