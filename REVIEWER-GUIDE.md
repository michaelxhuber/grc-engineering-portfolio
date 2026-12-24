# Five-minute reviewer guide · A.8.24, Use of cryptography

Start with these two lines in the [S3 logging configuration](engineering/compliance-pipeline/terraform/main.tf#L101-L107 "aws_s3_bucket_logging").

```hcl
bucket        = aws_s3_bucket.primary.id
target_bucket = aws_s3_bucket.log.id
```

S3 records requests to `primary` and writes the access logs to `log`. That's the bucket I'd inspect to find out how the files were encrypted. This [seven-stage review](README.md#how-i-review-a-control) starts with the proposed settings and works out what evidence I'd still need from AWS.

To try the same encryption rule without installing anything, open the [demo page](https://michaelxhuber.github.io/grc-engineering-portfolio/).

You can follow the links on GitHub or [clone the repository](README.md#verify-the-repository) and run the commands from its root. You'll need Conftest and Python 3 for the walkthrough. Both read saved files, so you can work offline.

## 1. Risk

Access logs can contain sensitive request details. A reviewer who checks only `primary` could overlook the bucket that holds them.

## 2. Requirement

The [Statement of Applicability](portfolio/soa.md#a8-technological-controls-34-of-34-applicable) lists A.8.24, Use of cryptography. The [cryptography template](isms-templates/cryptography-management-and-key-control.md) covers both storage and transport. For this Terraform project, I require an explicit encryption configuration for each S3 bucket in the root module.

## 3. Implementation

In [the two encryption resources](engineering/compliance-pipeline/terraform/main.tf#L40-L58 "aws_s3_bucket_server_side_encryption_configuration"), follow each `bucket` reference back to `primary` or `log`. The [SC-28 rule](engineering/compliance-pipeline/policies/sc28_encryption_aws.rego#L13-L44 "configuration.root_module.resources") looks for those references in the plan. You can also see `AES256` in Terraform, but the rule doesn't check the algorithm.

## 4. Test

Run Conftest on the [saved plan](engineering/compliance-pipeline/plan.json). Both buckets should pass.

```bash
pipeline=engineering/compliance-pipeline
conftest test --policy "$pipeline/policies" --namespace compliance.sc28_aws "$pipeline/plan.json"
```

In the same shell, run it again on a [copy with both encryption resources removed](engineering/compliance-pipeline/evidence/plan-broken-sc28.json). This time Conftest should exit with code 1. Look for two SC-28 failures naming `aws_s3_bucket.log` and `aws_s3_bucket.primary`. An exit code alone could also mean Conftest couldn't read the plan.

```bash
conftest test --policy "$pipeline/policies" --namespace compliance.sc28_aws "$pipeline/evidence/plan-broken-sc28.json"
```

## 5. Evidence

The [sample OSCAL report](evidence-collector/sample/oscal-assessment-results.json#L1674-L1720 "A.8.24 trust and expiry of served TLS certificates: pass") also has an entry for A.8.24. The collector wrote it for a synthetic host, so nothing in it describes a real system. It records `satisfied` for `A.8.24.tls-certificates`. To see what passed, match the finding's `observation-uuid` to the [observation's `uuid`](evidence-collector/sample/oscal-assessment-results.json#L446-L497 "A.8.24 Use of cryptography automated check").

```bash
sample=evidence-collector/sample/oscal-assessment-results.json
grep -A 9 '"target-id": "A.8.24.tls-certificates"' "$sample"
grep -B 1 -A 1 '"title": "A.8.24 Use of cryptography automated check"' "$sample"
python3 -B evidence-collector/oscal.py --validate "$sample"
```

The first certificate due to expire has **60 days left**. The observation itself expires 24 hours after collection.

The Python command checks the saved report's structure and references. [CI](.github/workflows/checks.yml) also validates it against the pinned NIST schema and compares it with what the collector writes today. None of these steps contacts an endpoint.

## 6. Assessment

The original plan meets my requirement for both buckets. I'd send the second one back and ask for the two missing encryption configurations. The certificate result has no bearing on that decision.

Search [traceability.json](traceability.json) for `ART-63572055` to see how both checks map to the same requirement. The plan check uses `compliance.sc28_aws` and the certificate check uses `A.8.24.tls-certificates`.

## 7. Limitation

I took the [AWS environment](engineering/compliance-pipeline/CASE-STUDY.md) down after the exercise, so I can't go back and verify the stored logs. In a live review, I'd check the deployed settings on `log`, select files from the review period and inspect their encryption metadata. I'd record the bucket, object keys and collection time so another reviewer could repeat the check.

## Further examples

The [collector case study](evidence-collector/CASE-STUDY.md#reproduce-the-boundary-offline) tests a trusted certificate with exactly 14 days left, then one with a second less. Only the first meets the renewal threshold.

In the [agent authorization demo](engineering/mcp-policy-gate/CASE-STUDY.md), an analyst tries to deploy through an agent with broader permissions. With Make, Python 3 and OPA 1.x installed, compare the proxy's decisions with the mock server's log.

```bash
review_dir=$(mktemp -d)
make -C engineering/mcp-policy-gate demo OUT="$review_dir/run"
wc -l "$review_dir/run/audit.jsonl" "$review_dir/run/dispatch.jsonl"
grep -F AGENT_HUMAN_SCOPE_EXCEEDED "$review_dir/run/audit.jsonl"
cat "$review_dir/run/dispatch.jsonl"
python3 -B evidence-collector/oscal.py --validate "$review_dir/run/oscal-assessment-results.json"
```

You'll see eight decisions in `audit.jsonl`. Find the analyst's denial, then check `dispatch.jsonl`. The mock server received the ticket read and the engineer's approved release to staging. The [runtime test](engineering/mcp-policy-gate/tests/test_demo.py) also catches duplicate calls and altered decisions.

[Portfolio overview](README.md) · [Engineering projects](engineering/README.md) · [Governance documents](portfolio/index.md)
