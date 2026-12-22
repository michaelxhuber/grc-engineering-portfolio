# AWS Compliance-as-Code Pipeline

This historical six-week GRC Engineering Club demonstration implemented four NIST SP 800-53 controls on two S3 buckets. The AWS resources were torn down the same day. A separate [IAM example](CASE-STUDY.md#can-the-report-reader-read-more-than-one-file) uses synthetic plans for one report reader. Both reviews run offline.

The [repository workflow](../../.github/workflows/checks.yml) runs 24 OPA tests (14 S3 and ten IAM) and checks four Conftest namespaces. The S3 and IAM fixtures model different workloads. Run each against its own rules.

## S3 controls and checks

| Control | [Terraform configuration](terraform/main.tf) | Plan check |
|---|---|---|
| SC-28 | Server-side encryption on both buckets | [Matching encryption resource](policies/sc28_encryption_aws.rego) for each bucket |
| AC-3 | All four public access block flags enabled on both buckets | [Matching block and public access flags](policies/ac3_no_public_aws.rego) |
| CM-6 | Four default tags on both buckets and versioning on the primary bucket | [Required tag keys](policies/cm6_required_tags_aws.rego) only. Versioning has no separate check. |
| AU-3 | Access logs sent to a dedicated log bucket | Terraform configuration only. No Conftest gate. |

## Run the checks

From this directory, run the policy tests and the passing plan with OPA and Conftest. Neither requires AWS credentials.

```bash
opa test policies/ -v --fail-on-empty
conftest test --policy policies \
  --namespace compliance.sc28_aws \
  --namespace compliance.ac3_aws \
  --namespace compliance.cm6_aws plan.json
```

Replace `plan.json` with [the broken encryption plan](evidence/plan-broken-sc28.json) to see SC-28 fail. Run `python3 check_s3.py` to reproduce CI. Each namespace must return the expected decision for the passing plan, the broken plan and an empty JSON object. The check verifies the exit code, input file, policy and exact reasons for denial.

## Reproduce the IAM decision

From this directory, use Python 3 and Conftest to run both synthetic plans. Choose a new output directory for each run.

```bash
python3 oscal/assess_iam.py --out iam-review
```

The [runner](oscal/assess_iam.py) expects a pass for the scoped plan and a specific resource denial for the wildcard plan. It saves the policy, both input plans, both raw Conftest reports and `oscal-assessment-results.json`. Omit `--out` for a temporary run. CI adds `--schema` with the pinned NIST 1.2.2 Assessment Results schema and installs `jsonschema` and `regex` for that step.

To inspect the denial directly, run this command. Expect exit code 1 and a message naming `aws_iam_role_policy.report_reader` and `Resource`.

```bash
conftest test --policy policies/iam_aws.rego --namespace compliance.iam_aws evidence/plan-iam-wildcard.json
```

## Historical evidence

The [case study](CASE-STUDY.md) covers the four controls in [OSCAL](oscal/), the original [signing workflow](ci/grc-gate.yml) and the [CloudTrail and Security Hub capture](evidence/week5-acceptance.md). The signing workflow is a reference copy. The signed bundle was an external CI artifact.

If you have the original `grc-evidence-signed` artifact, extract `evidence.tar.gz`, `evidence.tar.gz.sha256`, `evidence.sigstore.json` and `evidence.identity.txt` together in this directory. With Cosign installed, run `./verify-evidence.sh evidence.tar.gz`. The verifier prints `CHAIN INTACT` only after the checksum and signature checks pass.
