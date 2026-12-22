# Authentication Information Allocation and Management Process

- Type: procedure
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-28AF4E1F

This procedure implements Access Management Policy for the organization.

## Framework mapping

- ISO 27002: 5.16, 5.17, 8.5
- SOC 2: CC6.1, CC6.2

## Template

### Purpose

This procedure implements [Access Management Policy](access-management-policy.md) for the organization. It treats the scenarios in [Information Security Risk Scenario Catalogue](information-security-risk-scenario-catalogue.md).

### Objective

- Verify identity before 100% of authenticator bindings and recovery actions.
- Record 100% of binding and revocation events without reusable secrets.
- Require multi-factor authentication for 100% of privileged and high-risk access, except valid risk acceptances.

The IT Operations Manager records each shortfall as a deviation. Recurring or material failures enter the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This procedure covers passwords, passkeys, tokens, certificates, API credentials, recovery methods, and authenticators for human and non-person identities.

### Roles & Responsibilities

Chief Information Security Officer (CISO) and Data Protection Officer (DPO) are the canonical role abbreviations.

The IT Operations Manager is the Process Owner and the Document Owner of this procedure. The IT Director approves it.
[Roles and Responsibilities](roles-and-responsibilities.md) defines the canonical roles. The ISMS Manager names a verifier independent of the executor.

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Set assurance requirements | System Owner | System Owner | ISMS Manager | IT Operations Manager |
| Verify identity, bind, and recover | IT Operations Manager | System Owner | HR Manager; Line Manager | User |
| Independently approve high-risk recovery | Verifier | System Owner | ISMS Manager | SOC Lead |
| Monitor compromise and revoke | IT Operations Manager | System Owner | SOC Lead | User |

### Prerequisites & Inputs

- The requirements in [Access Management Policy](access-management-policy.md).
- An approved identity and entitlement under [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md).
- Authoritative contact channels, required assurance, approved authenticator, and inventory in [Authentication Information](authentication-information.md).
- The approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md).

### Procedure

#### Select and Bind

1. The System Owner shall set assurance from classification, privilege, exposure, transaction impact, and recovery risk.
2. Require multi-factor authentication for privileged and high-risk access. Require phishing-resistant authentication for privileged and high-risk access where technically feasible.
3. Prefer phishing-resistant methods for other multi-factor use. Do not treat biometrics alone as an independent secret.
4. Do not use SMS or voice for high-risk access where stronger supported methods exist.
5. Verify the subject through authoritative records and a protected channel before binding an authenticator.
6. Notify the subject through an independent verified channel after addition, replacement, or removal.
7. Record type, non-secret identifier, identity, issuer, assurance, binding time, expiry, and status in [Authentication Information](authentication-information.md).

#### Apply Password Controls

1. Require at least 15 characters for single-factor passwords and at least 8 when used only within multi-factor authentication.
2. Permit at least 64 characters and spaces where supported. Record unsupported limits as exceptions with a migration target.
3. Check proposed passwords against common, expected, and compromised values. Do not impose arbitrary composition rules.
4. Do not require periodic password change without compromise, recovery, or another documented risk reason.
5. Do not use password hints or knowledge-based security questions.
6. Store passwords only as salted hashes using an approved password-hashing scheme. Protect transmission with authenticated encryption.
7. Rate-limit failed authentication. Record and alert on abnormal failure patterns through the SOC Lead.

#### Issue, Reset, and Recover

1. Issue unique temporary secrets through protected channels. Expire unused activation secrets after 24 hours and invalidate them after use.
2. Require first-use activation or change and proof of possession. Remove vendor defaults before production use.
3. Reverify the requester using assurance suitable for the recovered account. Do not rely solely on public or directory information.
4. High-risk recovery needs enhanced verification and independent approval before binding the replacement.
5. Invalidate lost or compromised authenticators, recovery codes, and active sessions as applicable. Notify the subject through an independent channel.
6. Generate recovery codes securely. Protect their storage and invalidate each code after use.
7. Review high-risk recovery evidence by the next business day.

#### Manage Non-person Secrets and Compromise

1. Keep service secrets in approved secrets management. Do not place secrets in source code, tickets, chat, or evidence.
2. Limit secret retrieval and use by least privilege. Log access and prefer short-lived workload identities.
3. Set and record a risk-based maximum secret age. Rotate on exposure, compromise, ownership change, or platform change.
4. Report lost authenticators or suspected compromise immediately. Revoke affected factors and sessions immediately after confirmation of the affected scope.
5. Include certificates, API credentials, delegated grants, keys, and recovery methods. Inform the SOC Lead and investigate related accounts.
6. Revoke factors when identity or access ends through [Provisioning and Revocation of Access Rights Procedure](provisioning-and-revocation-of-access-rights-procedure.md).
7. Review authenticator inventory, reset abuse, legacy methods, multi-factor coverage, and secret age at least quarterly.

#### Exceptions and Escalation

Each exception shall be documented, risk-assessed, and time-limited. The ISMS Manager records the exception in the risk register.
The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception.
The request shall state the affected population, compensating controls, Risk Owner, expiry, and treatment plan.
Acceptance does not waive applicable law or extend a statutory deadline. Expired acceptance needs a new decision.
Report suspected compromise or disclosure immediately through the [Reporting Information Security Events Procedure](reporting-information-security-events-procedure.md).

#### Monitoring and Review

The IT Operations Manager checks the objective targets monthly using the outputs below. Each check records the population, numerator, denominator, and exceptions.
Where no executions occur, record the result as not applicable, with the reason.
The review uses the evidence and test results of [Secure Authentication Control](secure-authentication-control.md). Its control measures remain authoritative.
The IT Operations Manager owns this procedure and reviews it at least annually, after material incidents, and after relevant legal or technical changes.
The IT Operations Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.
The IT Director approves changes. These company review intervals are not statutory intervals.

### Outputs & Records

| Output | Record artefact | Retention |
|---|---|---|
| Assurance, inventory, bindings, non-secret identifiers, expiry, reset, recovery, and revocation | [Authentication Information](authentication-information.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Identity checks, independent approval, notifications, and administrative logs | Linked restricted service tickets in [Authentication Information](authentication-information.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Exceptions, acceptance signatures, expiry, and treatment | [Results of Information Security Risk Assessments](results-of-information-security-risk-assessments.md) and [Results of Risk Treatment Process](results-of-risk-treatment-process.md) | Per [Documents and Records Policy](documents-and-records-policy.md) |
| Monthly checks, review, and improvement decisions | Controlled procedure review record | Per [Documents and Records Policy](documents-and-records-policy.md) |

Protect evidence from unauthorised access and alteration. Apply legal holds before evidence disposal.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
