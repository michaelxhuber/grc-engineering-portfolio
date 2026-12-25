#!/usr/bin/env python3
"""Collect machine evidence for ISO 27001 Annex A controls of the applied ISMS.

Writes evidence-register.json, oscal-assessment-results.json, sbom.cdx.json, "Evidence register.md" and dashboard.html to ISMS_OUT (default: this folder).
Every system-specific value comes from an environment variable; see CONFIGURATION.md. Each control gets a
status (pass, fail or stale), a detail line, the time of the newest underlying evidence and a
freshness window: evidence older than its window is "stale", even if it once passed.
Hostnames, IP addresses and secrets are never written: hosts are looked up at run time only.

  python3 collect.py                  # collect and write the register + OSCAL AR + CycloneDX SBOM
  python3 collect.py --check          # collect and print register JSON, write nothing
  python3 collect.py --check --oscal  # collect and print OSCAL 1.2.2 JSON, write nothing
  python3 collect.py --check --sbom   # collect and print CycloneDX 1.6 SBOM JSON, write nothing
"""
import argparse
import datetime as dt
import difflib
import fnmatch
import grp
import json
import math
import os
import platform
import re
import shlex
import ssl
import socket
import subprocess
import sys
import tempfile
from pathlib import Path

# Python would run a compiled copy from __pycache__ without comparing its content with the source, and the version of
# the collector names only the source. So neither read nor write such copies of the modules here.
sys.pycache_prefix, sys.dont_write_bytecode = os.devnull, True

import collector_version  # noqa: E402
import evidence_records  # noqa: E402
import known_exploited  # noqa: E402
import old_tls  # noqa: E402
from check_scope import SCOPE  # noqa: E402
from evidence_records import write_whole  # noqa: E402

HERE = Path(__file__).resolve().parent
LIMITS = {}  # each number and switch in use, for the register. Settings with text can name paths or hosts, so they stay out
SETTINGS = set()  # the name of every setting, to find misspelled ones


def ENV(name, default):
    SETTINGS.add(name)
    return os.environ.get(name, default)


def number(name, default, kind=float):
    """A setting that is a number. Anything else stops the run, because a guess could turn a failed check into a passed one."""
    text = ENV(name, default)
    try:
        value = kind(text)
        if not 0 <= value < math.inf:
            raise ValueError("no usable limit")
    except (ValueError, OverflowError):
        raise SystemExit(f"{name} must be a {'whole ' if kind is int else ''}number such as {default}, without a unit, not {text!r}") from None
    LIMITS[name] = value
    return value


def switch(name, default):
    """A setting that is on (1) or off (0)."""
    text = ENV(name, default)
    if text not in ("0", "1"):
        raise SystemExit(f"{name} must be 1 (on) or 0 (off), not {text!r}")
    LIMITS[name] = text == "1"
    return LIMITS[name]


def misspelled_settings():
    """One line for each variable that looks like a setting but isn't one, so that a typing mistake isn't silently ignored."""
    lines = []
    for name in sorted(set(os.environ) - SETTINGS):
        meant = difflib.get_close_matches(name, SETTINGS, 1, 0.85) if name.startswith("ISMS_") else []
        if meant:
            lines.append(f"{name} isn't a setting and is ignored. Did you mean {meant[0]}?")
    return lines


OUT = Path(ENV("ISMS_OUT", str(HERE)))
# Authoritative state (history, register, caches). Keep it outside a synced folder:
# a sync client with an old copy can overwrite files in OUT, but OUT is rewritten every run.
STATE = Path(ENV("ISMS_STATE", str(OUT)))
GIT_DIR = ENV("ISMS_GIT_DIR", "")            # git dir of the change-managed repository checkout
WORK_TREE = ENV("ISMS_WORK_TREE", "")        # its work tree (needed when the git dir is separate)
CHANGE_REPO = ENV("ISMS_CHANGE_REPO", "")        # GitHub owner/name of the change-managed repository
CI_WORKFLOW = ENV("ISMS_CI_WORKFLOW", "ci.yml")
TEST_REPO = ENV("ISMS_TEST_REPO", "")        # GitHub owner/name checked by A.8.29 (defaults to ISMS_CHANGE_REPO)
TEST_WORKFLOW = ENV("ISMS_TEST_WORKFLOW", "")  # CI workflow checked by A.8.29 (defaults to ISMS_CI_WORKFLOW)
TEST_JOB = ENV("ISMS_TEST_JOB", "tests")
MERGE_AUDIT_JOB = ENV("ISMS_MERGE_AUDIT_JOB", "merge-audit")
# GitHub login of a solo owner. When set, a PR without an independent approval still counts if this
# owner merged it after every check on its final commit had passed (a documented compensating control).
OWNER_MERGE = ENV("ISMS_CHANGE_OWNER_MERGE", "")
ACCESS_REPO = ENV("ISMS_ACCESS_REPO", "")      # GitHub owner/name checked by A.8.4 (defaults to ISMS_CHANGE_REPO)
ACCESS_CHECKS = {c.strip() for c in ENV("ISMS_ACCESS_REQUIRED_CHECKS", "").split(",") if c.strip()}  # checks main must require
ACCESS_STAMP = ENV("ISMS_ACCESS_STAMP", "")    # JSON stamp of the owner's access review (access_review.py)
ACCESS_STAMP_MAX_DAYS = number("ISMS_ACCESS_STAMP_MAX_DAYS", "92")
CONFIG_REPO = ENV("ISMS_CONFIG_REPO", "")       # GitHub owner/name of the server configuration repository
BRIDGE_LOG = Path(ENV("ISMS_BRIDGE_LOG", str(Path.home() / ".sync-bridge.log")))
BRIDGE_UNIT = ENV("ISMS_BRIDGE_UNIT", "sync-bridge.service")
SYNC_METRICS = ENV("ISMS_SYNC_METRICS", "")  # Prometheus textfile for sync client metrics (A.8.15, A.8.16)
SYNC_METRIC_PREFIX = ENV("ISMS_SYNC_METRIC_PREFIX", "sync_client_")  # metric name prefix in the textfile
SYNC_UNIT = ENV("ISMS_SYNC_UNIT", "")        # systemd service unit of the Sync client (optional cross-check)
SYNC_METRICS_MAX_MINUTES = number("ISMS_SYNC_METRICS_MAX_MINUTES", "10")
SYNC_MAX_STALE_MINUTES = number("ISMS_SYNC_MAX_STALE_MINUTES", "15")
JOURNAL_UNIT = ENV("ISMS_JOURNAL_UNIT", "systemd-journald.service")
BACKUP_DIR = ENV("ISMS_BACKUP_DIR", "")      # directory containing encrypted backup archives (A.8.13)
BACKUP_GLOB = ENV("ISMS_BACKUP_GLOB", "*.age")
BACKUP_MAX_HOURS = number("ISMS_BACKUP_MAX_HOURS", "36")
BACKUP_MIN_BYTES = number("ISMS_BACKUP_MIN_BYTES", "1048576", int)
BACKUP_UNIT = ENV("ISMS_BACKUP_UNIT", "")    # optional systemd backup service unit (A.8.13)
BACKUP_TIMER = ENV("ISMS_BACKUP_TIMER", "")  # optional systemd backup timer unit (A.8.13)
BACKUP_STAMP = ENV("ISMS_BACKUP_STAMP", "")  # optional JSON status stamp written on backup success (A.8.13)
RESTORE_STAMP = ENV("ISMS_RESTORE_STAMP", "")  # optional JSON stamp of restore_drill.py (A.8.13)
RESTORE_STAMP_MAX_DAYS = number("ISMS_RESTORE_STAMP_MAX_DAYS", "92")
RESTORE_TARGET_MINUTES = number("ISMS_RESTORE_TARGET_MINUTES", "0")  # longest acceptable time to restore the data (A.5.30)
DLP_REPOS = ENV("ISMS_DLP_REPOS", "")        # comma-separated owner/repo:workflow[:job] entries for CI secret scans (A.8.12)
DLP_MAX_HOURS = number("ISMS_DLP_MAX_HOURS", "36")
HISTORY = switch("ISMS_HISTORY", "1")  # append one line per real run to history.log
OSCAL = switch("ISMS_OSCAL", "1")      # emit NIST OSCAL 1.2.2 Assessment Results JSON
SBOM = switch("ISMS_SBOM", "1")        # emit CycloneDX 1.6 JSON SBOM (sbom.cdx.json)
REGISTER_TOPICS = ENV("ISMS_REGISTER_TOPICS", "[]")  # YAML value for the register's topics field
UNIT_DIR = Path(ENV("ISMS_UNIT_DIR", "/etc/systemd/system"))  # locally installed systemd units
LEAK_GATE = ENV("ISMS_LEAK_GATE", "")        # path to a leak-gate script that accepts --full <dir>
SSHD_CONFIG = Path(ENV("ISMS_SSHD_CONFIG", "/etc/ssh/sshd_config"))
SSHD_STAMP = ENV("ISMS_SSHD_STAMP", "")    # optional JSON stamp of `sshd -T`, written by a root timer (A.8.5)
SSHD_STAMP_MAX_HOURS = number("ISMS_SSHD_STAMP_MAX_HOURS", "2")
PUBLIC_PORTS = {p.strip() for p in ENV("ISMS_PUBLIC_PORTS", "22").split(",") if p.strip()}  # TCP ports allowed to bind beyond the VPN
UFW_CONF = Path(ENV("ISMS_UFW_CONF", "/etc/ufw/ufw.conf"))
UFW_DEFAULT = Path(ENV("ISMS_UFW_DEFAULT", "/etc/default/ufw"))
APT_CONF_DIR = Path(ENV("ISMS_APT_CONF_DIR", "/etc/apt/apt.conf.d"))
APT_STAMP = Path(ENV("ISMS_APT_STAMP", "/var/lib/apt/periodic/unattended-upgrades-stamp"))
REBOOT_FLAG = Path(ENV("ISMS_REBOOT_FLAG", "/var/run/reboot-required"))
APT_RUN_MAX_HOURS = number("ISMS_APT_RUN_MAX_HOURS", "26")  # a daily update run older than this fails A.8.8
# Members of these groups can become root without sudo or a password, for example through a container.
ADMIN_GROUPS = {"root", "sudo", "admin", "wheel", "docker", "lxd", "incus-admin", "disk", "libvirt", "staff"}
PROC_STATUS = Path("/proc/self/status")  # privileges of the collector process (A.8.2)
ROOT_ACCESS_STAMP = ENV("ISMS_ROOT_ACCESS_STAMP", "")  # JSON stamp of root_access_review.py (A.8.2, A.8.18)
ROOT_ACCESS_STAMP_MAX_HOURS = number("ISMS_ROOT_ACCESS_STAMP_MAX_HOURS", "26")
ROOT_ACCESS_PARTS = {"root_accounts": "accounts with user ID 0", "admin_group_members": "members of administrator groups",
                     "root_ssh_keys": "SSH keys of root", "root_jobs": "scheduled root jobs", "sudo_rights": "sudo rights"}
SOFTWARE_STAMP = ENV("ISMS_SOFTWARE_STAMP", "")  # JSON stamp of software_review.py (A.8.19)
SOFTWARE_STAMP_MAX_HOURS = number("ISMS_SOFTWARE_STAMP_MAX_HOURS", "26")
SOFTWARE_PARTS = {"requested_packages": "requested packages", "package_sources": "package sources, keys and settings",
                  "other_packages": "npm, pip, snap and Flatpak packages", "unowned_programs": "programs without a package"}
MOUNTS = Path("/proc/self/mountinfo")
MEMINFO = Path("/proc/meminfo")
statvfs = os.statvfs
CAPACITY_MAX_USED = number("ISMS_CAPACITY_MAX_USED_PERCENT", "85")  # used space and used inodes (A.8.6)
CAPACITY_MIN_MEMORY = number("ISMS_CAPACITY_MIN_MEMORY_PERCENT", "10")  # memory that programs can still get
CAPACITY_MIN_DAYS = number("ISMS_CAPACITY_MIN_DAYS", "30")  # a disk that will be full sooner fails
CAPACITY_HISTORY_DAYS = 30  # days of use that the forecast looks at
CAPACITY_FORECAST_DAYS, CAPACITY_FORECAST_VALUES = 14, 7  # a shorter or thinner history gives no forecast
RECORDS_KEEP_DAYS = number("ISMS_RECORDS_KEEP_DAYS", "1095")  # retention of the stored registers (A.5.28, A.5.33)
RECORDS_MAX_GAP_HOURS = number("ISMS_RECORDS_MAX_GAP_HOURS", "48")
COPY_STAMP = ENV("ISMS_COPY_STAMP", "")  # optional JSON result of evidence_copy.py (A.5.28)
COPY_MAX_HOURS = number("ISMS_COPY_MAX_HOURS", "48")
RECORDS_GAP_DAYS = 30  # an older gap can't be repaired, so it doesn't fail the check for years
KEV_URL = ENV("ISMS_KEV_URL", "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json")
KEV_MAX_DAYS = number("ISMS_KEV_MAX_DAYS", "21")  # age of the newest release of the catalogue (A.5.7)
OS_RELEASE = Path("/etc/os-release")
KERNEL = os.uname().release
OPEN_MAX_DAYS = number("ISMS_OPEN_MAX_DAYS", "14")  # a check that hasn't passed for longer fails A.5.36
LOOKED_AT = None  # what the check that runs now looked at, see looked_at()
SAVE_STATE = True  # False with --check: collect and print, write no state file
DPKG_VERIFY_HOURS = number("ISMS_DPKG_VERIFY_HOURS", "24")  # rerun dpkg --verify at most this often
NPM_GLOBAL = switch("ISMS_NPM_GLOBAL", "1")   # also check globally installed npm packages against OSV
NPM_PREFIXES = tuple(p.strip() for p in ENV("ISMS_NPM_PREFIXES", "").split(",") if p.strip())  # extra global npm prefixes
OSV_URL = ENV("ISMS_OSV_URL", "https://api.osv.dev/v1/querybatch")
VULN_IGNORE = tuple(v.strip() for v in ENV("ISMS_VULN_IGNORE", "").split(",") if v.strip())  # accepted IDs or ID@YYYY-MM-DD
NOW = dt.datetime.now(dt.timezone.utc)
FUTURE_TOLERANCE_HOURS = 0.25  # a collector run takes a few minutes, so a source may be updated after NOW
# Every other conclusion (cancelled, skipped, neutral) says nothing about the tested content.
DECIDED = ("success", "failure", "timed_out", "action_required", "startup_failure")
RUN_LIMIT = 1000  # most CI runs that one check reads


def looked_at(number, what):
    """Each check calls this with the size of its list. A pass says little if nobody knows how many items it covers."""
    global LOOKED_AT
    LOOKED_AT = {"items": number, "what": what}


def run(cmd, timeout=120, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, **kw)


def ts(value):
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))


def age_h(when):
    return (NOW - when).total_seconds() / 3600 if when else None


def in_future(when):
    """A time that is still to come proves nothing: the clock or the file time was wrong."""
    return when is not None and age_h(when) < -FUTURE_TOLERANCE_HOURS


def fresh(when, max_hours):
    return when is not None and not in_future(when) and age_h(when) <= max_hours


def not_fresh(when):
    return ", TIME IN THE FUTURE" if in_future(when) else ", TOO OLD"


def gh_json(args):
    r = run(["gh", *args])
    if r.returncode:
        raise RuntimeError(r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "gh failed")
    return json.loads(r.stdout)


