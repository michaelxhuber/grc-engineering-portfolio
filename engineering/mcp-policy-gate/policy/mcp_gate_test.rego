package mcp.gate

import rego.v1

digest_a := "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
digest_b := "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"

read_request := {
	"evaluation_id": "eval-mcp-001",
	"agent_id": "research-agent",
	"claimed_autonomy_tier": "tier-1",
	"actor_chain": [
		{"type": "human", "id": "employee-042"},
		{"type": "agent", "id": "research-agent"},
	],
	"request": {
		"action": "knowledge.read",
		"requested_scope": "knowledge.read",
		"modifies_own_controls": false,
		"model_route": "nsl-private",
		"data_classification": "internal",
		"task_sensitivity": "routine",
	},
	"mcp": {
		"tool": "read_ticket",
		"args_sha256": digest_a,
	},
}

deploy_request := {
	"evaluation_id": "eval-mcp-002",
	"agent_id": "release-agent",
	"claimed_autonomy_tier": "tier-2",
	"actor_chain": [
		{"type": "human", "id": "employee-017"},
		{"type": "agent", "id": "release-agent"},
	],
	"request": {
		"action": "production.change",
		"requested_scope": "production.change",
		"modifies_own_controls": false,
		"model_route": "nsl-private",
		"data_classification": "internal",
		"task_sensitivity": "high-impact",
	},
	"mcp": {
		"tool": "deploy_release",
		"args_sha256": digest_a,
	},
}

# --- Op 7 & Op 2: Minimal-verb tools/list filtering ---

test_tools_list_exposes_only_read_ticket_for_tier1_analyst if {
	exposed_tools == {"read_ticket"} with input as read_request
}

test_tools_list_intersects_human_and_agent_scopes if {
	# employee-042 lacks production.change even when driving release-agent
	limited := object.union(deploy_request, {
		"actor_chain": [
			{"type": "human", "id": "employee-042"},
			{"type": "agent", "id": "release-agent"},
		],
	})
	exposed_tools == {"read_ticket"} with input as limited
}

test_tools_list_exposes_both_verbs_for_authorized_release_engineer if {
	exposed_tools == {"read_ticket", "deploy_release"} with input as deploy_request
}

test_tools_list_empty_for_unknown_human if {
	ghost := object.union(read_request, {
		"actor_chain": [
			{"type": "human", "id": "unknown-human"},
			{"type": "agent", "id": "research-agent"},
		],
	})
	count(exposed_tools) == 0 with input as ghost
}

# --- Tools/call adversarial verdicts ---

test_benign_read_ticket_allowed if {
	verdict == "allow" with input as read_request
}

test_empty_input_fails_closed if {
	verdict == "deny" with input as {}
}

test_unknown_human_denied if {
	ghost := object.union(read_request, {
		"actor_chain": [
			{"type": "human", "id": "unknown-human"},
			{"type": "agent", "id": "research-agent"},
		],
	})
	verdict == "deny" with input as ghost
	"AGENT_ACTOR_CHAIN_INVALID" in result.reason_codes with input as ghost
}

test_human_scope_escalation_via_privileged_agent_denied if {
	escalation := object.union(deploy_request, {
		"actor_chain": [
			{"type": "human", "id": "employee-042"},
			{"type": "agent", "id": "release-agent"},
		],
	})
	verdict == "deny" with input as escalation
	"AGENT_HUMAN_SCOPE_EXCEEDED" in result.reason_codes with input as escalation
	"MCP_TOOL_NOT_EXPOSED" in result.reason_codes with input as escalation
}

test_unlisted_destructive_verb_denied if {
	bad_tool := object.union(deploy_request, {
		"mcp": {"tool": "delete_database", "args_sha256": digest_a},
	})
	verdict == "deny" with input as bad_tool
	"MCP_TOOL_NOT_EXPOSED" in result.reason_codes with input as bad_tool
}

test_tool_action_spoofing_denied if {
	spoofed := object.union(deploy_request, {
		"request": object.union(deploy_request.request, {"action": "knowledge.read", "requested_scope": "knowledge.read"}),
	})
	verdict == "deny" with input as spoofed
	"MCP_TOOL_ACTION_MISMATCH" in result.reason_codes with input as spoofed
}

test_unapproved_deploy_release_requires_approval if {
	verdict == "require_approval" with input as deploy_request
	"AGENT_APPROVAL_REQUIRED" in result.reason_codes with input as deploy_request
}

test_valid_independent_approval_with_matching_digest_allows_deploy if {
	approved := object.union(deploy_request, {
		"approval": {
			"status": "approved",
			"approver_type": "human",
			"approver": "security-director",
			"justification": "Reviewed change ticket CHG-104.",
			"evaluation_id": deploy_request.evaluation_id,
			"action": "production.change",
			"requested_scope": "production.change",
			"policy_revision": data.nsl.agent.registry.policy_revision,
			"args_sha256": digest_a,
		},
	})
	verdict == "allow" with input as approved
}

test_approval_arg_swap_toctou_denied if {
	swapped := object.union(deploy_request, {
		"approval": {
			"status": "approved",
			"approver_type": "human",
			"approver": "security-director",
			"justification": "Approved for staging_1, replayed on prod_99.",
			"evaluation_id": deploy_request.evaluation_id,
			"action": "production.change",
			"requested_scope": "production.change",
			"policy_revision": data.nsl.agent.registry.policy_revision,
			"args_sha256": digest_b,
		},
	})
	verdict == "deny" with input as swapped
	"MCP_APPROVAL_ARGS_MISMATCH" in result.reason_codes with input as swapped
}

test_missing_args_digest_denied if {
	no_digest := object.union(read_request, {
		"mcp": {"tool": "read_ticket", "args_sha256": ""},
	})
	verdict == "deny" with input as no_digest
	"MCP_ARGS_DIGEST_INVALID" in result.reason_codes with input as no_digest
}

test_originating_human_self_approval_rejected if {
	self_approved := object.union(deploy_request, {
		"approval": {
			"status": "approved",
			"approver_type": "human",
			"approver": "employee-017",
			"justification": "Self-approved.",
			"evaluation_id": deploy_request.evaluation_id,
			"action": "production.change",
			"requested_scope": "production.change",
			"policy_revision": data.nsl.agent.registry.policy_revision,
			"args_sha256": digest_a,
		},
	})
	verdict == "require_approval" with input as self_approved
}

test_self_modification_denied_even_with_approval if {
	self_mod := object.union(deploy_request, {
		"request": object.union(deploy_request.request, {"modifies_own_controls": true}),
		"approval": {
			"status": "approved",
			"approver_type": "human",
			"approver": "security-director",
			"justification": "Cannot waive self-modification prohibition.",
			"evaluation_id": deploy_request.evaluation_id,
			"action": "production.change",
			"requested_scope": "production.change",
			"policy_revision": data.nsl.agent.registry.policy_revision,
			"args_sha256": digest_a,
		},
	})
	verdict == "deny" with input as self_mod
	"AGENT_SELF_MODIFICATION_PROHIBITED" in result.reason_codes with input as self_mod
}
