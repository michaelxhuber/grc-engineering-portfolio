package nsl.agent.model_routing

import rego.v1

registry := data.nsl.agent.registry

valid_input if {
	request := object.get(input, "request", {})
	data_classification := object.get(request, "data_classification", null)
	is_string(data_classification)
	data_classification != ""
	task_sensitivity := object.get(request, "task_sensitivity", null)
	is_string(task_sensitivity)
	task_sensitivity != ""
	model_route := object.get(request, "model_route", null)
	is_string(model_route)
	model_route != ""
}

model := route if {
	valid_input
	route := registry.models[input.request.model_route]
	is_object(route)
}

data_classification_permitted if {
	some classification in model.permitted_data_classifications
	classification == input.request.data_classification
}

task_sensitivity_permitted if {
	some sensitivity in model.permitted_task_sensitivities
	sensitivity == input.request.task_sensitivity
}

retention_posture := object.get(model, "retention_posture", null)

retention_posture_approved if {
	is_string(retention_posture)
	some posture in registry.approved_retention_postures
	posture == retention_posture
}

private_route_required if {
	input.request.task_sensitivity == "institutional-judgment"
}

private_route_required if {
	input.request.data_classification in {"confidential", "restricted"}
}

approved_alternative_routes := sort([route_id |
	some route_id, route in registry.models
	route_id != input.request.model_route
	route.approved == true
	route.route_type == "private"
	route.retention_posture == "zero-retention"
	input.request.data_classification in route.permitted_data_classifications
	input.request.task_sensitivity in route.permitted_task_sensitivities
])

recommended_route := approved_alternative_routes[0] if {
	valid_input
	private_route_required
	count(approved_alternative_routes) > 0
}

deny contains {
	"code": "MODEL_ROUTING_INPUT_MALFORMED",
	"category": "routing",
	"stage": "routing",
	"message": "The routing request is missing data classification, task sensitivity, or model route.",
	"controls": ["AISC-01"],
	"risks": ["R-AI-DATA-EGRESS"],
	"remediation": "Classify both the data and task, then identify the requested model route.",
} if {
	not valid_input
}

deny contains {
	"code": "MODEL_ROUTE_UNKNOWN",
	"category": "routing",
	"stage": "routing",
	"message": sprintf("Model route '%s' is not registered.", [object.get(object.get(input, "request", {}), "model_route", "")]),
	"controls": ["AISC-01", "AISC-04"],
	"risks": ["R-AI-PROVENANCE", "R-AI-DATA-EGRESS"],
	"remediation": "Use a registered route with approved provenance, retention, and residency posture.",
} if {
	valid_input
	not model
}

deny contains {
	"code": "MODEL_PROVIDER_NOT_APPROVED",
	"category": "routing",
	"stage": "routing",
	"message": sprintf("Model route '%s' is registered but not approved.", [input.request.model_route]),
	"controls": ["AISC-01", "AISC-04"],
	"risks": ["R-AI-PROVENANCE", "R-AI-DATA-EGRESS"],
	"remediation": "Complete provider approval or select an approved route.",
} if {
	valid_input
	object.get(model, "approved", false) != true
}

deny contains {
	"code": "MODEL_RETENTION_POSTURE_UNKNOWN",
	"category": "routing",
	"stage": "routing",
	"message": sprintf("Retention posture '%v' is not in the approved routing contract.", [retention_posture]),
	"controls": ["AISC-01", "AISC-04"],
	"risks": ["R-AI-DATA-EGRESS", "R-AI-PROVENANCE"],
	"remediation": "Register an approved retention posture for the route before use.",
} if {
	valid_input
	model.approved == true
	not retention_posture_approved
}

deny contains {
	"code": "MODEL_DATA_CLASSIFICATION_NOT_PERMITTED",
	"category": "routing",
	"stage": "routing",
	"message": sprintf("Data classification '%s' is not permitted on route '%s'.", [input.request.data_classification, input.request.model_route]),
	"controls": ["AISC-01"],
	"risks": ["R-AI-DATA-EGRESS"],
	"remediation": "Minimize or reclassify the data, or use the approved private zero-retention route.",
} if {
	valid_input
	model.approved == true
	not data_classification_permitted
}

deny contains {
	"code": "MODEL_TASK_SENSITIVITY_NOT_PERMITTED",
	"category": "routing",
	"stage": "routing",
	"message": sprintf("Task sensitivity '%s' is not permitted on route '%s'.", [input.request.task_sensitivity, input.request.model_route]),
	"controls": ["AISC-01"],
	"risks": ["R-AI-INSTITUTIONAL-JUDGMENT"],
	"remediation": "Use a route approved for the task's sensitivity, independent of ordinary data classification.",
} if {
	valid_input
	model.approved == true
	not task_sensitivity_permitted
}

deny contains {
	"code": "MODEL_RETENTION_POSTURE_NOT_PERMITTED",
	"category": "routing",
	"stage": "routing",
	"message": sprintf("Retention posture '%v' is not permitted for data or task sensitivity requiring a zero-retention route.", [retention_posture]),
	"controls": ["AISC-01"],
	"risks": ["R-AI-DATA-EGRESS", "R-AI-INSTITUTIONAL-JUDGMENT"],
	"remediation": "Use an approved private route with a zero-retention posture; approval cannot waive this prohibition.",
} if {
	valid_input
	model.approved == true
	private_route_required
	retention_posture != "zero-retention"
}

deny contains {
	"code": "MODEL_SENSITIVE_DATA_PRIVATE_ROUTE_REQUIRED",
	"category": "routing",
	"stage": "routing",
	"message": sprintf("Data classification '%s' requires an approved private route.", [input.request.data_classification]),
	"controls": ["AISC-01"],
	"risks": ["R-AI-DATA-EGRESS"],
	"remediation": "Use an approved private, zero-retention route; approval cannot waive this prohibition.",
} if {
	valid_input
	input.request.data_classification in {"confidential", "restricted"}
	object.get(model, "route_type", null) != "private"
}

deny contains {
	"code": "MODEL_INSTITUTIONAL_JUDGMENT_PRIVATE_ROUTE_REQUIRED",
	"category": "routing",
	"stage": "routing",
	"message": "Sensitive institutional judgment requires a private route, even when its source data is only internal.",
	"controls": ["AISC-01"],
	"risks": ["R-AI-INSTITUTIONAL-JUDGMENT"],
	"remediation": "Route the task to nsl-private or another approved private, zero-retention route; approval cannot waive this prohibition.",
} if {
	valid_input
	input.request.task_sensitivity == "institutional-judgment"
	object.get(model, "route_type", null) != "private"
}