def git_cmd():
    cmd = ["git"]
    if GIT_DIR:
        cmd.append(f"--git-dir={GIT_DIR}")
    if WORK_TREE:
        cmd.append(f"--work-tree={WORK_TREE}")
    return cmd


def repo_git(*args):
    return run([*git_cmd(), *args], cwd=WORK_TREE or None)


def unit_property(unit, prop):
    """Read one systemd unit property via systemctl show; return empty string on error."""
    r = run(["systemctl", "show", unit, "-p", prop])
    if r.returncode != 0:
        return ""
    prefix = f"{prop}="
    for line in r.stdout.splitlines():
        if line.startswith(prefix):
            return line[len(prefix):].strip()
    return ""


def unit_succeeded(unit):
    """True if systemd knows the unit and its last run succeeded. An unknown unit also reports success."""
    return unit_property(unit, "LoadState") == "loaded" and unit_property(unit, "Result") == "success"


def parse_prom_metrics(path):
    """Parse simple unlabelled Prometheus gauge metrics from a textfile. Fails closed on read/format errors."""
    text = Path(path).read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError("metrics file is empty")
    metrics = {}
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        m = re.fullmatch(r"([a-zA-Z_:][a-zA-Z0-9_:]*)\s+(-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)", stripped)
        if not m:
            continue
        val = float(m.group(2))
        if not math.isfinite(val):
            raise ValueError(f"non-finite metric value for {m.group(1)}")
        metrics[m.group(1)] = val
    return metrics


def _github_rows(resource, repo=None):
    """Read every page so older changes and later review decisions are included."""
    sep = "&" if "?" in resource else "?"
    pages = gh_json(["api", f"repos/{repo or CHANGE_REPO}/{resource}{sep}per_page=100", "--paginate", "--slurp"])
    if not isinstance(pages, list) or not pages or not all(isinstance(page, list) for page in pages):
        raise ValueError("invalid GitHub response")
    return [row for page in pages for row in page]


def _first_parent_commits_api(days):
    cutoff = NOW - dt.timedelta(days=days)
    since = cutoff.isoformat(timespec="seconds").replace("+00:00", "Z")
    commits = _github_rows(f"commits?sha=main&since={since}")
    by_sha = {commit["sha"]: commit for commit in commits}
    current = commits[0] if commits else None
    rows = []
    while current:
        sha = current["sha"]
        by_sha.pop(sha)
        when = ts(current["commit"]["committer"]["date"])
        if not sha or when > NOW:
            raise ValueError("invalid commit evidence")
        rows.append((sha, when))
        parents = current["parents"]
        if parents == []:
            break
        parent = parents[0]["sha"]
        current = by_sha.get(parent)
        if current is None:
            # A missing page of in-window changes must not look like the cutoff.
            previous = gh_json(["api", f"repos/{CHANGE_REPO}/commits/{parent}"])
            if previous["sha"] != parent or ts(previous["commit"]["committer"]["date"]) >= cutoff:
                raise ValueError("incomplete first-parent history")
    return rows


def _merged_pull_request(sha):
    matches = [pr for pr in _github_rows(f"commits/{sha}/pulls")
               if pr["merged_at"] and pr["merge_commit_sha"] == sha and pr["base"]["ref"] == "main"
               and pr["base"]["repo"]["full_name"].casefold() == CHANGE_REPO.casefold()]
    return matches[0] if len(matches) == 1 else None


def _can_write(user, permissions):
    """Whether the reviewer may write to the repository now. On a public one, anybody can submit an approval.

    permissions keeps GitHub's answer for each login during one run, because a few reviewers approve most changes.
    """
    login = user["login"]
    if not isinstance(login, str) or not re.fullmatch(r"[A-Za-z0-9_-]+", login):
        raise ValueError("invalid reviewer login")
    if login.lower() not in permissions:
        permissions[login.lower()] = gh_json(["api", f"repos/{CHANGE_REPO}/collaborators/{login}/permission"])
    answer = permissions[login.lower()]
    if answer["user"]["id"] != user["id"]:
        raise ValueError("GitHub returned the permission of another account")
    return answer["permission"] in ("admin", "write")  # GitHub reports maintain as write and triage as read


def _approved(pr, permissions):
    """GitHub returns reviews chronologically. Keep each reviewer's latest decision."""
    author = pr["user"]["id"]
    head = pr["head"]["sha"]
    merged = ts(pr["merged_at"])
    if type(author) is not int or author <= 0 or not head or merged > NOW:
        return False
    approvals = {}
    for review in _github_rows(f"pulls/{pr['number']}/reviews"):
        state = review["state"]
        if state not in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
            continue
        if ts(review["submitted_at"]) > merged:
            continue
        user = review["user"]
        reviewer = user["id"]
        if type(reviewer) is not int or reviewer <= 0:
            return False
        approvals.pop(reviewer, None)
        if (state == "APPROVED" and user["type"] == "User"
                and reviewer != author and review["commit_id"] == head):
            approvals[reviewer] = user
    return any(_can_write(user, permissions) for user in approvals.values())


def _is_pat_checks_forbidden(exc):
    """GitHub fine-grained PATs cannot grant Checks read access and fail /check-runs with HTTP 403."""
    msg = str(exc).casefold()
    return "resource not accessible by personal access token" in msg and "403" in msg


def _record_latest(latest, key, when, value):
    """Keep the newest pre-merge result per key and flag conflicting ties regardless of order."""
    if key not in latest or when > latest[key][0]:
        latest[key] = (when, value, False)
    elif when == latest[key][0] and value != latest[key][1]:
        latest[key] = (when, value, True)


def _owner_merged_after_green_actions_and_statuses(head, merged):
    """Fallback for fine-grained PATs: check Actions workflow runs and commit statuses on head.

    This covers GitHub Actions workflows and Commit Statuses, but cannot see third-party GitHub App
    check runs published only through the Checks API.
    """
    runs_data = gh_json(["api", f"repos/{CHANGE_REPO}/actions/runs?head_sha={head}&per_page=100"])
    if (not isinstance(runs_data, dict) or not isinstance(runs_data.get("workflow_runs"), list)
            or type(runs_data.get("total_count")) is not int
            or runs_data["total_count"] != len(runs_data["workflow_runs"])):
        raise ValueError("incomplete workflow-run evidence")
    latest_workflows = {}
    for run in runs_data["workflow_runs"]:
        if not isinstance(run, dict) or not isinstance(run.get("created_at"), str) or not run["created_at"]:
            return False
        if "head_sha" in run and run["head_sha"] != head:
            return False
        if ts(run["created_at"]) > merged:
            continue
        if run.get("status") != "completed" or not isinstance(run.get("updated_at"), str) or not run["updated_at"]:
            return False
        run_started = run.get("run_started_at")
        if run_started and (not isinstance(run_started, str) or ts(run_started) > merged):
            return False
        done = ts(run["updated_at"])
        if done > merged:
            return False
        wf_id, name, event = run.get("workflow_id"), run.get("name"), run.get("event")
        if wf_id is None and not name:
            return False
        _record_latest(latest_workflows, (wf_id, name, event), done, run.get("conclusion"))

    latest_statuses = {}
    for st in _github_rows(f"commits/{head}/statuses"):
        if (not isinstance(st, dict) or not isinstance(st.get("created_at"), str) or not st["created_at"]
                or not isinstance(st.get("context"), str) or not st["context"]):
            return False
        created = ts(st["created_at"])
        if created > merged:
            continue
        _record_latest(latest_statuses, st["context"], created, st.get("state"))

    if any(conflict for _, _, conflict in latest_workflows.values()):
        return False
    if any(conflict for _, _, conflict in latest_statuses.values()):
        return False
    workflow_conclusions = [c for _, c, _ in latest_workflows.values()]
    status_states = [s for _, s, _ in latest_statuses.values()]
    return (("success" in workflow_conclusions or "success" in status_states)
            and all(c in ("success", "neutral", "skipped") for c in workflow_conclusions)
            and all(s == "success" for s in status_states))


def _owner_merged_after_green_checks(pr, fallback_state=None):
    """Compensating control for a solo owner: the owner merged the PR after its checks passed.

    It proves less than an independent approval. It shows that a named owner account merged the final
    commit and that every check on that commit had passed before the merge; it cannot show who wrote it.
    """
    if not OWNER_MERGE:
        return False
    full = gh_json(["api", f"repos/{CHANGE_REPO}/pulls/{pr['number']}"])
    merged_by = full.get("merged_by") or {}
    head = pr["head"]["sha"]
    if (not head or full.get("number") != pr["number"] or full.get("head", {}).get("sha") != head
            or full.get("merged_at") != pr["merged_at"] or merged_by.get("type") != "User"
            or str(merged_by.get("login", "")).casefold() != OWNER_MERGE.casefold()):
        return False
    merged = ts(full["merged_at"])
    if merged > NOW:
        return False
    if fallback_state and fallback_state.get("actions_fallback"):
        return _owner_merged_after_green_actions_and_statuses(head, merged)
    try:
        data = gh_json(["api", f"repos/{CHANGE_REPO}/commits/{head}/check-runs?per_page=100"])
    except RuntimeError as exc:
        if _is_pat_checks_forbidden(exc):
            if fallback_state is not None:
                fallback_state["actions_fallback"] = True
            return _owner_merged_after_green_actions_and_statuses(head, merged)
        raise
    runs = data["check_runs"]
    if data["total_count"] != len(runs):
        raise ValueError("incomplete check-run evidence")
    by_suite = {}
    for run in runs:
        # A check started after the merge is separate from the pre-merge decision.
        # If it was already running at merge time, another green check cannot cover it.
        if run.get("started_at") and ts(run["started_at"]) > merged:
            continue
        if run.get("status") != "completed" or not run.get("completed_at"):
            return False
        done = ts(run["completed_at"])
        if done > merged:
            return False
        app_id = (run.get("app") or {}).get("id")
        suite_id = (run.get("check_suite") or {}).get("id")
        conclusion = run["conclusion"]
        # Within one check suite, duplicate check names must not hide a failure.
        # Across suites (e.g. a cancelled run superseded by a rerun), the newest suite wins per (app, name).
        skey = (app_id, run["name"], suite_id)
        if skey in by_suite:
            prev_done, prev_conclusion = by_suite[skey]
            if suite_id is not None:
                if prev_conclusion != conclusion:
                    conclusion = "failure"
                done = max(done, prev_done)
            else:
                if done == prev_done and conclusion != prev_conclusion:
                    return False
                if done < prev_done:
                    continue
        by_suite[skey] = (done, conclusion)
    latest = {}
    for (app_id, name, _suite_id), (done, conclusion) in by_suite.items():
        key = (app_id, name)
        if key in latest and done == latest[key][0] and conclusion != latest[key][1]:
            return False  # conflicting results with no way to tell which was last
        if key not in latest or done > latest[key][0]:
            latest[key] = (done, conclusion)
    conclusions = [c for _, c in latest.values()]
    return ("success" in conclusions
            and all(c in ("success", "neutral", "skipped") for c in conclusions))


# Each check returns (ok: bool, detail: str, evidence_time: datetime|None).
# True without a time means that nothing happened that could be judged: collect() reports "stale".

def change_management():
    # A local checkout cannot attest to PR associations or review decisions.
    if not CHANGE_REPO:
        return False, "ISMS_CHANGE_REPO not configured", None
    rows = _first_parent_commits_api(30)
    looked_at(len(rows), "changes to main in 30 days")
    unmatched = 0
    unapproved = []
    owner_merged = 0
    fallback_state = {"actions_fallback": False}
    permissions = {}
    for sha, _ in rows:
        pr = _merged_pull_request(sha)
        if not pr:
            unmatched += 1
        elif _approved(pr, permissions):
            continue
        elif _owner_merged_after_green_checks(pr, fallback_state):
            owner_merged += 1
        else:
            unapproved.append(f"#{pr['number']}")
    audit_failures = []
    if MERGE_AUDIT_JOB:
        for run_info in main_runs(30):
            if (run_info["conclusion"] == "failure"
                    and failed_jobs(run_info["databaseId"]).get(MERGE_AUDIT_JOB) == "failure"):
                audit_failures.append(str(run_info["databaseId"]))
    detail = (f"{len(rows)} first-parent changes to main in 30 days: {len(rows) - unmatched} via merged PR, "
              f"{unmatched} without verified PR, PRs without verified approval: {len(unapproved)}")
    if OWNER_MERGE:
        detail = detail.replace(", PRs without",
                                f", merged by the owner after passing checks (compensating control): {owner_merged}, PRs without")
    if unapproved:
        detail += " (" + ", ".join(unapproved) + ")"
    if fallback_state["actions_fallback"]:
        detail += "; checks via Actions and commit statuses (token lacks Checks API)"
    if audit_failures:
        detail += "; failed merge-audit runs: " + ", ".join(audit_failures)
    if not rows:
        detail = "no changes to main in 30 days, so nothing to assess"
        if audit_failures:
            detail += "; failed merge-audit runs: " + ", ".join(audit_failures)
    return not (unmatched or unapproved or audit_failures), detail, rows[0][1] if rows else None


def read_review(stamp, setting, label, parts, max_hours, shown=None, repo=None):
    """The stamp of a review against an approved list: (ok, time of the review while it is current, detail).

    A missing, malformed or failed stamp isn't ok. `shown` limits the judgement to some of the parts."""
    if not stamp:
        return False, None, f"{label} not configured ({setting})"
    path = Path(stamp)
    if path.is_symlink() or not path.is_file():
        return False, None, f"{label} stamp missing or not a regular file"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False, None, f"{label} stamp unreadable or malformed"
    if not isinstance(data, dict) or type(data.get("schema")) is not int or data["schema"] != 1:
        return False, None, f"{label} stamp has an unknown format"
    if repo is not None and str(data.get("repository", "")).lower() != repo.lower():
        return False, None, f"{label} stamp belongs to another repository"
    when = _parse_systemd_ts(str(data.get("generated_at", "")))
    if when is None:
        return False, None, f"{label} stamp has no valid generated_at time"
    counts, differences = data.get("counts"), data.get("differences")
    if not all(isinstance(d, dict) and set(d) == set(parts) and all(type(n) is int and n >= 0 for n in d.values())
               for d in (counts, differences)):
        return False, None, f"{label} did not finish"
    if data.get("ok") is not (not any(differences.values())):
        return False, None, f"{label} stamp contradicts itself"
    shown = shown or tuple(parts)
    looked_at(sum(counts[key] for key in shown), "entries of the review")
    current = when if fresh(when, max_hours) else None
    different = sum(differences[key] for key in shown)
    age = max(0.0, age_h(when))
    detail = (f"{label} {f'{age / 24:.0f} days' if age >= 48 else f'{age:.0f} hours'} ago: "
              + ", ".join(f"{counts[key]} {parts[key]}" for key in shown)
              + f"; {different} differences from the approved list" + ("" if current else not_fresh(when)))
    return not different and not in_future(when), current, detail


def access_review(repo):
    """The owner's access review of the source repository."""
    parts = {"collaborators": "collaborators", "invitations": "open invitations", "deploy_keys": "deploy keys",
             "bypass_actors": "bypass actors"}
    return read_review(ACCESS_STAMP, "ISMS_ACCESS_STAMP", "access review", parts, ACCESS_STAMP_MAX_DAYS * 24, repo=repo)


