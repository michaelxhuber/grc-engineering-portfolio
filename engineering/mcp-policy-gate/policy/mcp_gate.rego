# METADATA
# title: MCP Policy Gate — Minimal-Verb & Runtime Authorization Contract
# description: Reuses nsl.agent.decision and nsl.agent.agent_authorization to filter MCP tools/list
#   to the intersection of human and agent scopes (ART-AF60662E Ops 1-5, 7) and enforce fail-closed
#   tools/call verdicts bound to canonical argument digests.
package mcp.gate

import data.nsl.agent.agent_authorization
import data.nsl.agent.decision
import rego.v1

catalog := data.mcp.tool_catalog
registry := data.nsl.agent.registry

# Minimal-verb tools/list filter (ART-AF60662E Op 7 + Op 2 intersection):
# A tool is exposed only if the agent is registered, the actor chain starts with a
# registered human, both hold the tool's required scope, and the agent's autonomy tier
# permits the tool's bound action. Absent verbs cannot be attempted at all.
exposed_tools contains tool_name if {
	some tool_name, spec in catalog
	agent_authorization.registered_agent
	agent_authorization.actor_chain_valid
	human := registry.humans[input.actor_chain[0].id]
	agent := registry.agents[input.agent_id]
	act := registry.actions[spec.action]
	some h_scope in human.assigned_scopes
	h_scope == spec.required_scope
	some a_scope in agent.assigned_scopes
	a_scope == spec.required_scope
	some tier in act.permitted_autonomy_tiers
	tier == agent.autonomy_tier
}

mcp_input := object.get(input, "mcp", {})
requested_tool := object.get(mcp_input, "tool", "")
args_sha256 := object.get(mcp_input, "args_sha256", "")

valid_sha256(val) if {
	is_string(val)
	regex.match(`^[0-9a-f]{64}$`, val)
}

tool_call_denies contains {
	"code": "MCP_ARGS_DIGEST_INVALID",
	"stage": "mcp_gate",
	"message": "MCP tool call is missing a valid 64-hex canonical args_sha256 digest.",
	"controls": ["AAG-03"],
} if {
	not valid_sha256(args_sha256)
}

tool_call_denies contains {
	"code": "MCP_TOOL_NOT_EXPOSED",
	"stage": "mcp_gate",
	"message": sprintf("Tool '%s' is not in the minimal exposed verb set for this human and agent.", [requested_tool]),
	"controls": ["AAG-02"],
} if {
	not exposed_tools[requested_tool]
}

tool_call_denies contains {
	"code": "MCP_TOOL_ACTION_MISMATCH",
	"stage": "mcp_gate",
	"message": sprintf("Tool '%s' requires action '%s', not '%s'.", [requested_tool, catalog[requested_tool].action, object.get(object.get(input, "request", {}), "action", "")]),
	"controls": ["AAG-02"],
} if {
	spec := catalog[requested_tool]
	object.get(object.get(input, "request", {}), "action", "") != spec.action
}

# Bind approval strictly to the canonical args_sha256 to block arg-swap TOCTOU.
tool_call_denies contains {
	"code": "MCP_APPROVAL_ARGS_MISMATCH",
	"stage": "approval",
	"message": "Approval token args_sha256 does not match the canonical request args_sha256 (TOCTOU blocked).",
	"controls": ["AAG-03"],
} if {
	approval := object.get(input, "approval", null)
	approval != null
	object.get(approval, "status", "") == "approved"
	valid_sha256(args_sha256)
	object.get(approval, "args_sha256", "") != args_sha256
}

all_denies := decision.deny_reasons | tool_call_denies

# Fail-closed verdict reusing nsl.agent.decision without duplicating authorization rules.
default verdict := "deny"

verdict := "deny" if {
	count(all_denies) > 0
}

verdict := "require_approval" if {
	count(all_denies) == 0
	decision.outcome == "require_approval"
}

verdict := "allow" if {
	count(all_denies) == 0
	decision.outcome == "allow"
}

result := {
	"verdict": verdict,
	"exposed_tools": sort([t | some t in exposed_tools]),
	"reason_codes": sort({r.code | some r in (all_denies | decision.approval_reasons)}),
	"decision_outcome": decision.outcome,
	"policy_revision": registry.policy_revision,
}
