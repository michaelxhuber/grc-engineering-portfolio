# AWS case study · Does the plan encrypt both S3 buckets?

A six-week GRC Engineering Club project used a primary S3 bucket and a log bucket to demonstrate four NIST SP 800-53 controls. The AWS resources were torn down the same day. You can still reproduce the decision to accept or reject a proposed configuration from the committed Terraform plans.

## Follow one control from configuration to evidence

1. **Configure.** [Terraform](terraform/main.tf) configures server-side encryption on both buckets for SC-28.
2. **Check.** The [Rego policy](policies/sc28_encryption_aws.rego) checks each planned bucket for a matching encryption resource. Compare the [passing plan](plan.json) with the [broken SC-28 fixture](evidence/plan-broken-sc28.json) using the [local commands](README.md#run-the-checks).
3. **Test missing evidence.** [CI](../../.github/workflows/checks.yml) runs nine OPA tests. It checks that all three Conftest gates accept the passing plan and each rejects an empty plan. It also checks that the broken SC-28 fixture is rejected.
4. **Inspect the evidence link.** The [OSCAL profile](oscal/profiles/grc-pipeline-profile/profile.json) selects four controls. The [component definition](oscal/component-definitions/my-pipeline/component-definition.json) links their implementations to the original signed evidence bundle.

## What a reviewer can verify

The three plan gates cover encryption (SC-28), public access blocking (AC-3) and required tag keys (CM-6). Access logging (AU-3) is visible in Terraform and has no separate plan gate.

The [original signing workflow](ci/grc-gate.yml) stored the bundle as an external CI artifact. The repository includes the [signing record](evidence/week4-acceptance.md) and [verifier](verify-evidence.sh). Verifying the signature requires the [original bundle and sidecars](README.md#historical-evidence). The OSCAL links alone cannot establish that the artifact is available or intact.

The [CloudTrail and Security Hub capture](evidence/week5-acceptance.md) records a single observation. Current CI checks the committed fixtures and makes no live AWS queries.