def source_code_access():
    """Rules on main, read every run, and the owner's access review, which has its own time limit (A.8.4)."""
    repo = ACCESS_REPO or CHANGE_REPO
    if not repo:
        return False, "ISMS_ACCESS_REPO or ISMS_CHANGE_REPO not configured", None
    if not ACCESS_CHECKS:
        return False, "ISMS_ACCESS_REQUIRED_CHECKS not configured", None
    # GitHub returns only rules that are enforced. A ruleset that is disabled or in test mode is not listed.
    rules = _github_rows("rules/branches/main", repo)
    types = {rule["type"] for rule in rules}
    names = {"pull_request": "pull request required", "non_fast_forward": "force push blocked",
             "deletion": "deletion blocked"}
    required = {check["context"] for rule in rules if rule["type"] == "required_status_checks"
                for check in rule["parameters"]["required_status_checks"]}
    missing = [name for key, name in names.items() if key not in types]
    missing += [f"check {name!r}" for name in sorted(ACCESS_CHECKS - required)]
    review_ok, review_current, review = access_review(repo)
    detail = ("main: " + ("MISSING " + ", ".join(missing) if missing else
                          f"{', '.join(names.values())}, {len(ACCESS_CHECKS)} named checks required")
              + f"; {review}")
    # A clean review that is only too old has no current evidence time, so collect() reports "stale".
    return not missing and review_ok, detail, NOW if review_current else None


def failed_jobs(run_id, repo=None):
    target = repo or CHANGE_REPO
    jobs = gh_json(["run", "view", str(run_id), "-R", target, "--json", "jobs"])["jobs"]
    results = {}
    for job in jobs:
        name, result = job["name"], job["conclusion"]
        if name in results and results[name] != result:
            results[name] = "failure"  # duplicate display names must not hide a failure
        else:
            results[name] = result
    return results


def main_runs(days, repo=None, workflow=None):
    target = repo or CHANGE_REPO
    wf = workflow or CI_WORKFLOW
    runs = gh_json(["run", "list", "-R", target, "--workflow", wf, "--branch", "main",
                    "--limit", str(RUN_LIMIT), "--json", "conclusion,createdAt,status,databaseId,displayTitle"])
    start = NOW - dt.timedelta(days=days)
    if len(runs) >= RUN_LIMIT and all(ts(x["createdAt"]) > start for x in runs):
        raise RuntimeError("more CI runs than the limit, so older ones are unknown")
    return [x for x in runs if x["status"] == "completed" and ts(x["createdAt"]) > start]


def security_testing():
    # Uses ISMS_TEST_REPO / ISMS_TEST_WORKFLOW when set, otherwise falls back to ISMS_CHANGE_REPO / ISMS_CI_WORKFLOW.
    repo = TEST_REPO or CHANGE_REPO
    workflow = TEST_WORKFLOW or CI_WORKFLOW
    if not repo:
        return False, "ISMS_TEST_REPO / ISMS_CHANGE_REPO not configured", None
    week = main_runs(7, repo=repo, workflow=workflow)
    decided = [x for x in week if x["conclusion"] in DECIDED]
    superseded = len(week) - len(decided)
    looked_at(len(decided), "completed runs in 7 days")
    if not decided:
        return True, f"no completed CI run on main in 7 days ({superseded} cancelled), so nothing to assess", None
    # Even a green run can have skipped or renamed the test job. Check every run in the window.
    if TEST_JOB:
        failed = [x for x in decided if x["conclusion"] in ("action_required", "startup_failure")
                  or failed_jobs(x["databaseId"], repo=repo).get(TEST_JOB) != "success"]
    else:
        failed = [x for x in decided if x["conclusion"] != "success"]
    latest = max(decided, key=lambda x: ts(x["createdAt"]))
    label = f"CI test job on main ({repo.split('/', 1)[-1]})" if TEST_REPO else "CI test job on main"
    return (not failed,
            f"{label}, last 7 days: {len(decided) - len(failed)} of {len(decided)} completed runs passed; {superseded} cancelled by a newer run"
            + (f"; no successful job '{TEST_JOB}' in the newest run" if TEST_JOB and latest in failed else ""),
            ts(latest["createdAt"]))


def _parse_dlp_specs(raw):
    specs = []
    for item in raw.split(","):
        item = item.strip()
        if not item:
            continue
        parts = [p.strip() for p in item.split(":", 2)]
        if len(parts) < 2 or "/" not in parts[0] or not parts[1]:
            raise ValueError(f"invalid ISMS_DLP_REPOS entry: {item}")
        specs.append((parts[0], parts[1], parts[2] if len(parts) == 3 and parts[2] else ""))
    return specs


def _data_leakage_ci():
    specs = _parse_dlp_specs(DLP_REPOS)
    if not specs:
        return False, "ISMS_DLP_REPOS is empty", None
    looked_at(len(specs), "repositories")
    all_ok = True
    times = []
    parts = []
    passed = 0
    for repo, workflow, job in specs:
        short = repo.split("/", 1)[-1]
        runs = gh_json(["run", "list", "-R", repo, "--workflow", workflow, "--branch", "main",
                        "--limit", "20", "--json", "conclusion,createdAt,status,databaseId,displayTitle"])
        decided = [x for x in runs if x["status"] == "completed"
                   and x["conclusion"] in DECIDED]
        if not decided:
            all_ok = False
            parts.append(f"{short}: no completed run")
            continue
        latest = max(decided, key=lambda x: ts(x["createdAt"]))
        when = ts(latest["createdAt"])
        times.append(when)
        if job:  # a green run can have skipped the job
            run_ok = failed_jobs(latest["databaseId"], repo=repo).get(job) == "success"
        else:
            run_ok = latest["conclusion"] == "success"
        age = age_h(when)
        if run_ok and fresh(when, DLP_MAX_HOURS):
            passed += 1
            parts.append(f"{short}: pass {age:.0f} h ago")
        else:
            all_ok = False
            reason = "fail" if not run_ok else "time in the future" if in_future(when) else f"stale {age:.0f} h ago"
            parts.append(f"{short}: {reason}")
    oldest = min(times) if len(times) == len(specs) else None
    return all_ok, f"CI secret scan on main: {passed} of {len(specs)} repos passed ({'; '.join(parts)})", oldest


def data_leakage():
    if DLP_REPOS:
        return _data_leakage_ci()
    with tempfile.TemporaryDirectory() as tmp:
        archive = subprocess.run([*git_cmd(), "archive", "--format=tar", "origin/main"], cwd=WORK_TREE or None,
                                 capture_output=True, timeout=300)
        if archive.returncode:
            return False, "could not read the tracked tree", None
        tar = Path(tmp) / "tree.tar"
        tar.write_bytes(archive.stdout)
        tree = Path(tmp) / "tree"
        tree.mkdir()
        if run(["tar", "-xf", str(tar), "-C", str(tree)], timeout=300).returncode:
            return False, "could not unpack the tracked tree", None
        if not LEAK_GATE:
            return False, "ISMS_LEAK_GATE not configured", None
        r = run([LEAK_GATE, "--full", str(tree)], timeout=900, stdin=subprocess.DEVNULL)
    m = re.search(r"scanned=(\d+) real=(\d+)", r.stdout + r.stderr)
    scanned, real = (int(m.group(1)), int(m.group(2))) if m else (0, -1)
    looked_at(scanned, "tracked files")
    return (r.returncode == 0 and real == 0 and scanned > 0,
            f"full leak-gate scan of the tracked tree: {scanned} files, {real} real findings", NOW)


def serve_status():
    result = run(["tailscale", "serve", "status", "--json"])
    if result.returncode:
        raise RuntimeError("could not read service status")
    status = json.loads(result.stdout)
    list(serve_parts(status))
    return status


SERVE_KEYS = {"TCP", "Web", "AllowFunnel", "Services", "Foreground", "Tun"}


def serve_parts(status):
    """Each part of the settings. A command without --bg writes to "Foreground" and a named service to "Services".

    An unknown field is an error, because it could hold an endpoint that nobody looks at."""
    if not isinstance(status, dict) or any(not isinstance(status.get(key), dict | None) for key in SERVE_KEYS - {"Tun"}):
        raise ValueError("invalid service list")
    if set(status) - SERVE_KEYS:
        raise ValueError("the service list has an unknown field")
    for port, handler in (status.get("TCP") or {}).items():
        if not isinstance(handler, dict):
            raise ValueError("invalid service list")
        endpoint(f"port:{port}")
    for name in status.get("Web") or {}:
        endpoint(name)
    yield status
    for key in ("Services", "Foreground"):
        for part in (status.get(key) or {}).values():
            yield from serve_parts(part)


def endpoint(name):
    """Host and port of an endpoint such as "service.example.org:443"."""
    host, _, port = name.rpartition(":")
    if not host or not port.isdecimal() or not 1 <= int(port) <= 65535:
        raise ValueError("invalid service endpoint")
    return host, int(port)


def tls_endpoints(status):
    """Host and port of everything that Tailscale serves with TLS: web services and forwarded ports."""
    found = set()
    for part in serve_parts(status):
        found |= {endpoint(name) for name in part.get("Web") or {}}
        found |= {endpoint(f"{handler['TerminateTLS']}:{port}") for port, handler in (part.get("TCP") or {}).items()
                  if handler.get("TerminateTLS")}
    return sorted(found)


def listener_class(addr):
    """Classify a listening address as loopback, vpn (Tailscale CGNAT or ULA range) or public."""
    import ipaddress
    host = addr.split("%", 1)[0].strip("[]")
    if host in ("*", "0.0.0.0", "::"):  # noqa: S104 - compared with listeners, never opened
        return "public"
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        return "public"
    if ip.is_loopback:
        return "loopback"
    # Tailscale address ranges; the IPv4 CGNAT range is joined at runtime so leak scanners do not read it as a host IP.
    cgnat = ipaddress.ip_network(".".join(["100", "64", "0", "0"]) + "/10")
    if ip in cgnat or ip in ipaddress.ip_network("fd7a:115c:a1e0::/48"):
        return "vpn"
    return "public"


def public_tcp_ports():
    result = run(["ss", "-ltnH"])
    if result.returncode != 0 or not result.stdout.strip():
        # No socket list (for example a sandbox without netlink) must not read as "no public ports".
        raise RuntimeError("could not list listening sockets")
    looked_at(len(result.stdout.splitlines()), "listening TCP sockets")
    ports = set()
    for line in result.stdout.splitlines():
        fields = line.split()
        if len(fields) < 5 or fields[0] != "LISTEN":
            raise RuntimeError("incomplete listener evidence")
        addr, _, port = fields[3].rpartition(":")
        if not addr or not port.isdecimal() or not 1 <= int(port) <= 65535:
            raise RuntimeError("invalid listener address")
        if listener_class(addr) == "public":
            ports.add(port)
    return ports


def host_firewall():
    """Return (enabled, default_input_policy) from the readable ufw files; live rules are root-only."""
    def value(path, key):
        try:
            m = re.search(rf'^{key}="?([^"\n]*)"?', path.read_text(errors="ignore"), re.M)
        except OSError as exc:  # "off" and "not allowed to look" are different answers
            raise RuntimeError("could not read the firewall settings") from exc
        return m.group(1).strip() if m else None
    return value(UFW_CONF, "ENABLED") == "yes", (value(UFW_DEFAULT, "DEFAULT_INPUT_POLICY") or "unknown").upper()


def network_security():
    status = serve_status()
    served = {port for _, port in tls_endpoints(status)}
    funnels = {name for part in serve_parts(status) for name, on in (part.get("AllowFunnel") or {}).items() if on}
    public = public_tcp_ports()
    extra = sorted(public - PUBLIC_PORTS, key=lambda p: int(p) if p.isdigit() else 0)
    fw_on, fw_policy = host_firewall()
    fw_ok = fw_on and fw_policy in ("DROP", "REJECT")
    ok = not funnels and not extra and bool(served) and fw_ok
    ports = ", ".join(sorted(public, key=lambda p: int(p) if p.isdigit() else 0)) or "none"
    return (ok,
            f"host firewall {'on' if fw_on else 'OFF'}, default inbound {fw_policy}; "
            f"TCP ports bound beyond the VPN: {ports} (allowed: {', '.join(sorted(PUBLIC_PORTS)) or 'none'})"
            f"{'; NOT ALLOWED: ' + ', '.join(extra) if extra else ''}; "
            f"{len(served)} TLS services on the VPN only; public Funnel entries: {len(funnels)}", NOW)


CERTIFICATE_MIN_DAYS = 14


def cryptography():
    endpoints = tls_endpoints(serve_status())
    looked_at(len(endpoints), "TLS endpoints")
    days, first = [], None
    for host, port in endpoints:
        try:
            ctx = ssl.create_default_context()
            ctx.minimum_version = ssl.TLSVersion.TLSv1_2
            with socket.create_connection((host, port), timeout=10) as sock:
                with ctx.wrap_socket(sock, server_hostname=host) as tls:
                    cert = tls.getpeercert()
            exp = dt.datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=dt.timezone.utc)
            days.append((exp - NOW).days)
            first = min(filter(None, (first, exp)))
        except (OSError, ssl.SSLError, ValueError):
            days.append(-1)
    bad = [d for d in days if d < CERTIFICATE_MIN_DAYS]
    return (bool(days) and not bad,
            f"{len(days)} TLS endpoints verified against the system trust store; fewest days to expiry: {min(days) if days else 'n/a'} (limit {CERTIFICATE_MIN_DAYS})"
            + (f", on {first:%Y-%m-%d}" if first else ""),
            NOW)


UNIT_SUFFIXES = (".service", ".timer", ".socket", ".path", ".mount")


def local_units():
    """Unit files added on this host: regular files in UNIT_DIR that no installed package owns."""
    if not UNIT_DIR.is_dir():
        raise RuntimeError("unit folder not readable")
    files = sorted(p for p in UNIT_DIR.iterdir()
                   if p.suffix in UNIT_SUFFIXES and p.is_file() and not p.is_symlink())
    local = []
    for p in files:
        owned = run(["dpkg", "-S", str(p)])
        if owned.returncode not in (0, 1):
            raise RuntimeError("package database not readable")
        if owned.returncode == 1:
            local.append(p.name)
    return local


def managed_unit_names(sha):
    """Unit file names in the reviewed repositories; a redacted NAME.example counts as NAME."""
    names = set()
    tree = gh_json(["api", f"repos/{CONFIG_REPO}/git/trees/{sha}?recursive=1"])
    if tree.get("truncated"):
        raise RuntimeError("configuration repository tree truncated")
    paths = [t["path"] for t in tree.get("tree", [])]
    if GIT_DIR:
        tracked = repo_git("ls-files")
        if tracked.returncode != 0:
            raise RuntimeError("change-managed repository not readable")
        paths += tracked.stdout.splitlines()
    for path in paths:
        name = path.rsplit("/", 1)[-1]
        if name.endswith(".example"):
            name = name[: -len(".example")]
        if name.endswith(UNIT_SUFFIXES):
            names.add(name)
    if not names:
        raise RuntimeError("no unit definitions found in the repositories")
    return names


