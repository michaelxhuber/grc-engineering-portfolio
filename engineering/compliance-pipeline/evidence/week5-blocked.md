# Week 5 — apply blocked 2026-08-14

| Field | Value |
|---|---|
| Account | `111122223333` |
| Principal | `arn:aws:iam::111122223333:user/grcclub` |
| Region | `eu-central-1` |
| Start | 2026-08-14T18:44Z |
| Teardown deadline | same calendar day (nothing billable created) |

`terraform validate` and `terraform plan` succeeded (9 add, 0 destroy). `terraform apply` failed. No CloudTrail, S3 bucket, or Security Hub subscription was created. Local `random_id` was destroyed. `terraform state list` is empty.

## Errors (verbatim)

1. `s3:CreateBucket` on `arn:aws:s3:::grc-w5-logs-111122223333-48252835` — `AccessDenied` — no identity-based policy allows the action.
2. `securityhub:EnableSecurityHub` — `SubscriptionRequiredException` — the access key needs a subscription for the service.

## What is ready

- Terraform in `monitoring/` (multi-region trail, log-file validation, exact `aws:SourceArn`, AES-256, PAB, NIST 800-53 Rev. 5 only).
- `monitoring/teardown.sh` refuses destroy if findings are empty unless an explicit waiver is set.
- IAM policy to attach: `monitoring/iam-week5-grcclub.json`.

## Waiver

Findings were not captured because apply did not succeed. That is an access exception, not a findings waiver. Do not sign an empty findings file as a successful observation.
