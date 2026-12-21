package compliance.iam_aws

import rego.v1

read_grant := {"Effect": "Allow", "Action": "s3:GetObject", "Resource": "arn:aws:s3:::example-finance-reports/quarterly/q4.csv"}
addr := "module.reports.aws_iam_role_policy.reader"

role_policy(items) := {
	"type": "aws_iam_role_policy", "mode": "managed", "address": addr,
	"change": {
		"actions": ["update"], "after_unknown": {"id": true},
		"after": {"role": "report-reader", "policy": json.marshal({"Statement": items})},
	},
}

decision(changes) := reasons if {
	reasons := deny with input as {"resource_changes": changes}
}

test_scoped_read_and_explicit_deny if {
	block := {"Effect": "Deny", "Action": "*", "Resource": "*"}
	count(decision([role_policy([read_grant, block])])) == 0
	count(decision([role_policy(read_grant)])) == 0
}

test_wildcard_action if {
	every action in ["*", "s3:*", ["s3:GetObject", "*"], "s3:PutObject"] {
		changed := object.union(read_grant, {"Action": action})
		decision([role_policy([read_grant, changed])]) == {sprintf("IAM: %s grants Action outside the approved scope", [addr])}
	}
}

test_wildcard_resource if {
	every resource in ["*", ["arn:aws:s3:::example-finance-reports/quarterly/q4.csv", "*"], "arn:aws:s3:::example-finance-reports/*", "arn:aws:s3:::example-finance-reports/private.csv"] {
		changed := object.union(read_grant, {"Resource": resource})
		decision([role_policy(changed)]) == {sprintf("IAM: %s grants Resource outside the approved scope", [addr])}
	}
}

test_managed_attachments_cannot_hide_behind_a_scoped_policy if {
	every kind in ["aws_iam_role_policy_attachment", "aws_iam_group_policy_attachment", "aws_iam_user_policy_attachment", "aws_iam_policy_attachment"] {
		attachment := {
			"address": sprintf("%s.admin", [kind]), "mode": "managed", "type": kind,
			"change": {"actions": ["delete", "create"], "after": {"policy_arn": "arn:aws:iam::aws:policy/AdministratorAccess"}},
		}
		decision([role_policy(read_grant), attachment]) == {sprintf("IAM: %s attaches a managed policy outside the approved grant", [attachment.address])}
	}
}

test_empty_plan_fails_closed if {
	every plan in [
		{}, {"resource_changes": []}, {"resource_changes": null}, {"resource_changes": [{}]},
		{"complete": false, "resource_changes": [role_policy(read_grant)]},
		{"deferred_changes": [{}], "resource_changes": [role_policy(read_grant)]},
		{"errored": true, "resource_changes": [role_policy(read_grant)]},
	] {
		reasons := deny with input as plan
		count(reasons) > 0
	}
}

test_unknown_or_malformed_policy_fails_closed if {
	good := role_policy(read_grant)
	every change in [
		{"after_unknown": {"role": true}}, {"after_unknown": {"policy": true}}, {"after": {"policy": null}},
		{"after": {"policy": json.marshal({"Version": "bad", "Statement": read_grant})}},
		{"after": {"policy": "{"}}, {"after": {"policy": "{}"}}, {"after": {"role": "other"}}, {"after": null},
	] {
		bad := object.union(good, {"change": change})
		count(decision([good, bad])) > 0
	}
}

test_incomplete_statements_fail_closed if {
	every stmt in [
		{"Condition": 42}, {"action": "*"}, {"Effect": null}, {"Action": []}, {"Resource": null}, {"Action": [42]}, {"Effect": "unknown"}, {"NotResource": "*"}, {"NotAction": "*"},
	] {
		bad := object.union(read_grant, stmt)
		count(decision([role_policy([read_grant, bad])])) > 0
	}
}

test_no_grant_fails_closed if {
	every items in [[{"Effect": "Allow", "Action": "s3:GetObject"}], [{"Effect": "Allow", "Resource": "*"}], [], [{"Effect": "Deny", "Resource": "*", "Action": "*"}]] {
		count(decision([role_policy(items)])) > 0
	}
}

test_delete_is_not_a_grant if {
	deleted := object.union(role_policy(read_grant), {"change": {"actions": ["delete"], "after": null}})
	count(decision([deleted])) > 0
	count(decision([deleted, role_policy(read_grant)])) == 0
}

test_unsupported_iam_change_fails_closed if {
	other := object.union(role_policy(read_grant), {"type": "aws_iam_policy", "address": "aws_iam_policy.extra"})
	count(decision([role_policy(read_grant), other])) > 0
}
