# Week 5 acceptance — 2026-08-15

| Field | Value |
|---|---|
| Account | `111122223333` |
| Principal | `arn:aws:iam::111122223333:user/grcclub` |
| Region | `eu-central-1` |
| Trail | `grc-w5-trail-4dda9fce` |
| Log bucket | `grc-w5-logs-111122223333-4dda9fce` |
| NIST standard | `arn:aws:securityhub:eu-central-1::standards/nist-800-53/v/5.0.0` |
| Findings captured | 50 (`evidence/security-hub-findings.json`) |
| Apply | 2026-08-15T18:12:04Z |
| Teardown | same calendar day |
| Signed run | run `31900524890` (original private challenge) — `CHAIN INTACT`; one-byte tamper failed integrity |

| Criterion | Result |
|---|---|
| Multi-region CloudTrail | `IsMultiRegionTrail: true`; logging on; no data events |
| Log-file validation | `LogFileValidationEnabled: true` (AU-10) |
| Bucket | AES-256, all four public-access blocks, versioning on, `aws:SourceArn` on the trail |
| Security Hub | Hub imported; CIS + FSBP disabled; NIST 800-53 Rev. 5 `READY` |
| Findings | Non-empty array; 50 findings captured before destroy |
| Chain of custody | Same Week 4 Cosign pipeline signs `evidence/` including these files |

Account started on the AWS Free plan. Security Hub stayed `SubscriptionRequiredException` until the owner upgraded to Paid and enabled the hub as root.
