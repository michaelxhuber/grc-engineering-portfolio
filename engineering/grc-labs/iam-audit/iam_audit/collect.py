from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from iam_audit.models import Inventory, parse_dt

REPORT_ATTEMPTS = 15
REPORT_WAIT_SECONDS = 2.0


def load_fixture(path: Path) -> Inventory:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path} must contain a JSON object")
    data.setdefault("source", "fixture")
    return Inventory.from_dict(data)


def collect_live(profile: str | None = None, region: str = "us-east-1") -> Inventory:
    """Read IAM state. Do not create, change, or delete identities.

    GenerateCredentialReport is the only write-shaped call. It refreshes the
    AWS credential report. It does not change users, keys, or policies.
    """
    try:
        import boto3
        from botocore.exceptions import BotoCoreError, ClientError
    except ImportError as exc:
        raise RuntimeError("Install boto3 first: python3 -m pip install --require-hashes -r requirements.txt") from exc

    session = boto3.Session(profile_name=profile, region_name=region)
    sts = session.client("sts")
    iam = session.client("iam")

    caller_arn = None
    account_id = "unknown"
    errors: list[str] = []
    try:
        identity = sts.get_caller_identity()
        caller_arn = identity.get("Arn")
        account_id = str(identity.get("Account") or "unknown")
    except (BotoCoreError, ClientError) as exc:
        errors.append(f"sts:GetCallerIdentity denied or failed: {exc}")

    summary: dict[str, Any] = {}
    summary_available = True
    try:
        summary = iam.get_account_summary().get("SummaryMap") or {}
    except (BotoCoreError, ClientError) as exc:
        summary_available = False
        errors.append(f"iam:GetAccountSummary denied: {exc}")

    password_policy: dict[str, Any] | None = None
    password_policy_available = True
    try:
        password_policy = iam.get_account_password_policy().get("PasswordPolicy")
    except ClientError as exc:
        code = exc.response.get("Error", {}).get("Code", "")
        if code == "NoSuchEntity":
            password_policy = None
        else:
            password_policy_available = False
            errors.append(f"iam:GetAccountPasswordPolicy denied: {exc}")
    except BotoCoreError as exc:
        password_policy_available = False
        errors.append(f"iam:GetAccountPasswordPolicy failed: {exc}")

    users: list[dict[str, Any]] = []
    roles: list[dict[str, Any]] = []
    groups: list[dict[str, Any]] = []
    customer_policies: list[dict[str, Any]] = []

    details = _authorization_details(iam, errors)
    if details:
        users = details["users"]
        roles = details["roles"]
        groups = details["groups"]
        customer_policies = details["customer_policies"]
    else:
        users = _list_users(iam, errors)
        roles = _list_roles(iam, errors)
        groups = _list_groups(iam, errors)
        customer_policies = _list_customer_policies(iam, errors)

    _enrich_users(iam, users, errors)
    _merge_credential_report(iam, users, errors)

    return Inventory.from_dict(
        {
            "account_id": account_id,
            "collected_at": datetime.now(timezone.utc).isoformat(),
            "source": "live",
            "caller_arn": caller_arn,
            "account_summary": summary,
            "password_policy": password_policy,
            "users": users,
            "roles": roles,
            "groups": groups,
            "customer_policies": customer_policies,
            "collector_errors": errors,
            "summary_available": summary_available,
            "password_policy_available": password_policy_available,
        }
    )


def inventory_to_dict(inventory: Inventory) -> dict[str, Any]:
    return {
        "account_id": inventory.account_id,
        "collected_at": inventory.collected_at.isoformat(),
        "source": inventory.source,
        "caller_arn": inventory.caller_arn,
        "collector_errors": inventory.collector_errors,
        "summary_available": inventory.summary_available,
        "password_policy_available": inventory.password_policy_available,
        "account_summary": inventory.account_summary,
        "password_policy": inventory.password_policy,
        "users": [
            {
                "user_name": user.user_name,
                "arn": user.arn,
                "create_date": user.create_date.isoformat(),
                "password_enabled": user.password_enabled,
                "password_last_used": user.password_last_used.isoformat() if user.password_last_used else None,
                "mfa_active": user.mfa_active,
                "access_keys": [
                    {
                        "access_key_id": key.access_key_id,
                        "status": key.status,
                        "create_date": key.create_date.isoformat(),
                        "last_used": key.last_used.isoformat() if key.last_used else None,
                    }
                    for key in user.access_keys
                ],
                "attached_policies": user.attached_policies,
                "inline_policies": user.inline_policies,
                "groups": user.groups,
            }
            for user in inventory.users
        ],
        "roles": [
            {
                "role_name": role.role_name,
                "arn": role.arn,
                "assume_role_policy": role.assume_role_policy,
                "attached_policies": role.attached_policies,
                "inline_policies": role.inline_policies,
            }
            for role in inventory.roles
        ],
        "groups": [
            {
                "group_name": group.group_name,
                "attached_policies": group.attached_policies,
                "inline_policies": group.inline_policies,
            }
            for group in inventory.groups
        ],
        "customer_policies": [
            {
                "policy_name": policy.policy_name,
                "arn": policy.arn,
                "document": policy.document,
            }
            for policy in inventory.customer_policies
        ],
    }