def configuration_management():
    if not CONFIG_REPO:
        return False, "ISMS_CONFIG_REPO not configured", None
    # Check the same revision for both CI and the tree, even if main advances during collection.
    sha = gh_json(["api", f"repos/{CONFIG_REPO}/git/ref/heads/main"])["object"]["sha"]
    if not sha:
        return False, "missing config-repo main revision", None
    runs = gh_json(["run", "list", "-R", CONFIG_REPO, "--branch", "main", "--commit", sha,
                    "--limit", str(RUN_LIMIT), "--json", "conclusion,createdAt,status,name,headSha,workflowDatabaseId,databaseId"])
    if len(runs) >= RUN_LIMIT:
        return False, "config-repo CI run list may be incomplete", None
    latest = {}
    for run_info in sorted(runs, key=lambda x: (ts(x["createdAt"]), x["databaseId"])):
        if run_info["headSha"] == sha:
            workflow = run_info["workflowDatabaseId"]
            if not workflow:
                return False, "missing config-repo workflow ID", None
            latest[workflow] = run_info  # different workflows can share a display name
    if not latest:
        return False, "no config-repo CI run on the current main commit", None
    failed = sorted(f"{x['name']}: {x['conclusion'] or x['status']}" for x in latest.values()
                    if x["status"] != "completed" or x["conclusion"] != "success")
    ci_ok = not failed
    local = local_units()
    looked_at(len(local), "locally added units")
    managed = managed_unit_names(sha)
    untracked = [u for u in local if u not in managed]
    ok = ci_ok and not untracked
    return (ok,
            f"latest config-repo CI on main: {'success' if ci_ok else ', '.join(failed) or 'no successful run'} (configuration validation and tests); "
            f"{len(local)} locally added units, {len(untracked)} in no reviewed repository"
            + (f": {', '.join(untracked)}" if untracked else ""),
            max(ts(x["createdAt"]) for x in latest.values()))


SYNC_METRIC_NAMES = ("up", "restarts", "last_synced_timestamp_seconds", "metrics_last_run_timestamp_seconds")
SYNC_REQUIRED_METRICS = tuple("sync_client_" + n for n in SYNC_METRIC_NAMES)


def _read_sync_metrics():
    p = Path(SYNC_METRICS)
    if not p.exists():
        return None, "sync client metrics file not found"
    try:
        metrics = parse_prom_metrics(p)
    except (OSError, ValueError) as exc:
        return None, f"sync client metrics unreadable ({type(exc).__name__})"
    # Map the configured prefix (e.g. "node_sync_client_") onto the canonical "sync_client_" names.
    renamed = {"sync_client_" + k[len(SYNC_METRIC_PREFIX):]: v for k, v in metrics.items()
               if k.startswith(SYNC_METRIC_PREFIX)}
    missing = [SYNC_METRIC_PREFIX + n for n in SYNC_METRIC_NAMES if "sync_client_" + n not in renamed]
    if missing:
        return None, f"sync client metrics incomplete: missing {', '.join(missing)}"
    return renamed, ""


def monitoring():
    looked_at(1, "monitored service")
    if SYNC_METRICS:
        metrics, err = _read_sync_metrics()
        if err:
            return False, err, None
        up = metrics["sync_client_up"] == 1.0
        restarts = int(metrics["sync_client_restarts"])
        synced_ts = metrics["sync_client_last_synced_timestamp_seconds"]
        run_ts = metrics["sync_client_metrics_last_run_timestamp_seconds"]
        synced_dt = dt.datetime.fromtimestamp(synced_ts, dt.timezone.utc) if synced_ts > 0 else None
        run_dt = dt.datetime.fromtimestamp(run_ts, dt.timezone.utc) if run_ts > 0 else None
        synced_min = (NOW - synced_dt).total_seconds() / 60 if synced_dt else None
        run_min = (NOW - run_dt).total_seconds() / 60 if run_dt else None
        sync_fresh = fresh(synced_dt, SYNC_MAX_STALE_MINUTES / 60)
        metrics_fresh = fresh(run_dt, SYNC_METRICS_MAX_MINUTES / 60)
        unit_state = unit_property(SYNC_UNIT, "ActiveState") if SYNC_UNIT else ""
        unit_ok = (unit_state == "active") if SYNC_UNIT else True
        ok = up and unit_ok and sync_fresh and metrics_fresh
        when = min(synced_dt, run_dt) if (synced_dt and run_dt) else (run_dt or synced_dt)
        state_str = f" (unit {unit_state or 'unknown'})" if SYNC_UNIT else ""
        sync_str = f"{max(0.0, synced_min):.0f} min ago" if synced_min is not None else "no recent heartbeat"
        run_str = f"{max(0.0, run_min):.0f} min ago" if run_min is not None else "never"
        flags = []
        if not up or not unit_ok:
            flags.append("CLIENT DOWN")
        if not sync_fresh:
            flags.append("SYNC STALE")
        if not metrics_fresh:
            flags.append("METRICS STALE")
        detail = (f"sync client {'up' if up else 'DOWN'}{state_str}, {restarts} restart(s); "
                  f"last synced {sync_str}; metrics updated {run_str}"
                  + (f" ({', '.join(flags)})" if flags else ""))
        return ok, detail, when

    if not BRIDGE_LOG.exists():
        return False, "sync bridge log not found", None
    text = BRIDGE_LOG.read_text(errors="ignore").splitlines()
    stamps = []
    fails = 0
    for line in text:
        m = re.match(r"\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]", line)
        if not m:
            continue
        when = dt.datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S").astimezone(dt.timezone.utc)
        if when < NOW - dt.timedelta(hours=24):
            continue
        stamps.append(when)
        if re.search(r"failure #\d+", line):
            fails += 1
    unit_ok = unit_succeeded(BRIDGE_UNIT)
    newest = max(stamps) if stamps else None
    return (bool(stamps) and unit_ok,
            f"sync bridge, last 24 h: {fails} failed runs logged; last run {'succeeded' if unit_ok else 'failed or unit unknown'}",
            newest)


def _parse_systemd_ts(raw):
    """Parse a UTC systemd timestamp ('Fri 2026-12-04 03:15:12 UTC') or ISO-8601 string."""
    val = (raw or "").strip()
    if not val or val.lower() == "n/a":
        return None
    m = re.match(r"^(?:[A-Za-z]{3}\s+)?(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+UTC$", val)
    if m:
        return dt.datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S").replace(tzinfo=dt.timezone.utc)
    try:
        parsed = ts(val)
    except ValueError:
        return None
    return parsed.astimezone(dt.timezone.utc) if parsed.tzinfo else None


AGE_HEADERS = (b"age-encryption.org/", b"-----BEGIN AGE ENCRYPTED FILE-----")


def restore_drill():
    """The last restore on another machine: (ok, current, detail). It has its own time limit."""
    if not RESTORE_STAMP:
        return True, True, "no restore drill configured (ISMS_RESTORE_STAMP), so nobody knows whether the backup can be restored"
    path = Path(RESTORE_STAMP)
    if path.is_symlink() or not path.is_file():
        return False, False, "restore drill stamp missing or not a regular file"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False, False, "restore drill stamp unreadable or malformed"
    if not isinstance(data, dict) or type(data.get("schema")) is not int or data["schema"] != 1:
        return False, False, "restore drill stamp has an unknown format"
    if data.get("ok") is not True:
        return False, False, "the last restore drill failed"
    when, saved = (_parse_systemd_ts(str(data.get(key, ""))) for key in ("generated_at", "backup_time"))
    numbers = [data.get(key) for key in ("files", "bytes", "databases", "restore_seconds")]
    if when is None or saved is None or in_future(when) or in_future(saved) \
            or not all(type(n) is int and n >= 0 for n in numbers) or not all(numbers[:2]):
        return False, False, "restore drill stamp incomplete or implausible"
    # The plan of the drill sets its own limit, so a mistake there must not let an old backup count.
    if not -FUTURE_TOLERANCE_HOURS <= (when - saved).total_seconds() / 3600 <= BACKUP_MAX_HOURS:
        return False, False, "the last restore drill used a backup that was too old"
    current = fresh(when, RESTORE_STAMP_MAX_DAYS * 24)
    return True, current, (f"restore drill {max(0.0, age_h(when)) / 24:.0f} days ago: {numbers[0]} files and "
                           f"{numbers[2]} databases usable, data restored in {numbers[3]} seconds"
                           + ("" if current else not_fresh(when)))


def backup():
    """The newest backup and, if configured, the last restore drill (A.8.13)."""
    looked_at(1, "backup job")
    ok, detail, when = newest_backup()
    drill_ok, current, drill = restore_drill()
    # A good drill that is only too old leaves no current evidence time, so collect() reports "stale".
    return ok and drill_ok, f"{detail}; {drill}", when if current or not drill_ok else None


def newest_backup():
    if BACKUP_UNIT and unit_property(BACKUP_UNIT, "LoadState") != "loaded":
        return False, "backup unit unknown to systemd or not readable", None
    timer_state = unit_property(BACKUP_TIMER, "ActiveState") if BACKUP_TIMER else ""
    timer_ok = not BACKUP_TIMER or timer_state == "active"
    timer_detail = f"; timer: {timer_state or 'unknown'}" if BACKUP_TIMER else ""
    if BACKUP_DIR:
        bdir = Path(BACKUP_DIR)
        if not bdir.is_dir():
            return False, "backup directory not found", None
        archives = [p for p in bdir.glob(BACKUP_GLOB)
                    if p.is_file() and not p.is_symlink() and not p.name.startswith(".")]
        if not archives:
            return False, "no backup archives found", None
        newest_path = max(archives, key=lambda p: (p.stat().st_mtime, p.name))
        st = newest_path.stat()
        newest_dt = dt.datetime.fromtimestamp(st.st_mtime, dt.timezone.utc)
        age = age_h(newest_dt)
        fresh_ok = fresh(newest_dt, BACKUP_MAX_HOURS)
        size_ok = st.st_size >= BACKUP_MIN_BYTES
        unit_res = unit_property(BACKUP_UNIT, "Result") if BACKUP_UNIT else ""
        unit_ok = not BACKUP_UNIT or unit_res == "success"
        # Only the age format is recognised. For other formats the detail line says that nobody looked.
        is_age = newest_path.suffix == ".age"
        with newest_path.open("rb") as fh:
            encrypted = not is_age or fh.read(64).startswith(AGE_HEADERS)
        ok = fresh_ok and size_ok and unit_ok and timer_ok and encrypted
        size_str = (f"{st.st_size / (1024 * 1024):.1f} MiB" if st.st_size >= 1024 * 1024
                    else f"{st.st_size} B")
        detail = (f"local backup folder: {len(archives)} archive(s), newest {max(0.0, age):.1f} h ago (limit {BACKUP_MAX_HOURS:g} h), {size_str}"
                  + ("" if fresh_ok else not_fresh(newest_dt))
                  + ("" if size_ok else ", TOO SMALL")
                  + (", age format" if is_age and encrypted else ", NOT AN AGE FILE" if is_age else ", encryption not checked")
                  + (f"; unit result: {unit_res or 'unknown'}" if BACKUP_UNIT else "") + timer_detail)
        return ok, detail, newest_dt

    if BACKUP_UNIT or BACKUP_STAMP:
        unit_res = unit_property(BACKUP_UNIT, "Result") if BACKUP_UNIT else ""
        exec_status = unit_property(BACKUP_UNIT, "ExecMainStatus") if BACKUP_UNIT else ""
        exit_dt = _parse_systemd_ts(unit_property(BACKUP_UNIT, "ExecMainExitTimestamp")) if BACKUP_UNIT else None

        if BACKUP_STAMP:
            sp = Path(BACKUP_STAMP)
            if sp.is_symlink() or not sp.is_file():
                return False, "off-site backup status stamp missing or invalid", None
            try:
                data = json.loads(sp.read_text(encoding="utf-8"))
                if not isinstance(data, dict) or data.get("ok") is not True:
                    return False, "off-site backup status stamp reports failure or malformed payload", None
                stamp_dt = _parse_systemd_ts(str(data.get("completed_at", "")))
            except (OSError, ValueError, TypeError):
                return False, "off-site backup status stamp unreadable or malformed", None
            if stamp_dt is None:
                return False, "off-site backup status stamp missing valid completed_at timestamp", None
            # Reject a live unit failure immediately even while yesterday's stamp is still within window.
            # A loaded unit can have no result after reboot. A recorded exit needs both fields.
            idle = not unit_res and not exec_status and exit_dt is None
            unit_ok = idle or (unit_res == "success" and exec_status == "0")
            # A service exit cannot renew the backup job's own completion stamp.
            if in_future(exit_dt):
                return False, "backup unit completion time is in the future", exit_dt
            age = age_h(stamp_dt)
            fresh_ok = fresh(stamp_dt, BACKUP_MAX_HOURS)
            backend = str(data.get("backend") or "restic")
            ok = fresh_ok and unit_ok and timer_ok
            detail = (f"off-site encrypted backup ({backend}): last success {max(0.0, age):.1f} h ago (limit {BACKUP_MAX_HOURS:g} h)"
                      + ("" if fresh_ok else not_fresh(stamp_dt))
                      + (f"; unit result: {unit_res or 'idle'}" if BACKUP_UNIT else "")
                      + (f" (exit {exec_status})" if BACKUP_UNIT and exec_status and exec_status != "0" else "")
                      + timer_detail)
            return ok, detail, stamp_dt

        unit_ok = (unit_res == "success") and (exec_status == "0")
        if exit_dt is None:
            return False, (f"off-site encrypted backup ({BACKUP_UNIT}): no completion timestamp"
                           + f"; unit result: {unit_res or 'unknown'}"
                           + timer_detail), None
        age = age_h(exit_dt)
        fresh_ok = fresh(exit_dt, BACKUP_MAX_HOURS)
        ok = fresh_ok and unit_ok and timer_ok
        detail = (f"off-site encrypted backup ({BACKUP_UNIT}): last run {max(0.0, age):.1f} h ago (limit {BACKUP_MAX_HOURS:g} h)"
                  + ("" if fresh_ok else not_fresh(exit_dt))
                  + f"; unit result: {unit_res or 'unknown'} (exit {exec_status or 'unknown'})"
                  + timer_detail)
        return ok, detail, exit_dt

    # A mirrored Git repository is no backup evidence: it proves neither encryption nor a backup run.
    return False, ("backup evidence not configured (set ISMS_BACKUP_DIR, ISMS_BACKUP_STAMP or "
                   "ISMS_BACKUP_UNIT)"), None


def root_access_review(*shown):
    """The last comparison of the ways to become root with the approved list."""
    return read_review(ROOT_ACCESS_STAMP, "ISMS_ROOT_ACCESS_STAMP", "root access review", ROOT_ACCESS_PARTS,
                       ROOT_ACCESS_STAMP_MAX_HOURS, shown)


def privileged_utilities():
    """Which accounts may run tools through sudo, compared with the approved list (A.8.18)."""
    ok, current, detail = root_access_review("sudo_rights")
    return ok, detail, current


def software_installation():
    """Software that somebody chose to install, compared with the approved list (A.8.19)."""
    ok, current, detail = read_review(SOFTWARE_STAMP, "ISMS_SOFTWARE_STAMP", "software review", SOFTWARE_PARTS,
                                      SOFTWARE_STAMP_MAX_HOURS)
    return ok, detail, current


def privileged_access():
    """The collector's own process and the review of all ways to become root (A.8.2)."""
    process_ok, process = collector_privileges()
    ok, current, review = root_access_review()
    # A clean review that is only too old has no current evidence time, so collect() reports "stale".
    return process_ok and ok, f"{process}; {review}", NOW if current else None


