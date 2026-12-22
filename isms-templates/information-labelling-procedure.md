# Information Labelling Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-C6866ECE

This procedure implements ISO/IEC 27002 5.12 (classification of information) and 5.13 (labelling of information) for the organization.

## Framework mapping

- ISO 27002: 5.13, 5.9, 5.10, 5.12
- GDPR: Article 25
- SOC 2: C1.1

## Template

### Purpose

This procedure implements ISO/IEC 27002 5.12 (classification of information) and 5.13 (labelling of information) for the organization. It defines the four classification levels of the organization and sets how personnel label information when they create, copy, send, or store it. The [Information Handling Procedure](information-handling-procedure.md) sets how personnel handle information at each level. [Information Classification and Labelling Control](information-classification-and-labelling-control.md) gives the control detail.

### Objective

- Label 100% of new documents, emails, and media with their classification level when they are created.
- Keep at least 95% of the items in each quarterly label sample correctly classified and labelled.
- Approve and record 100% of classification downgrades before the new label is applied.

**Measure of achievement.** This procedure meets its objective in a period when these three conditions are true:

- At least 95% of the items in the quarterly label sample are correctly classified and labelled.
- 100% of downgrades in the period have an approval record.
- No Confidential or Restricted item in the sample is without a label.

The ISMS Manager records each shortfall as a deviation. The ISMS Manager raises a recurring shortfall as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure applies to all information of the organization in all forms and environments: documents, emails, spreadsheets, presentations, databases, application screens, exports, removable media, and paper. It applies on premises, in the cloud, and at remote workplaces. It applies to all personnel, contractors, and third parties who create or handle information of the organization.

### Roles & Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Define and maintain the classification levels | ISMS Manager | Chief Information Security Officer (CISO) | Legal Counsel; Data Protection Officer (DPO); Compliance Officer | All staff |
| Classify information and approve downgrades | Asset Owner | Asset Owner | ISMS Manager | Users of the information |
| Apply labels to new information | Author (all staff) | Asset Owner | ISMS Manager | None |
| Configure labelling in email and other tools | IT Operations Manager | IT Manager | ISMS Manager | All staff |
| Record the classification of systems | System Owner | Asset Owner | ISMS Manager | IT Asset Manager |
| Check labels in the quarterly sample | ISMS Manager | CISO | Asset Owner | Line Manager of the author |
| Prepare a labelling exception | ISMS Manager | Signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level | Asset Owner | CISO |

[Roles and Responsibilities](roles-and-responsibilities.md) defines each role. The ISMS Manager is the Process Owner and the Document Owner of this procedure.

### Prerequisites & Inputs

- The asset records and their classification in [Information and Asset Inventory](information-and-asset-inventory.md).
- The approved labelling tool and its configuration.
- The handling rules in the [Information Handling Procedure](information-handling-procedure.md).
- The legal and contractual requirements in [Legal, Statutory and Regulatory Requirements](legal-statutory-and-regulatory-requirements.md).

### Procedure

#### Classification Levels

The organization uses four classification levels. Each item of information has exactly one level.

| Level | Criteria | Examples |
|---|---|---|
| **Public** | Approved for release to the public. Disclosure causes no harm. | Marketing material, published press releases |
| **Internal** | For personnel of the organization only. Disclosure causes limited harm. | Internal newsletters, general policies, organisation charts |
| **Confidential** | For a defined group with a business need. Disclosure causes significant harm to the organization, its customers, or data subjects. | Financial reports, contracts, HR records, customer data, personal data |
| **Restricted** | For named persons only. Disclosure causes severe harm, or breaks a legal or contractual duty with severe effects. | Cryptographic keys, authentication secrets, merger and acquisition data, special categories of personal data |

The Asset Owner classifies information when it is created or received. The classification considers the value of the information, its sensitivity, and the legal and contractual requirements.

#### Integrity and Availability Needs

The classification level states the need for confidentiality. The Asset Owner also records the integrity need and the availability need of each asset in [Information and Asset Inventory](information-and-asset-inventory.md), as the [Information Security Policy](information-security-policy.md) requires classification by criticality and by the impact of a compromise.

| Need | Normal | High |
|---|---|---|
| Integrity | An unauthorised or wrong change causes limited harm. | An unauthorised or wrong change causes significant harm, for example to financial records, contracts, or published information. |
| Availability | The asset supports no prioritized activity. | The asset supports a prioritized activity in the [Business Impact Analysis (BIA)](business-impact-analysis-bia.md). |

A High integrity or availability need requires protection that the classification level alone does not set, for example integrity checks, change control, backup, or redundancy. Public information can have a High integrity need. The labels on information show only the classification level.

