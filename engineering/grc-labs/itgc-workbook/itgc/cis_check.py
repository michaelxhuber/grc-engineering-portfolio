"""Check saved `sshd -T` and `sysctl -a` output against a small CIS-derived baseline.

Supports ITGC-ACC-04 (secure remote administration) and ITGC-OPS-04
(secure configuration baseline). Check wording is our own; the CIS reference
column gives the recommendation number only, because the benchmark text is
licensed and is not reproduced here.

Accepted risk exceptions (approved, dated, with an expiry) turn a FAIL into
EXCEPTION, so the result shows the deviation without hiding it.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Check:
    check_id: str
    control_id: str
    cis_ref: str
    source: str  # "sshd" or "sysctl"
    key: str
    allowed: tuple[str, ...]
    description: str


BASELINE: tuple[Check, ...] = (
    # cis_ref = CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0 recommendation number.
    # "local" = our own baseline item with no direct CIS number.
    Check("SSH-01", "ITGC-ACC-04", "5.1.22", "sshd", "permitrootlogin", ("no",), "Direct root login over SSH is disabled"),
    Check("SSH-02", "ITGC-ACC-04", "local", "sshd", "passwordauthentication", ("no",), "SSH uses keys, not passwords"),
    Check("SSH-03", "ITGC-ACC-04", "5.1.21", "sshd", "permitemptypasswords", ("no",), "Empty passwords are refused"),
    Check("SSH-04", "ITGC-ACC-04", "5.1.18", "sshd", "maxauthtries", ("1", "2", "3", "4"), "Login attempts per connection are limited to 4 or fewer"),
    Check("SSH-05", "ITGC-ACC-04", "5.1.9", "sshd", "disableforwarding", ("yes",), "SSH forwarding (X11, agent, TCP) is off"),
    Check("NET-01", "ITGC-OPS-04", "3.3.1.1", "sysctl", "net.ipv4.ip_forward", ("0",), "The host does not route IPv4 packets"),
    Check("NET-02", "ITGC-OPS-04", "3.3.1.8", "sysctl", "net.ipv4.conf.all.accept_redirects", ("0",), "ICMP redirects are ignored"),
    Check("NET-03", "ITGC-OPS-04", "3.3.1.18", "sysctl", "net.ipv4.tcp_syncookies", ("1",), "TCP SYN cookies are on"),
    Check("KRN-01", "ITGC-OPS-04", "1.5.9", "sysctl", "kernel.randomize_va_space", ("2",), "Full address space layout randomisation is on"),
)


@dataclass(frozen=True)
class RiskAcceptance:
    check_id: str
    exception_id: str
    expires: date


@dataclass
class CheckResult:
    check_id: str
    control_id: str
    cis_ref: str
    description: str
    expected: str
    actual: str
    result: str  # PASS, FAIL, EXCEPTION or MISSING
    exception_id: str = ""


def parse_sshd(text: str) -> dict[str, str]:
    """`sshd -T` prints lowercase `key value` lines."""
    values: dict[str, str] = {}
    for line in text.splitlines():
        parts = line.strip().split(None, 1)
        if len(parts) == 2:
            values.setdefault(parts[0].lower(), parts[1].strip())
    return values


def parse_sysctl(text: str) -> dict[str, str]:
    """`sysctl -a` prints `key = value` lines."""
    values: dict[str, str] = {}
    for line in text.splitlines():
        key, sep, value = line.partition("=")
        if sep:
            values[key.strip()] = value.strip()
    return values


def run_checks(
    sshd: dict[str, str],
    sysctl: dict[str, str],
    acceptances: list[RiskAcceptance] | None = None,
    today: date | None = None,
) -> list[CheckResult]:
    today = today or date.today()
    accepted = {a.check_id: a for a in acceptances or [] if a.expires >= today}
    results = []
    for check in BASELINE:
        values = sshd if check.source == "sshd" else sysctl
        actual = values.get(check.key)
        if actual is None:
            outcome, exc = "MISSING", ""
        elif actual in check.allowed:
            outcome, exc = "PASS", ""
        elif check.check_id in accepted:
            outcome, exc = "EXCEPTION", accepted[check.check_id].exception_id
        else:
            outcome, exc = "FAIL", ""
        results.append(
            CheckResult(
                check_id=check.check_id,
                control_id=check.control_id,
                cis_ref=check.cis_ref,
                description=check.description,
                expected=" or ".join(check.allowed),
                actual=actual if actual is not None else "",
                result=outcome,
                exception_id=exc,
            )
        )
    return results


def control_summary(results: list[CheckResult]) -> dict[str, str]:
    """A control passes only if every check passes. EXCEPTION is not a pass."""
    summary: dict[str, str] = {}
    rank = {"PASS": 0, "EXCEPTION": 1, "MISSING": 2, "FAIL": 3}
    for r in results:
        current = summary.get(r.control_id, "PASS")
        summary[r.control_id] = max(current, r.result, key=rank.__getitem__)
    return summary


def load_acceptances(path: Path) -> list[RiskAcceptance]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return [
        RiskAcceptance(a["check_id"], a["exception_id"], date.fromisoformat(a["expires"]))
        for a in data
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sshd", type=Path, help="saved `sshd -T` output")
    parser.add_argument("sysctl", type=Path, help="saved `sysctl -a` output")
    parser.add_argument("--acceptances", type=Path, help="JSON list of approved risk acceptances")
    parser.add_argument("--as-of", type=date.fromisoformat, help="evaluation date (default today)")
    args = parser.parse_args(argv)
    acceptances = load_acceptances(args.acceptances) if args.acceptances else []
    results = run_checks(
        parse_sshd(args.sshd.read_text(encoding="utf-8")),
        parse_sysctl(args.sysctl.read_text(encoding="utf-8")),
        acceptances,
        args.as_of,
    )
    summary = control_summary(results)
    print(json.dumps({"controls": summary, "checks": [asdict(r) for r in results]}, indent=2))
    return 0 if all(v == "PASS" for v in summary.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
