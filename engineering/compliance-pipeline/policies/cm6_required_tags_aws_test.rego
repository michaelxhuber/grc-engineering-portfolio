package compliance.cm6_aws

import rego.v1

# Compliant: all four required tags present in tags_all.
compliant_input := {"planned_values": {"root_module": {"resources": [{
	"address": "aws_s3_bucket.primary",
	"type": "aws_s3_bucket",
	"values": {"tags_all": {
		"Project": "grc-challenge",
		"Environment": "dev",
		"ManagedBy": "terraform",
		"ComplianceScope": "grc-challenge",
	}},
}]}}}

# Non-compliant: only one tag present.
broken_input := {"planned_values": {"root_module": {"resources": [{
	"address": "aws_s3_bucket.primary",
	"type": "aws_s3_bucket",
	"values": {"tags_all": {"Project": "grc-challenge"}},
}]}}}

test_all_tags_present_passes if {
	count(deny) == 0 with input as compliant_input
}

test_missing_tags_denied if {
	count(deny) >= 1 with input as broken_input
}

test_empty_plan_fails_closed if {
	count(deny) == 1 with input as {}
}

test_planned_tags_accept_provider_or_direct_values if {
	bucket := compliant_input.planned_values.root_module.resources[0]
	tags := bucket.values.tags_all
	every values in [{"tags_all": tags}, {"tags": tags}, {"tags": null, "tags_all": tags}] {
		resource := object.union(object.remove(bucket, {"values"}), {"values": values})
		plan := {"planned_values": {"root_module": {"resources": [resource]}}}
		count(deny) == 0 with input as plan
	}
}

test_planned_tags_require_readable_values if {
	bucket := compliant_input.planned_values.root_module.resources[0]
	bare := object.remove(bucket, {"values"})
	every resource in [
		bare,
		{"type": "aws_s3_bucket"},
		object.union(bare, {"values": null}),
		object.union(bare, {"values": {"tags_all": null, "tags": bucket.values.tags_all}}),
		object.union(bare, {"values": {"tags": []}}),
		object.union(bucket, {"values": {"tags_all": {"Environment": null}}}),
		object.union(bucket, {"values": {"tags_all": object.union(bucket.values.tags_all, {"Project": ""})}}),
		object.union(bucket, {"values": {"tags_all": object.union(bucket.values.tags_all, {"Environment": "   "})}}),
	] {
		plan := {"planned_values": {"root_module": {"resources": [resource]}}}
		some msg in deny with input as plan
		contains(msg, "is missing required tags")
	}
}

test_planned_tags_require_a_matching_bucket if {
	bucket := compliant_input.planned_values.root_module.resources[0]
	configured := {"type": "aws_s3_bucket", "name": "primary"}
	config := {"configuration": {"root_module": {"resources": [configured]}}}
	every addr in ["aws_s3_bucket.primary", "aws_s3_bucket.primary[0]", "aws_s3_bucket.primary[\"logs\"]"] {
		planned := object.union(bucket, {"address": addr})
		plan := object.union(config, {"planned_values": {"root_module": {"resources": [planned]}}})
		count(deny) == 0 with input as plan
	}
	every resources in [
		[],
		[object.union(bucket, {"address": "aws_s3_bucket.log"})],
		[object.union(bucket, {"mode": "data"})],
		[object.union(bucket, {"type": "aws_s3_bucket_versioning"})],
	] {
		plan := object.union(config, {"planned_values": {"root_module": {"resources": resources}}})
		some msg in deny with input as plan
		contains(msg, "aws_s3_bucket.primary has no planned bucket")
	}
}
