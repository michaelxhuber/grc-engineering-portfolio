# Information Handling Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-FB78C773

This procedure implements ISO/IEC 27002 5.10 (acceptable use of information) and 7.10 (storage media) for the organization.

## Framework mapping

- ISO 27002: 5.10, 7.10, 5.12, 5.13, 8.24, 7.7, 5.14
- NIS2: Article 21(2)(h)
- CIS Controls v8: 3.10, 3.11
- NIST CSF: PR.DS-01, PR.DS-02
- SOC 2: CC6.7, C1.1

## Template

### Purpose

This procedure implements ISO/IEC 27002 5.10 (acceptable use of information) and 7.10 (storage media) for the organization. It sets the minimum handling rules for each classification level: storage, encryption, access, transfer, printing, clear desk, and disposal. The classification levels and labels are defined in the [Information Labelling Procedure](information-labelling-procedure.md). [Information Classification and Labelling Control](information-classification-and-labelling-control.md) gives the control detail.

### Objective

- Handle 100% of information by the rules for its classification level.
- Keep at least 95% of the workplaces in each quarterly clean desk check without a finding.
- Find no Confidential or Restricted information unprotected in the clean desk checks.

**Measure of achievement.** This procedure meets its objective in a period when these three conditions are true:

- At least 95% of the workplaces in the clean desk checks of the period have no finding.
- No Confidential or Restricted information is found unprotected.
- 100% of handling exceptions in the period have an approved acceptance and an expiry date.

The ISMS Manager records each shortfall as a deviation. The ISMS Manager raises a recurring shortfall as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure applies to all personnel, contractors, and external parties who access, process, store, or transfer information of the organization. It covers digital and physical information at all sites and at remote workplaces.

### Roles & Responsibilities

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Classify information and confirm its level | Asset Owner | Asset Owner | ISMS Manager | Users of the information |
| Handle information by its level | All staff | Line Manager | ISMS Manager | None |
| Provide encrypted storage and transfer methods | IT Operations Manager | IT Manager | ISMS Manager | All staff |
| Provide secure printers, lockable storage, and shredding bins | Facilities Manager | COO | ISMS Manager; IT Operations Manager | All staff |
| Carry out the clean desk and clear screen checks | ISMS Manager | Chief Information Security Officer (CISO) | Facilities Manager | Line Manager; HR Manager |
| Train personnel on handling | ISMS Manager | CISO | HR Manager | Line Manager |
| Prepare a handling exception | ISMS Manager | Signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level | Asset Owner | CISO |

[Roles and Responsibilities](roles-and-responsibilities.md) defines each role. The ISMS Manager is the Process Owner and the Document Owner of this procedure.

### Prerequisites & Inputs

- The classification levels and labels in the [Information Labelling Procedure](information-labelling-procedure.md).
- The approved encryption methods in [Cryptography Management and Key Control](cryptography-management-and-key-control.md).
- The approved transfer methods for each classification under the [Communication Security Policy](communication-security-policy.md).
- The clear desk and clear screen rules in the [IT Security Policy](it-security-policy.md).

### Procedure

#### Handling Rules by Classification

The table gives the minimum rules for each level. The Asset Owner can require stronger rules where the risk justifies them.

| Level | Storage | Encryption | Access | Transfer | Printing | Disposal |
|---|---|---|---|---|---|---|
| Public | Any approved system | Not required | No restriction | Any channel | No restriction | Normal waste |
| Internal | Systems of the organization or approved cloud services. Not on personal devices without approval. | Full-disk encryption on endpoint devices | By role. No external sharing without the approval of the Asset Owner. | Encrypted channel. No public file-sharing services. | Collect promptly | Cross-cut shredder or locked shredding bin |
| Confidential | Access-controlled systems with encrypted storage. Approved cloud services with encryption. Not on unencrypted removable media. | Encrypted at rest and in transit with the methods in [Cryptography Management and Key Control](cryptography-management-and-key-control.md) | Need-to-know. Access is logged. | Approved encrypted transfer method for Confidential information. The sender confirms the identity of the recipient. | Secure print release only. Collect at once. | Locked shredding bin. Certified destruction to at least DIN 66399 P-4. |
| Restricted | Encrypted storage with role-based access and full access logging. Paper and media in locked, access-controlled areas. Cloud only with CISO approval and keys that the organization manages. | Encrypted at rest. End-to-end encryption in transit. Keys that the organization manages. | Named persons only. Each access is logged and reviewed. | Approved end-to-end encrypted transfer method only. The sender confirms the identity and the authorisation of the recipient before the transfer. Each transfer is logged. | Secure printer only. Each copy is numbered and accounted for. Two persons hand over physical copies. | Certified destruction to at least DIN 66399 P-5, with a certificate |

