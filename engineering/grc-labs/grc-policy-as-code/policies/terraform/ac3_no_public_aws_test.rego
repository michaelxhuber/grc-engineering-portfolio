package compliance.ac3_aws

import rego.v1

bucket := {"address": "aws_s3_bucket.primary", "mode": "managed", "type": "aws_s3_bucket", "name": "primary"}
pab := {
	"address": "aws_s3_bucket_public_access_block.primary",
	"mode": "managed",
	"type": "aws_s3_bucket_public_access_block",
	"name": "primary",
	"expressions": {"bucket": {"references": ["aws_s3_bucket.primary.id"]}},
}

planned_bucket := object.union(bucket, {"values": {"tags_all": {}}})
planned_pab := object.union(pab, {"values": {
	"block_public_acls": true,
	"block_public_policy": true,
	"ignore_public_acls": true,
	"restrict_public_buckets": true,
}})

compliant_input := {
	"configuration": {"root_module": {"resources": [bucket, pab]}},
	"planned_values": {"root_module": {"resources": [planned_bucket, planned_pab]}},
}

test_complete_pab_passes if {
	count(deny) == 0 with input as compliant_input
}

test_missing_pab_denied if {
	broken := {
		"configuration": {"root_module": {"resources": [bucket]}},
		"planned_values": {"root_module": {"resources": [planned_bucket]}},
	}
	some violation in deny with input as broken
	violation.code == "AC3_PUBLIC_ACCESS_BLOCK_REQUIRED"
	violation.remediation != ""
}

test_incomplete_pab_denied if {
	incomplete := object.union(planned_pab, {"values": object.union(planned_pab.values, {"block_public_policy": false})})
	wrong_type := object.union(planned_pab, {"type": "aws_s3_bucket"})
	every candidate in [incomplete, wrong_type] {
		broken := object.union(compliant_input, {"planned_values": {"root_module": {"resources": [planned_bucket, candidate]}}})
		some violation in deny with input as broken
		violation.code == "AC3_PUBLIC_ACCESS_BLOCK_REQUIRED"
	}
}

test_child_module_bucket_is_evaluated if {
	child := {
		"configuration": {"root_module": {"resources": [], "module_calls": {"storage": {"module": {"resources": [bucket]}}}}},
		"planned_values": {"root_module": {"resources": [], "child_modules": [{"address": "module.storage", "resources": [planned_bucket]}]}},
	}
	some violation in deny with input as child
	violation.code == "AC3_PUBLIC_ACCESS_BLOCK_REQUIRED"
}

test_data_source_is_not_evaluated if {
	data_bucket := object.union(bucket, {"mode": "data"})
	data_planned := object.union(planned_bucket, {"mode": "data"})
	data_input := {
		"configuration": {"root_module": {"resources": [data_bucket]}},
		"planned_values": {"root_module": {"resources": [data_planned]}},
	}
	count(deny) == 0 with input as data_input
}

test_missing_input_denied if {
	some violation in deny with input as {}
	violation.code == "PLAN_INPUT_MALFORMED"
}

test_malformed_resources_denied if {
	some violation in deny with input as {"configuration": {"root_module": {"resources": []}}, "planned_values": {"root_module": {"resources": [{}]}}}
	violation.code == "PLAN_INPUT_MALFORMED"
}

# Root and nested module use the same names, as real plans do: relative in the configuration, full in the plan.
nested_input(module_resources, planned_resources) := {
	"configuration": {"root_module": {
		"resources": [bucket, pab],
		"module_calls": {"a": {"module": {"module_calls": {"b": {"module": {"resources": module_resources}}}}}},
	}},
	"planned_values": {"root_module": {
		"resources": [planned_bucket, planned_pab],
		"child_modules": [{"address": "module.a", "child_modules": [{
			"address": "module.a.module.b",
			"resources": [object.union(resource, {"address": concat("", ["module.a.module.b.", resource.address])}) |
				some resource in planned_resources
			],
		}]}],
	}},
}

test_module_bucket_is_not_covered_by_root_controls if {
	denied := {violation.resource |
		some violation in deny with input as nested_input([bucket], [planned_bucket])
		violation.code == "AC3_PUBLIC_ACCESS_BLOCK_REQUIRED"
	}
	denied == {"module.a.module.b.aws_s3_bucket.primary"}
}

test_module_bucket_with_its_own_controls_passes if {
	count(deny) == 0 with input as nested_input([bucket, pab], [planned_bucket, planned_pab])
}
