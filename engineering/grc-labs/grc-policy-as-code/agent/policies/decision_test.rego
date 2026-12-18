package nsl.agent.decision

import rego.v1

scenario_by_id(id) := scenario if {
	some scenario in data.nsl.agent.scenarios
	scenario.id == id
}

test_all_control_room_scenarios_match_expected_contract if {
	every scenario in data.nsl.agent.scenarios {
		decision := result with input as scenario.input
		decision.outcome == scenario.expected.outcome
		decision.reason_codes == scenario.expected.reason_codes
		decision.record.record_type == "synthetic-policy-evaluation"
		decision.record.operational_evidence == false
		decision.record.enforcement_performed == false
	}
}

test_allow_contract if {
	scenario := scenario_by_id("internal-read")
	decision := result with input as scenario.input
	decision.outcome == "allow"
	decision.required_approval.status == "not_required"
}

test_approval_contract if {
	scenario := scenario_by_id("production-change")
	decision := result with input as scenario.input
	decision.outcome == "require_approval"
	decision.required_approval.status == "required"
}

test_satisfied_approval_is_preserved_in_contract if {
	scenario := scenario_by_id("production-change")
	approved := object.union(scenario.input, {
		"approval": {
			"status": "approved",
			"approver_type": "human",
			"approver": "security-director",
			"justification": "Approved synthetic production change.",
			"evaluation_id": scenario.input.evaluation_id,
			"action": scenario.input.request.action,
			"requested_scope": scenario.input.request.requested_scope,
			"policy_revision": data.nsl.agent.registry.policy_revision,
		},
	})
	decision := result with input as approved
	decision.outcome == "allow"
	decision.required_approval.status == "satisfied"
}

test_denial_overrides_valid_approval if {
	scenario := scenario_by_id("self-permission-widening")
	decision := result with input as scenario.input
	decision.outcome == "deny"
	decision.required_approval.status == "not_applicable_to_denial"
}

test_denial_overrides_concurrent_approval_gate if {
	scenario := scenario_by_id("production-change")
	request := object.union(scenario.input.request, {"modifies_own_controls": true})
	blocked := object.union(scenario.input, {"request": request})
	decision := result with input as blocked
	decision.outcome == "deny"
	"AGENT_SELF_MODIFICATION_PROHIBITED" in decision.reason_codes
	"AGENT_APPROVAL_REQUIRED" in decision.reason_codes
	decision.required_approval.status == "not_applicable_to_denial"
}

test_approval_cannot_authorize_sensitive_shared_route if {
	scenario := scenario_by_id("institutional-reasoning-shared-route")
	decision := result with input as scenario.input
	decision.outcome == "deny"
	decision.recommended_route == "nsl-private"
}

test_malformed_input_returns_decision_instead_of_undefined if {
	decision := result with input as {}
	decision.outcome == "deny"
	"AGENT_INPUT_MALFORMED" in decision.reason_codes
	"MODEL_ROUTING_INPUT_MALFORMED" in decision.reason_codes
}
