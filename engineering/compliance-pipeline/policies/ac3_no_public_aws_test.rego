package compliance.ac3_aws

import rego.v1

# Compliant: bucket plus a public access block with all four flags true.
compliant_input := {
	"configuration": {"root_module": {"resources": [
		{"type": "aws_s3_bucket", "name": "primary", "expressions": {}},
		{
			"type": "aws_s3_bucket_public_access_block",
			"name": "primary",
			"expressions": {"bucket": {"references": ["aws_s3_bucket.primary.id"]}},
		},
	]}},
	"planned_values": {"root_module": {"resources": [{
		"address": "aws_s3_bucket_public_access_block.primary",
		"type": "aws_s3_bucket_public_access_block",
		"values": {
			"block_public_acls": true,
			"block_public_policy": true,
			"ignore_public_acls": true,
			"restrict_public_buckets": true,
		},
	}]}},
}

# Non-compliant: a bucket with no public access block at all.
broken_input := {
	"configuration": {"root_module": {"resources": [
		{"type": "aws_s3_bucket", "name": "primary", "expressions": {}},
	]}},
	"planned_values": {"root_module": {"resources": []}},
}

test_complete_pab_passes if {
	count(deny) == 0 with input as compliant_input
}

test_missing_pab_denied if {
	count(deny) == 1 with input as broken_input
}

test_empty_plan_fails_closed if {
	count(deny) == 1 with input as {}
}

test_planned_block_accepts_complete_evidence if {
	block := compliant_input.planned_values.root_module.resources[0]
	other := object.union(block, {"address": "aws_s3_bucket_public_access_block.log"})
	every resources in [[block], [block, other], [other, block]] {
		plan := object.union(compliant_input, {"planned_values": {"root_module": {"resources": resources}}})
		count(deny) == 0 with input as plan
	}
}

test_planned_block_requires_all_four_booleans if {
	block := compliant_input.planned_values.root_module.resources[0]
	every resources in [
		[],
		[object.union(block, {"address": "aws_s3_bucket_public_access_block.log"})],
		[object.union(block, {"type": "aws_s3_bucket"})],
		[object.union(block, {"mode": "data"})],
		[block, object.union(block, {"values": null})],
		[object.remove(block, {"values"})],
		[object.union(block, {"values": null})],
		[object.union(block, {"values": {"block_public_acls": "true"}})],
		[object.union(block, {"values": {"restrict_public_buckets": false}})],
	] {
		plan := object.union(compliant_input, {"planned_values": {"root_module": {"resources": resources}}})
		some msg in deny with input as plan
		startswith(msg, "AC-3: aws_s3_bucket.primary public access block")
	}
}
