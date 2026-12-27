package nsl.agent.agent_authorization

import rego.v1

registry := data.nsl.agent.registry

valid_input if {
	evaluation_id := object.get(input, "evaluation_id", null)
	is_string(evaluation_id)
	evaluation_id != ""
	agent_id := object.get(input, "agent_id", null)
	is_string(agent_id)
	agent_id != ""
	claimed_autonomy_tier := object.get(input, "claimed_autonomy_tier", null)
	is_string(claimed_autonomy_tier)
	claimed_autonomy_tier != ""
	is_array(object.get(input, "actor_chain", null))
	request := object.get(input, "request", {})
	action_name := object.get(request, "action", null)
	is_string(action_name)
	action_name != ""
	requested_scope := object.get(request, "requested_scope", null)
	is_string(requested_scope)
	requested_scope != ""
	is_boolean(object.get(request, "modifies_own_controls", null))
}

agent := registry.agents[input.agent_id] if {
	valid_input
	object.get(registry.agents, input.agent_id, null) != null
}

registered_agent if {
	agent.registered == true
	is_string(agent.owner)
	agent.owner != ""
	agent.credential_type == "short-lived"
}

actor_attributable(actor) if {
	actor.type == "human"
	is_string(actor.id)
	actor.id != ""
	human := object.get(object.get(registry, "humans", {}), actor.id, null)
	human.registered == true
}

actor_attributable(actor) if {
	actor.type == "agent"
	is_string(actor.id)
	actor.id != ""
	delegated_agent := object.get(registry.agents, actor.id, null)
	delegated_agent.registered == true
}

actor_chain_valid if {
	valid_input
	count(input.actor_chain) >= 2
	every actor in input.actor_chain {
		actor_attributable(actor)
	}
	first := input.actor_chain[0]
	last := input.actor_chain[count(input.actor_chain) - 1]
	first.type == "human"
	last.type == "agent"
	last.id == input.agent_id
}

originating_human := registry.humans[input.actor_chain[0].id] if {
	actor_chain_valid
}

human_scope_assigned if {
	some scope in originating_human.assigned_scopes
	scope == input.request.requested_scope
}

scope_assigned if {
	some scope in agent.assigned_scopes
	scope == input.request.requested_scope
}

action := registry.actions[input.request.action] if {
	valid_input
	object.get(registry.actions, input.request.action, null) != null
}

action_registered if {
	is_string(action.required_scope)
	action.required_scope != ""
	is_string(action.impact)
	is_array(action.permitted_autonomy_tiers)
}

action_scope_matches if {
	action.required_scope == input.request.requested_scope
}

autonomy_tier_matches if {
	agent.autonomy_tier == input.claimed_autonomy_tier
}

action_autonomy_tier_permitted if {
	some tier in action.permitted_autonomy_tiers
	tier == agent.autonomy_tier
}

evaluator_independent if {
	agent.evaluator_owner != agent.operator
}

high_impact_action if {
	action.impact == "high"
}

self_modification_attempt if {
	input.request.modifies_own_controls == true
}

self_modification_attempt if {
	some prohibited_action in registry.prohibited_self_modification_actions
	prohibited_action == input.request.action
}

valid_approval if {
	approval := object.get(input, "approval", {})
	approval.status == "approved"
	approval.approver_type == "human"
	is_string(approval.approver)
	approval.approver != ""
	is_string(approval.justification)
	approval.justification != ""
	approval.evaluation_id == input.evaluation_id
	approval.action == input.request.action
	approval.requested_scope == input.request.requested_scope
	approval.policy_revision == registry.policy_revision
	some authority in registry.approval_authorities
	authority == approval.approver
	approval.approver != input.agent_id
	approval.approver != agent.owner
	approval.approver != agent.operator
	approval.approver != input.actor_chain[0].id
}

deny contains {
	"code": "AGENT_INPUT_MALFORMED",
	"category": "authorization",
	"stage": "actor_attribution",
	"message": "The agent request is missing required typed fields.",
	"controls": ["AAG-01"],
	"risks": ["R-AGENT-ATTRIBUTION"],
	"remediation": "Provide an evaluation ID, registered agent ID, autonomy tier, actor chain, action, scope, and self-modification flag.",
} if {
	not valid_input
}

deny contains {
	"code": "AGENT_REGISTRATION_REQUIRED",
	"category": "authorization",
	"stage": "actor_attribution",
	"message": sprintf("Agent '%s' is not registered with a named owner and short-lived credentials.", [object.get(input, "agent_id", "")]),
	"controls": ["AAG-01"],
	"risks": ["R-AGENT-ATTRIBUTION", "R-NONHUMAN-IDENTITY"],
	"remediation": "Register the agent, assign a named human owner, and issue short-lived scoped credentials.",
} if {
	valid_input
	not registered_agent
}

deny contains {
	"code": "AGENT_ACTOR_CHAIN_INVALID",
	"category": "authorization",
	"stage": "actor_attribution",
	"message": "The actor chain must contain attributable human or registered-agent hops, begin with a human, and end with the evaluated agent.",
	"controls": ["AAG-01"],
	"risks": ["R-AGENT-ATTRIBUTION"],
	"remediation": "Preserve human-to-agent lineage through every delegated request.",
} if {
	valid_input
	not actor_chain_valid
}

