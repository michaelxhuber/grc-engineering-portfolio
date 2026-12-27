from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Iterable

from iam_audit.models import Finding, Inventory

ADMIN_POLICY_ARNS = {
    "arn:aws:iam::aws:policy/AdministratorAccess",
}

ALL_ACTIONS = {"*", "*:*"}  # IAM treats both as every action

UNUSED_DAYS = 90
KEY_MAX_AGE_DAYS = 90
PASSWORD_MIN_LENGTH = 14

SEVERITY_RANK = {"critical": 0, "high": 1, "medium": 2, "low": 3}


def evaluate(inventory: Inventory, as_of: datetime | None = None) -> list[Finding]:
    now = as_of or inventory.collected_at
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    findings: list[Finding] = []
    findings.extend(_collector_errors(inventory))
    findings.extend(_root_account(inventory))
    findings.extend(_password_policy(inventory))
    findings.extend(_users(inventory, now))
    findings.extend(_groups(inventory))
    findings.extend(_roles(inventory))
    findings.extend(_customer_policies(inventory))
    return sorted(
        findings,
        key=lambda item: (SEVERITY_RANK.get(item.severity, 9), item.check_id, item.resource),
    )


def fail_count(findings: Iterable[Finding], minimum_severity: str = "high") -> int:
    threshold = SEVERITY_RANK.get(minimum_severity, 1)
    return sum(
        1
        for item in findings
        if item.status == "FAIL" and SEVERITY_RANK.get(item.severity, 9) <= threshold
    )


def _finding(
    check_id: str,
    title: str,
    severity: str,
    status: str,
    resource: str,
    evidence: str,
    remediation: str,
    nist: tuple[str, ...],
    iso: tuple[str, ...],
    cis: str | None = None,
) -> Finding:
    return Finding(
        check_id=check_id,
        title=title,
        severity=severity,
        status=status,
        resource=resource,
        evidence=evidence,
        remediation=remediation,
        nist_800_53=nist,
        iso_27001=iso,
        cis_aws=cis,
    )


def _collector_errors(inventory: Inventory) -> list[Finding]:
    errors = list(inventory.collector_errors)
    if not inventory.summary_available:
        errors.append("Account summary unavailable")
    if not inventory.password_policy_available:
        errors.append("Password policy unavailable")
    for role in inventory.roles:
        if not _has_statements(role.assume_role_policy, "Principal"):
            errors.append(f"Missing or incomplete trust policy for {role.role_name}")
    for policy in inventory.customer_policies:
        if not _has_statements(policy.document, "Resource"):
            errors.append(f"Missing or incomplete document for {policy.policy_name}")
    for identity in [*inventory.users, *inventory.groups, *inventory.roles]:
        for name, document in identity.inline_policies.items():
            if not _has_statements(document, "Resource"):
                errors.append(f"Missing or incomplete inline policy {name}")
    if not errors:
        return []
    evidence = "; ".join(errors)
    return [
        _finding(
            "AUDIT-001",
            "IAM collector was denied or incomplete",
            "high",
            "FAIL",
            inventory.caller_arn or f"account/{inventory.account_id}",
            evidence,
            "Grant the auditor principal read-only IAM and STS. Minimum: iam:Get*, iam:List*, iam:GenerateCredentialReport.",
            ("AU-6", "CA-7"),
            ("A.5.35", "A.8.16"),
            None,
        )
    ]


def _root_account(inventory: Inventory) -> list[Finding]:
    if not inventory.summary_available:
        return []
    summary = inventory.account_summary
    findings: list[Finding] = []
    keys_present = summary.get("AccountAccessKeysPresent")  # a missing value is unknown, not zero
    mfa_enabled = summary.get("AccountMFAEnabled")
    findings.append(
        _finding(
            "IAM-006",
            "Root access keys must not exist",
            "critical",
            "PASS" if type(keys_present) is int and keys_present == 0 else "FAIL",
            f"account/{inventory.account_id}/root",
            f"AccountAccessKeysPresent={'not reported' if keys_present is None else keys_present}",
            "Delete every root access key. Use an IAM or Identity Center user for API work.",
            ("AC-6", "IA-5"),
            ("A.5.15", "A.5.17"),
            "1.4",
        )
    )
    findings.append(
        _finding(
            "IAM-007",
            "Root account MFA must be enabled",
            "critical",
            "PASS" if type(mfa_enabled) is int and mfa_enabled == 1 else "FAIL",
            f"account/{inventory.account_id}/root",
            f"AccountMFAEnabled={'not reported' if mfa_enabled is None else mfa_enabled}",
            "Enable MFA on the root user. Prefer a hardware token.",
            ("IA-2",),
            ("A.5.17",),
            "1.5",
        )
    )
    return findings