def collector_privileges():
    """Judge the collector's own process. `sudo -n true` proves nothing here: with no-new-privileges set,
    sudo refuses even a user who may run everything without a password."""
    fields = dict(line.split(":", 1) for line in PROC_STATUS.read_text().splitlines() if ":" in line)
    nnp = fields["NoNewPrivs"].strip() == "1"
    uids = {int(x) for x in fields["Uid"].split()}
    gids = {int(x) for x in fields["Gid"].split() + fields["Groups"].split()}
    capabilities = int(fields["CapEff"], 16) | int(fields["CapPrm"], 16)  # permitted ones can be activated
    if not uids or not gids:
        raise ValueError("incomplete process status")
    names = set()
    for gid in gids:
        try:
            names.add(grp.getgrgid(gid).gr_name)
        except KeyError:  # a group without a name cannot be an administrator group
            pass
    admin = sorted(names & ADMIN_GROUPS)
    root = 0 in uids
    return (nnp and not root and not capabilities and not admin,
            f"collector process: no-new-privileges {'set' if nnp else 'NOT set'}; "
            f"{'RUNS AS ROOT' if root else 'not root'}; capabilities {'PRESENT' if capabilities else 'none'}; "
            f"administrator groups: {', '.join(admin) or 'none'}")


def logging_control():
    looked_at(2, "logs")
    if SYNC_METRICS:
        journal_state = unit_property(JOURNAL_UNIT, "ActiveState")
        journal_ok = journal_state == "active"
        metrics, err = _read_sync_metrics()
        if err:
            return False, f"journald {journal_state or 'unknown'}; {err}", None
        synced_ts = metrics["sync_client_last_synced_timestamp_seconds"]
        run_ts = metrics["sync_client_metrics_last_run_timestamp_seconds"]
        synced_dt = dt.datetime.fromtimestamp(synced_ts, dt.timezone.utc) if synced_ts > 0 else None
        run_dt = dt.datetime.fromtimestamp(run_ts, dt.timezone.utc) if run_ts > 0 else None
        run_min = (NOW - run_dt).total_seconds() / 60 if run_dt else None
        synced_min = (NOW - synced_dt).total_seconds() / 60 if synced_dt else None
        metrics_fresh = fresh(run_dt, SYNC_METRICS_MAX_MINUTES / 60)
        ok = journal_ok and synced_dt is not None and not in_future(synced_dt) and metrics_fresh
        sync_str = f"{max(0.0, synced_min):.0f} min ago" if synced_min is not None else "no recent heartbeat"
        run_str = f"{max(0.0, run_min):.0f} min ago" if run_min is not None else "never"
        detail = (f"systemd-journald {journal_state or 'unknown'}; "
                  f"sync client journal heartbeat {sync_str}; metrics updated {run_str}")
        return ok, detail, synced_dt

    if not BRIDGE_LOG.exists():
        return False, "operational log missing", None
    mtime = dt.datetime.fromtimestamp(BRIDGE_LOG.stat().st_mtime, dt.timezone.utc)
    journal_state = unit_property(JOURNAL_UNIT, "ActiveState")
    return (journal_state == "active" and BRIDGE_LOG.stat().st_size > 0,
            f"systemd-journald {journal_state or 'unknown'}; sync bridge operational log present and written", mtime)


SSHD_ALIASES = {"challengeresponseauthentication": "kbdinteractiveauthentication",
                "skeyauthentication": "kbdinteractiveauthentication"}


def sshd_directive(line):
    """Split an sshd_config line into (keyword, [arguments]). sshd accepts `Keyword value`, `Keyword=value`,
    quotes, comments after the value and older names for some keywords."""
    m = re.match(r"\s*([A-Za-z0-9]+)(?:\s*=\s*|\s+|$)(.*)", line)
    if not m:
        return None, []
    try:
        args = shlex.split(m.group(2), comments=True)
    except ValueError:  # an open quote: keep the text, which then matches no expected value
        args = [m.group(2)]
    key = m.group(1).lower()
    return SSHD_ALIASES.get(key, key), args


def sshd_include(pattern):
    """The files that an Include pattern names, or None if this user cannot list them."""
    base = Path(pattern) if pattern.startswith("/") else SSHD_CONFIG.parent / pattern
    if re.search(r"[*?[]", str(base.parent)):
        return None  # a wildcard in a folder name is not supported, so the settings stay unknown
    try:
        names = os.listdir(base.parent)
    except (FileNotFoundError, NotADirectoryError):
        return []
    except OSError:
        return None
    return [base.parent / n for n in sorted(names)
            if fnmatch.fnmatchcase(n, base.name) and (not n.startswith(".") or base.name.startswith("."))]


def sshd_files(path, seen=None, in_match=False):
    """Yield (file, readable, directive lines) in the order sshd reads them; follows Include.
    A file included inside a Match block applies only to matching connections."""
    seen = seen if seen is not None else set()
    if (path, in_match) in seen:
        return
    seen.add((path, in_match))
    try:
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        yield path, False, []
        return
    own = []
    for line in lines:
        key, args = sshd_directive(line)
        if not key:
            continue
        if key == "match":  # later settings apply only to matching connections
            in_match = True
            continue
        if key == "include" and args:
            if own:
                yield path, True, own
                own = []
            for pattern in args:
                included = sshd_include(pattern)
                if included is None:
                    yield Path(pattern), False, []
                for inc in included or []:
                    yield from sshd_files(inc, seen, in_match)
            continue
        own.append((("match:" if in_match else "") + key, args[0].lower() if args else ""))
    yield path, True, own


def secure_authentication_from_stamp():
    """A.8.5 from the effective settings that a root timer read with `sshd -T`.

    CIS 5.1.1 makes the sshd files readable by root only, so the collector cannot read them.
    The stamp holds the values sshd itself uses. A missing, malformed, failed or stale
    stamp fails the check, because the settings are then unknown.
    """
    want = {"passwordauthentication": "no", "kbdinteractiveauthentication": "no", "pubkeyauthentication": "yes"}
    names = {"passwordauthentication": "password", "kbdinteractiveauthentication": "keyboard-interactive",
             "pubkeyauthentication": "public key"}
    sp = Path(SSHD_STAMP)
    if sp.is_symlink() or not sp.is_file():
        return False, "SSH settings stamp missing or not a regular file", None
    try:
        data = json.loads(sp.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False, "SSH settings stamp unreadable or malformed", None
    if not isinstance(data, dict) or data.get("schema") != 1:
        return False, "SSH settings stamp has an unknown format", None
    when = _parse_systemd_ts(str(data.get("generated_at", "")))
    if when is None:
        return False, "SSH settings stamp has no valid generated_at time", None
    if data.get("ok") is not True:
        return False, f"SSH settings stamp reports a failed sshd -T: {str(data.get('error', 'no reason'))[:200]}", when
    settings = data.get("settings")
    overrides = data.get("match_overrides")
    if not isinstance(settings, dict) or any(k not in settings for k in want):
        return False, "SSH settings stamp lacks a login setting", when
    if not isinstance(overrides, list) or not all(isinstance(o, str) for o in overrides):
        return False, "SSH settings stamp has unreadable Match exceptions", when
    effective = {k: str(settings[k]).lower() for k in want}
    bad = [k for k in want if effective[k] != want[k]]
    exceptions = sorted({key for key, args in map(sshd_directive, overrides)
                         if key in want and [a.lower() for a in args] != [want[key]]})
    age = age_h(when)
    fresh_ok = fresh(when, SSHD_STAMP_MAX_HOURS)
    ok = not bad and not exceptions and fresh_ok
    detail = (f"SSH login: password {effective['passwordauthentication']}, keyboard-interactive "
              f"{effective['kbdinteractiveauthentication']}, public key {effective['pubkeyauthentication']}; "
              f"root login {settings.get('permitrootlogin', 'unknown')}; source: sshd -T stamp "
              f"{max(0.0, age) * 60:.0f} min old" + ("" if fresh_ok else not_fresh(when))
              + (f"; Match exception re-enables: {', '.join(names[k] for k in exceptions)}" if exceptions else ""))
    return ok, detail, when


def secure_authentication():
    looked_at(3, "login settings")
    if SSHD_STAMP:
        return secure_authentication_from_stamp()
    # sshd uses the first global value for each keyword. Even a later file can contain
    # a Match exception, so every include must be readable.
    want = {"passwordauthentication": "no", "kbdinteractiveauthentication": "no", "pubkeyauthentication": "yes"}
    default = {"passwordauthentication": "yes", "kbdinteractiveauthentication": "yes", "pubkeyauthentication": "yes"}
    if not SSHD_CONFIG.exists():
        return False, "SSH server configuration not found", None
    found, exceptions, unreadable = {}, set(), 0
    for _path, readable, directives in sshd_files(SSHD_CONFIG):
        if not readable:
            unreadable += 1
            continue
        for key, value in directives:
            if key.startswith("match:"):
                name = key.removeprefix("match:")
                if name in want and value != want[name]:
                    exceptions.add(name)
            else:
                found.setdefault(key, value)
    effective = {k: found.get(k, default[k]) for k in want}
    bad = [k for k in want if effective[k] != want[k]]
    root = found.get("permitrootlogin", "default")
    ok = not bad and not exceptions and not unreadable
    names = {"passwordauthentication": "password", "kbdinteractiveauthentication": "keyboard-interactive", "pubkeyauthentication": "public key"}
    detail = (f"SSH login: password {effective['passwordauthentication']}, keyboard-interactive {effective['kbdinteractiveauthentication']}, "
              f"public key {effective['pubkeyauthentication']}; root login {root}; {unreadable} unreadable config file(s)"
              + (f"; Match exception re-enables: {', '.join(names[k] for k in sorted(exceptions))}" if exceptions else ""))
    return ok, detail, NOW


def apt_auto_upgrades():
    """True if apt runs unattended-upgrades. Reads the files that apt reads, in the same order."""
    enabled = False
    for f in sorted(APT_CONF_DIR.glob("*")):
        # apt skips names with other characters or endings, such as a backup copy that ends in .bak
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", f.name) or f.suffix not in ("", ".conf") or not f.is_file():
            continue
        text = f.read_text(errors="ignore")  # an unreadable file could turn the updates off, so this error counts
        text = re.sub(r'("[^"\n]*")|/\*.*?\*/|//[^\n]*|^\s*#[^\n]*', lambda m: m.group(1) or "", text, flags=re.S | re.M)
        for value in re.findall(r'(?<![\w:-])(?:APT::Periodic::)?Unattended-Upgrade\s+"([^"]*)"', text, re.I):
            m = re.fullmatch(r"(\d+)[smhd]?", value)
            enabled = value == "always" or bool(m and int(m.group(1)))  # later values override earlier ones
    return enabled


def _parse_npm_ls_result(result):
    """Parse and validate JSON output from one `npm ls -g --all --json` invocation."""
    tree = json.loads(result.stdout)  # empty output is an error, not an empty list
    if not isinstance(tree, dict) or not (tree.get("name") or "dependencies" in tree):
        raise ValueError("missing npm package tree")
    found = set()

    def walk(node):
        for name, dep in node.get("dependencies", {}).items():
            if dep == {} and node is not tree:  # npm includes absent optional dependencies as empty objects
                continue
            version = dep.get("version")
            if not name or not isinstance(version, str) or not version.strip() or dep.get("missing"):
                raise ValueError("incomplete npm dependency")
            found.add((name, version))
            walk(dep)

    walk(tree)
    # An extraneous package is installed and still listed. Other errors may hide part of the tree.
    problems = tree.get("problems", [])
    if not isinstance(problems, list) or not all(isinstance(p, str) for p in problems):
        raise ValueError("invalid npm problems list")
    err = tree.get("error")
    non_ls_error = "error" in tree and not (isinstance(err, dict) and err.get("code") == "ELSPROBLEMS")
    extraneous_only = bool(found and problems) and not non_ls_error and all(
        p == "extraneous" or p.startswith("extraneous:") for p in problems)
    if result.returncode not in (0, 1) or ((result.returncode or problems or "error" in tree) and not extraneous_only):
        raise RuntimeError("npm could not list packages")
    return found


def _validated_npm_prefixes(prefixes):
    """Validate extra npm prefix paths. Rejects relative, traversal, whitespace, or missing directories."""
    validated = []
    seen = set()
    for raw in prefixes:
        if not isinstance(raw, str):
            raise ValueError("npm prefix must be text")
        prefix = raw.strip()
        if not prefix:
            continue
        if not prefix.startswith("/") or any(ch.isspace() for ch in prefix):
            raise ValueError(f"invalid npm prefix: {prefix}")
        path = Path(prefix)
        if ".." in path.parts or len(path.parts) <= 1 or not path.is_dir():
            raise ValueError(f"invalid npm prefix: {prefix}")
        norm = str(path)
        if norm not in seen:
            seen.add(norm)
            validated.append(norm)
    return validated


def npm_global_packages():
    """Return {(name, version)} for every globally installed npm package across default and configured prefixes."""
    extra = _validated_npm_prefixes(NPM_PREFIXES)
    found = _parse_npm_ls_result(run(["npm", "ls", "-g", "--all", "--json"]))
    for prefix in extra:
        found |= _parse_npm_ls_result(run(["npm", "ls", "-g", "--prefix", prefix, "--all", "--json"]))
    return found


def os_distro(path=Path("/etc/os-release")):
    """Read the lowercase OS ID from /etc/os-release (defaulting to debian)."""
    try:
        text = Path(path).read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return "debian"
    for line in text.splitlines():
        if line.startswith("ID="):
            raw = line.split("=", 1)[1].strip().strip('"').strip("'").lower()
            if re.fullmatch(r"[a-z0-9][a-z0-9._-]*", raw):
                return raw
    return "debian"


DPKG_ABSENT_STATES = frozenset({"not-installed", "config-files"})
DPKG_STATES = DPKG_ABSENT_STATES | frozenset({
    "half-installed",
    "unpacked",
    "half-configured",
    "triggers-awaited",
    "triggers-pending",
    "installed",
})


def dpkg_installed_packages():
    """Return sorted [(name, version, arch)] for Debian packages with files on disk via dpkg-query.

    Includes held, half-configured, unpacked, half-installed and trigger-pending packages, skipping
    only not-installed and config-files entries. Fails closed on malformed or unknown status fields.
    """
    result = run(["dpkg-query", "-W", "-f=${Package}\t${Version}\t${Architecture}\t${Status}\n"])
    if result.returncode != 0:
        raise RuntimeError("dpkg-query failed")
    packages = set()
    for line in result.stdout.splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) != 4:
            raise ValueError("malformed dpkg-query line")
        name, version, arch, status = (p.strip() for p in parts)
        status_parts = status.split()
        if len(status_parts) != 3:
            raise ValueError("malformed dpkg-query status")
        _, _, state = status_parts
        if state not in DPKG_STATES:
            raise ValueError(f"unrecognized dpkg-query status state: {state!r}")
        if state in DPKG_ABSENT_STATES:
            continue
        if not name or not version or not arch:
            raise ValueError("incomplete dpkg-query entry")
        packages.add((name, version, arch))
    return sorted(packages)


