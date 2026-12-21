# AWS plan review

[Check the report reader’s access](#can-the-report-reader-read-more-than-one-file) or follow the original S3 encryption review below.

## Does the plan encrypt both S3 buckets?

A six-week GRC Engineering Club project used a primary S3 bucket and a log bucket to demonstrate four NIST SP 800-53 controls. The AWS resources were torn down the same day. You can still reproduce the decision to accept or reject a proposed configuration from the committed Terraform plans.

### Follow one control from configuration to evidence

1. **Configure.** [Terraform](terraform/main.tf) configures server-side encryption on both buckets for SC-28.
2. **Check.** The [Rego policy](policies/sc28_encryption_aws.rego) checks each planned bucket for a matching encryption resource. Compare the [passing plan](plan.json) with the [broken SC-28 fixture](evidence/plan-broken-sc28.json) using the [local commands](README.md#run-the-checks).
3. **Test missing evidence.** [CI](../../.github/workflows/checks.yml) runs nine S3 policy tests with OPA. It checks that all three Conftest gates accept the passing plan and each rejects an empty plan. It also checks that the broken SC-28 fixture is rejected.
4. **Inspect the evidence link.** The [OSCAL profile](oscal/profiles/grc-pipeline-profile/profile.json) selects four controls. The [component definition](oscal/component-definitions/my-pipeline/component-definition.json) links their implementations to the original signed evidence bundle.

### What a reviewer can verify

The three plan gates cover encryption (SC-28), public access blocking (AC-3) and required tag keys (CM-6). Access logging (AU-3) is visible in Terraform and has no separate plan gate.

The [original signing workflow](ci/grc-gate.yml) stored the bundle as an external CI artifact. The repository includes the [signing record](evidence/week4-acceptance.md) and [verifier](verify-evidence.sh). Verifying the signature requires the [original bundle and sidecars](README.md#historical-evidence). The OSCAL links alone cannot establish that the artifact is available or intact.

The [CloudTrail and Security Hub capture](evidence/week5-acceptance.md) records a single observation. Current CI checks the committed fixtures and makes no live AWS queries.

## Can the report reader read more than one file?

A reporting job needs the fourth-quarter figures. Its role should read one CSV file. Would the proposed policy also cover other reports?

### 1. Risk

A reviewer can see `s3:GetObject` and assume the grant is narrow because it only permits reads. If the resource is `*`, the statement also covers other objects, including files the job has no reason to read.

### 2. Requirement

For this example, the [access rule](../../isms-templates/access-control-rules.md) (A.5.15) permits the `report-reader` role to call `s3:GetObject` only on the approved report. The [information access restriction](../../isms-templates/sensitive-information-access-management.md) (A.8.3) limits that permission to `arn:aws:s3:::example-finance-reports/quarterly/q4.csv`.

### 3. Implementation

The [Rego policy](policies/iam_aws.rego) reads the [Terraform change list](https://developer.hashicorp.com/terraform/internals/json-format#change-representation) and parses the proposed inline role policy. It compares every `Allow` action and resource with the approved pair. A wildcard in a `Deny` statement grants nothing.

The example accepts only this role’s inline policies. It rejects managed policy attachments, including [AdministratorAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AdministratorAccess.html). An attachment ARN alone cannot demonstrate the narrow grant.

### 4. Test

[Run the comparison](README.md#reproduce-the-iam-decision) with Python and Conftest. The [fixture test](tests/test_iam_gate.py) verifies that changing only `Resource` produces the second plan.

| Plan | Resource | Expected decision |
|---|---|---|
| [Scoped](evidence/plan-iam-scoped.json) | The exact Q4 object ARN | Accept |
| [Wildcard](evidence/plan-iam-wildcard.json) | `*` | Reject the resource grant |

The [policy tests](policies/iam_aws_test.rego) also change the action, add an administrator attachment and remove required evidence. Missing or unknown grants must fail.

### 5. Evidence

Open `plan-iam-wildcard.conftest.json`. The failure names the role policy and the field that exceeded the approved scope. In `oscal-assessment-results.json`, follow each finding to its observation. Each observation links to the plan, Rego policy and raw decision with SHA-256 digests.

### 6. Assessment

I would accept the scoped grant for this job and reject the wildcard grant. The negative test passes when Conftest rejects the exact mutation. The wildcard plan still receives `not-satisfied` for both objectives. The [control mappings](../../traceability.json) mark both checks as partial.

### 7. Limitation

This is a plan-time check for one workload. It requires exact spelling. Other IAM resource types, conditional statements and incomplete plans fail the check and need manual review.

The check skips resource-based policies, including an S3 bucket policy (`aws_s3_bucket_policy`) in the same plan. A passing result also says nothing about other policies already attached to the role. For a live review, I would inspect effective permissions and verify that the role can read the approved file and cannot read a different report.
