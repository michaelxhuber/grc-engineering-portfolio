# IAM Audit Report

- Account: `123456789012`
- Source: `fixture`
- Collected at: `2026-08-18T00:00:00+00:00`
- Caller: `arn:aws:iam::123456789012:user/auditor`
- Users: 4
- Roles: 2
- Groups: 2
- Customer policies: 1
- Findings: 21 (11 FAIL, 10 PASS)
- High-or-worse FAIL: 8

## FAIL by severity

| Severity | Count |
|---|---:|
| critical | 5 |
| high | 3 |
| medium | 3 |
| low | 0 |

## Control map

Each check maps to NIST SP 800-53 and ISO/IEC 27001:2022. CIS AWS Foundations IDs are listed when they apply.

| Check | NIST SP 800-53 | ISO/IEC 27001 | CIS AWS |
|---|---|---|---|
| IAM-004 | AC-6 | A.5.15, A.8.2 | — |
| IAM-005 | AC-6 | A.8.2, A.8.3 | — |
| IAM-006 | AC-6, IA-5 | A.5.15, A.5.17 | 1.4 |
| IAM-007 | IA-2 | A.5.17 | 1.5 |
| IAM-009 | AC-3, AC-6 | A.5.15, A.8.3 | — |
| IAM-001 | IA-2 | A.5.17 | 1.10 |
| IAM-002 | IA-5 | A.5.17 | 1.14 |
| IAM-008 | IA-5 | A.5.17 | 1.8 |
| IAM-003 | AC-2 | A.5.16, A.5.18 | 1.12 |
| IAM-010 | AC-2 | A.5.16, A.5.18 | 1.12 |
| IAM-012 | AC-6 | A.8.2 | — |

## Failed findings

| Check | Severity | Resource | Evidence | Remediation |
|---|---|---|---|---|
| IAM-004 | critical | arn:aws:iam::123456789012:user/alice | attached AdministratorAccess; group admins | Remove AdministratorAccess from the user. Use a role with a tight trust policy. |
| IAM-005 | critical | arn:aws:iam::123456789012:user/svc-deploy/inline/deploy | Inline policy deploy has Allow Action=* Resource=*. | Replace the wildcard with the least set of actions and resources. |
| IAM-006 | critical | account/123456789012/root | AccountAccessKeysPresent=1 | Delete every root access key. Use an IAM or Identity Center user for API work. |
| IAM-007 | critical | account/123456789012/root | AccountMFAEnabled=0 | Enable MFA on the root user. Prefer a hardware token. |
| IAM-009 | critical | arn:aws:iam::123456789012:role/open-admin | assume_role_policy Principal includes *. | Set the trust Principal to a named account, service, or role. Add an external ID or condition if cross-account. |
| IAM-001 | high | arn:aws:iam::123456789012:user/alice | password_enabled=true mfa_active=false | Enable MFA on every IAM user that has a console password. |
| IAM-002 | high | arn:aws:iam::123456789012:user/alice/access-key/AKIAIOSFODNN7EXAMPLE | create_date=2024-01-01 age_days=960 | Rotate the access key. Prefer an IAM role over long-lived keys. |
| IAM-008 | high | account/123456789012/password-policy | MinimumPasswordLength=8 (< 14). | Set MinimumPasswordLength >= 14. Leave expiry off. Change a password only after compromise (NIST SP 800-63B). |
| IAM-003 | medium | arn:aws:iam::123456789012:user/alice/access-key/AKIAIOSFODNN7EXAMPLE | last_used=2025-01-01 unused_days=594 | Disable and delete unused access keys. |
| IAM-010 | medium | arn:aws:iam::123456789012:user/bob | create_date=2023-01-01 unused_days=1325 never_used=true | Disable or delete unused IAM users after an owner review. |
| IAM-012 | medium | arn:aws:iam::123456789012:policy/WideS3 | Customer policy WideS3 allows a service:* action on Resource=*. | Limit the action list and the resource ARNs. |

## Passed checks

| Check | Resource | Evidence |
|---|---|---|
| IAM-004 | arn:aws:iam::123456789012:user/bob | No AdministratorAccess on the user or its groups. |
| IAM-004 | arn:aws:iam::123456789012:user/carol | No AdministratorAccess on the user or its groups. |
| IAM-004 | arn:aws:iam::123456789012:user/svc-deploy | No AdministratorAccess on the user or its groups. |
| IAM-009 | arn:aws:iam::123456789012:role/lambda-reader | Trust policy does not allow Principal=*. |
| IAM-001 | arn:aws:iam::123456789012:user/carol | password_enabled=true mfa_active=true |
| IAM-002 | arn:aws:iam::123456789012:user/svc-deploy/access-key/AKIAI44QH8DHBEXAMPLE | create_date=2026-08-01 age_days=17 |
| IAM-003 | arn:aws:iam::123456789012:user/svc-deploy/access-key/AKIAI44QH8DHBEXAMPLE | last_used=2026-08-17 unused_days=1 |
| IAM-010 | arn:aws:iam::123456789012:user/alice | create_date=2024-01-01 unused_days=17 never_used=false |
| IAM-010 | arn:aws:iam::123456789012:user/carol | create_date=2026-07-01 unused_days=3 never_used=false |
| IAM-010 | arn:aws:iam::123456789012:user/svc-deploy | create_date=2026-08-01 unused_days=1 never_used=false |