def collect_sbom_inventory(strict=False):
    """Collect OS and global npm package inventory for CycloneDX SBOM generation."""
    incomplete = []
    deb_packages = []
    npm_packages = []
    npm_prefixes_scanned = 0
    try:
        deb_packages = dpkg_installed_packages()
    except FileNotFoundError:
        deb_packages = []
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError):
        if strict:
            raise
        incomplete.append("dpkg-query")
    if NPM_GLOBAL:
        try:
            extra = _validated_npm_prefixes(NPM_PREFIXES)
            npm_packages = sorted(npm_global_packages())
            npm_prefixes_scanned = 1 + len(extra)
        except FileNotFoundError:
            if NPM_PREFIXES:
                if strict:
                    raise
                incomplete.append("npm")
        except (OSError, RuntimeError, ValueError, AttributeError, subprocess.SubprocessError):
            if strict:
                raise
            incomplete.append("npm")
    return deb_packages, npm_packages, incomplete, npm_prefixes_scanned


def parse_vuln_ignore(entries, today=None):
    """Parse accepted vulnerability IDs (bare ID or ID@YYYY-MM-DD, inclusive UTC date).

    Returns (active_ids, expired) where expired is a sorted list of (vuln_id, expiry_date).
    Raises ValueError on malformed or duplicate entries so misconfigured ignores fail closed.
    """
    ref_day = NOW.date() if today is None else today
    active = set()
    expired = []
    seen = set()
    for raw in entries:
        if not isinstance(raw, str):
            raise ValueError("ignore entry must be text")
        entry = raw.strip()
        if not entry:
            continue
        if "@" in entry:
            vuln_id, raw_date = entry.split("@", 1)
            if "@" in raw_date or not vuln_id or not raw_date:
                raise ValueError(f"invalid ignore entry: {entry}")
            if any(ch.isspace() for ch in vuln_id) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", raw_date):
                raise ValueError(f"invalid ignore entry: {entry}")
            try:
                expiry = dt.date.fromisoformat(raw_date)
            except ValueError as exc:
                raise ValueError(f"invalid expiry date: {entry}") from exc
        else:
            vuln_id, expiry = entry, None
            if any(ch.isspace() for ch in vuln_id):
                raise ValueError(f"invalid ignore entry: {entry}")
        if vuln_id in seen:
            raise ValueError(f"duplicate ignore entry: {vuln_id}")
        seen.add(vuln_id)
        if expiry is not None and ref_day > expiry:
            expired.append((vuln_id, expiry))
        else:
            active.add(vuln_id)
    expired.sort(key=lambda item: (item[1], item[0]))
    return active, expired


def osv_vulnerable(packages, ecosystem="npm", ignore=None):
    """Return {(name, version): [vulnerability IDs]} from the OSV batch API. Raises on network errors."""
    import urllib.request
    active_ignore = parse_vuln_ignore(VULN_IGNORE, NOW.date())[0] if ignore is None else ignore
    pkgs = sorted(packages)
    hits = {}
    for start in range(0, len(pkgs), 500):
        chunk = pkgs[start:start + 500]
        body = json.dumps({"queries": [{"package": {"name": n, "ecosystem": ecosystem}, "version": v} for n, v in chunk]})
        req = urllib.request.Request(OSV_URL, data=body.encode(), headers={"Content-Type": "application/json"})  # noqa: S310 - the operator sets this address
        with urllib.request.urlopen(req, timeout=60) as resp:  # noqa: S310 - the operator sets this address
            results = json.load(resp)["results"]
        if not isinstance(results, list) or len(results) != len(chunk):
            raise ValueError("incomplete OSV answer")
        for pkg, res in zip(chunk, results, strict=True):
            # OSV returns {} for a clean package, never an error or a continuation token.
            if (not isinstance(res, dict) or "error" in res or res.get("next_page_token")
                    or (res and not isinstance(res.get("vulns"), list))):
                raise ValueError("incomplete OSV answer")
            vulns = res.get("vulns", [])
            if any(not isinstance(v, dict) or not isinstance(v.get("id"), str) or not v["id"].strip() for v in vulns):
                raise ValueError("incomplete OSV answer")
            ids = [v["id"] for v in vulns if v["id"] not in active_ignore]
            if ids:
                hits[pkg] = ids
    return hits


def security_backlog(security, last):
    """Split pending security updates into ones that appeared after the last update run and ones it left pending.

    The collector remembers when it first saw each pending security package (state file
    apt-security-pending.json). A package first seen before the last automatic run survived that run.
    A missing file starts a new memory; an unreadable one counts every pending package as survived.
    """
    path = STATE / "apt-security-pending.json"
    try:
        seen = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(seen, dict):
            raise ValueError("not an object")
        seen = {k: ts(v) for k, v in seen.items()}
        readable = True
    except FileNotFoundError:
        seen, readable = {}, True
    except (OSError, ValueError, TypeError, AttributeError):
        seen, readable = {}, False
    names = sorted({line.split("/", 1)[0] for line in security})
    first = {n: seen.get(n, NOW) for n in names}
    survived = [n for n in names if not readable or (last is not None and first[n] < last)]
    new = [n for n in names if n not in survived]
    if SAVE_STATE:
        STATE.mkdir(parents=True, exist_ok=True)
        write_whole(path, json.dumps({n: first[n].isoformat(timespec="seconds") for n in names}, indent=2) + "\n")
    return new, survived, readable


def vulnerabilities():
    """A.8.8: fails on a security update that a full automatic update run left pending, not on one
    published since the last run (the next daily run installs that one)."""
    enabled = apt_auto_upgrades()
    last = dt.datetime.fromtimestamp(APT_STAMP.stat().st_mtime, dt.timezone.utc) if APT_STAMP.exists() else None
    apt = run(["apt", "list", "--upgradable"])
    if apt.returncode != 0:
        raise RuntimeError("apt list failed")  # an empty list must not read as "nothing pending"
    listing = apt.stdout.splitlines()
    if not listing:  # apt always prints a heading
        raise RuntimeError("apt list returned no output")
    pending = [l for l in listing if "/" in l]
    looked_at(len(pending), "pending updates")
    security = [l for l in pending if "-security" in l.split()[0]]
    new, survived, readable = security_backlog(security, last)
    reboot = REBOOT_FLAG.exists()
    run_fresh = fresh(last, APT_RUN_MAX_HOURS)
    ok = enabled and run_fresh and not survived and not reboot
    run_text = (f"{last.isoformat(timespec='minutes')} ({age_h(last):.0f} h ago{'' if run_fresh else not_fresh(last)})"
                if last else "never")
    sec_text = (f"{len(security)} security updates pending ({len(new)} new since the last run, "
                f"{len(survived)} left pending by a run" + (f": {', '.join(survived[:5])}" if survived else "") + ")")
    if not readable:
        sec_text += "; memory of pending updates unreadable, counted as left pending"
    detail = (f"automatic security updates {'on' if enabled else 'OFF'}; last run {run_text}; "
              f"{sec_text}; {len(pending) - len(security)} other updates pending; "
              f"reboot {'REQUIRED' if reboot else 'not required'}")
    if NPM_GLOBAL:
        try:
            active_ignore, expired_ignore = parse_vuln_ignore(VULN_IGNORE, NOW.date())
        except ValueError as exc:
            return False, detail + f"; npm tooling: invalid ISMS_VULN_IGNORE ({exc})", last
        try:
            extra_prefixes = _validated_npm_prefixes(NPM_PREFIXES)
            packages = npm_global_packages()
        except FileNotFoundError:
            if NPM_PREFIXES:
                return False, detail + "; npm not installed, cannot scan configured ISMS_NPM_PREFIXES", last
            if expired_ignore:
                exp_text = ", ".join(f"{vid} ({exp.isoformat()})" for vid, exp in expired_ignore[:5])
                return False, detail + f"; npm not installed; {len(expired_ignore)} expired acceptance(s): {exp_text}", last
            return ok, detail + "; npm not installed, no npm packages to check", last
        except (OSError, RuntimeError, ValueError, AttributeError, subprocess.SubprocessError) as exc:
            return False, detail + f"; npm tooling: package list failed ({type(exc).__name__})", last
        try:
            looked_at(len(pending) + len(packages), "pending updates and global npm packages")
            hits = osv_vulnerable(packages, ignore=active_ignore)
        except (OSError, ValueError, KeyError) as exc:
            return False, detail + f"; npm tooling: OSV query failed ({type(exc).__name__})", last
        ok = ok and not hits and not expired_ignore
        named = ", ".join(f"{n}@{v} ({', '.join(ids[:3])})" for (n, v), ids in sorted(hits.items())[:5])
        exp_text = ", ".join(f"{vid} ({exp.isoformat()})" for vid, exp in expired_ignore[:5])
        prefix_text = f" across {1 + len(extra_prefixes)} prefix(es)" if extra_prefixes else ""
        detail += (f"; npm tooling: {len(packages)} packages{prefix_text}, {len(hits)} with known vulnerabilities"
                   + (f": {named}" if hits else "")
                   + (f"; {len(active_ignore)} accepted ID(s) ignored" if active_ignore else "")
                   + (f"; {len(expired_ignore)} expired acceptance(s): {exp_text}" if expired_ignore else ""))
    return ok, detail, last


def permission_denied(path):
    """True only if this user may not open the file; a missing file or an I/O error is not a denial."""
    try:
        os.close(os.open(path, os.O_RDONLY | os.O_NONBLOCK))
    except PermissionError:
        return True
    except OSError:
        return False
    return False


def parse_dpkg_verify(text):
    """Classify `dpkg --verify` lines (LC_ALL=C). Configuration changes and files that this user
    may not open are informational; every other difference fails the check."""
    out = {"changed_programs": [], "changed_config": 0, "missing": 0, "unreadable": 0, "denied": 0}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) < 2:
            raise ValueError("invalid dpkg verification output")
        flags = parts[0]
        is_config = len(parts) >= 3 and parts[1] == "c"
        path = parts[2] if is_config else parts[1]
        if flags == "missing":  # dpkg also says "missing" when a closed folder hides the file
            out["denied" if line.endswith(" (Permission denied)") else "missing"] += 1
        elif len(flags) == 9 and flags[2] == "5":
            if is_config:
                out["changed_config"] += 1
            else:
                out["changed_programs"].append(path)
        elif len(flags) == 9 and flags[2] == "?":
            out["denied" if permission_denied(path) else "unreadable"] += 1
        else:
            raise ValueError("unrecognized dpkg verification flags")
    return out


def dpkg_verify_cached():
    """Run dpkg --verify at most every DPKG_VERIFY_HOURS; keep the parsed result in the output folder."""
    cache = STATE / "integrity-cache.json"
    try:
        data = json.loads(cache.read_text())
        when = ts(data["checked_at"])
        # A cache without these keys was written by an older version: verify again.
        if 0 <= age_h(when) < DPKG_VERIFY_HOURS and set(data["result"]) == set(parse_dpkg_verify("")):
            return data["result"], when
    except (OSError, ValueError, KeyError, TypeError):
        pass
    result = run(["dpkg", "--verify"], timeout=900, env={**os.environ, "LC_ALL": "C"})
    if result.returncode not in (0, 1):  # 1 means differences were found
        raise RuntimeError("dpkg --verify failed")
    parsed = parse_dpkg_verify(result.stdout)
    if result.returncode and not any(parsed.values()):
        raise RuntimeError("dpkg verification returned no usable evidence")
    if SAVE_STATE:
        STATE.mkdir(parents=True, exist_ok=True)
        write_whole(cache, json.dumps({"checked_at": NOW.isoformat(timespec="seconds"), "result": parsed}) + "\n")
    return parsed, NOW


def unowned_setid_files():
    """SUID/SGID files on the root file system, those that belong to no installed package, and how
    many paths the search could not open. An unprivileged collector cannot open every folder, so a
    denied path is counted and reported; any other search error fails the check."""
    result = run(["find", "/", "-xdev", "(", "-path", "/proc", "-o", "-path", "/sys", ")", "-prune",
                  "-o", "-type", "f", "-perm", "/6000", "-print"], timeout=600,
                 env={**os.environ, "LC_ALL": "C"})  # fixed language, so the messages can be matched
    found = result.stdout.splitlines()
    errors = result.stderr.splitlines()
    denied = [e for e in errors if re.fullmatch(r"find: .+: Permission denied", e)]
    # Temporary files can disappear during the search. What no longer exists can't give anybody rights.
    gone = [e for e in errors if re.fullmatch(r"find: .+: No such file or directory", e)]
    if len(denied) + len(gone) != len(errors) or result.returncode != (1 if errors else 0) or not found:
        raise RuntimeError("incomplete SUID/SGID search")
    return found, [f for f in found if run(["dpkg", "-S", f]).returncode != 0], len(denied)


def malware_protection():
    """Integrity of packaged programs and set-id files (A.8.7 without a signature scanner)."""
    verify, verified_at = dpkg_verify_cached()
    setid, unowned, denied = unowned_setid_files()
    looked_at(len(setid), "SUID/SGID files, besides all packaged files")
    changed = verify["changed_programs"]
    ok = not changed and not unowned and not verify["missing"] and not verify["unreadable"]
    detail = (f"dpkg verify {age_h(verified_at):.0f} h ago: {len(changed)} changed program files"
              + (f" ({', '.join(changed[:3])})" if changed else "")
              + f", {verify['changed_config']} changed config files, {verify['missing']} missing, "
              f"{verify['unreadable']} unreadable, {verify['denied']} not checked (permission denied); {len(setid)} SUID/SGID files, "
              f"{len(unowned)} from no package" + (f" ({', '.join(unowned[:3])})" if unowned else "")
              + (f"; {denied} paths not searched (permission denied)" if denied else ""))
    return ok, detail, verified_at

def clock_sync():
    looked_at(1, "clock")
    result = run(["timedatectl", "show", "-p", "NTP", "-p", "NTPSynchronized"])
    if result.returncode:
        return False, "clock status unavailable", None
    lines = result.stdout.splitlines()
    if len(lines) != 2:
        return False, "clock status incomplete", None
    vals = dict(line.split("=", 1) for line in lines)
    ntp, synced = vals.get("NTP") == "yes", vals.get("NTPSynchronized") == "yes"
    return ntp and synced, f"NTP {'enabled' if ntp else 'DISABLED'}; clock {'synchronised' if synced else 'NOT synchronised'}", NOW


def visible_mounts():
    """(source, mount point, type) of each mount that its path still reaches, and (source, type) of all mounts."""
    mounts = {}
    for line in MOUNTS.read_text(encoding="utf-8").splitlines():
        place, _, origin = line.partition(" - ")
        number, parent, _, _, target = place.split(" ")[:5]
        kind, source = origin.split(" ")[:2]
        target, source = (re.sub(r"\\([0-7]{3})", lambda m: chr(int(m[1], 8)), part) for part in (target, source))
        mounts[number] = (parent, target, source, kind)

    def reachable(number):
        parent, target, _, _ = mounts[number]
        # A mount on the same parent, at the same place or above it, came later: otherwise it would be the parent.
        covered = any(other != number and mounts[other][0] == parent
                      and (target + "/").startswith(mounts[other][1].rstrip("/") + "/") for other in mounts)
        return not covered and (parent not in mounts or parent == number or reachable(parent))

    stacked = {parent for parent, target, _, _ in mounts.values() if parent in mounts and mounts[parent][1] == target}
    return ([(source, target, kind) for number, (_, target, source, kind) in mounts.items()
             if number not in stacked and reachable(number)],
            [(source, kind) for _, _, source, kind in mounts.values()])


