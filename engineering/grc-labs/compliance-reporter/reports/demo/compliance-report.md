# Compliance Report

- Generated at: `2026-08-18T10:54:21.870035+00:00`
- Inputs: --iam=iam-audit.json, --security-hub=securityhub-findings.json, --cloudtrail=cloudtrail-events.json
- Controls: 24 (22 FAIL, 0 WARN, 2 PASS)

Status is the worst evidence row for that control. FAIL beats WARN. WARN beats PASS.

## Control status

| Control | Status | Fail | Warn | Pass | Severity | Owner | Last evidence | Sources |
|---|---|---:|---:|---:|---|---|---|---|
| AC-3 | FAIL | 2 | 0 | 1 | critical | Identity | 2026-08-18T00:00:00+00:00 | iam-audit, security-hub |
| AC-6 | FAIL | 5 | 0 | 4 | critical | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| IA-2 | FAIL | 3 | 0 | 1 | critical | Identity | 2026-08-18T00:00:00+00:00 | iam-audit, security-hub |
| IA-5 | FAIL | 3 | 0 | 1 | critical | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| IAM-004 | FAIL | 1 | 0 | 3 | critical | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| IAM-005 | FAIL | 1 | 0 | 0 | critical | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| IAM-006 | FAIL | 1 | 0 | 0 | critical | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| IAM-007 | FAIL | 1 | 0 | 0 | critical | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| IAM-009 | FAIL | 1 | 0 | 1 | critical | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| IAM.6 | FAIL | 1 | 0 | 0 | critical | Identity | 2026-08-17T08:00:00.000Z | security-hub |
| A.8.3 | FAIL | 1 | 0 | 0 | high | Storage | 2026-08-17T09:00:00.000Z | security-hub |
| AU-2 | FAIL | 1 | 0 | 0 | high | Logging | 2026-08-17T22:15:00+00:00 | cloudtrail |
| AU-3 | FAIL | 1 | 0 | 0 | high | Logging | 2026-08-17T22:15:00+00:00 | cloudtrail |
| CloudTrail.1 | FAIL | 1 | 0 | 0 | high | Logging | 2026-08-17T22:15:00+00:00 | cloudtrail |
| IAM-001 | FAIL | 1 | 0 | 1 | high | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| IAM-002 | FAIL | 1 | 0 | 1 | high | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| IAM-008 | FAIL | 1 | 0 | 0 | high | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| S3.8 | FAIL | 1 | 0 | 0 | high | Storage | 2026-08-17T09:00:00.000Z | security-hub |
| AC-2 | FAIL | 2 | 0 | 4 | medium | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| IAM-003 | FAIL | 1 | 0 | 1 | medium | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| IAM-010 | FAIL | 1 | 0 | 3 | medium | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| IAM-012 | FAIL | 1 | 0 | 0 | medium | Identity | 2026-08-18T00:00:00+00:00 | iam-audit |
| RDS.3 | PASS | 0 | 0 | 1 | low | Storage | 2026-08-16T11:00:00.000Z | security-hub |
| SC-28 | PASS | 0 | 0 | 1 | low | Storage | 2026-08-16T11:00:00.000Z | security-hub |

## Failed controls

| Control | Owner | Title | Resources |
|---|---|---|---|
| AC-3 | Identity | Role trust policy allows Principal=* | arn:aws:iam::123456789012:role/lambda-reader; arn:aws:iam::123456789012:role/open-admin; arn:aws:s3:::demo-public |
| AC-6 | Identity | IAM user has AdministratorAccess | account/123456789012/root; arn:aws:iam::123456789012:policy/WideS3; arn:aws:iam::123456789012:role/lambda-reader; arn:aws:iam::123456789012:role/open-admin; arn:aws:iam::123456789012:user/alice |
| IA-2 | Identity | Root account MFA must be enabled | AWS::::Account:123456789012; account/123456789012/root; arn:aws:iam::123456789012:user/alice; arn:aws:iam::123456789012:user/carol |
| IA-5 | Identity | Root access keys must not exist | account/123456789012/password-policy; account/123456789012/root; arn:aws:iam::123456789012:user/alice/access-key/AKIAIOSFODNN7EXAMPLE; arn:aws:iam::123456789012:user/svc-deploy/access-key/AKIAI44QH8DHBEXAMPLE |
| IAM-004 | Identity | IAM user has AdministratorAccess | arn:aws:iam::123456789012:user/alice; arn:aws:iam::123456789012:user/bob; arn:aws:iam::123456789012:user/carol; arn:aws:iam::123456789012:user/svc-deploy |
| IAM-005 | Identity | Identity allows Action=* on Resource=* | arn:aws:iam::123456789012:user/svc-deploy/inline/deploy |
| IAM-006 | Identity | Root access keys must not exist | account/123456789012/root |
| IAM-007 | Identity | Root account MFA must be enabled | account/123456789012/root |
| IAM-009 | Identity | Role trust policy allows Principal=* | arn:aws:iam::123456789012:role/lambda-reader; arn:aws:iam::123456789012:role/open-admin |
| IAM.6 | Identity | Hardware MFA should be enabled for the root user | AWS::::Account:123456789012 |
| A.8.3 | Storage | S3 general purpose buckets should block public access | arn:aws:s3:::demo-public |
| AU-2 | Logging | CloudTrail multi-Region trail is logging | demo-trail |
| AU-3 | Logging | CloudTrail multi-Region trail is logging | demo-trail |
| CloudTrail.1 | Logging | CloudTrail multi-Region trail is logging | demo-trail |
| IAM-001 | Identity | Console user has no MFA | arn:aws:iam::123456789012:user/alice; arn:aws:iam::123456789012:user/carol |
| IAM-002 | Identity | Active access key is older than 90 days | arn:aws:iam::123456789012:user/alice/access-key/AKIAIOSFODNN7EXAMPLE; arn:aws:iam::123456789012:user/svc-deploy/access-key/AKIAI44QH8DHBEXAMPLE |
| IAM-008 | Identity | Account password policy is missing or too short | account/123456789012/password-policy |
| S3.8 | Storage | S3 general purpose buckets should block public access | arn:aws:s3:::demo-public |
| AC-2 | Identity | Active access key is unused for 90 days | arn:aws:iam::123456789012:user/alice; arn:aws:iam::123456789012:user/alice/access-key/AKIAIOSFODNN7EXAMPLE; arn:aws:iam::123456789012:user/bob; arn:aws:iam::123456789012:user/carol; arn:aws:iam::123456789012:user/svc-deploy |
| IAM-003 | Identity | Active access key is unused for 90 days | arn:aws:iam::123456789012:user/alice/access-key/AKIAIOSFODNN7EXAMPLE; arn:aws:iam::123456789012:user/svc-deploy/access-key/AKIAI44QH8DHBEXAMPLE |
| IAM-010 | Identity | IAM user has no recorded use for 90 days | arn:aws:iam::123456789012:user/alice; arn:aws:iam::123456789012:user/bob; arn:aws:iam::123456789012:user/carol; arn:aws:iam::123456789012:user/svc-deploy |
| IAM-012 | Identity | Customer policy allows a service-wide Action on Resource=* | arn:aws:iam::123456789012:policy/WideS3 |