def _client_error_code(exc: Exception) -> str:
    response = getattr(exc, "response", None) or {}
    return str((response.get("Error") or {}).get("Code") or "")


def _authorization_details(iam: Any, errors: list[str]) -> dict[str, list[dict[str, Any]]] | None:
    BotoCoreError, ClientError = _aws_errors()

    try:
        pages = iam.get_paginator("get_account_authorization_details").paginate(
            Filter=["User", "Role", "Group", "LocalManagedPolicy"]
        )
        users: list[dict[str, Any]] = []
        roles: list[dict[str, Any]] = []
        groups: list[dict[str, Any]] = []
        policies: list[dict[str, Any]] = []
        for page in pages:
            for user in page.get("UserDetailList") or []:
                users.append(_user_from_detail(user))
            for role in page.get("RoleDetailList") or []:
                roles.append(_role_from_detail(role))
            for group in page.get("GroupDetailList") or []:
                groups.append(_group_from_detail(group))
            for policy in page.get("Policies") or []:
                policies.append(_policy_from_detail(policy))
        return {
            "users": users,
            "roles": roles,
            "groups": groups,
            "customer_policies": policies,
        }
    except (BotoCoreError, ClientError) as exc:
        errors.append(f"iam:GetAccountAuthorizationDetails denied: {exc}")
        return None


def _user_from_detail(detail: dict[str, Any]) -> dict[str, Any]:
    name = detail.get("UserName")
    keys = []
    for key in detail.get("AccessKeyMetadata") or []:
        keys.append(
            {
                "access_key_id": key.get("AccessKeyId"),
                "status": key.get("Status", "Active"),
                "create_date": _aws_dt(key.get("CreateDate")),
                "last_used": None,
            }
        )
    return {
        "user_name": name,
        "arn": detail.get("Arn"),
        "create_date": _aws_dt(detail.get("CreateDate")),
        "password_enabled": False,
        "password_last_used": _aws_dt(detail.get("PasswordLastUsed")),
        "mfa_active": bool(detail.get("MFADevices")),
        "access_keys": keys,
        "attached_policies": [item.get("PolicyArn") for item in detail.get("AttachedManagedPolicies") or []],
        "inline_policies": _inline_map(detail.get("UserPolicyList") or []),
        "groups": list(detail.get("GroupList") or []),
    }


def _role_from_detail(detail: dict[str, Any]) -> dict[str, Any]:
    return {
        "role_name": detail.get("RoleName"),
        "arn": detail.get("Arn"),
        "assume_role_policy": detail.get("AssumeRolePolicyDocument") or {},
        "attached_policies": [item.get("PolicyArn") for item in detail.get("AttachedManagedPolicies") or []],
        "inline_policies": _inline_map(detail.get("RolePolicyList") or []),
    }


def _group_from_detail(detail: dict[str, Any]) -> dict[str, Any]:
    return {
        "group_name": detail.get("GroupName"),
        "attached_policies": [item.get("PolicyArn") for item in detail.get("AttachedManagedPolicies") or []],
        "inline_policies": _inline_map(detail.get("GroupPolicyList") or []),
    }


def _policy_from_detail(detail: dict[str, Any]) -> dict[str, Any]:
    document = {}
    default_version = detail.get("DefaultVersionId")
    for version in detail.get("PolicyVersionList") or []:
        if version.get("VersionId") == default_version:
            document = version.get("Document") or {}
            break
    return {
        "policy_name": detail.get("PolicyName"),
        "arn": detail.get("Arn"),
        "document": document,
    }