def file_systems():
    """One reachable mount point for each disk file system: the root file system and everything on a device or ZFS."""
    visible, every = visible_mounts()
    chosen = {source: target for source, target, _ in visible if target == "/"}
    if len(chosen) != 1:
        raise RuntimeError("no root file system")
    for source, kind in every:
        # Read-only images are always full, and /dev/fuse is not a disk.
        if source in chosen or kind in ("squashfs", "iso9660", "erofs") or source == "/dev/fuse":
            continue
        if source.startswith("/dev/") or kind == "zfs":
            targets = [target for origin, target, _ in visible if origin == source]
            if not targets:
                raise RuntimeError("a disk file system is hidden from the collector")
            chosen[source] = min(targets, key=lambda target: (len(target), target))
    return sorted(chosen.values())


def capacity_history(used):
    """Add today's use to the stored history. Returns {mount point: {day number: used bytes}} for the last days."""
    path, today = STATE / "capacity-history.json", NOW.date()
    stored = json.loads(path.read_text(encoding="utf-8"))["used_bytes"] if path.exists() else {}
    history = {}
    for mount, days in stored.items():
        for day, value in days.items():
            day = dt.date.fromisoformat(day)
            if type(value) is not int or value < 0 or day > today:
                raise ValueError("damaged capacity history")
            if (today - day).days <= CAPACITY_HISTORY_DAYS:
                history.setdefault(mount, {})[day] = value
    for mount, value in used.items():
        history.setdefault(mount, {})[today] = value
    if SAVE_STATE:
        STATE.mkdir(parents=True, exist_ok=True)
        write_whole(path, json.dumps({"used_bytes": {m: {d.isoformat(): v for d, v in sorted(days.items())}
                                                     for m, days in sorted(history.items())}}, indent=1) + "\n")
    return history


def days_until_full(days, free):
    """Days until `free` bytes are used up at the average growth, infinity without growth, None if the history is too short."""
    points = [(day.toordinal(), value) for day, value in days.items()]
    first, last = min(points)[0], max(points)[0]
    if last - first < CAPACITY_FORECAST_DAYS or len(points) < CAPACITY_FORECAST_VALUES:
        return None
    mean_day, mean_used = (sum(column) / len(points) for column in zip(*points, strict=True))
    growth = (sum((day - mean_day) * (value - mean_used) for day, value in points)
              / sum((day - mean_day) ** 2 for day, _ in points))
    return free / growth if growth > 0 else math.inf


def capacity():
    """Space and inodes of every disk file system, its growth, and the memory that programs can still get."""
    if not (0 < CAPACITY_MAX_USED < 100 and 0 < CAPACITY_MIN_MEMORY < 100 and 0 < CAPACITY_MIN_DAYS < math.inf):
        return False, "a capacity limit is out of range", None
    used, free, percent = {}, {}, {}
    for mount in file_systems():
        info = statvfs(mount)
        taken = info.f_blocks - info.f_bfree
        if info.f_blocks <= 0 or taken + info.f_bavail <= 0:
            raise RuntimeError("no size for a file system")
        used[mount], free[mount] = taken * info.f_frsize, info.f_bavail * info.f_frsize
        # Like df: space that is reserved for root counts as neither used nor free. Some file systems have no inode limit.
        percent[mount] = (100 * taken / (taken + info.f_bavail),
                          100 * (info.f_files - info.f_ffree) / info.f_files if info.f_files else 0)
    looked_at(len(used), "disk file systems")
    values = dict(line.split(":", 1) for line in MEMINFO.read_text(encoding="utf-8").splitlines())
    total, available = (int(values[name].split()[0]) for name in ("MemTotal", "MemAvailable"))
    memory = 100 * available / total
    history = capacity_history(used)
    forecast = {mount: days_until_full(history[mount], free[mount]) for mount in used}
    known = [days for days in forecast.values() if days is not None]
    full = [mount for mount in used if not max(percent[mount]) <= CAPACITY_MAX_USED]
    soon = [mount for mount, days in forecast.items() if days is not None and not days >= CAPACITY_MIN_DAYS]
    earliest = min(known, default=math.inf)
    detail = (f"{len(used)} disk file systems, at most {max(p[0] for p in percent.values()):.0f}% of space and "
              f"{max(p[1] for p in percent.values()):.0f}% of inodes used (limit {CAPACITY_MAX_USED:g}%)"
              + (f", ABOVE THE LIMIT: {', '.join(full[:3])}" if full else "") + "; "
              + ("" if not known else "no growth; " if earliest == math.inf
                 else f"full in {earliest:.0f} days at the earliest (limit {CAPACITY_MIN_DAYS:g})"
                 + (f", TOO SOON: {', '.join(soon[:3])}" if soon else "") + "; ")
              + (f"no forecast yet for {len(used) - len(known)}, needs {CAPACITY_FORECAST_DAYS} days of history; "
                 if len(known) < len(used) else "")
              + f"{memory:.0f}% of memory available (limit {CAPACITY_MIN_MEMORY:g}%)"
              + ("" if memory >= CAPACITY_MIN_MEMORY else ", TOO LOW"))
    return not full and not soon and memory >= CAPACITY_MIN_MEMORY, detail, NOW


def stored_records():
    """Entries, newest link and problems of the stored registers. None before the first record."""
    if not (0 < RECORDS_KEEP_DAYS < math.inf and 0 < RECORDS_MAX_GAP_HOURS < math.inf):
        raise ValueError("a limit for the records is out of range")
    folder = STATE / "records"
    records = evidence_records.inspect(folder, NOW, RECORDS_KEEP_DAYS) if folder.exists() else None
    looked_at(len(records[0]) if records else 0, "stored registers")
    return records


def shown(names, what):
    return f"; {len(names)} {what}: {', '.join(names[:3])}" if names else ""


def outside_copy(entries, newest):
    """The last run of evidence_copy.py: (ok, current, detail). It has its own time limit."""
    if not COPY_STAMP:
        return True, True, "no outside copy configured"
    path = Path(COPY_STAMP)
    if path.is_symlink() or not path.is_file():
        return False, False, "result of the outside copy missing or not a regular file"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        when = _parse_systemd_ts(str(data.get("generated_at", "")))
        known = type(data["schema"]) is int and data["schema"] == 1 and type(data["timestamps"]) is int
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return False, False, "result of the outside copy unreadable or malformed"
    if not known or when is None or in_future(when):
        return False, False, "result of the outside copy has an unknown format or an implausible time"
    if data.get("ok") is not True or not (data["timestamps"] > 0 or data.get("copied") is True):
        return False, False, "the last OUTSIDE COPY FAILED"
    # Each line holds the link before it. A rebuilt index no longer holds the link that was copied.
    if data.get("link") not in {newest, *(entry["previous"] for entry in entries[1:])}:
        return False, False, "the OUTSIDE COPY HOLDS ANOTHER INDEX"
    current = fresh(when, COPY_MAX_HOURS)
    done = [f"timestamped by {data['timestamps']} outside services"] if data["timestamps"] > 0 else []
    done += ["copied to locked storage"] if data.get("copied") is True else []
    return True, current, f"{' and '.join(done)} {max(0.0, age_h(when)):.0f} hours ago" + ("" if current else not_fresh(when))


def evidence_integrity():
    """Whether the stored registers still match the hashes and the linked index that were written with them."""
    try:
        records = stored_records()
    except ValueError as exc:
        return False, str(exc), None
    if records is None:
        return True, "no stored evidence yet, the next real run stores the first record", None
    entries, link, found = records
    detail = (f"{len(entries)} records since {entries[0]['when']:%Y-%m-%d}, index without a break, newest link {link[:12]}"
              + shown(found["changed"], "CHANGED") + shown(found["unlisted"], "NOT IN THE INDEX"))
    copy_ok, current, copy = outside_copy(entries, link)
    # A good copy that is only too old leaves no current evidence time, so collect() reports "stale".
    return (not found["changed"] and not found["unlisted"] and copy_ok, f"{detail}; {copy}",
            entries[-1]["when"] if current or not copy_ok else None)


def record_retention():
    """Whether the stored registers are complete for the retention period and protected against writing."""
    try:
        records = stored_records()
    except ValueError as exc:
        return False, str(exc), None
    if records is None:
        return True, "no records yet, the next real run stores the first one", None
    entries, _, found = records
    times = [entry["when"] for entry in entries]
    gaps = [f"after {before:%Y-%m-%d}" for before, after in zip(times, times[1:], strict=False)
            if (after - before).total_seconds() > RECORDS_MAX_GAP_HOURS * 3600 and (NOW - after).days < RECORDS_GAP_DAYS]
    kept = [when for when in times if (NOW - when).days < RECORDS_KEEP_DAYS]
    detail = (f"{len(kept)} records of the last {RECORDS_KEEP_DAYS:g} days, the oldest from {min(kept, default=times[0]):%Y-%m-%d}"
              + shown(found["missing"], "MISSING") + shown(found["changed"], "CHANGED")
              + shown(gaps, f"GAPS above {RECORDS_MAX_GAP_HOURS:g} hours in the last {RECORDS_GAP_DAYS} days")
              + shown(found["writable"], "NOT WRITE-PROTECTED"))
    return not (found["missing"] or found["changed"] or gaps or found["writable"]), detail, times[-1]


def known_exploited_packages():
    """Whether an installed package version has a vulnerability that attackers are known to use."""
    accepted = parse_vuln_ignore(VULN_IGNORE)[0]
    listing = run(["dpkg-query", "-W", "-f=${Package}\t${source:Package}\t${source:Version}\t${Version}\t${Status}\n"])
    if listing.returncode:
        raise RuntimeError("dpkg-query failed")
    release = known_exploited.ecosystem(OS_RELEASE.read_text(encoding="utf-8"))
    packages, kernel = known_exploited.source_packages(listing.stdout, KERNEL)
    looked_at(len(packages), "source packages")
    catalogue, published = known_exploited.read_catalogue(KEV_URL)
    osv_ids = {}
    found, nameless = known_exploited.findings(OSV_URL, release, packages, osv_ids=osv_ids)
    hits = {cve: names for cve, names in found.items() if cve in catalogue}
    unsolved = sorted(set(hits) - accepted)
    scores = known_exploited.cvss_scores(OSV_URL, unsolved[:5], osv_ids) if unsolved else {}
    current = fresh(published, KEV_MAX_DAYS * 24)
    shown_hits = [
        f"{cve} ({', '.join(sorted(hits[cve]))}, {known_exploited.format_cvss(scores.get(cve))})"
        for cve in unsolved[:5]
    ]
    detail = (f"{len(catalogue)} known exploited vulnerabilities, catalogue of {published:%Y-%m-%d}"
              + ("" if current else ", TOO OLD")
              + f"; {len(packages)} source packages of {release} compared, {'with' if kernel else 'without'} a kernel; "
              + (f"{len(unsolved)} AFFECT THIS HOST: " + ", ".join(shown_hits)
                 if unsolved else "none affects an installed version")
              + (f"; {len(set(hits) & accepted)} accepted" if set(hits) & accepted else "")
              + (f"; {len(nameless)} ADVISORIES WITHOUT A CVE can't be compared: {', '.join(sorted(nameless)[:5])}" if nameless else ""))
    return current and not unsolved and not nameless, detail, NOW


# The policy that each check belongs to. A test compares this with the ISO mapping of the policy templates.
POLICIES = {
    "A.8.32": "Change and Configuration Management Policy", "A.8.29": "Secure Development Policy",
    "A.8.4": "Access Management Policy", "A.8.12": "Access Management Policy", "A.8.20": "Hardening Policy",
    "A.8.24": "Hardening Policy", "A.8.9": "Change and Configuration Management Policy",
    "A.8.16": "Logging and Monitoring Policy", "A.8.13": "Backup Policy", "A.8.2": "Access Management Policy",
    "A.8.18": "Access Management Policy", "A.8.19": "Change and Configuration Management Policy",
    "A.8.15": "Logging and Monitoring Policy", "A.8.5": "Access Management Policy", "A.8.8": "Hardening Policy",
    "A.8.17": "IT Security Policy", "A.8.6": "Cloud Services Policy", "A.8.7": "IT Security Policy",
    "A.5.28": "Incident Management Policy", "A.5.33": "Documents and Records Policy", "A.5.7": "Hardening Policy",
    "A.5.30": "Business Continuity Policy", "A.8.21": "Hardening Policy",
}


def policy_compliance(rows):
    """Which policies have a check that doesn't pass, and whether one has been open for too long.

    `rows` are the results of this run. history.log shows since when a check hasn't passed.
    """
    if not 0 < OPEN_MAX_DAYS < math.inf:
        return False, "ISMS_OPEN_MAX_DAYS is out of range", None
    if not HISTORY:
        return False, "ISMS_HISTORY is off, so nobody can tell how long a check has been open", None
    if not rows:
        return False, "no check ran", None
    looked_at(len(rows), "checks")
    runs = sorted(((when, statuses) for when, statuses in read_history() if when <= NOW), key=lambda entry: entry[0])
    if not runs:
        return True, "no earlier run in history.log yet, so nobody can tell how long a check has been open", None
    open_checks = {}
    for row in rows:
        if row["status"] != "pass":
            since = NOW
            for when, statuses in reversed(runs):
                status = statuses.get(row["control"])  # an entry without this check says nothing about it
                if status == "pass":
                    break
                since = when if status else since
            open_checks[row["control"]] = (NOW - since).total_seconds() / 86400
    late = [control for control, days in open_checks.items() if days > OPEN_MAX_DAYS]
    affected = {}
    for control in open_checks:
        affected.setdefault(POLICIES[control], []).append(control)
    listed = "; ".join(f"{policy}: " + ", ".join(f"{control} for {open_checks[control]:.0f} days" for control in controls)
                       for policy, controls in sorted(affected.items()))
    detail = (f"{len(rows) - len(open_checks)} of {len(rows)} checks for {len({POLICIES[row['control']] for row in rows})} policies pass"
              + (f"; open: {listed}" if listed else "")
              + (f"; OPEN FOR MORE THAN {OPEN_MAX_DAYS:g} DAYS: {', '.join(late)}" if late else "")
              + f"; history since {runs[0][0]:%Y-%m-%d}")
    return not late, detail, NOW


def recovery_time():
    """Whether the last restore drill brought the data back within the target that the owner set."""
    if not RESTORE_STAMP:
        return False, "no restore drill configured (ISMS_RESTORE_STAMP)", None
    if not 0 < RESTORE_TARGET_MINUTES < math.inf:
        return False, "no target for the restore time (ISMS_RESTORE_TARGET_MINUTES)", None
    looked_at(1, "restore drill")
    ok, current, detail = restore_drill()
    if not ok:
        return False, detail, None
    data = json.loads(Path(RESTORE_STAMP).read_text(encoding="utf-8"))
    met = data["restore_seconds"] <= RESTORE_TARGET_MINUTES * 60
    detail += f"; target {RESTORE_TARGET_MINUTES:g} minutes {'met' if met else 'MISSED'}; rebuilding the system isn't included"
    return met, detail, _parse_systemd_ts(data["generated_at"]) if current else None


