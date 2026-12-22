# METADATA
# title: SC-28 - Encryption at Rest (AWS S3)
# description: Every managed aws_s3_bucket must have a matching planned encryption configuration with an approved algorithm.
# custom:
#   control_id: SC-28
#   framework: nist-800-53
#   severity: high
#   remediation: Add a matching aws_s3_bucket_server_side_encryption_configuration with AES256 or AWS KMS encryption.
package compliance.sc28_aws

import data.compliance.plan_helpers as plan
import rego.v1

approved_algorithm(algorithm) if {
	algorithm in {"AES256", "aws:kms", "aws:kms:dsse"}
}

encryption_planned(address) if {
	resource := plan.planned_resource(address)
	resource.type == "aws_s3_bucket_server_side_encryption_configuration"
	rules := object.get(object.get(resource, "values", {}), "rule", [])
	some rule in rules
	defaults := object.get(rule, "apply_server_side_encryption_by_default", [])
	some encryption in defaults
	approved_algorithm(encryption.sse_algorithm)
}

has_encryption_configuration(bucket_address) if {
	some resource in plan.configuration_resources
	resource.type == "aws_s3_bucket_server_side_encryption_configuration"
	plan.references_resource(resource, bucket_address)
	encryption_planned(resource.address)
}

deny contains {
	"code": "PLAN_INPUT_MALFORMED",
	"control_id": "SC-28",
	"severity": "high",
	"resource": "terraform-plan",
	"msg": "Terraform plan input has missing or malformed configuration/planned resource trees.",
	"message": "Terraform plan input has missing or malformed configuration/planned resource trees.",
	"remediation": "Evaluate a complete `terraform show -json` document whose resource records include mode, address, type, and name.",
} if {
	not plan.valid_input
}

deny contains {
	"code": "SC28_ENCRYPTION_REQUIRED",
	"control_id": "SC-28",
	"severity": "high",
	"resource": address,
	"msg": sprintf("%s has no matching planned encryption configuration using AES256 or AWS KMS.", [address]),
	"message": sprintf("%s has no matching planned encryption configuration using AES256 or AWS KMS.", [address]),
	"remediation": "Add aws_s3_bucket_server_side_encryption_configuration referencing the bucket with AES256, aws:kms, or aws:kms:dsse.",
} if {
	plan.valid_input
	some bucket in plan.configuration_resources
	bucket.type == "aws_s3_bucket"
	address := plan.resource_address(bucket)
	not has_encryption_configuration(address)
}