#### Phase 1: Electronic Documents and Files

1.1 Each document shall show its classification level in the header or the footer of each page, for example `CLASSIFICATION: CONFIDENTIAL`.

1.2 The author selects the sensitivity label in the approved labelling tool before the author saves or shares the document. The tool stores the label in the metadata.

1.3 Where a storage location cannot keep metadata labels, the file name starts with the level, for example `[CONFIDENTIAL] Q3 Budget.xlsx`.

1.4 Presentations show the level on the title slide and in the footer of each slide.

#### Phase 2: Email

2.1 The sender selects a classification label in the email client before sending. The tool marks the subject line and the body header, for example `[RESTRICTED]`.

2.2 An email has at least the highest classification of its attachments.

2.3 Before an external email with Confidential or Restricted information, the sender confirms the identity of the recipient, as the [Communication Security Policy](communication-security-policy.md) requires. Restricted information goes to an external recipient only with the approval of the Asset Owner.

#### Phase 3: Systems and Applications

3.1 Applications that show Confidential or Restricted information display a persistent classification banner.

3.2 The System Owner records the highest classification of the information in each system in [Information and Asset Inventory](information-and-asset-inventory.md).

3.3 Exports and interface responses with Confidential or Restricted information carry the level in their metadata or in a covering note.

#### Phase 4: Physical Media and Paper

4.1 Paper documents show the level on each page, as a stamp, a print mark, or a watermark.

4.2 Removable media, for example USB drives, external disks, and backup tapes, carry a label on the casing with the level and the asset ID.

4.3 Storage and handling of labelled paper and media follow the [Information Handling Procedure](information-handling-procedure.md).

#### Phase 5: Inherited Classification and Changes

5.1 A container, for example a folder, an archive, or an email thread, has the highest classification of the items in it.

5.2 A document that combines information from several sources has the highest classification of these sources.

5.3 Only the Asset Owner can approve a downgrade. The approval is in writing and states the reason. The document management system records the approval before the new label is applied.

5.4 The Asset Owner raises the level at once when the sensitivity of the information increases.

#### Phase 6: Automated Labelling

6.1 The IT Operations Manager configures automatic classification rules in the labelling tool. The rules detect patterns such as payment card numbers, national identity numbers, and other personal data. The rules apply or recommend a label.

6.2 Tools and systems that process personal data shall apply the Confidential label by default. The Asset Owner can approve a lower level.

6.3 The author confirms each automatic label before the document is final.

6.4 The labelling tool keeps its activity logs for at least 12 months. The ISMS Manager reviews them each quarter for downgrades without approval and for removed labels.

#### Phase 7: Unlabelled Information

7.1 Information without a label is handled as Confidential until the Asset Owner classifies it.

7.2 Each Asset Owner reviews the unlabelled information in the Asset Owner's systems within 90 days after this procedure becomes effective. The Asset Owner records a plan for each remaining backlog.

7.3 Information that cannot be relabelled, for example a read-only archive, is recorded in [Information and Asset Inventory](information-and-asset-inventory.md) with its classification.

#### Phase 8: Quarterly Label Sample

8.1 Each quarter, the ISMS Manager checks a sample of documents, emails, systems, and media from different departments.

8.2 The ISMS Manager checks that each item has the correct level and a label, and that each downgrade has an approval record.

8.3 The ISMS Manager reports each wrong or missing label to the Asset Owner. The Asset Owner corrects it within 10 business days.

8.4 A Confidential or Restricted item that was shared without its label is an information security event. The ISMS Manager reports it as given in the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Exceptions and Escalation

A request to deviate from this procedure, for example a legacy system that cannot show labels, goes to the ISMS Manager. The request states the business reason, the risk, and the compensating controls. Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An exception lasts no longer than its acceptance period.

The ISMS Manager escalates repeated labelling failures in one department to the Line Manager and, if they continue, to the CISO.

#### Review

The ISMS Manager owns this procedure and reviews it at least annually. The ISMS Manager also reviews it after a change to the classification levels, the labelling tools, or the applicable law. The CISO approves it.

Each review uses the results of the quarterly label samples and the tests of [Information Classification and Labelling Control](information-classification-and-labelling-control.md).

Each review shall judge whether this procedure is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Classification of systems and archives | [Information and Asset Inventory](information-and-asset-inventory.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Downgrade approvals | Document management system | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Labelling tool activity logs | Labelling tool | At least 12 months |
| Quarterly label sample results | ISMS repository | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions and their acceptance | Risk register and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
