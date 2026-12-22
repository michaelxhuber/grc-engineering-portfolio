# METADATA
# title: CM-6 - Configuration Settings (AWS required tags and versioning)
# description: Managed S3 buckets must carry non-empty compliance tags and have versioning enabled.
# custom:
#   control_id: CM-6
#   framework: nist-800-53
#   severity: medium
#   remediation: Add non-empty required tags through provider default_tags and enable aws_s3_bucket_versioning.
package compliance.cm6_aws

import data.compliance.plan_helpers as plan
import rego.v1

required_tags := {"Project", "Environment", "ManagedBy", "ComplianceScope"}

# A configured bucket without planned values has no proven tags.
present_tags(address) := {tag |
	resource := plan.planned_resource(address)
	resource.type == "aws_s3_bucket"
	is_object(resource.values)
	tags := object.get(resource.values, "tags_all", object.get(resource.values, "tags", {}))
	is_object(tags)
	some tag, value in tags
	is_string(value)
	trim_space(value) != ""
}

versioning_enabled(bucket_address) if {
	some configured in plan.configuration_resources
	configured.type == "aws_s3_bucket_versioning"
	plan.references_resource(configured, bucket_address)
	planned := plan.planned_resource(configured.address)
	planned.type == "aws_s3_bucket_versioning"
	values := object.get(planned, "values", {})
	configurations := object.get(values, "versioning_configuration", [])
	some configuration in configurations
	configuration.status == "Enabled"
}

deny contains {
	"code": "PLAN_INPUT_MALFORMED",
	"control_id": "CM-6",
	"severity": "medium",
	"resource": "terraform-plan",
	"msg": "Terraform plan input has missing or malformed configuration/planned resource trees.",
	"message": "Terraform plan input has missing or malformed configuration/planned resource trees.",
	"remediation": "Evaluate a complete `terraform show -json` document whose resource records include mode, address, type, and name.",
} if {
	not plan.valid_input
}

deny contains {
	"code": "CM6_REQUIRED_TAGS_MISSING",
	"control_id": "CM-6",
	"severity": "medium",
	"resource": address,
	"msg": sprintf("%s is missing required non-empty tags: %s.", [address, concat(", ", sort(missing))]),
	"message": sprintf("%s is missing required non-empty tags: %s.", [address, concat(", ", sort(missing))]),
	"remediation": "Set non-empty Project, Environment, ManagedBy, and ComplianceScope values through provider default_tags or resource tags.",
} if {
	plan.valid_input
	some bucket in plan.configuration_resources
	bucket.type == "aws_s3_bucket"
	address := plan.resource_address(bucket)
	missing := required_tags - present_tags(address)
	count(missing) > 0
}

deny contains {
	"code": "CM6_VERSIONING_REQUIRED",
	"control_id": "CM-6",
	"severity": "medium",
	"resource": address,
	"msg": sprintf("%s does not have versioning enabled.", [address]),
	"message": sprintf("%s does not have versioning enabled.", [address]),
	"remediation": "Add aws_s3_bucket_versioning referencing the bucket with status set to Enabled.",
} if {
	plan.valid_input
	some bucket in plan.configuration_resources
	bucket.type == "aws_s3_bucket"
	address := plan.resource_address(bucket)
	not versioning_enabled(address)
}
