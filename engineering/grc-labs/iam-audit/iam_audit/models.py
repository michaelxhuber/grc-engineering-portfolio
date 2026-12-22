from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


def parse_dt(value: str | datetime | None) -> datetime | None:
    if value is None or value == "":
        return None
    if isinstance(value, datetime):
        if value.tzinfo is None:
            return value.replace(tzinfo=timezone.utc)
        return value.astimezone(timezone.utc)
    text = str(value).replace("Z", "+00:00")
    parsed = datetime.fromisoformat(text)
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def require_dt(value: str | datetime | None, field_name: str) -> datetime:
    parsed = parse_dt(value)
    if parsed is None:
        raise ValueError(f"{field_name} is required")
    return parsed


def _boolean(data: dict[str, Any], field_name: str, default: bool) -> bool:
    value = data.get(field_name, default)
    if not isinstance(value, bool):
        raise ValueError(f"{field_name} must be a JSON boolean")
    return value


@dataclass
class AccessKey:
    access_key_id: str
    status: str
    create_date: datetime
    last_used: datetime | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> AccessKey:
        return cls(
            access_key_id=str(data["access_key_id"]),
            status=str(data.get("status", "Active")),
            create_date=require_dt(data.get("create_date"), "access_keys.create_date"),
            last_used=parse_dt(data.get("last_used")),
        )


@dataclass
class User:
    user_name: str
    arn: str
    create_date: datetime
    password_enabled: bool = False
    password_last_used: datetime | None = None
    mfa_active: bool = False
    access_keys: list[AccessKey] = field(default_factory=list)
    attached_policies: list[str] = field(default_factory=list)
    inline_policies: dict[str, Any] = field(default_factory=dict)
    groups: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> User:
        user_name = str(data["user_name"])
        return cls(
            user_name=user_name,
            arn=str(data.get("arn") or f"arn:aws:iam::unknown:user/{user_name}"),
            create_date=require_dt(data.get("create_date"), f"users.{user_name}.create_date"),
            password_enabled=_boolean(data, "password_enabled", False),
            password_last_used=parse_dt(data.get("password_last_used")),
            mfa_active=_boolean(data, "mfa_active", False),
            access_keys=[AccessKey.from_dict(item) for item in data.get("access_keys") or []],
            attached_policies=list(data.get("attached_policies") or []),
            inline_policies=dict(data.get("inline_policies") or {}),
            groups=list(data.get("groups") or []),
        )


@dataclass
class Role:
    role_name: str
    arn: str
    assume_role_policy: dict[str, Any] = field(default_factory=dict)
    attached_policies: list[str] = field(default_factory=list)
    inline_policies: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Role:
        role_name = str(data["role_name"])
        return cls(
            role_name=role_name,
            arn=str(data.get("arn") or f"arn:aws:iam::unknown:role/{role_name}"),
            assume_role_policy=dict(data.get("assume_role_policy") or {}),
            attached_policies=list(data.get("attached_policies") or []),
            inline_policies=dict(data.get("inline_policies") or {}),
        )


@dataclass
class Group:
    group_name: str
    attached_policies: list[str] = field(default_factory=list)
    inline_policies: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Group:
        return cls(
            group_name=str(data["group_name"]),
            attached_policies=list(data.get("attached_policies") or []),
            inline_policies=dict(data.get("inline_policies") or {}),
        )


@dataclass
class CustomerPolicy:
    policy_name: str
    arn: str
    document: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CustomerPolicy:
        policy_name = str(data["policy_name"])
        return cls(
            policy_name=policy_name,
            arn=str(data.get("arn") or f"arn:aws:iam::unknown:policy/{policy_name}"),
            document=dict(data.get("document") or {}),
        )


@dataclass
class Inventory:
    account_id: str
    collected_at: datetime
    source: str
    account_summary: dict[str, Any] = field(default_factory=dict)
    password_policy: dict[str, Any] | None = None
    users: list[User] = field(default_factory=list)
    roles: list[Role] = field(default_factory=list)
    groups: list[Group] = field(default_factory=list)
    customer_policies: list[CustomerPolicy] = field(default_factory=list)
    collector_errors: list[str] = field(default_factory=list)
    caller_arn: str | None = None
    summary_available: bool = True
    password_policy_available: bool = True

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Inventory:
        if "account_id" not in data:
            raise ValueError("inventory is missing account_id")
        return cls(
            account_id=str(data["account_id"]),
            collected_at=require_dt(data.get("collected_at"), "collected_at"),
            source=str(data.get("source") or "fixture"),
            account_summary=dict(data.get("account_summary") or {}),
            password_policy=data.get("password_policy"),
            users=[User.from_dict(item) for item in data.get("users") or []],
            roles=[Role.from_dict(item) for item in data.get("roles") or []],
            groups=[Group.from_dict(item) for item in data.get("groups") or []],
            customer_policies=[CustomerPolicy.from_dict(item) for item in data.get("customer_policies") or []],
            collector_errors=list(data.get("collector_errors") or []),
            caller_arn=data.get("caller_arn"),
            summary_available=_boolean(data, "summary_available", True),
            password_policy_available=_boolean(data, "password_policy_available", True),
        )


@dataclass
class Finding:
    check_id: str
    title: str
    severity: str
    status: str
    resource: str
    evidence: str
    remediation: str
    nist_800_53: tuple[str, ...]
    iso_27001: tuple[str, ...]
    cis_aws: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "check_id": self.check_id,
            "title": self.title,
            "severity": self.severity,
            "status": self.status,
            "resource": self.resource,
            "evidence": self.evidence,
            "remediation": self.remediation,
            "nist_800_53": list(self.nist_800_53),
            "iso_27001": list(self.iso_27001),
            "cis_aws": self.cis_aws,
        }
