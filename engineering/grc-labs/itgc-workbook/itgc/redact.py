"""Redact host-identifying data from saved audit evidence before it is committed.

The evidence files (Lynis report, sshd -T, sysctl) can contain the hostname,
host IDs, IP addresses, MAC addresses, local usernames and home paths. This
module replaces them with stable placeholders so the raw evidence can sit in a
public repository and still be re-parsed by the tests.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

# Keys in lynis-report.dat whose whole value identifies the host.
LYNIS_IDENTITY_KEYS = {
    "hostname",
    "domainname",
    "resolv_conf_domain",
    "resolv_conf_search_domain",
    "hostid",
    "hostid2",
    "os_kernel_version_full",
    "linux_kernel_release",
    "uptime_in_seconds",
    "uptime_in_days",
    "report_datetime_start",
    "report_datetime_end",
    "auditor",
    "real_user",
    "home_directory",
}

# sshd -T keys whose values name local accounts or groups.
SSHD_IDENTITY_KEYS = {"allowusers", "allowgroups", "denyusers", "denygroups"}

IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
# Full form (8 groups) or compressed form with "::" and at least one group.
# A plain "10:30:100" (sshd MaxStartups) must not match.
IPV6_RE = re.compile(
    r"\b(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}\b"
    r"|\b(?:[0-9a-fA-F]{1,4}:){1,6}:(?:[0-9a-fA-F]{1,4}(?::[0-9a-fA-F]{1,4})*)?"
    r"|::(?:[0-9a-fA-F]{1,4}:){0,6}[0-9a-fA-F]{1,4}\b"
)
MAC_RE = re.compile(r"\b(?:[0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}\b")
HOME_RE = re.compile(r"/home/[A-Za-z0-9._-]+")
# Keep loopback and "any" addresses: they carry meaning for the checks.
KEEP_IPS = {"127.0.0.1", "0.0.0.0", "255.255.255.255"}  # noqa: S104 - compared with text, never opened


def _redact_ip(match: re.Match[str]) -> str:
    value = match.group(0)
    return value if value in KEEP_IPS else "<IP>"


def redact_text(text: str, extra_terms: list[str] | None = None) -> str:
    """Return text with host identifiers replaced by placeholders."""
    out_lines = []
    for line in text.splitlines():
        key, sep, _value = line.partition("=")
        if sep and key.strip().rstrip("[]") in LYNIS_IDENTITY_KEYS:
            out_lines.append(f"{key}=<REDACTED>")
            continue
        words = line.split(None, 1)
        if len(words) == 2 and words[0].lower() in SSHD_IDENTITY_KEYS:
            out_lines.append(f"{words[0]} <REDACTED>")
            continue
        out_lines.append(line)
    result = "\n".join(out_lines)
    if text.endswith("\n"):
        result += "\n"
    result = MAC_RE.sub("<MAC>", result)
    result = IPV6_RE.sub("<IP6>", result)
    result = IPV4_RE.sub(_redact_ip, result)
    result = HOME_RE.sub("/home/<USER>", result)
    for term in extra_terms or []:
        if term:
            result = re.sub(re.escape(term), "<REDACTED>", result, flags=re.IGNORECASE)
    return result


# Keys kept by --lynis-extract. Everything else in lynis-report.dat is host
# inventory (users, services, listeners, interfaces, cron jobs) that the
# control test does not need, so it stays on the host.
LYNIS_EXTRACT_KEYS = {
    "report_version_major",
    "report_version_minor",
    "lynis_version",
    "os",
    "os_name",
    "os_version",
    "hardening_index",
    "tests_executed",
    "tests_skipped",
    "warning[]",
    "suggestion[]",
    "details[]",
    "vulnerable_package[]",
    "vulnerable_packages_found",
}


def extract_lynis(text: str) -> str:
    """Keep only the lynis-report.dat keys the control test needs, then redact."""
    kept = [
        line
        for line in text.splitlines()
        if line.partition("=")[0].strip() in LYNIS_EXTRACT_KEYS
    ]
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    header = [
        "# Extract of lynis-report.dat made by itgc/redact.py --lynis-extract.",
        f"# sha256 of the full original report (kept on the host): {digest}",
        f"# lines kept: {len(kept)} of {len(text.splitlines())}",
    ]
    return redact_text("\n".join(header + kept) + "\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="raw evidence file")
    parser.add_argument("dest", type=Path, help="redacted output file")
    parser.add_argument(
        "--term",
        action="append",
        default=[],
        help="extra literal to redact (hostname, username); repeatable",
    )
    parser.add_argument(
        "--lynis-extract",
        action="store_true",
        help="keep only the lynis-report.dat keys the control test needs",
    )
    args = parser.parse_args(argv)
    text = args.source.read_text(encoding="utf-8", errors="replace")
    out = extract_lynis(text) if args.lynis_extract else text
    args.dest.write_text(redact_text(out, args.term), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
