# Asset Management Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-3E3CA5B9

This policy sets how the organization identifies, owns, uses, protects, returns, and disposes of information and other associated assets.

## Framework mapping

- ISO 27002: 5.9, 5.10, 5.11, 8.3
- NIS2: Article 21(2)(i), Article 21(3)
- SOC 2: CC2.1, CC3.2, CC6.1, C1.1

## Template

### Introduction

This policy sets how the organization identifies, owns, uses, protects, returns, and disposes of information and other associated assets.

### Objective

The objective of this policy is to set consistent, risk-based, and accountable requirements for asset management across the organization.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Asset Inventory Management](asset-inventory-management.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all information and other associated assets of the organization, physical and digital. Examples are hardware, software and licences, information, and services. It applies to all personnel, contractors, and third parties that use these assets.

### Policy Requirements

#### Inventory of Assets

1. The IT Asset Manager shall keep an inventory of information and other associated assets. Each asset shall have a unique identifier.
2. The inventory shall record for each asset its owner, its classification, its location, and its status.
3. The inventory shall be accurate and up to date. Each acquisition, transfer, change, and disposal shall be recorded.
4. Software licences shall be recorded in the inventory and kept valid.
5. [Asset Inventory Management](asset-inventory-management.md) gives the control detail.

#### Ownership of Assets

1. Each asset shall have an Asset Owner. The Asset Owner is accountable for the protection of the asset during its life cycle.
2. The Asset Owner shall make sure that the asset is classified and protected, and that access to it is restricted as given in [Access Management Policy](access-management-policy.md).
3. The Asset Owner shall review the inventory entries for the asset at least annually.
4. Assets of the organization are its property. Personnel shall not sell, transfer, or lend them without authorisation.

#### Acceptable Use

1. Personnel shall use information and other associated assets only for authorised business purposes and as given in [IT Security Policy](it-security-policy.md).
2. Use for illegal purposes, for personal gain, or in a way that can harm the organization is prohibited.
3. Personnel shall report the damage, loss, or theft of an asset to the IT service desk without delay.
4. Personnel shall install software only as given in [Software Installation Procedure](software-installation-procedure.md).
5. The organization can monitor the use of its assets, within the limits of applicable law. [Information and Asset Use Control](information-and-asset-use-control.md) gives the control detail.

#### Handling, Storage, and Marking

1. Information shall be handled and labelled as given in [Information Classification and Labelling Control](information-classification-and-labelling-control.md).
2. Storage media that hold sensitive information shall be marked and handled only by authorised personnel.
3. Assets shall be stored as the manufacturer and the baselines in [Hardening Policy](hardening-policy.md) specify.
4. Information shall be backed up as given in [Backup Policy](backup-policy.md).

#### Return of Assets

1. Personnel and external parties shall return all assets of the organization when their employment, contract, or agreement ends, or when they no longer need the asset.
2. The Line Manager shall confirm the return. The IT Asset Manager shall record it in [Return of Assets Records](return-of-assets-records.md).
3. Information of the organization on personal devices shall be returned or deleted at the end of the relationship.

#### Disposal and Deletion

1. The Asset Owner shall approve the disposal of an asset.
2. Information shall be securely deleted before disposal or reuse, as given in the [Information Deletion Procedure](information-deletion-procedure.md).
3. The IT Asset Manager shall record each disposal in the inventory.

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. A breach of this policy can lead to disciplinary action.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The Chief Information Security Officer (CISO) approves it.

The implementing control [Asset Inventory Management](asset-inventory-management.md) measures the effectiveness of this policy in its Monitoring Specification. Internal audits check the accuracy of the inventory.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
