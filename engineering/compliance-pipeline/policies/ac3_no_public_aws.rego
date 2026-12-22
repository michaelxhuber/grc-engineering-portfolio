# METADATA
# title: AC-3 - Access Enforcement (AWS S3 public access block)
# description: Every aws_s3_bucket must have a public access block with all four flags true.
# custom:
#   control_id: AC-3
#   framework: nist-800-53
#   severity: critical
#   remediation: Add aws_s3_bucket_public_access_block referencing the bucket, all four flags true.
package compliance.ac3_aws

import rego.v1

required_flags := {
	"block_public_acls",
	"block_public_policy",
	"ignore_public_acls",
	"restrict_public_buckets",
}

s3_buckets := [r |
	some r in input.configuration.root_module.resources
	r.type == "aws_s3_bucket"
]

pab_resources := [r |
	some r in input.configuration.root_module.resources
	r.type == "aws_s3_bucket_public_access_block"
]

bucket_addr(name) := sprintf("aws_s3_bucket.%s", [name])

pab_covers(pab, name) if {
	some ref in pab.expressions.bucket.references
	ref == bucket_addr(name)
}

pab_covers(pab, name) if {
	some ref in pab.expressions.bucket.references
	ref == sprintf("%s.id", [bucket_addr(name)])
}

pab_for(name) := pab if {
	some pab in pab_resources
	pab_covers(pab, name)
}

# Keep the lookup inside the positive check. A missing planned block or
# values object must make the check false, so the denial still runs.
complete_block(pab) if {
	addr := sprintf("aws_s3_bucket_public_access_block.%s", [pab.name])
	matches := [r | some r in input.planned_values.root_module.resources; r.address == addr]
	count(matches) == 1
	pv := matches[0]
	pv.type == "aws_s3_bucket_public_access_block"
	object.get(pv, "mode", "managed") == "managed"
	every flag in required_flags {
		pv.values[flag] == true
	}
}

has_plan_structure if {
	is_array(object.get(object.get(object.get(input, "configuration", {}), "root_module", {}), "resources", null))
	is_array(object.get(object.get(object.get(input, "planned_values", {}), "root_module", {}), "resources", null))
}

deny contains msg if {
	not has_plan_structure
	msg := "AC-3: Terraform plan JSON is missing configuration.root_module.resources or planned_values.root_module.resources (fail closed)."
}

deny contains msg if {
	some b in s3_buckets
	not pab_for(b.name)
	addr := bucket_addr(b.name)
	msg := sprintf("AC-3: %s has no matching aws_s3_bucket_public_access_block. Add one that references this bucket with all four flags true.", [addr])
}

deny contains msg if {
	some b in s3_buckets
	pab := pab_for(b.name)
	not complete_block(pab)
	addr := bucket_addr(b.name)
	msg := sprintf("AC-3: %s public access block does not set all four flags to true. Set block_public_acls, block_public_policy, ignore_public_acls, and restrict_public_buckets to true.", [addr])
}
