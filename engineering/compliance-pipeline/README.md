# AWS Compliance-as-Code Pipeline

This historical six-week GRC Engineering Club demonstration implemented four NIST SP 800-53 controls on two S3 buckets. The AWS resources were torn down the same day. The [repository workflow](../../.github/workflows/checks.yml) runs nine OPA tests and three Conftest gates against committed Terraform plan fixtures. It does not deploy infrastructure or inspect a live AWS account.

## Controls and checks

| Control | [Terraform configuration](terraform/main.tf) | Plan check |
|---|---|---|
| SC-28 | Server-side encryption on both buckets | [Matching encryption resource](policies/sc28_encryption_aws.rego) for each bucket |
| AC-3 | All four public access block flags enabled on both buckets | [Matching block and public access flags](policies/ac3_no_public_aws.rego) |
| CM-6 | Four default tags on both buckets and versioning on the primary bucket | [Required tag keys](policies/cm6_required_tags_aws.rego) only. Versioning has no separate check. |
| AU-3 | Access logs sent to a dedicated log bucket | Terraform configuration only. No Conftest gate. |

## Run the checks

From this directory, run the policy tests and the passing plan with OPA and Conftest. Neither requires AWS credentials.

```bash
opa test policies/ -v
conftest test --policy policies \
  --namespace compliance.sc28_aws \
  --namespace compliance.ac3_aws \
  --namespace compliance.cm6_aws plan.json
```

Replace `plan.json` with [the broken encryption plan](evidence/plan-broken-sc28.json) to see SC-28 fail. CI also checks that each gate rejects an empty JSON object (`{}`).

## Historical evidence

The [case study](CASE-STUDY.md) covers the four controls in [OSCAL](oscal/), the original [signing workflow](ci/grc-gate.yml) and the [CloudTrail and Security Hub capture](evidence/week5-acceptance.md). The signing workflow is a reference copy. The signed bundle was an external CI artifact.

If you have the original `grc-evidence-signed` artifact, extract `evidence.tar.gz`, `evidence.tar.gz.sha256`, `evidence.sigstore.json` and `evidence.identity.txt` together in this directory. With Cosign installed, run `./verify-evidence.sh evidence.tar.gz`. The verifier prints `CHAIN INTACT` only after the checksum and signature checks pass.
