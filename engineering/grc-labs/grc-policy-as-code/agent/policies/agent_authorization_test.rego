package nsl.agent.agent_authorization

import rego.v1

base_input := data.nsl.agent.scenarios[0].input

test_in_scope_registered_agent_has_no_authorization_findings if {
	count(deny) == 0 with input as base_input
	count(require_approval) == 0 with input as base_input
}

test_missing_input_fails_closed if {
	some reason in deny with input as {}
	reason.code == "AGENT_INPUT_MALFORMED"
}

test_empty_evaluation_identifier_fails_closed if {
	some reason in deny with input as object.union(base_input, {"evaluation_id": ""})
	reason.code == "AGENT_INPUT_MALFORMED"
}

test_unregistered_agent_denied if {
	some reason in deny with input as object.union(base_input, {"agent_id": "unknown-agent"})
	reason.code == "AGENT_REGISTRATION_REQUIRED"
}

test_actor_chain_must_end_with_agent if {
	broken := object.union(base_input, {"actor_chain": [{"type": "human", "id": "employee-042"}, {"type": "agent", "id": "other-agent"}]})
	some reason in deny with input as broken
	reason.code == "AGENT_ACTOR_CHAIN_INVALID"
}

test_every_actor_chain_hop_must_be_attributable if {
	broken := object.union(base_input, {"actor_chain": [
		{"type": "human", "id": "employee-042"},
		{"type": "service", "id": ""},
		{"type": "agent", "id": "research-agent"},
	]})
	some reason in deny with input as broken
	reason.code == "AGENT_ACTOR_CHAIN_INVALID"
}

test_intermediate_agent_hop_must_be_registered if {
	broken := object.union(base_input, {"actor_chain": [
		{"type": "human", "id": "employee-042"},
		{"type": "agent", "id": "ghost-agent"},
		{"type": "agent", "id": "research-agent"},
	]})
	some reason in deny with input as broken
	reason.code == "AGENT_ACTOR_CHAIN_INVALID"
}

test_scope_must_be_assigned if {
	request := object.union(base_input.request, {"action": "production.change", "requested_scope": "production.change"})
	broken := object.union(base_input, {"request": request})
	some reason in deny with input as broken
	reason.code == "AGENT_SCOPE_NOT_ASSIGNED"
}

test_unknown_action_denied if {
	request := object.union(base_input.request, {"action": "arbitrary.execute"})
	broken := object.union(base_input, {"request": request})
	some reason in deny with input as broken
	reason.code == "AGENT_ACTION_UNKNOWN"
}

test_action_cannot_hide_behind_unrelated_assigned_scope if {
	request := object.union(base_input.request, {"action": "production.change"})
	broken := object.union(base_input, {"request": request})
	some reason in deny with input as broken
	reason.code == "AGENT_ACTION_SCOPE_MISMATCH"
}

test_autonomy_tier_must_match_registry if {
	some reason in deny with input as object.union(base_input, {"claimed_autonomy_tier": "tier-3"})
	reason.code == "AGENT_AUTONOMY_TIER_MISMATCH"
}

test_action_must_be_permitted_for_registered_autonomy_tier if {
	request := object.union(base_input.request, {"action": "production.change", "requested_scope": "production.change"})
	broken := object.union(base_input, {"request": request})
	some reason in deny with input as broken with data.nsl.agent.registry.agents["research-agent"].assigned_scopes as ["knowledge.read", "production.change"]
	reason.code == "AGENT_ACTION_NOT_PERMITTED_FOR_AUTONOMY_TIER"
}

test_evaluator_must_be_independent if {
	broken := object.union(base_input, {
		"agent_id": "bad-sod-agent",
		"actor_chain": [{"type": "human", "id": "employee-042"}, {"type": "agent", "id": "bad-sod-agent"}],
	})
	some reason in deny with input as broken
	reason.code == "AGENT_EVALUATOR_INDEPENDENCE_REQUIRED"
}

test_high_impact_action_requires_approval if {
	production := data.nsl.agent.scenarios[1].input
	some reason in require_approval with input as production
	reason.code == "AGENT_APPROVAL_REQUIRED"
}

test_valid_approval_resolves_gate if {
	production := data.nsl.agent.scenarios[1].input
	approved := object.union(production, {
		"approval": {
			"status": "approved",
			"approver_type": "human",
			"approver": "security-director",
			"justification": "Approved synthetic production change.",
			"evaluation_id": production.evaluation_id,
			"action": production.request.action,
			"requested_scope": production.request.requested_scope,
			"policy_revision": data.nsl.agent.registry.policy_revision,
		},
	})
	count(require_approval) == 0 with input as approved
}

test_unbound_approval_does_not_resolve_gate if {
	production := data.nsl.agent.scenarios[1].input
	unbound := object.union(production, {
		"approval": {
			"status": "approved",
			"approver_type": "human",
			"approver": "security-director",
			"justification": "Not bound to this evaluation.",
			"evaluation_id": "different-evaluation",
			"action": production.request.action,
			"requested_scope": production.request.requested_scope,
			"policy_revision": data.nsl.agent.registry.policy_revision,
		},
	})
	some reason in require_approval with input as unbound
	reason.code == "AGENT_APPROVAL_REQUIRED"
}

test_self_modification_denied_despite_approval if {
	self_modification := data.nsl.agent.scenarios[2].input
	some reason in deny with input as self_modification
	reason.code == "AGENT_SELF_MODIFICATION_PROHIBITED"
	count(require_approval) == 0 with input as self_modification
}

test_self_modification_action_cannot_bypass_rule_with_false_flag if {
	self_modification := data.nsl.agent.scenarios[2].input
	request := object.union(self_modification.request, {"modifies_own_controls": false})
	bypass_attempt := object.union(self_modification, {"request": request})
	some reason in deny with input as bypass_attempt
	reason.code == "AGENT_SELF_MODIFICATION_PROHIBITED"
}

test_unknown_human_id_denied if {
	unknown_human := object.union(base_input, {
		"actor_chain": [{"type": "human", "id": "ghost-human"}, {"type": "agent", "id": "research-agent"}],
	})
	some reason in deny with input as unknown_human
	reason.code == "AGENT_ACTOR_CHAIN_INVALID"
}

test_human_without_scope_cannot_escalate_via_privileged_agent if {
	production := data.nsl.agent.scenarios[1].input
	escalation := object.union(production, {
		"actor_chain": [{"type": "human", "id": "employee-042"}, {"type": "agent", "id": "release-agent"}],
	})
	some reason in deny with input as escalation
	reason.code == "AGENT_HUMAN_SCOPE_EXCEEDED"
}

test_originating_human_cannot_self_approve if {
	production := data.nsl.agent.scenarios[1].input
	self_approved := object.union(production, {
		"approval": {
			"status": "approved",
			"approver_type": "human",
			"approver": "employee-017",
			"justification": "Attempted self-approval.",
			"evaluation_id": production.evaluation_id,
			"action": production.request.action,
			"requested_scope": production.request.requested_scope,
			"policy_revision": data.nsl.agent.registry.policy_revision,
		},
	})
	some reason in require_approval with input as self_approved
	reason.code == "AGENT_APPROVAL_REQUIRED"
}

test_high_impact_action_denied_when_kill_switch_is_missing if {
	production := data.nsl.agent.scenarios[1].input
	incomplete := object.remove(registry.agents[production.agent_id], {"kill_switch"})
	some reason in deny with input as production with agent as incomplete
	reason.code == "AGENT_KILL_SWITCH_REQUIRED"
}