Storage media and equipment are disposed of as given in the [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md) and the [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md) procedure. Information on systems that stay in service is deleted as given in the [Information Deletion Procedure](information-deletion-procedure.md).

#### Phase 1: Confirm the Classification

1.1 Before personnel process, store, or transfer information, they confirm its classification level from its label.

1.2 Information without a label is handled as Confidential until the Asset Owner classifies it. Information that can be Restricted is handled as Restricted until the Asset Owner decides.

1.3 Information from external parties, for example customers, suppliers, or authorities, gets a level from its content and from the applicable agreement.

1.4 Copies, extracts, and presentations keep the level of their source. They get a higher level if they contain more sensitive information.

#### Phase 2: Store and Encrypt

2.1 Personnel store information only in the locations that the table permits for its level.

2.2 Information above Public on endpoint devices and removable media shall be encrypted with the methods in [Cryptography Management and Key Control](cryptography-management-and-key-control.md).

2.3 Removable media with Confidential or Restricted information are labelled as given in the [Information Labelling Procedure](information-labelling-procedure.md). They are kept locked away when they are not in use. Their use, transport, and storage follow [Storage Media Lifecycle Management](storage-media-lifecycle-management.md).

#### Phase 3: Transfer

3.1 Before a transfer, the sender identifies the classification of the information and uses only a transfer method that is approved for that level, as the [Communication Security Policy](communication-security-policy.md) requires.

3.2 Information above Public shall be encrypted in transit.

3.3 Passwords and keys that protect a transfer go through a different channel than the information.

3.4 Physical media with Confidential or Restricted information are carried by hand or by a trusted courier, and they are tracked.

#### Phase 4: Print

4.1 Confidential and Restricted information is printed only on approved printers with secure print release.

4.2 Personnel collect printouts at once. Unattended printouts with Confidential or Restricted information are not permitted.

4.3 Printouts that are no longer needed are disposed of as the table requires for their level. Confidential and Restricted printouts shall not go into normal waste.

#### Phase 5: Clear Desk and Clear Screen

5.1 Paper and storage media with Confidential or Restricted information shall be locked away when they are not in use. They shall always be locked away when the workplace is left, as the [IT Security Policy](it-security-policy.md) requires.

5.2 Paper with Internal information is locked away at the end of the working day.

5.3 Endpoint devices lock automatically after no more than 10 minutes of inactivity. Personnel lock the screen each time they leave the device.

5.4 Passwords and other authentication information shall not be visible at the workplace, for example on notes.

5.5 Confidential or Restricted information on whiteboards and screens is removed when it is no longer needed.

5.6 The same rules apply at remote workplaces, as given in the [IT Security Policy](it-security-policy.md).

#### Phase 6: Check and Train

6.1 The ISMS Manager checks a sample of workplaces, printers, meeting rooms, and whiteboards at least each quarter, as given in [Clear Desk and Screen Compliance Check](clear-desk-and-screen-compliance-check.md). The checks include unannounced checks and checks after working hours.

6.2 The ISMS Manager records each finding with the location, the finding type, the classification of the information, and the team. The ISMS Manager reports each finding to the Line Manager. The ISMS Manager reports repeated findings for one person to the HR Manager.

6.3 Confidential or Restricted information that is found unprotected is an information security event. The ISMS Manager reports it as given in the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

6.4 The ISMS Manager includes the handling rules in the awareness training, as given in the [Awareness Management Policy](awareness-management-policy.md).

#### Exceptions and Escalation

A request to deviate from the storage or transfer rules, for example because of a technical constraint, goes to the ISMS Manager with a compensating control. Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.

The ISMS Manager escalates repeated findings in one department to the Line Manager and, if they continue, to the CISO.

#### Review

The ISMS Manager owns this procedure and reviews it at least annually. The ISMS Manager also reviews it after a change to the classification levels, the infrastructure, or an audit finding. The CISO approves it.

Each review uses the results of the clean desk checks and the Monitoring Specification of [Information Transfer Security Control](information-transfer-security-control.md).

Each review shall judge whether this procedure is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Clean desk and clear screen check results | ISMS repository, under [Clear Desk and Screen Compliance Check](clear-desk-and-screen-compliance-check.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Reports of unprotected information | [Information Security Incident Reports](information-security-incident-reports.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Training records | [Information Security Awareness, Training and Education Participation Records](information-security-awareness-training-and-education-participation-records.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Certificates of destruction for Restricted paper | ISMS repository | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions and their acceptance | Risk register and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
