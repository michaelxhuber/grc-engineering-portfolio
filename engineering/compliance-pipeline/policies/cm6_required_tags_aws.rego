# METADATA
# title: CM-6 - Configuration Settings (AWS required tags)
# description: Taggable resources must carry the four required compliance tags.
# custom:
#   control_id: CM-6
#   framework: nist-800-53
#   severity: medium
#   remediation: Add the missing tags or rely on provider default_tags.
package compliance.cm6_aws

import rego.v1

required := {"Project", "Environment", "ManagedBy", "ComplianceScope"}

# Week 1 tags live on S3 buckets via provider default_tags (merged into tags_all).
taggable_types := {"aws_s3_bucket"}

planned_resources := object.get(object.get(input, "planned_values", {}), "root_module", {"resources": []}).resources

# Missing or malformed values yield an empty set. An undefined function
# result would suppress the denial. Prefer tags_all when it is present.
effective_tags(res) := {key |
	is_object(res.values)
	tags := object.get(res.values, "tags_all", object.get(res.values, "tags", {}))
	is_object(tags)
	some key in required
	is_string(tags[key])
	trim_space(tags[key]) != ""
}

has_plan_structure if {
	is_array(object.get(object.get(object.get(input, "planned_values", {}), "root_module", {}), "resources", null))
}

deny contains msg if {
	not has_plan_structure
	msg := "CM-6: Terraform plan JSON is missing planned_values.root_module.resources (fail closed)."
}

planned_buckets := {split(res.address, "[")[0] |
	some res in planned_resources
	taggable_types[res.type]
	object.get(res, "mode", "managed") == "managed"
}

deny contains msg if {
	has_plan_structure
	some res in input.configuration.root_module.resources
	taggable_types[res.type]
	object.get(res, "mode", "managed") == "managed"
	addr := sprintf("aws_s3_bucket.%s", [res.name])
	not addr in planned_buckets
	msg := sprintf("CM-6: %s has no planned bucket to check for required tags.", [addr])
}

deny contains msg if {
	some res in planned_resources
	taggable_types[res.type]
	missing := required - effective_tags(res)
	count(missing) > 0
	addr := object.get(res, "address", "unnamed S3 bucket")
	msg := sprintf("CM-6: %s is missing required tags %v. Add Project, Environment, ManagedBy, and ComplianceScope (provider default_tags is enough).", [addr, missing])
}
