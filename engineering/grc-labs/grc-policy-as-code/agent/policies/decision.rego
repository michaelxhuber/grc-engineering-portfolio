package nsl.agent.decision

import data.nsl.agent.agent_authorization
import data.nsl.agent.model_routing
import rego.v1

deny_reasons := agent_authorization.deny | model_routing.deny
approval_reasons := agent_authorization.require_approval
reason_set := deny_reasons | approval_reasons
reasons := sort([reason | some reason in reason_set])

outcome := "deny" if {
	count(deny_reasons) > 0
}

outcome := "require_approval" if {
	count(deny_reasons) == 0
	count(approval_reasons) > 0
}

outcome := "allow" if {
	count(deny_reasons) == 0
	count(approval_reasons) == 0
}

reason_codes := sort({reason.code | some reason in reasons})
matched_controls := sort({control | some reason in reasons; some control in reason.controls})
matched_risks := sort({risk | some reason in reasons; some risk in reason.risks})
remediation := sort({item | some reason in reasons; item := reason.remediation})

required_approval := {
	"status": "required",
	"action": object.get(object.get(input, "request", {}), "action", ""),
	"requirements": ["independent human approver", "explicit approved status", "recorded justification"],
} if {
	outcome == "require_approval"
}

required_approval := {
	"status": "satisfied",
	"action": object.get(object.get(input, "request", {}), "action", ""),
	"requirements": ["independent human approver", "explicit approved status", "recorded justification"],
} if {
	outcome == "allow"
	agent_authorization.high_impact_action
	agent_authorization.valid_approval
}

required_approval := {
	"status": "not_required",
	"action": object.get(object.get(input, "request", {}), "action", ""),
	"requirements": [],
} if {
	outcome == "allow"
	not agent_authorization.high_impact_action
}

required_approval := {
	"status": "not_applicable_to_denial",
	"action": object.get(object.get(input, "request", {}), "action", ""),
	"requirements": [],
} if {
	outcome == "deny"
}

recommended_route := model_routing.recommended_route

recommended_route := null if {
	not model_routing.recommended_route
}

stage_status(stage) := "fail" if {
	some reason in deny_reasons
	reason.stage == stage
}

stage_status(stage) := "gate" if {
	not some_denial_at_stage(stage)
	some reason in approval_reasons
	reason.stage == stage
}

stage_status(stage) := "pass" if {
	not some_denial_at_stage(stage)
	not some_approval_at_stage(stage)
}

some_denial_at_stage(stage) if {
	some reason in deny_reasons
	reason.stage == stage
}

some_approval_at_stage(stage) if {
	some reason in approval_reasons
	reason.stage == stage
}

stages := [
	{"id": "actor_attribution", "label": "Actor attribution", "status": stage_status("actor_attribution")},
	{"id": "scope", "label": "Scope", "status": stage_status("scope")},
	{"id": "routing", "label": "Routing", "status": stage_status("routing")},
	{"id": "impact", "label": "Impact", "status": stage_status("impact")},
	{"id": "approval", "label": "Approval", "status": stage_status("approval")},
	{"id": "decision", "label": "Decision", "status": outcome},
	{"id": "record", "label": "Record", "status": "synthetic"},
]

result := {
	"evaluation_id": object.get(input, "evaluation_id", "evaluation-missing"),
	"evaluated_at": object.get(input, "evaluated_at", null),
	"policy_revision": data.nsl.agent.registry.policy_revision,
	"outcome": outcome,
	"reason_codes": reason_codes,
	"reasons": reasons,
	"matched_controls": matched_controls,
	"matched_risks": matched_risks,
	"evaluated_controls": ["AAG-01", "AAG-02", "AAG-03", "AAG-04", "AAG-05", "AISC-01", "AISC-04"],
	"evaluated_risks": [
		"R-AGENT-ATTRIBUTION",
		"R-AGENT-CONTAINMENT",
		"R-AGENT-HIGH-IMPACT",
		"R-AGENT-PRIVILEGE",
		"R-AGENT-SELF-MODIFICATION",
		"R-AI-DATA-EGRESS",
		"R-AI-INSTITUTIONAL-JUDGMENT",
		"R-AI-PROVENANCE",
	],
	"required_approval": required_approval,
	"remediation": remediation,
	"recommended_route": recommended_route,
	"stages": stages,
	"record": {
		"record_type": "synthetic-policy-evaluation",
		"operational_evidence": false,
		"enforcement_performed": false,
	},
}
