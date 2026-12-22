# Cryptographic Key Management Procedure

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-93CBD3DA

This procedure implements IT Security Policy for the organization.

## Framework mapping

- ISO 27002: 8.24, 5.17, 5.33, 8.5, 5.34
- NIS2: Article 21(2)(h)
- CIS Controls v8: 3.11
- NIST CSF: PR.DS-01, PR.DS-02
- SOC 2: CC6.1, CC6.7

## Template

### Purpose

This procedure implements [IT Security Policy](it-security-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Inventory 100% of production keys and certificates with owners, dependencies, and expiry or rotation dates.
- Verify 100% of key destruction actions independently before closure.
- Preserve decryption capability for 100% of lawfully retained encrypted information.
- Renew 100% of managed certificates before expiry.

The IT Operations Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers encryption at rest and in transit, TLS, SSH, signing, data and key encryption keys, certificates, escrow, and supplier key services.

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The IT Operations Manager is the Process Owner and the Document Owner of this procedure. The IT Director approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. The ISMS Manager names a verifier independent of the executor.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Maintain cryptography standard | ISMS Manager | CISO | System Owner | IT Manager |
| Approve key purpose and dependencies | System Owner | System Owner | Asset Owner | IT Operations Manager |
| Generate, operate, rotate, and revoke | IT Operations Manager | System Owner | SOC Lead | ISMS Manager |
| Verify destruction and recovery | Verifier | System Owner | Legal Counsel; Asset Owner | ISMS Manager |

### Prerequisites & Inputs

- The requirements in [IT Security Policy](it-security-policy.md).
- The approved algorithms, protocols, and key lengths under [Cryptography Management and Key Control](cryptography-management-and-key-control.md).
- System classification, retention, key dependencies, and supplier terms under [Supplier Management Policy](supplier-management-policy.md).
- Authorised custodian access under [Access Management Policy](access-management-policy.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Approve and Inventory

1. The ISMS Manager shall maintain the approved cryptography standard. The CISO shall approve algorithms, protocols, key lengths, post-quantum transition rules (NIST FIPS 203, FIPS 204, and FIPS 205), and prohibited mechanisms.
2. Apply the standard to encryption at rest and in transit, including stored personal data. Do not treat signature algorithms as encryption algorithms.
3. The System Owner shall approve each key purpose, cryptoperiod, custodian, recovery requirement, and affected data before generation.
4. Record each key's non-secret identifier, algorithm, quantum-vulnerability class, data confidentiality shelf-life, purpose, owner, store, dates, status, and protected systems and data.
5. Include volumes, replicas, snapshots, backups, archives, escrow copies, exported keys, and wrapping-key dependencies. Flag long-lived archives protected by quantum-vulnerable asymmetric wrapping for harvest-now-decrypt-later risk.
6. Record the applicable certificate issuer limits. A public certificate's permitted validity can be shorter than company rotation limits.
7. Set certificate expiry alerts at 30, 14, and 7 days. Renew before expiry and test the replacement.
8. Set key cryptoperiods from algorithm strength, quantum-transition timelines, usage, data life, exposure, and platform limits. Review them at least annually.

#### Generate, Store, and Distribute

1. Generate keys with an approved cryptographic random generator in an approved HSM, key service, or protected vault.
2. Keep private and symmetric keys outside source code, tickets, chat, and unprotected configuration.
3. Restrict use and administration by least privilege. Separate data users from custodians for high-value keys.
4. Require two authorised custodians for master-key and signing-key lifecycle actions. Record both identities and approvals.
5. Distribute keys only through authenticated encrypted channels. Verify recipient identity and certificate trust before use.
6. Log key creation, use, export, administration, rotation, revocation, and destruction without logging key material.
7. Protect required recovery copies with encryption, separate storage, and two-person access. Test critical-data recovery at least annually.
8. Verify supplier key-service guarantees and deletion evidence against contracts and assurance reports.

#### Rotate, Migrate, and Revoke

1. Rotate keys through [Change Control Procedure](change-control-procedure.md) before their recorded cryptoperiod ends. Test dependent services and rollback safeguards.
2. Execute algorithm migrations (such as hybrid post-quantum key exchange and post-quantum signature transitions) through [Change Control Procedure](change-control-procedure.md). Maintain crypto-agility, keep dual-verification windows during signature transitions, and re-encrypt retained long-lived archives with quantum-resistant wrapping where feasible.
3. Replace exposed or suspected compromised keys immediately. Inform the SOC Lead and investigate affected data and signatures.
4. Revoke affected credentials and certificates using supported status services. Verify relying systems reject revoked credentials.
5. Replace human-held keys on departure or ownership change. Do not destroy retained-data keys solely because a custodian leaves.
6. Disable old keys for new encryption after rotation. Restrict required old keys to authorised decryption or verification use.
7. Do not apply an automatic 30-day destruction rule to keys needed for retained data.

#### Check Dependencies and Destroy

1. The System Owner shall check the complete key dependency inventory before every destruction request.
2. Confirm retention periods, legal holds, live systems, snapshots, backups, archives, escrow, exported copies, and shared wrapping keys.
3. Legal Counsel shall confirm any hold release or permitted preservation arrangement before irreversible key destruction.
4. If retained data still needs the key, do not destroy it. Re-encrypt retained data with a new key where possible.
5. Verify re-encrypted data and required recovery before the old key is destroyed. Update all dependency records.
6. If re-encryption is not possible, keep the key protected until the last retained dependency expires.
7. Record the final retention date, authorised decryption access, interim controls, and review dates. Do not claim cryptographic erasure while keys remain.
8. Delete every relevant copy and wrapping-key path only after all dependencies are resolved and the System Owner approves destruction.
9. Use validated zeroisation or key-service destruction. Media disposal follows [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md).
10. A verifier independent of the executor shall verify destruction evidence, copy coverage, and dependency resolution before closure.
11. Record request, approval, dependency check, tool, executor, verifier, time, result, and provider evidence without secret material.
12. Apply [Information Deletion Procedure](information-deletion-procedure.md) and [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md) when key destruction supports sanitisation.
13. Restricted cloud data with retained shared keys needs the exception required by [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md).

#### Recover and Review

1. The System Owner shall approve recovery purpose and scope. Two authorised custodians shall execute escrow access.
2. Record recovery approvals and use. Replace emergency credentials after use and review the event by the next business day.
3. The IT Operations Manager shall review expiry alerts daily and key access logs monthly.
4. Reconcile inventory against key services quarterly. Review algorithms, recovery arrangements, and post-quantum readiness annually and after material threat changes. Align reviews with NIST FIPS 203, 204, and 205, BSI TR-02102, and G7 or EU 2030 to 2035 milestones.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
The request shall state the affected population, compensating controls, Risk Owner, expiry, and treatment plan.
Acceptance does not waive applicable law or extend a statutory deadline. Expired acceptance needs a new decision.
Report suspected compromise or disclosure immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The IT Operations Manager checks the objective targets monthly using the outputs below. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and test results of [Cryptography Management and Key Control](cryptography-management-and-key-control.md). Its control measures remain authoritative.
The IT Operations Manager owns this procedure and reviews it at least annually, after material incidents, and after relevant legal or technical changes.
The IT Operations Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The IT Director approves changes. These company review intervals are not statutory intervals.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Key inventory, dependencies, cryptoperiods, lifecycle approvals, and destruction verification | Key inventory and lifecycle log under [Cryptography Management and Key Control](cryptography-management-and-key-control.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Recovery tests, escrow access, expiry alerts, and supplier evidence | Linked controlled key service records | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, review, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
