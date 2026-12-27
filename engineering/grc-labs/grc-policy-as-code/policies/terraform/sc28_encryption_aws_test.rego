package compliance.sc28_aws

import rego.v1

bucket := {"address": "aws_s3_bucket.primary", "mode": "managed", "type": "aws_s3_bucket", "name": "primary"}
encryption := {
	"address": "aws_s3_bucket_server_side_encryption_configuration.primary",
	"mode": "managed",
	"type": "aws_s3_bucket_server_side_encryption_configuration",
	"name": "primary",
	"expressions": {"bucket": {"references": ["aws_s3_bucket.primary.id"]}},
}

planned_bucket := object.union(bucket, {"values": {"tags_all": {}}})
planned_encryption := object.union(encryption, {"values": {
	"rule": [{"apply_server_side_encryption_by_default": [{"sse_algorithm": "AES256"}]}],
}})

compliant_input := {
	"configuration": {"root_module": {"resources": [bucket, encryption]}},
	"planned_values": {"root_module": {"resources": [planned_bucket, planned_encryption]}},
}

broken_input := {
	"configuration": {"root_module": {"resources": [bucket]}},
	"planned_values": {"root_module": {"resources": [planned_bucket]}},
}

test_compliant_bucket_passes if {
	count(deny) == 0 with input as compliant_input
}

test_unencrypted_bucket_denied if {
	some violation in deny with input as broken_input
	violation.code == "SC28_ENCRYPTION_REQUIRED"
	violation.resource == "aws_s3_bucket.primary"
	violation.remediation != ""
}

test_unapproved_or_missing_algorithm_denied if {
	invalid := object.union(planned_encryption, {"values": {"rule": [{"apply_server_side_encryption_by_default": [{"sse_algorithm": "ROT13"}]}]}})
	wrong_type := object.union(planned_encryption, {"type": "aws_s3_bucket"})
	every candidate in [invalid, wrong_type] {
		broken := object.union(compliant_input, {"planned_values": {"root_module": {"resources": [planned_bucket, candidate]}}})
		some violation in deny with input as broken
		violation.code == "SC28_ENCRYPTION_REQUIRED"
	}
}

test_child_module_bucket_is_evaluated if {
	child := {
		"configuration": {"root_module": {"resources": [], "module_calls": {"storage": {"module": {"resources": [bucket]}}}}},
		"planned_values": {"root_module": {"resources": [], "child_modules": [{"address": "module.storage", "resources": [planned_bucket]}]}},
	}
	some violation in deny with input as child
	violation.code == "SC28_ENCRYPTION_REQUIRED"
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
	some violation in deny with input as {"configuration": {"root_module": {"resources": [{}]}}, "planned_values": {"root_module": {"resources": []}}}
	violation.code == "PLAN_INPUT_MALFORMED"
}

# Root and nested module use the same names, as real plans do: relative in the configuration, full in the plan.
nested_input(module_resources, planned_resources) := {
	"configuration": {"root_module": {
		"resources": [bucket, encryption],
		"module_calls": {"a": {"module": {"module_calls": {"b": {"module": {"resources": module_resources}}}}}},
	}},
	"planned_values": {"root_module": {
		"resources": [planned_bucket, planned_encryption],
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
		violation.code == "SC28_ENCRYPTION_REQUIRED"
	}
	denied == {"module.a.module.b.aws_s3_bucket.primary"}
}

test_module_bucket_with_its_own_controls_passes if {
	count(deny) == 0 with input as nested_input([bucket, encryption], [planned_bucket, planned_encryption])
}