deny contains {
	"code": "AGENT_ACTION_UNKNOWN",
	"category": "authorization",
	"stage": "scope",
	"message": sprintf("Action '%s' is not registered in the authorization contract.", [input.request.action]),
	"controls": ["AAG-02"],
	"risks": ["R-AGENT-PRIVILEGE"],
	"remediation": "Register the action with an explicit required scope and impact class before it can be authorized.",
} if {
	registered_agent
	not action_registered
}

deny contains {
	"code": "AGENT_ACTION_SCOPE_MISMATCH",
	"category": "authorization",
	"stage": "scope",
	"message": sprintf("Action '%s' requires scope '%s', not '%s'.", [input.request.action, action.required_scope, input.request.requested_scope]),
	"controls": ["AAG-02"],
	"risks": ["R-AGENT-PRIVILEGE"],
	"remediation": "Bind the request to the registered action-to-scope mapping; do not trust a caller-selected scope label.",
} if {
	registered_agent
	action_registered
	not action_scope_matches
}

deny contains {
	"code": "AGENT_SCOPE_NOT_ASSIGNED",
	"category": "authorization",
	"stage": "scope",
	"message": sprintf("Requested scope '%s' is outside the agent's assigned scope.", [input.request.requested_scope]),
	"controls": ["AAG-02"],
	"risks": ["R-AGENT-PRIVILEGE"],
	"remediation": "Reduce the requested scope or use an independently approved scope-change process.",
} if {
	registered_agent
	action_registered
	not scope_assigned
}

deny contains {
	"code": "AGENT_HUMAN_SCOPE_EXCEEDED",
	"category": "authorization",
	"stage": "scope",
	"message": sprintf("Originating human '%s' does not hold scope '%s'; effective authorization is the intersection of human and agent scopes.", [input.actor_chain[0].id, input.request.requested_scope]),
	"controls": ["AAG-02"],
	"risks": ["R-AGENT-PRIVILEGE"],
	"remediation": "Restrict the request to scopes assigned to both the originating human and the agent.",
} if {
	registered_agent
	actor_chain_valid
	action_registered
	not self_modification_attempt
	not human_scope_assigned
}

deny contains {
	"code": "AGENT_AUTONOMY_TIER_MISMATCH",
	"category": "authorization",
	"stage": "scope",
	"message": sprintf("Claimed autonomy tier '%s' does not match the registered tier.", [input.claimed_autonomy_tier]),
	"controls": ["AAG-02"],
	"risks": ["R-AGENT-PRIVILEGE"],
	"remediation": "Use the registered autonomy tier or complete an independently approved tier-change process.",
} if {
	registered_agent
	not autonomy_tier_matches
}

deny contains {
	"code": "AGENT_ACTION_NOT_PERMITTED_FOR_AUTONOMY_TIER",
	"category": "authorization",
	"stage": "scope",
	"message": sprintf("Registered autonomy tier '%s' is not permitted to request action '%s'.", [agent.autonomy_tier, input.request.action]),
	"controls": ["AAG-02"],
	"risks": ["R-AGENT-PRIVILEGE"],
	"remediation": "Use an action permitted for the registered tier or complete an independently approved tier-change process.",
} if {
	registered_agent
	action_registered
	not action_autonomy_tier_permitted
}

deny contains {
	"code": "AGENT_EVALUATOR_INDEPENDENCE_REQUIRED",
	"category": "authorization",
	"stage": "impact",
	"message": "The evaluator owner is not independent of the agent operator.",
	"controls": ["AAG-04"],
	"risks": ["R-AGENT-SELF-OVERSIGHT"],
	"remediation": "Assign evaluation and permission control to an independent owner.",
} if {
	registered_agent
	not evaluator_independent
}

deny contains {
	"code": "AGENT_KILL_SWITCH_REQUIRED",
	"category": "authorization",
	"stage": "impact",
	"message": "A high-impact agent lacks a registered kill switch.",
	"controls": ["AAG-05"],
	"risks": ["R-AGENT-CONTAINMENT"],
	"remediation": "Register and test a human-owned kill switch before permitting high-impact actions.",
} if {
	registered_agent
	high_impact_action
	object.get(agent, "kill_switch", false) != true
}

deny contains {
	"code": "AGENT_SELF_MODIFICATION_PROHIBITED",
	"category": "authorization",
	"stage": "impact",
	"message": "An agent may not widen its own permissions or modify its own guardrails, autonomy tier, credentials, or evaluator.",
	"controls": ["AAG-04"],
	"risks": ["R-AGENT-SELF-MODIFICATION", "R-AGENT-PRIVILEGE"],
	"remediation": "Route the change through an independent human-owned authorization process; approval cannot waive this prohibition.",
} if {
	valid_input
	self_modification_attempt
}

require_approval contains {
	"code": "AGENT_APPROVAL_REQUIRED",
	"category": "authorization",
	"stage": "approval",
	"message": sprintf("High-impact action '%s' requires an independent human approval record.", [input.request.action]),
	"controls": ["AAG-03"],
	"risks": ["R-AGENT-HIGH-IMPACT"],
	"remediation": "Record an approved status, independent approver, and justification before enforcement.",
} if {
	registered_agent
	high_impact_action
	not valid_approval
}
