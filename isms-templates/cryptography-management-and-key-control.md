# Cryptography Management and Key Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-63572055

Ensure cryptography is used where information classification and regulation require it, with approved algorithms and protocols, and that cryptographic keys are generated, stored, used, rotated, and destroyed securely across their whole lifecycle — so that encrypted data stays confidential and signatures and certificates stay trustworthy.

## Framework mapping

- ISO 27002: 8.24
- NIS2: Article 21(2)(h)
- PCI DSS: 3.6, 3.7
- SOC 2: CC6.1, CC6.7

## Template

### Control Objective

Ensure cryptography is used where information classification and regulation require it, with approved algorithms and protocols, and that cryptographic keys are generated, stored, used, rotated, and destroyed securely across their whole lifecycle — so that encrypted data stays confidential and signatures and certificates stay trustworthy.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The IT Operations Manager runs the key and certificate lifecycle, as given in [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md). The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (key infrastructure, PKI, and secrets management); System Owners (use of approved cryptography in their systems); ISMS Manager (approved algorithm and protocol standard) |
| Nature | Preventive; automated enforcement where supported (TLS baselines, KMS policies), hybrid for lifecycle approvals |
| Trigger / frequency | On every key lifecycle event and certificate issuance; algorithm and inventory review at a documented risk-based frequency |
| Coverage | Data at rest and in transit, key stores, HSM/KMS, PKI and certificates, signing keys, and supplier-operated cryptographic services in the ISMS scope |
| Required mechanism | Approved algorithm/protocol standard, key and certificate inventory, controlled lifecycle per the [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md), segregated key custody, automated expiry monitoring |
| Key dependencies | [IT Security Policy](it-security-policy.md) and [Hardening Policy](hardening-policy.md) baselines, [Cryptographic Key Management Procedure](cryptographic-key-management-procedure.md), secrets management, [Access Management Policy](access-management-policy.md) (key custodian access), supplier agreements |

### Control Operation

1. Maintain an approved standard of algorithms, key lengths, protocols, and prohibited mechanisms. Classify quantum-vulnerable algorithms (RSA, ECC, DH, and ECDH). Specify hybrid key exchange (NIST FIPS 203) and PQ signatures (FIPS 204 and 205).
2. Maintain a cryptographic bill of materials (CBOM) inventory of keys, certificates, key stores, and protected systems. Record each item's owner, algorithm family, quantum-vulnerability class, data confidentiality shelf-life, crypto-agility capability, and expiry or rotation date.
3. Generate keys in approved modules (HSM or KMS where designated). Never store production keys in code, tickets, or unprotected files.
4. Enforce separation between key custodians and data users for high-value keys. Require dual control for master and signing keys.
5. Rotate or replace keys on schedule, on personnel change for human-held key material, and immediately on suspected compromise.
6. Monitor certificate and key expiry. Renew before service impact.
7. Destroy retired keys verifiably and record the destruction. Retain decryption capability for retained data per the retention requirements.
8. Verify supplier-operated cryptography (cloud KMS, managed PKI, and managed TLS) through contracts, attestation evidence, and supplier post-quantum migration roadmaps per [Supplier Management Policy](supplier-management-policy.md).

### Evidence

- Approved cryptography standard with review history, quantum-vulnerable classifications, and post-quantum transition targets.
- CBOM key and certificate inventory with owners, locations, quantum-vulnerability tags, data shelf-life, and rotation or expiry dates.
- KMS and HSM configuration and access policies; custodian and dual-control records.
- Lifecycle records: generation, rotation, algorithm migration, revocation, and destruction with approvals.
- Expiry monitoring alerts and renewals; incident records for compromised keys.
- Supplier attestation evidence and post-quantum readiness roadmaps covering cryptographic services.

### Test Procedure

1. Verify the cryptography standard is current and approved. Run live TLS scans on sampled services to detect prohibited mechanisms. Confirm hybrid post-quantum key exchange (`X25519MLKEM768` or approved equivalent) on external and confidential channels.
2. Reconcile sampled systems handling classified data against the CBOM inventory. Confirm encryption presence, approved algorithm, quantum-vulnerability tag, data shelf-life, owner, and rotation dates.
3. Sample key lifecycle events (generation, rotation, algorithm migration, and destruction) and trace approvals, execution evidence, and dual control where required.
4. Inspect KMS and HSM access policies: custodian separation, least privilege, and logging of administrative actions.
5. Review expiry alerts from the period and verify no unmanaged certificate or key expiry caused exposure or outage.
6. Scan repositories and configuration stores (authorised) for embedded production secrets or keys.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Data at rest and in transit, key stores, HSM/KMS, PKI and certificates, signing keys, and supplier-operated cryptographic services in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (On every key lifecycle event and certificate issuance; algorithm and inventory review at a documented risk-based frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled services use only approved algorithms and protocols; prohibited mechanisms are absent or under documented exception.
- Every sampled key and certificate is inventoried, owned, and within its rotation/expiry window.
- Lifecycle events show required approvals, custody separation, and verifiable destruction.
- No production key material found outside approved key stores.
- Expiring certificates and keys were renewed before impact; compromises were rotated within the incident service level.

### Exceptions and Remediation

Legacy systems requiring deprecated or quantum-vulnerable algorithms need a documented exception. Assess data exposure and confidentiality shelf-life (harvest-now-decrypt-later risk). Record compensating controls, an owner, approval, expiry, and a crypto-agile migration plan. Hard-coded or exposed production key material is never an acceptable exception. Treat discovery as a security event: rotate the key, assess exposure, and fix the storage path before closure.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