def _inline_map(entries: list[dict[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for entry in entries:
        name = entry.get("PolicyName")
        if name:
            result[name] = entry.get("PolicyDocument") or {}
    return result


def _list_users(iam: Any, errors: list[str]) -> list[dict[str, Any]]:
    BotoCoreError, ClientError = _aws_errors()

    users: list[dict[str, Any]] = []
    try:
        for page in iam.get_paginator("list_users").paginate():
            for user in page.get("Users") or []:
                name = user["UserName"]
                record = {
                    "user_name": name,
                    "arn": user.get("Arn"),
                    "create_date": _aws_dt(user.get("CreateDate")),
                    "password_enabled": False,
                    "password_last_used": _aws_dt(user.get("PasswordLastUsed")),
                    "mfa_active": False,
                    "access_keys": [],
                    "attached_policies": [],
                    "inline_policies": {},
                    "groups": [],
                }
                try:
                    record["mfa_active"] = bool(iam.list_mfa_devices(UserName=name).get("MFADevices"))
                except (BotoCoreError, ClientError) as exc:
                    errors.append(f"iam:ListMFADevices denied for {name}: {exc}")
                try:
                    for key in iam.list_access_keys(UserName=name).get("AccessKeyMetadata") or []:
                        last_used = None
                        try:
                            used = iam.get_access_key_last_used(AccessKeyId=key["AccessKeyId"])
                            last_used = _aws_dt((used.get("AccessKeyLastUsed") or {}).get("LastUsedDate"))
                        except (BotoCoreError, ClientError) as exc:
                            errors.append(f"iam:GetAccessKeyLastUsed denied for {key.get('AccessKeyId')}: {exc}")
                        record["access_keys"].append(
                            {
                                "access_key_id": key.get("AccessKeyId"),
                                "status": key.get("Status", "Active"),
                                "create_date": _aws_dt(key.get("CreateDate")),
                                "last_used": last_used,
                            }
                        )
                except (BotoCoreError, ClientError) as exc:
                    errors.append(f"iam:ListAccessKeys denied for {name}: {exc}")
                try:
                    record["attached_policies"] = [
                        item["PolicyArn"]
                        for item in iam.list_attached_user_policies(UserName=name).get("AttachedPolicies") or []
                    ]
                except (BotoCoreError, ClientError) as exc:
                    errors.append(f"iam:ListAttachedUserPolicies denied for {name}: {exc}")
                try:
                    inline: dict[str, Any] = {}
                    for policy_name in iam.list_user_policies(UserName=name).get("PolicyNames") or []:
                        body = iam.get_user_policy(UserName=name, PolicyName=policy_name)
                        inline[policy_name] = body.get("PolicyDocument") or {}
                    record["inline_policies"] = inline
                except (BotoCoreError, ClientError) as exc:
                    errors.append(f"iam:ListUserPolicies denied for {name}: {exc}")
                try:
                    record["groups"] = [
                        item["GroupName"] for item in iam.list_groups_for_user(UserName=name).get("Groups") or []
                    ]
                except (BotoCoreError, ClientError) as exc:
                    errors.append(f"iam:ListGroupsForUser denied for {name}: {exc}")
                users.append(record)
    except (BotoCoreError, ClientError) as exc:
        errors.append(f"iam:ListUsers denied: {exc}")
    return users


def _list_roles(iam: Any, errors: list[str]) -> list[dict[str, Any]]:
    BotoCoreError, ClientError = _aws_errors()

    roles: list[dict[str, Any]] = []
    try:
        for page in iam.get_paginator("list_roles").paginate():
            for role in page.get("Roles") or []:
                name = role["RoleName"]
                record = {
                    "role_name": name,
                    "arn": role.get("Arn"),
                    "assume_role_policy": role.get("AssumeRolePolicyDocument") or {},
                    "attached_policies": [],
                    "inline_policies": {},
                }
                try:
                    record["attached_policies"] = [
                        item["PolicyArn"]
                        for item in iam.list_attached_role_policies(RoleName=name).get("AttachedPolicies") or []
                    ]
                except (BotoCoreError, ClientError) as exc:
                    errors.append(f"iam:ListAttachedRolePolicies denied for {name}: {exc}")
                try:
                    inline: dict[str, Any] = {}
                    for policy_name in iam.list_role_policies(RoleName=name).get("PolicyNames") or []:
                        body = iam.get_role_policy(RoleName=name, PolicyName=policy_name)
                        inline[policy_name] = body.get("PolicyDocument") or {}
                    record["inline_policies"] = inline
                except (BotoCoreError, ClientError) as exc:
                    errors.append(f"iam:ListRolePolicies denied for {name}: {exc}")
                roles.append(record)
    except (BotoCoreError, ClientError) as exc:
        errors.append(f"iam:ListRoles denied: {exc}")
    return roles


def _list_groups(iam: Any, errors: list[str]) -> list[dict[str, Any]]:
    BotoCoreError, ClientError = _aws_errors()

    groups: list[dict[str, Any]] = []
    try:
        for page in iam.get_paginator("list_groups").paginate():
            for group in page.get("Groups") or []:
                name = group["GroupName"]
                record = {
                    "group_name": name,
                    "attached_policies": [],
                    "inline_policies": {},
                }
                try:
                    record["attached_policies"] = [
                        item["PolicyArn"]
                        for item in iam.list_attached_group_policies(GroupName=name).get("AttachedPolicies") or []
                    ]
                except (BotoCoreError, ClientError) as exc:
                    errors.append(f"iam:ListAttachedGroupPolicies denied for {name}: {exc}")
                try:
                    inline: dict[str, Any] = {}
                    for policy_name in iam.list_group_policies(GroupName=name).get("PolicyNames") or []:
                        body = iam.get_group_policy(GroupName=name, PolicyName=policy_name)
                        inline[policy_name] = body.get("PolicyDocument") or {}
                    record["inline_policies"] = inline
                except (BotoCoreError, ClientError) as exc:
                    errors.append(f"iam:ListGroupPolicies denied for {name}: {exc}")
                groups.append(record)
    except (BotoCoreError, ClientError) as exc:
        errors.append(f"iam:ListGroups denied: {exc}")
    return groups


def _list_customer_policies(iam: Any, errors: list[str]) -> list[dict[str, Any]]:
    BotoCoreError, ClientError = _aws_errors()

    policies: list[dict[str, Any]] = []
    try:
        for page in iam.get_paginator("list_policies").paginate(Scope="Local"):
            for policy in page.get("Policies") or []:
                document = {}
                try:
                    version = iam.get_policy_version(
                        PolicyArn=policy["Arn"], VersionId=policy["DefaultVersionId"]
                    )
                    document = (version.get("PolicyVersion") or {}).get("Document") or {}
                except (BotoCoreError, ClientError) as exc:
                    errors.append(f"iam:GetPolicyVersion denied for {policy.get('Arn')}: {exc}")
                policies.append(
                    {
                        "policy_name": policy.get("PolicyName"),
                        "arn": policy.get("Arn"),
                        "document": document,
                    }
                )
    except (BotoCoreError, ClientError) as exc:
        errors.append(f"iam:ListPolicies denied: {exc}")
    return policies


def _aws_errors() -> tuple[type[BaseException], type[BaseException]]:
    try:
        from botocore.exceptions import BotoCoreError, ClientError

        return BotoCoreError, ClientError
    except ImportError:
        return Exception, Exception


def _enrich_users(iam: Any, users: list[dict[str, Any]], errors: list[str]) -> None:
    """Fill MFA and access keys. Authorization details does not include key metadata."""
    BotoCoreError, ClientError = _aws_errors()

    for user in users:
        name = user.get("user_name")
        if not name:
            continue
        try:
            user["mfa_active"] = bool(iam.list_mfa_devices(UserName=name).get("MFADevices"))
        except (BotoCoreError, ClientError) as exc:
            errors.append(f"iam:ListMFADevices denied for {name}: {exc}")
        try:
            keys = []
            for key in iam.list_access_keys(UserName=name).get("AccessKeyMetadata") or []:
                last_used = None
                try:
                    used = iam.get_access_key_last_used(AccessKeyId=key["AccessKeyId"])
                    last_used = _aws_dt((used.get("AccessKeyLastUsed") or {}).get("LastUsedDate"))
                except (BotoCoreError, ClientError) as exc:
                    errors.append(f"iam:GetAccessKeyLastUsed denied for {key.get('AccessKeyId')}: {exc}")
                keys.append(
                    {
                        "access_key_id": key.get("AccessKeyId"),
                        "status": key.get("Status", "Active"),
                        "create_date": _aws_dt(key.get("CreateDate")),
                        "last_used": last_used,
                    }
                )
            user["access_keys"] = keys
        except (BotoCoreError, ClientError) as exc:
            errors.append(f"iam:ListAccessKeys denied for {name}: {exc}")


def _merge_credential_report(iam: Any, users: list[dict[str, Any]], errors: list[str]) -> None:
    import csv
    import io
    import time

    BotoCoreError, ClientError = _aws_errors()

    try:
        iam.generate_credential_report()
        body = None
        for attempt in range(REPORT_ATTEMPTS):
            if attempt:
                time.sleep(REPORT_WAIT_SECONDS)
            try:
                report = iam.get_credential_report()
            except ClientError as exc:
                # AWS answers with an error, not with an empty report, while it still builds the report.
                if _client_error_code(exc) not in {"ReportInProgress", "ReportNotPresent"}:
                    raise
                continue
            if report.get("Content"):
                body = report["Content"]
                break
        if body is None:
            errors.append("iam:GetCredentialReport was not ready in time; run the audit again")
            return
        text = body.decode("utf-8") if isinstance(body, (bytes, bytearray)) else str(body)
        by_name = {user["user_name"]: user for user in users}
        reported: set[str] = set()
        reader = csv.DictReader(io.StringIO(text.removeprefix("\ufeff")), strict=True)
        fields = reader.fieldnames or []
        if len(set(fields)) != len(fields) or not {"user", "password_enabled", "mfa_active"}.issubset(fields):
            errors.append("iam:GetCredentialReport has missing or repeated columns")
            return
        for row in reader:
            name = row.get("user")
            if name == "<root_account>":
                continue
            user = by_name.get(name)
            if user is None:
                errors.append(f"iam:GetCredentialReport row {reader.line_num} has no matching user")
                continue
            if name in reported:
                errors.append(f"iam:GetCredentialReport has repeated rows for {name}")
                continue
            reported.add(name)
            password = (row["password_enabled"] or "").strip().lower()
            mfa = (row["mfa_active"] or "").strip().lower()
            if None in row or None in row.values() or password not in ("true", "false") or mfa not in ("true", "false"):
                errors.append(f"iam:GetCredentialReport has an incomplete or invalid row for {name}")
                continue
            user["password_enabled"] = password == "true"  # noqa: S105 - a column of the report, no secret
            user["mfa_active"] = mfa == "true"
            user["password_last_used"] = _csv_dt(row.get("password_last_used")) or user.get("password_last_used")
            key1 = row.get("access_key_1_id")
            if key1 and key1 not in {"N/A", "not_supported"}:
                _upsert_key(
                    user,
                    key1,
                    row.get("access_key_1_active"),
                    row.get("access_key_1_last_rotated"),
                    row.get("access_key_1_last_used_date"),
                )
            key2 = row.get("access_key_2_id")
            if key2 and key2 not in {"N/A", "not_supported"}:
                _upsert_key(
                    user,
                    key2,
                    row.get("access_key_2_active"),
                    row.get("access_key_2_last_rotated"),
                    row.get("access_key_2_last_used_date"),
                )
        missing = sorted(set(by_name) - reported)
        if missing:  # their console password is unknown, so IAM-001 cannot judge them
            errors.append("iam:GetCredentialReport has no row for: " + ", ".join(missing))
    except (csv.Error, ValueError, OverflowError):
        errors.append("iam:GetCredentialReport returned malformed CSV or dates")
    except (BotoCoreError, ClientError) as exc:
        errors.append(f"iam:GenerateCredentialReport/GetCredentialReport denied: {exc}")


def _upsert_key(
    user: dict[str, Any],
    access_key_id: str,
    active: str | None,
    created: str | None,
    last_used: str | None,
) -> None:
    status = "Active" if str(active).lower() == "true" else "Inactive"
    keys = user.setdefault("access_keys", [])
    for key in keys:
        if key.get("access_key_id") == access_key_id:
            key["status"] = status
            key["last_used"] = _csv_dt(last_used) or key.get("last_used")
            if created and not key.get("create_date"):
                key["create_date"] = _csv_dt(created)
            return
    create_date = _csv_dt(created)
    if create_date is None:
        return
    keys.append(
        {
            "access_key_id": access_key_id,
            "status": status,
            "create_date": create_date,
            "last_used": _csv_dt(last_used),
        }
    )


def _aws_dt(value: Any) -> str | None:
    parsed = parse_dt(value) if value else None
    return parsed.isoformat() if parsed else None


def _csv_dt(value: str | None) -> str | None:
    if not value or value in {"N/A", "no_information", "not_supported"}:
        return None
    parsed = parse_dt(value)
    return parsed.isoformat() if parsed else None