def _password_policy(inventory: Inventory) -> list[Finding]:
    if not inventory.password_policy_available:
        return []
    policy = inventory.password_policy
    resource = f"account/{inventory.account_id}/password-policy"
    if not isinstance(policy, dict) or not policy:
        return [
            _finding(
                "IAM-008",
                "Account password policy is missing or too short",
                "high",
                "FAIL",
                resource,
                "No account password policy is set.",
                f"Set a policy with MinimumPasswordLength >= {PASSWORD_MIN_LENGTH}. Do not require periodic expiry. NIST SP 800-63B: change a password only after compromise.",
                ("IA-5",),
                ("A.5.17",),
                "1.8",
            )
        ]
    length = policy.get("MinimumPasswordLength")
    invalid = type(length) is not int
    too_short = invalid or length < PASSWORD_MIN_LENGTH
    expire_note = ""
    if policy.get("ExpirePasswords"):
        expire_note = " ExpirePasswords is on; NIST SP 800-63B says do not require periodic rotation."
    if invalid:
        evidence = "MinimumPasswordLength is missing or is not an integer."
    elif too_short:
        evidence = f"MinimumPasswordLength={length} (< {PASSWORD_MIN_LENGTH}).{expire_note}"
    else:
        evidence = f"MinimumPasswordLength={length}.{expire_note}".rstrip()
    return [
        _finding(
            "IAM-008",
            "Account password policy is missing or too short",
            "high",
            "FAIL" if too_short else "PASS",
            resource,
            evidence,
            f"Set MinimumPasswordLength >= {PASSWORD_MIN_LENGTH}. Leave expiry off. Change a password only after compromise (NIST SP 800-63B).",
            ("IA-5",),
            ("A.5.17",),
            "1.8",
        )
    ]


def _users(inventory: Inventory, now: datetime) -> list[Finding]:
    findings: list[Finding] = []
    group_admin = {
        group.group_name
        for group in inventory.groups
        if _has_admin(group.attached_policies)
    }
    for user in inventory.users:
        resource = user.arn
        if user.password_enabled:
            findings.append(
                _finding(
                    "IAM-001",
                    "Console user has no MFA",
                    "high",
                    "FAIL" if not user.mfa_active else "PASS",
                    resource,
                    f"password_enabled=true mfa_active={str(user.mfa_active).lower()}",
                    "Enable MFA on every IAM user that has a console password.",
                    ("IA-2",),
                    ("A.5.17",),
                    "1.10",
                )
            )
        for key in user.access_keys:
            if key.status.lower() != "active":
                continue
            age_days = (now - key.create_date).days
            findings.append(
                _finding(
                    "IAM-002",
                    "Active access key is older than 90 days",
                    "high",
                    "PASS" if 0 <= age_days <= KEY_MAX_AGE_DAYS else "FAIL",
                    f"{resource}/access-key/{key.access_key_id}",
                    f"create_date={key.create_date.date().isoformat()} age_days={age_days}",
                    "Rotate the access key. Prefer an IAM role over long-lived keys.",
                    ("IA-5",),
                    ("A.5.17",),
                    "1.14",
                )
            )
            unused_days = _unused_days(key.last_used, now, key.create_date)
            findings.append(
                _finding(
                    "IAM-003",
                    "Active access key is unused for 90 days",
                    "medium",
                    "PASS" if 0 <= unused_days <= UNUSED_DAYS and key.create_date <= (key.last_used or now) else "FAIL",
                    f"{resource}/access-key/{key.access_key_id}",
                    f"last_used={_iso_or_never(key.last_used)} unused_days={unused_days}",
                    "Disable and delete unused access keys.",
                    ("AC-2",),
                    ("A.5.16", "A.5.18"),
                    "1.12",
                )
            )
        inherited = [name for name in user.groups if name in group_admin]
        admin_reason = []
        if _has_admin(user.attached_policies):
            admin_reason.append("attached AdministratorAccess")
        if inherited:
            admin_reason.append("group " + ", ".join(inherited))
        findings.append(
            _finding(
                "IAM-004",
                "IAM user has AdministratorAccess",
                "critical",
                "FAIL" if admin_reason else "PASS",
                resource,
                "; ".join(admin_reason) if admin_reason else "No AdministratorAccess on the user or its groups.",
                "Remove AdministratorAccess from the user. Use a role with a tight trust policy.",
                ("AC-6",),
                ("A.5.15", "A.8.2"),
                None,
            )
        )
        for name, document in user.inline_policies.items():
            if scope := _allow_star_star(document):
                findings.append(
                    _finding(
                        "IAM-005",
                        "Identity allows Action=* on Resource=*",
                        "critical",
                        "FAIL",
                        f"{resource}/inline/{name}",
                        f"Inline policy {name} has Allow Action=* {scope}.",
                        "Replace the wildcard with the least set of actions and resources.",
                        ("AC-6",),
                        ("A.8.2", "A.8.3"),
                        None,
                    )
                )
        last_activity = _latest(
            [user.password_last_used, user.create_date]
            + [key.last_used for key in user.access_keys]
            # A new key is not a use. A key date in the future is still an error.
            + [key.create_date for key in user.access_keys if key.create_date > now]
        )
        unused_user_days = (now - last_activity).days if last_activity else (now - user.create_date).days
        never_used = user.password_last_used is None and not any(key.last_used for key in user.access_keys)
        stale = not 0 <= unused_user_days <= UNUSED_DAYS
        findings.append(
            _finding(
                "IAM-010",
                "IAM user has no recorded use for 90 days",
                "medium",
                "FAIL" if stale else "PASS",
                resource,
                f"create_date={user.create_date.date().isoformat()} unused_days={unused_user_days} never_used={str(never_used).lower()}",
                "Disable or delete unused IAM users after an owner review.",
                ("AC-2",),
                ("A.5.16", "A.5.18"),
                "1.12",
            )
        )
    return findings


