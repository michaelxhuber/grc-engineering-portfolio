# One workload, one approved permission. Evaluate the flat resource_changes
# list so policies in child modules are checked too.
package compliance.iam_aws

import rego.v1

approved := {
	"Action": "s3:GetObject",
	"Resource": "arn:aws:s3:::example-finance-reports/quarterly/q4.csv",
}

valid_plan if {
	is_array(input.resource_changes)
	object.get(input, "errored", false) == false
	object.get(input, "complete", true) == true
	object.get(input, "deferred_changes", []) == []
	every r in input.resource_changes {
		r.mode in {"managed", "data"}
		is_string(r.address)
		trim_space(r.address) != ""
		is_string(r.type)
		trim_space(r.type) != ""
		r.change.actions in {["no-op"], ["create"], ["update"], ["read"], ["delete"], ["delete", "create"], ["create", "delete"]}
	}
}

iam_changes := [r |
	some r in input.resource_changes
	r.mode == "managed"
	startswith(r.type, "aws_iam_")
	r.change.actions != ["delete"]
]

deny contains "IAM: expected a complete Terraform plan with an IAM change" if {
	not valid_plan
}

deny contains "IAM: no IAM grant to assess" if {
	valid_plan
	count(iam_changes) == 0
}

# A policy ARN does not establish its effective permissions. Reject all
# attachments, including AdministratorAccess and opaque customer policies.
deny contains msg if {
	some r in iam_changes
	endswith(r.type, "_policy_attachment")
	msg := sprintf("IAM: %s attaches a managed policy outside the approved grant", [r.address])
}

deny contains msg if {
	some r in iam_changes
	r.type != "aws_iam_role_policy"
	not endswith(r.type, "_policy_attachment")
	msg := sprintf("IAM: %s is outside the supported role policy review", [r.address])
}

as_list(x) := x if is_array(x)

else := [x]

valid_statement(s) if {
	s.Effect in {"Allow", "Deny"}
	count(object.keys(s) - {"Sid", "Effect", "Action", "Resource"}) == 0
	is_string(object.get(s, "Sid", ""))
	every key in {"Action", "Resource"} {
		values := as_list(s[key])
		count(values) > 0
		every v in values {
			is_string(v)
			trim_space(v) != ""
		}
	}
}

statements(change) := items if {
	change.after.role == "report-reader"
	unknown := object.get(change, "after_unknown", {})
	is_object(unknown)
	object.get(unknown, "role", false) == false
	object.get(unknown, "policy", false) == false
	raw := change.after.policy
	is_string(raw)
	json.is_valid(raw)
	doc := json.unmarshal(raw)
	is_object(doc)
	count(object.keys(doc) - {"Version", "Statement"}) == 0
	object.get(doc, "Version", "2012-10-17") == "2012-10-17"
	items := as_list(doc.Statement)
	every s in items { valid_statement(s) }
	some grant in items
	grant.Effect == "Allow"
}

deny contains msg if {
	some r in iam_changes
	r.type == "aws_iam_role_policy"
	not statements(r.change)
	msg := sprintf("IAM: %s needs a known report-reader policy with explicit grants", [r.address])
}

deny contains msg if {
	some r in iam_changes
	r.type == "aws_iam_role_policy"
	some s in statements(r.change)
	s.Effect == "Allow"
	some key, expected in approved
	some value in as_list(s[key])
	value != expected
	msg := sprintf("IAM: %s grants %s outside the approved scope", [r.address, key])
}
