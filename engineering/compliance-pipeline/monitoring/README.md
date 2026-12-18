# Week 5 — native AWS monitoring (short-lived)

**Account:** `111122223333`  
**Principal:** `arn:aws:iam::111122223333:user/grcclub`  
**Region:** `eu-central-1`  
**Apply window:** 2026-08-15  
**Teardown:** same calendar day. Do not leave this running.

No CloudTrail data events. No AWS Config unless you later justify the extra cost.

## Gate before apply

`grcclub` currently cannot call `cloudtrail:DescribeTrails` or `s3:ListAllMyBuckets`. Security Hub returns `SubscriptionRequiredException` (service not enabled, or the key cannot subscribe).

An account admin must attach `monitoring/iam-week5-grcclub.json` to `grcclub` (or an equivalent scoped policy) **before** `terraform apply`.

## Commands

```bash
terraform -chdir=monitoring init
terraform -chdir=monitoring fmt -check
terraform -chdir=monitoring validate
terraform -chdir=monitoring plan -out=tfplan
terraform -chdir=monitoring show tfplan
# review: no data events, exact trail SourceArn, NIST 800-53 v5 ARN, AES-256 + PAB
terraform -chdir=monitoring apply tfplan
```

Evidence then teardown:

```bash
./monitoring/teardown.sh          # capture + write destroy plan
WEEK5_DESTROY_APPROVE=1 ./monitoring/teardown.sh
```

Findings must be a non-empty JSON array, or set `WEEK5_WAIVE_FINDINGS=1` and `WEEK5_WAIVE_REASON='...'`.