def _groups(inventory: Inventory) -> list[Finding]:
    findings: list[Finding] = []
    for group in inventory.groups:
        for name, document in group.inline_policies.items():
            if scope := _allow_star_star(document):
                findings.append(
                    _finding(
                        "IAM-005",
                        "Identity allows Action=* on Resource=*",
                        "critical",
                        "FAIL",
                        f"arn:aws:iam::{inventory.account_id}:group/{group.group_name}/inline/{name}",
                        f"Inline policy {name} has Allow Action=* {scope}.",
                        "Replace the wildcard with the least set of actions and resources.",
                        ("AC-6",),
                        ("A.8.2", "A.8.3"),
                        None,
                    )
                )
    return findings


def _roles(inventory: Inventory) -> list[Finding]:
    findings: list[Finding] = []
    for role in inventory.roles:
        open_trust = _open_trust(role.assume_role_policy)
        if open_trust or _has_statements(role.assume_role_policy, "Principal"):
            findings.append(_finding(
                "IAM-009",
                "Role trust policy allows Principal=*",
                "critical",
                "FAIL" if open_trust else "PASS",
                role.arn,
                {"Principal=*": "assume_role_policy Principal includes *.",
                 "NotPrincipal": "assume_role_policy allows everyone except the NotPrincipal list."}.get(
                    open_trust, "Trust policy does not allow Principal=*."),
                "Set the trust Principal to a named account, service, or role. Add an external ID or condition if cross-account.",
                ("AC-3", "AC-6"),
                ("A.5.15", "A.8.3"),
                None,
            ))
        for name, document in role.inline_policies.items():
            if scope := _allow_star_star(document):
                findings.append(
                    _finding(
                        "IAM-005",
                        "Identity allows Action=* on Resource=*",
                        "critical",
                        "FAIL",
                        f"{role.arn}/inline/{name}",
                        f"Inline policy {name} has Allow Action=* {scope}.",
                        "Replace the wildcard with the least set of actions and resources.",
                        ("AC-6",),
                        ("A.8.2", "A.8.3"),
                        None,
                    )
                )
    return findings


