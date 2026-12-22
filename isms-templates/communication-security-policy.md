# Communication Security Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-57EA4100

This policy sets how the organization protects information when it is transferred inside the organization and to external parties.

## Framework mapping

- ISO 27002: 5.14
- NIS2: Article 21(2)(h), Article 21(2)(j)
- PCI DSS: 4.1, 4.2
- SOC 2: CC2.3, CC6.7

## Template

### Introduction

This policy sets how the organization protects information when it is transferred inside the organization and to external parties. It covers electronic transfer, the transfer of physical storage media, and verbal communication. [Information Classification and Labelling Control](information-classification-and-labelling-control.md) sets the classification of the information. This policy sets the protection that each transfer needs for that classification.

### Objective

The objective of this policy is to keep the confidentiality and integrity of information during transfer at the level that its classification requires.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Information Transfer Security Control](information-transfer-security-control.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all transfers of information of the organization, internal and external. Examples are email, file transfer, APIs, messaging, voice and video calls, physical storage media, and conversations. It applies to all personnel, contractors, and external parties that send or receive information of the organization.

### Policy Requirements

#### Transfer Rules by Classification

1. Before a transfer, the sender shall identify the classification of the information, as given in [Information Classification and Labelling Control](information-classification-and-labelling-control.md).
2. The sender shall use only a transfer method that is approved for that classification. The Control Owner of [Information Transfer Security Control](information-transfer-security-control.md) keeps the list of approved transfer methods for each classification.
3. The sender shall confirm the identity of the recipient before a transfer of Confidential or Restricted information.
4. Information above Public shall not be sent through a channel that is not approved for its classification. Examples are personal email, personal messaging accounts, and public file-sharing services.

#### Encryption in Transit

1. Information above Public shall be encrypted in transit with the methods in [Cryptography Management and Key Control](cryptography-management-and-key-control.md).
2. Primary account numbers (PAN) shall be protected with strong cryptography when they are sent over open, public networks. PAN shall not be sent through end-user messaging, such as email or chat, unless strong cryptography protects it.
3. Passwords and keys that protect a transfer shall be sent through a different channel than the protected information. Authentication information shall meet the requirements of [Access Management Policy](access-management-policy.md).

#### Secure Communication Services

1. Voice, video, and text communication about Confidential or Restricted information shall use approved services that encrypt in transit and authenticate the participants.
2. The organization shall keep a secured emergency communication channel that works when the main systems are not available. [Warning and Communication Procedures](warning-and-communication-procedures.md) gives the detail.

#### Physical Media and Verbal Communication

1. Physical storage media in transit shall be protected as given in [Storage Media Lifecycle Management](storage-media-lifecycle-management.md). Media with Confidential or Restricted information shall be encrypted, carried by hand or by a trusted courier, and tracked.
2. Personnel shall not discuss Confidential or Restricted information where unauthorised persons can hear it. They shall not leave such information in voice messages.

#### Mobile and Personal Devices

1. Mobile devices that transfer information of the organization shall enforce encryption and access protection, as given in [Endpoint Device Security Control](endpoint-device-security-control.md).
2. Personal devices shall not be used to transfer information of the organization unless the Chief Information Security Officer (CISO) authorised this use.

#### Transfer Agreements with External Parties

1. Each recurring transfer to an external party shall be covered by a current agreement or contractual clause. The agreement states the protection, the handling, and the acceptable use of the information, and the notification of incidents.
2. The agreement shall be recorded in the [Register of Agreements with External Parties](register-of-agreements-with-external-parties.md).
3. A transfer of personal data shall also meet the requirements of the [Privacy Policy](privacy-policy.md), including the rules for international transfers.

#### Detection and Reporting

1. Transfers of Confidential and Restricted information shall be traceable through logs or transfer records.
2. Transfers that break this policy shall be detected as given in [Data Leakage Prevention](data-leakage-prevention.md).
3. Personnel shall report a transfer to the wrong recipient, or a transfer through a channel that is not approved, as a security event. [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md) gives the steps, and the [Incident Management Policy](incident-management-policy.md) applies.

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An exception shall not permit an unencrypted transfer of Confidential or Restricted information over a network that the organization does not control. It shall not permit a transfer to a recipient that is not authenticated.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a material change to the transfer channels or the classification rules. The CISO approves it.

The implementing control [Information Transfer Security Control](information-transfer-security-control.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
