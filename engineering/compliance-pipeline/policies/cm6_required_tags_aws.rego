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

effective_tags(res) := object.keys(object.get(res.values, "tags_all", object.get(res.values, "tags", {})))

deny contains msg if {
	some res in planned_resources
	taggable_types[res.type]
	missing := required - effective_tags(res)
	count(missing) > 0
	msg := sprintf("CM-6: %s is missing required tags %v. Add Project, Environment, ManagedBy, and ComplianceScope (provider default_tags is enough).", [res.address, missing])
}