def _customer_policies(inventory: Inventory) -> list[Finding]:
    findings: list[Finding] = []
    for policy in inventory.customer_policies:
        if scope := _allow_star_star(policy.document):
            findings.append(
                _finding(
                    "IAM-005",
                    "Identity allows Action=* on Resource=*",
                    "critical",
                    "FAIL",
                    policy.arn,
                    f"Customer policy {policy.policy_name} has Allow Action=* {scope}.",
                    "Replace the wildcard with the least set of actions and resources.",
                    ("AC-6",),
                    ("A.8.2", "A.8.3"),
                    None,
                )
            )
        elif scope := _allow_service_star(policy.document):
            findings.append(
                _finding(
                    "IAM-012",
                    "Customer policy allows a service-wide Action on Resource=*",
                    "medium",
                    "FAIL",
                    policy.arn,
                    f"Customer policy {policy.policy_name} allows a service:* action on {scope}.",
                    "Limit the action list and the resource ARNs.",
                    ("AC-6",),
                    ("A.8.2",),
                    None,
                )
            )
        elif _has_statements(policy.document, "Resource"):
            findings.append(
                _finding(
                    "IAM-012",
                    "Customer policy allows a service-wide Action on Resource=*",
                    "medium",
                    "PASS",
                    policy.arn,
                    f"Customer policy {policy.policy_name} is not a service-wide wildcard on Resource=*.",
                    "Limit the action list and the resource ARNs.",
                    ("AC-6",),
                    ("A.8.2",),
                    None,
                )
            )
    return findings


def _has_admin(policy_arns: Iterable[str]) -> bool:
    return any(arn in ADMIN_POLICY_ARNS for arn in policy_arns)


def _statements(document: dict[str, Any]) -> list[dict[str, Any]]:
    statement = document.get("Statement") if isinstance(document, dict) else None
    if isinstance(statement, dict):
        return [statement]
    return [item for item in statement if isinstance(item, dict)] if isinstance(statement, list) else []


def _has_statements(document: dict[str, Any], target: str) -> bool:
    """Missing statements cannot establish a PASS. Still report violations in any readable ones."""
    statements = _statements(document)
    if not statements:
        return False
    raw = document["Statement"]
    if isinstance(raw, list) and len(raw) != len(statements):
        return False
    for statement in statements:
        if statement.get("Effect") not in ("Allow", "Deny"):
            return False
        if not _has_names(statement.get("Action", statement.get("NotAction"))):
            return False
        value = statement.get(target, statement.get("Not" + target))
        if target == "Principal" and value != "*":
            if (not isinstance(value, dict) or not value
                    or not all(isinstance(k, str) and k.strip() and _has_names(item) for k, item in value.items())):
                return False
        elif not _has_names(value):
            return False
    return True


def _has_names(value: Any) -> bool:
    items = value if isinstance(value, list) else [value]
    return bool(items) and all(isinstance(item, str) and item.strip() for item in items)


def _as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    return [str(item) for item in value] if isinstance(value, list) else []


def _wide_scope(statement: dict[str, Any]) -> str | None:
    """Name the element that opens (nearly) all resources. NotResource means all resources except the listed ones."""
    if "NotResource" in statement:
        return "NotResource"
    return "Resource=*" if "*" in _as_list(statement.get("Resource")) else None


def _allow_star_star(document: dict[str, Any]) -> str | None:
    for statement in _statements(document):
        if str(statement.get("Effect", "Allow")) != "Allow":
            continue
        scope = _wide_scope(statement)
        if scope and ALL_ACTIONS & set(_as_list(statement.get("Action"))):
            return scope
    return None


def _allow_service_star(document: dict[str, Any]) -> str | None:
    for statement in _statements(document):
        if str(statement.get("Effect", "Allow")) != "Allow":
            continue
        scope = _wide_scope(statement)
        for action in _as_list(statement.get("Action")):
            if scope and action not in ALL_ACTIONS and action.endswith(":*"):
                return scope
    return None


def _open_trust(document: dict[str, Any]) -> str | None:
    """Name the element that lets (nearly) anyone assume the role. NotPrincipal means everyone except the listed ones."""
    for statement in _statements(document):
        if str(statement.get("Effect", "Allow")) != "Allow":
            continue
        if "NotPrincipal" in statement:
            return "NotPrincipal"
        principal = statement.get("Principal")
        if principal == "*":
            return "Principal=*"
        if isinstance(principal, dict):
            for value in principal.values():
                if "*" in _as_list(value):
                    return "Principal=*"
    return None


def _unused_days(last_used: datetime | None, now: datetime, created: datetime) -> int:
    start = last_used or created
    return (now - start).days


def _iso_or_never(value: datetime | None) -> str:
    return value.date().isoformat() if value else "never"


def _latest(values: list[datetime | None]) -> datetime | None:
    present = [item for item in values if item is not None]
    return max(present) if present else None
