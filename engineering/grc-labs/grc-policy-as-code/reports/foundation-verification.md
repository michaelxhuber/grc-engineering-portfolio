# Synthetic Terraform Policy Verification

Record type: synthetic verification summary

Operational assurance evidence: no

## Observed local result

- Terraform 1.15.8 formatted and validated the authored configuration.
- The generated synthetic plan contained 11 S3-related resources.
- OPA 1.18.2 passed 22 of 22 Terraform-policy tests, including child modules, data-source exclusion, blank tags, and missing or malformed input.
- Conftest 0.68.2 allowed the compliant plan.
- Four temporary mutations were denied with their expected codes:
  - `SC28_ENCRYPTION_REQUIRED`
  - `AC3_PUBLIC_ACCESS_BLOCK_REQUIRED`
  - `CM6_REQUIRED_TAGS_MISSING`
  - `CM6_VERSIONING_REQUIRED`

The binary plan and plan JSON were created in a temporary directory and deleted after evaluation. Only a plan digest and synthetic policy-result record are retained locally or as CI artifacts.

## Claim boundary

This verifies deterministic behavior against synthetic configuration and plan data. It does not prove that an AWS control is deployed, operating, or effective in a real account.
