package nsl.agent.model_routing

import rego.v1

base_input := data.nsl.agent.scenarios[0].input

test_approved_route_passes if {
	count(deny) == 0 with input as base_input
}

test_missing_routing_input_fails_closed if {
	some reason in deny with input as {}
	reason.code == "MODEL_ROUTING_INPUT_MALFORMED"
}

test_empty_route_fails_closed if {
	request := object.union(base_input.request, {"model_route": ""})
	broken := object.union(base_input, {"request": request})
	some reason in deny with input as broken
	reason.code == "MODEL_ROUTING_INPUT_MALFORMED"
}

test_unknown_route_denied if {
	request := object.union(base_input.request, {"model_route": "not-registered"})
	broken := object.union(base_input, {"request": request})
	some reason in deny with input as broken
	reason.code == "MODEL_ROUTE_UNKNOWN"
}

test_unapproved_provider_denied if {
	request := object.union(base_input.request, {"model_route": "unapproved-lab", "data_classification": "public"})
	broken := object.union(base_input, {"request": request})
	some reason in deny with input as broken
	reason.code == "MODEL_PROVIDER_NOT_APPROVED"
}

test_unknown_retention_posture_denied_on_otherwise_permitted_route if {
	some reason in deny with input as base_input with data.nsl.agent.registry.models["shared-frontier"].retention_posture as "unknown"
	reason.code == "MODEL_RETENTION_POSTURE_UNKNOWN"
}

test_restricted_data_denied_on_shared_route if {
	request := object.union(base_input.request, {"data_classification": "restricted"})
	broken := object.union(base_input, {"request": request})
	some reason in deny with input as broken
	reason.code == "MODEL_DATA_CLASSIFICATION_NOT_PERMITTED"
	some private_reason in deny with input as broken
	private_reason.code == "MODEL_SENSITIVE_DATA_PRIVATE_ROUTE_REQUIRED"
	route := recommended_route with input as broken
	route == "nsl-private"
}

test_sensitive_data_still_requires_private_route_when_shared_route_is_overpermissive if {
	request := object.union(base_input.request, {"data_classification": "restricted"})
	broken := object.union(base_input, {"request": request})
	some reason in deny
		with input as broken
		with data.nsl.agent.registry.models["shared-frontier"].permitted_data_classifications as ["public", "internal", "restricted"]
		with data.nsl.agent.registry.models["shared-frontier"].retention_posture as "zero-retention"
	reason.code == "MODEL_SENSITIVE_DATA_PRIVATE_ROUTE_REQUIRED"
}

test_institutional_judgment_denied_on_shared_route if {
	sensitive := data.nsl.agent.scenarios[3].input
	codes := {reason.code | some reason in deny with input as sensitive}
	codes == {
		"MODEL_INSTITUTIONAL_JUDGMENT_PRIVATE_ROUTE_REQUIRED",
		"MODEL_RETENTION_POSTURE_NOT_PERMITTED",
		"MODEL_TASK_SENSITIVITY_NOT_PERMITTED",
	}
	route := recommended_route with input as sensitive
	route == "nsl-private"
}

test_institutional_judgment_allowed_on_private_route if {
	sensitive := data.nsl.agent.scenarios[3].input
	request := object.union(sensitive.request, {"model_route": "nsl-private"})
	private := object.union(sensitive, {"request": request})
	count(deny) == 0 with input as private
}

test_sensitive_private_route_requires_zero_retention if {
	sensitive := data.nsl.agent.scenarios[3].input
	request := object.union(sensitive.request, {"model_route": "nsl-private"})
	private := object.union(sensitive, {"request": request})
	some reason in deny with input as private with data.nsl.agent.registry.models["nsl-private"].retention_posture as "provider-managed-30-day"
	reason.code == "MODEL_RETENTION_POSTURE_NOT_PERMITTED"
}

test_missing_provider_approval_denied if {
	incomplete := object.remove(registry.models["shared-frontier"], {"approved"})
	some reason in deny with input as base_input with model as incomplete
	reason.code == "MODEL_PROVIDER_NOT_APPROVED"
}

test_sensitive_data_denied_when_route_type_is_missing if {
	request := object.union(base_input.request, {"model_route": "nsl-private", "data_classification": "confidential"})
	incomplete := object.remove(registry.models["nsl-private"], {"route_type"})
	some reason in deny with input as object.union(base_input, {"request": request}) with model as incomplete
	reason.code == "MODEL_SENSITIVE_DATA_PRIVATE_ROUTE_REQUIRED"
}

test_institutional_judgment_denied_when_route_type_is_missing if {
	sensitive := data.nsl.agent.scenarios[3].input
	request := object.union(sensitive.request, {"model_route": "nsl-private"})
	incomplete := object.remove(registry.models["nsl-private"], {"route_type"})
	some reason in deny with input as object.union(sensitive, {"request": request}) with model as incomplete
	reason.code == "MODEL_INSTITUTIONAL_JUDGMENT_PRIVATE_ROUTE_REQUIRED"
}

test_missing_retention_posture_denied if {
	incomplete := object.remove(registry.models["shared-frontier"], {"retention_posture"})
	some reason in deny with input as base_input with model as incomplete
	reason.code == "MODEL_RETENTION_POSTURE_UNKNOWN"
}

test_missing_model_catalogue_denied if {
	incomplete := object.remove(registry, {"models"})
	some reason in deny with input as base_input with registry as incomplete
	reason.code == "MODEL_ROUTE_UNKNOWN"
}

test_missing_retention_posture_cannot_match_null_allowlist_entry if {
	incomplete := object.remove(registry.models["shared-frontier"], {"retention_posture"})
	some reason in deny with input as base_input with model as incomplete with data.nsl.agent.registry.approved_retention_postures as [null]
	reason.code == "MODEL_RETENTION_POSTURE_UNKNOWN"
}