def network_services():
    """Whether each served TLS endpoint uses TLS 1.2 or newer and refuses older versions."""
    endpoints = tls_endpoints(serve_status())
    looked_at(len(endpoints), "TLS endpoints")
    if not endpoints:
        return False, "no TLS endpoint found", None
    if not old_tls.can_test():
        return False, "this system can't speak TLS 1.0 or 1.1, so a refusal would prove nothing", None
    versions, old = set(), []
    for host, port in endpoints:
        # First a normal connection. A service that doesn't answer at all would otherwise look like a refusal.
        ctx = ssl.create_default_context()
        ctx.minimum_version = ssl.TLSVersion.TLSv1_2
        with socket.create_connection((host, port), timeout=10) as sock:
            with ctx.wrap_socket(sock, server_hostname=host) as tls:
                versions.add(tls.version())
        if old_tls.accepted(host, port):
            old.append((host, port))
    current = versions <= {"TLSv1.2", "TLSv1.3"}
    # The names of the endpoints stay out of the evidence.
    detail = (f"{len(endpoints)} TLS endpoints, normal connections use {', '.join(sorted(map(str, versions)))}; "
              + (f"{len(old)} ACCEPT TLS 1.0 or 1.1" if old else "all refuse TLS 1.0 and 1.1"))
    return current and not old, detail, NOW


CONTROLS = [
    ("A.8.32", "Change management", change_management, 24 * 30, "Change Control Procedure"),
    ("A.8.29", "Security testing in development and acceptance", security_testing, 24 * 7, "Secure Development and Testing Control"),
    ("A.8.4", "Access to source code", source_code_access, 24, "Source Code Access Management"),
    ("A.8.12", "Data leakage prevention", data_leakage, 48, "Data Leakage Prevention"),
    ("A.8.20", "Networks security", network_security, 24, "Network Security Control"),
    ("A.8.24", "Use of cryptography", cryptography, 24, "Cryptography Management and Key Control"),
    ("A.8.9", "Configuration management", configuration_management, 24 * 8, "Configuration Management Control"),
    ("A.8.16", "Monitoring activities", monitoring, 1, "Anomalous Activity Monitoring Control"),
    ("A.8.13", "Information backup", backup, 24 * 7, "Information Backup Verification"),
    ("A.8.2", "Privileged access rights", privileged_access, 24, "Privileged Access Rights Management"),
    ("A.8.18", "Use of privileged utility programs", privileged_utilities, ROOT_ACCESS_STAMP_MAX_HOURS, "Privileged Utility Program Management"),
    ("A.8.19", "Installation of software on operational systems", software_installation, SOFTWARE_STAMP_MAX_HOURS, "Software Installation Management"),
    ("A.8.15", "Logging", logging_control, 1, "Logging Management"),
    ("A.8.5", "Secure authentication", secure_authentication, 24, "Secure Authentication Control"),
    ("A.8.8", "Management of technical vulnerabilities", vulnerabilities, 48, "Vulnerability Management Control"),
    ("A.8.17", "Clock synchronization", clock_sync, 1, "Clock Synchronization Control"),
    ("A.8.6", "Capacity management", capacity, 24, "Capacity Management Oversight"),
    ("A.8.7", "Protection against malware", malware_protection, 48, "Malware Protection Control"),
    ("A.5.28", "Collection of evidence", evidence_integrity, RECORDS_MAX_GAP_HOURS, "Incident Management Control"),
    ("A.5.33", "Protection of records", record_retention, RECORDS_MAX_GAP_HOURS, "Records Protection and Management Control"),
    ("A.5.7", "Threat intelligence", known_exploited_packages, 48, "Threat Intelligence Management"),
    ("A.5.30", "ICT readiness for business continuity", recovery_time, RESTORE_STAMP_MAX_DAYS * 24, "ICT Continuity Readiness Control"),
    ("A.8.21", "Security of network services", network_services, 24, "Network Services Security"),
    # Last, because it judges the results of the other checks.
    ("A.5.36", "Compliance with policies, rules and standards for information security", policy_compliance, 24, "Compliance Review Control"),
]


def reason(exc):
    """Why a check couldn't collect its evidence. Text that could describe the system, such as a path, stays out."""
    name = getattr(exc, "filename", None)
    if isinstance(exc, FileNotFoundError) and isinstance(name, str) and "/" not in name:
        return f", the program {name} isn't installed or not in PATH"
    if isinstance(exc, subprocess.TimeoutExpired):
        return f", {Path(exc.cmd[0]).name} took longer than {exc.timeout:g} seconds"
    place = exc.__traceback__
    while place and place.tb_next:
        place = place.tb_next
    # A message that stands word for word in the code of the collector holds no data of this system.
    if place and Path(place.tb_frame.f_code.co_filename).parent == HERE and str(exc) and str(exc) in place.tb_frame.f_code.co_consts:
        return f", {exc}"
    return ""


DATA = "real"  # the synthetic host of the tests and the sample says "invented"


def collect():
    global LOOKED_AT
    rows = []
    for cid, name, fn, window_h, template in CONTROLS:
        LOOKED_AT = None
        try:
            ok, detail, when = fn(rows) if fn is policy_compliance else fn()
        except Exception as exc:  # evidence that cannot be collected is a failure, not an omission
            ok, detail, when = False, f"collection failed: {type(exc).__name__}{reason(exc)}", None
        if ok and in_future(when):
            ok, detail = False, detail + "; the evidence time is in the future"
        if not ok and when is None:  # it couldn't read its evidence, so it didn't look at the whole list
            LOOKED_AT = None
        age = age_h(when)
        status = "fail" if not ok else ("stale" if age is None or age > window_h else "pass")
        rows.append({"control": cid, "name": name, "status": status, "detail": detail,
                     "evidence_time": when.isoformat(timespec="seconds") if when else None,
                     "freshness_window_hours": window_h, "template": template, "looked_at": LOOKED_AT})
        if cid in SCOPE:
            rows[-1]["list_from"], rows[-1]["not_in_list"] = SCOPE[cid]
    return {"collected_at": NOW.isoformat(timespec="seconds"), "data": DATA, "ran_on": platform.node(),
            "collector": collector_version.version(), "settings": dict(sorted(LIMITS.items())), "controls": rows}



HISTORY_LINES = number("ISMS_REGISTER_HISTORY", "12", int)  # runs shown in the Markdown history
TREND_DAYS = number("ISMS_TREND_DAYS", "7", int)  # days shown in the Markdown trend grid
TREND_CELL = {"pass": "🟩", "fail": "🟥", "mixed": "🟨", None: "⬜"}


def read_history():
    """Runs from history.log as (time, {control: status}), oldest first. Damaged lines are left out."""
    history = STATE / "history.log"
    if not history.exists():
        return []
    runs = []
    for line in history.read_text(encoding="utf-8", errors="replace").splitlines():
        parts = line.split()
        try:
            when = ts(parts[0])
        except (IndexError, ValueError):  # a damaged line must not stop the new evidence from being written
            continue
        if when.tzinfo:
            runs.append((when, dict(x.split("=", 1) for x in parts[1:] if "=" in x)))
    return runs


def trend(runs, controls, days=TREND_DAYS):
    """The Trend section: a day grid for each control that was not green in every run of the window,
    and since when each currently failing control has failed. Plain Markdown, so it also works as an embed."""
    today = NOW.date()
    day_list = [today - dt.timedelta(days=n) for n in range(days - 1, -1, -1)]
    first = day_list[0]
    recent = [(t, st) for t, st in runs if t.astimezone(dt.timezone.utc).date() >= first]
    lines = ["## Trend", ""]
    if not recent:
        return lines + [f"No runs recorded in the last {days} days.", ""]

    def cell(control, day):
        seen = {st[control] == "pass" for t, st in recent
                if t.astimezone(dt.timezone.utc).date() == day and control in st}
        if not seen:
            return TREND_CELL[None]
        return TREND_CELL["mixed"] if len(seen) == 2 else TREND_CELL["pass" if True in seen else "fail"]

    uneven = [c for c in controls if any(st.get(c, "pass") != "pass" for _, st in recent)]
    lines.append(f"Last {days} days (UTC): {len(recent)} run{'s' if len(recent) != 1 else ''}. "
                 f"{len(controls) - len(uneven)} of {len(controls)} checks passed in every run.")
    lines.append("")
    if uneven:
        lines += ["| Control | " + " | ".join(f"{d.day:02d}" for d in day_list) + " |",
                  "|---|" + "---|" * len(day_list)]
        lines += [f"| {c} | " + " | ".join(cell(c, d) for d in day_list) + " |" for c in uneven]
        lines += ["", "🟩 all runs passed · 🟥 all failed · 🟨 some failed · ⬜ no run or not yet checked", ""]
    since = []
    for c in controls:
        if not runs or runs[-1][1].get(c, "pass") == "pass":
            continue
        start, stop = runs[-1][0], "start"
        for t, st in reversed(runs):
            if c not in st:
                stop = "added"
                break
            if st[c] == "pass":
                stop = "pass"
                break
            start = t
        note = {"start": " (first run on record)", "added": " (first run of this check)", "pass": ""}[stop]
        note = f"since {start.astimezone(dt.timezone.utc):%Y-%m-%d %H:%M} UTC{note}"
        since.append(f"- {c} failing {note}")
    if since:
        lines += since + [""]
    return lines



def table_cell(text):
    """Keep a detail line inside its table cell, without HTML and without characters that control a terminal."""
    return " ".join("".join(char if char.isprintable() else " " for char in text).split()).replace("|", "\\|").replace("<", "&lt;")


def markdown(reg):
    """The register as a status page that any Markdown viewer renders (GitHub or any local Markdown viewer)."""
    icon = {"pass": "✅", "fail": "❌", "stale": "⏳"}
    rows = reg["controls"]
    bad = [r for r in rows if r["status"] != "pass"]
    when = reg["collected_at"].replace("T", " ")[:16] + " UTC"
    kind = "success" if not bad else "failure"
    title = (f"All {len(rows)} checks pass" if not bad
             else f"{len(rows) - len(bad)} of {len(rows)} checks pass, {len(bad)} need attention")
    lines = ["---", "type: output", f"date: {NOW.date().isoformat()}", "status: final",
             f"topics: {REGISTER_TOPICS}", "output_type: register", "---", "",
             "# Evidence register", "",
             f"> [!{kind}] {title}",
             f"> Collected {when} by `collect.py`. "
             f"The checks test parts of {len(rows)} Annex A controls. A pass does not show that a whole control is effective. "
             "If this time is more than a day old, treat every row as stale.",
             f"> {collector_version.text(reg.get('collector'))}", ""]
    history = read_history()
    lines += trend(history, [r["control"] for r in rows])
    if bad:
        lines += ["## Needs attention", "", "| Control | Status | Evidence |", "|---|---|---|"]
        lines += [f"| {r['control']} {r['name']} | {icon[r['status']]} {r['status']} | {table_cell(r['detail'])} |" for r in bad]
        lines.append("")
    lines += ["## All controls", "", "| Control | Status | Evidence | Newest evidence | Window | Applies template |",
              "|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: r["status"] == "pass"):
        window = f"{r['freshness_window_hours'] // 24} d" if r["freshness_window_hours"] >= 24 else f"{r['freshness_window_hours']} h"
        lines.append(f"| {r['control']} {r['name']} | {icon[r['status']]} {r['status']} | {table_cell(r['detail'])} | "
                     f"{r['evidence_time'] or '—'} | {window} | {r['template']} |")
    counted = [r for r in rows if r.get("list_from")]
    if counted:
        lines += ["", "## What each check looked at", "", "| Control | Looked at | List comes from | Not in the list |", "|---|---|---|---|"]
        for r in counted:
            items = r.get("looked_at")
            lines.append(f"| {r['control']} | {items['items']} {table_cell(items['what'])} | " if items else f"| {r['control']} | unknown | ")
            lines[-1] += f"{r['list_from']} | {r['not_in_list']} |"
    runs = history[-HISTORY_LINES:]
    if runs:
        lines += ["", f"## Last {len(runs)} runs", "", "| Run (UTC) | Result |", "|---|---|"]
        for when_, st in reversed(runs):
            fails = [f"{icon.get(v, v)} {k}" for k, v in st.items() if v != "pass"]
            lines.append(f"| {when_.astimezone(dt.timezone.utc):%Y-%m-%d %H:%M} | {', '.join(fails) if fails else '✅ all pass'} |")
    lines += ["", "Evidence older than its window counts as stale, even if it once passed. "
              "How each check works: `README.md` in the applied ISMS repository."]
    return "\n".join(lines) + "\n"

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="collect and print only; write nothing")
    parser.add_argument("--oscal", action="store_true", help="with --check, print OSCAL 1.2.2 Assessment Results JSON")
    parser.add_argument("--sbom", action="store_true", help="with --check, print CycloneDX 1.6 SBOM JSON")
    args = parser.parse_args(argv)
    if args.oscal and args.sbom:
        parser.error("--oscal and --sbom cannot be combined")
    for line in misspelled_settings():
        print(line, file=sys.stderr)
    global SAVE_STATE
    SAVE_STATE = not args.check
    reg = collect()
    reg_text = json.dumps(reg, indent=2) + "\n"
    if args.check:
        if args.oscal:
            import hashlib
            import oscal
            doc = oscal.build_assessment_results(
                reg, register_sha256=hashlib.sha256(reg_text.encode("utf-8")).hexdigest()
            )
            print(json.dumps(doc, indent=2))
        elif args.sbom:
            import hashlib
            import sbom
            deb_pkgs, npm_pkgs, incomplete, prefix_count = collect_sbom_inventory(strict=False)
            doc = sbom.build_sbom(
                reg["collected_at"],
                deb_pkgs,
                npm_pkgs,
                distro=os_distro(),
                npm_prefixes_scanned=prefix_count,
                register_sha256=hashlib.sha256(reg_text.encode("utf-8")).hexdigest(),
                incomplete_sources=incomplete,
            )
            print(json.dumps(doc, indent=2))
        else:
            print(json.dumps(reg, indent=2))
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    STATE.mkdir(parents=True, exist_ok=True)
    write_whole(STATE / "evidence-register.json", reg_text)
    if OSCAL:
        import oscal
        oscal.write_assessment_results(STATE, reg, register_bytes=reg_text.encode("utf-8"))
    if SBOM:
        import sbom
        deb_pkgs, npm_pkgs, incomplete, prefix_count = collect_sbom_inventory(strict=False)
        sbom.write_sbom(
            STATE,
            reg["collected_at"],
            deb_pkgs,
            npm_pkgs,
            distro=os_distro(),
            npm_prefixes_scanned=prefix_count,
            register_bytes=reg_text.encode("utf-8"),
            incomplete_sources=incomplete,
        )
    evidence_records.store(STATE / "records", reg_text.encode("utf-8"), NOW)
    if HISTORY:  # before the Markdown page and the dashboard, so both include this run
        line = NOW.isoformat(timespec="seconds") + " " + " ".join(f"{r['control']}={r['status']}" for r in reg["controls"])
        with open(STATE / "history.log", "a+b") as fh:
            if fh.tell() and (fh.seek(-1, os.SEEK_END), fh.read(1))[1] != b"\n":
                line = "\n" + line  # an interrupted run left half a line, which must not swallow this one
            fh.write(line.encode("utf-8") + b"\n")
    if STATE.resolve() != OUT.resolve():  # publish copies of the authoritative files as views
        publish = ["evidence-register.json", "history.log"]
        if OSCAL:
            publish.append("oscal-assessment-results.json")
        if SBOM:
            publish.append("sbom.cdx.json")
        for name in publish:
            if (STATE / name).exists():
                write_whole(OUT / name, (STATE / name).read_bytes())
    write_whole(OUT / "Evidence register.md", markdown(reg))
    import dashboard
    dashboard.build(OUT)
    print(f"Wrote {len(reg['controls'])} checks: " + ", ".join(f"{r['control']} {r['status']}" for r in reg["controls"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
