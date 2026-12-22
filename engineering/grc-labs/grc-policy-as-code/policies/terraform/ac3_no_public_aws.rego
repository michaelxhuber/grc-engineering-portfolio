# METADATA
# title: AC-3 - Access Enforcement (AWS S3 public access block)
# description: Every managed aws_s3_bucket must have a public access block with all four flags true.
# custom:
#   control_id: AC-3
#   framework: nist-800-53
#   severity: critical
#   remediation: Add aws_s3_bucket_public_access_block referencing the bucket, all four flags true.
package compliance.ac3_aws

import data.compliance.plan_helpers as plan
import rego.v1

complete_public_access_block(bucket_address) if {
	some configured in plan.configuration_resources
	configured.type == "aws_s3_bucket_public_access_block"
	plan.references_resource(configured, bucket_address)
	planned := plan.planned_resource(configured.address)
	planned.type == "aws_s3_bucket_public_access_block"
	values := object.get(planned, "values", {})
	values.block_public_acls == true
	values.block_public_policy == true
	values.ignore_public_acls == true
	values.restrict_public_buckets == true
}

deny contains {
	"code": "PLAN_INPUT_MALFORMED",
	"control_id": "AC-3",
	"severity": "critical",
	"resource": "terraform-plan",
	"msg": "Terraform plan input has missing or malformed configuration/planned resource trees.",
	"message": "Terraform plan input has missing or malformed configuration/planned resource trees.",
	"remediation": "Evaluate a complete `terraform show -json` document whose resource records include mode, address, type, and name.",
} if {
	not plan.valid_input
}

deny contains {
	"code": "AC3_PUBLIC_ACCESS_BLOCK_REQUIRED",
	"control_id": "AC-3",
	"severity": "critical",
	"resource": address,
	"msg": sprintf("%s does not have a complete four-flag public access block.", [address]),
	"message": sprintf("%s does not have a complete four-flag public access block.", [address]),
	"remediation": "Reference the bucket from aws_s3_bucket_public_access_block and set all four public-access flags to true.",
} if {
	plan.valid_input
	some bucket in plan.configuration_resources
	bucket.type == "aws_s3_bucket"
	address := plan.resource_address(bucket)
	not complete_public_access_block(address)
}
