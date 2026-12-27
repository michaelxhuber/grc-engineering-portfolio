package compliance.cm6_aws

import rego.v1

bucket := {"address": "aws_s3_bucket.primary", "mode": "managed", "type": "aws_s3_bucket", "name": "primary"}
versioning := {
	"address": "aws_s3_bucket_versioning.primary",
	"mode": "managed",
	"type": "aws_s3_bucket_versioning",
	"name": "primary",
	"expressions": {"bucket": {"references": ["aws_s3_bucket.primary.id"]}},
}

tags := {
	"Project": "northstar-grc",
	"Environment": "dev",
	"ManagedBy": "terraform",
	"ComplianceScope": "grc-policy-as-code",
}

planned_bucket := object.union(bucket, {"values": {"tags_all": tags}})
planned_versioning := object.union(versioning, {"values": {"versioning_configuration": [{"status": "Enabled"}]}})

compliant_input := {
	"configuration": {"root_module": {"resources": [bucket, versioning]}},
	"planned_values": {"root_module": {"resources": [planned_bucket, planned_versioning]}},
}

test_compliant_configuration_passes if {
	count(deny) == 0 with input as compliant_input
}

test_missing_tags_denied if {
	missing := object.union(object.remove(planned_bucket, {"values"}), {"values": {"tags_all": {"Project": "northstar-grc"}}})
	broken := object.union(compliant_input, {"planned_values": {"root_module": {"resources": [missing, planned_versioning]}}})
	some violation in deny with input as broken
	violation.code == "CM6_REQUIRED_TAGS_MISSING"
	contains(violation.message, "ComplianceScope")
	violation.remediation != ""
}

test_blank_tag_value_denied if {
	blank := object.union(planned_bucket, {"values": {"tags_all": object.union(tags, {"ComplianceScope": "  "})}})
	broken := object.union(compliant_input, {"planned_values": {"root_module": {"resources": [blank, planned_versioning]}}})
	some violation in deny with input as broken
	violation.code == "CM6_REQUIRED_TAGS_MISSING"
}

test_disabled_versioning_denied if {
	disabled := object.union(planned_versioning, {"values": {"versioning_configuration": [{"status": "Suspended"}]}})
	wrong_type := object.union(planned_versioning, {"type": "aws_s3_bucket"})
	every candidate in [disabled, wrong_type] {
		broken := object.union(compliant_input, {"planned_values": {"root_module": {"resources": [planned_bucket, candidate]}}})
		some violation in deny with input as broken
		violation.code == "CM6_VERSIONING_REQUIRED"
	}
}

test_child_module_bucket_is_evaluated if {
	child := {
		"configuration": {"root_module": {"resources": [], "module_calls": {"storage": {"module": {"resources": [bucket]}}}}},
		"planned_values": {"root_module": {"resources": [], "child_modules": [{"address": "module.storage", "resources": [planned_bucket]}]}},
	}
	codes := {violation.code | some violation in deny with input as child}
	"CM6_VERSIONING_REQUIRED" in codes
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
	some violation in deny with input as {"configuration": {"root_module": {"resources": {}}}, "planned_values": {"root_module": {"resources": []}}}
	violation.code == "PLAN_INPUT_MALFORMED"
}

test_planned_tags_accept_provider_or_direct_values if {
	every values in [{"tags_all": tags}, {"tags": tags}, {"tags": null, "tags_all": tags}] {
		planned := object.union(bucket, {"values": values})
		plan := object.union(compliant_input, {"planned_values": {"root_module": {"resources": [planned, planned_versioning]}}})
		count(deny) == 0 with input as plan
	}
}

test_planned_tags_require_a_bucket_with_readable_values if {
	every resources in [
		[planned_versioning],
		[bucket, planned_versioning],
		[object.union(bucket, {"values": null}), planned_versioning],
		[object.union(bucket, {"values": {"tags_all": null, "tags": tags}}), planned_versioning],
		[object.union(planned_bucket, {"values": {"tags_all": {"Project": false}}}), planned_versioning],
		[object.union(planned_bucket, {"type": "aws_s3_bucket_logging"}), planned_versioning],
	] {
		plan := object.union(compliant_input, {"planned_values": {"root_module": {"resources": resources}}})
		some violation in deny with input as plan
		violation.code == "CM6_REQUIRED_TAGS_MISSING"
		violation.resource == bucket.address
	}
}

# Root and nested module use the same names, as real plans do: relative in the configuration, full in the plan.
nested_input(module_resources, planned_resources) := {
	"configuration": {"root_module": {
		"resources": [bucket, versioning],
		"module_calls": {"a": {"module": {"module_calls": {"b": {"module": {"resources": module_resources}}}}}},
	}},
	"planned_values": {"root_module": {
		"resources": [planned_bucket, planned_versioning],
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
		violation.code == "CM6_VERSIONING_REQUIRED"
	}
	denied == {"module.a.module.b.aws_s3_bucket.primary"}
}

test_module_bucket_with_its_own_controls_passes if {
	count(deny) == 0 with input as nested_input([bucket, versioning], [planned_bucket, planned_versioning])
}
