#!/usr/bin/env python3
"""Write every change to main of a public GitHub repository in a period to one CSV file.

    python3 audit/collect_changes.py OWNER/REPO --from 2026-12-18T08:12:21Z --to 2026-12-24T17:33:12Z --out changes.csv

The list starts from GitHub's activity log of the branch, so a push without a pull request is on it too. The script stops
if the log has a gap between the start and today, or if the log and the pull requests don't match. Set GITHUB_TOKEN to raise the request limit. Exit code: 0, or 2.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import csv
import itertools
import json
import os
import re
import sys
import urllib.error
import urllib.request

API = "https://api.github.com"
FIELDS = ["change_id", "kind", "at", "commit", "author", "merged_by", "approvals_by_others", "review_comments",
          "checks", "checks_not_passed", "last_check_finished", "checks_before_merge", "url"]
PASSED = {"success", "skipped", "neutral"}


class CannotCollect(RuntimeError):
    """The list can't be complete."""


def get(address: str) -> tuple[object, str | None]:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "repository-audit"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(address, headers=headers)  # noqa: S310 - always the fixed https address above
    try:
        with urllib.request.urlopen(request, timeout=30) as answer:  # noqa: S310 - always the fixed https address above
            following = re.search(r'<([^>]+)>; rel="next"', answer.headers.get("Link") or "")
            return json.load(answer), following and following[1]
    except (urllib.error.URLError, TimeoutError, ValueError) as error:
        raise CannotCollect(f"{address}: {error}") from error


def pages(path: str, key: str | None = None) -> list[dict]:
    rows, address = [], f"{API}/{path}{'&' if '?' in path else '?'}per_page=100"
    while address:
        if not address.startswith(f"{API}/"):
            raise CannotCollect(f"unexpected next page {address}")
        answer, address = get(address)
        rows += answer[key] if key else answer
    return rows


def latest_checks(runs: list[dict], merged: str) -> list[dict]:
    """The newest run of each check that had started before the merge."""
    newest: dict[tuple, dict] = {}
    for run in sorted((run for run in runs if run["started_at"] <= merged), key=lambda run: (run["started_at"], run["id"])):
        newest[(run["app"]["slug"], run["name"])] = run
    return list(newest.values())


def approvers(reviews: list[dict], author: str, merged: str) -> set[str]:
    """Everybody else whose last verdict before the merge was an approval. A comment doesn't change a verdict."""
    verdicts = {}
    for row in sorted((row for row in reviews if row["submitted_at"] <= merged), key=lambda row: row["submitted_at"]):
        if row["state"] in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
            verdicts[row["user"]["login"]] = row["state"]
    return {login for login, state in verdicts.items() if state == "APPROVED" and login != author}


def pull_row(repo: str, entry: dict, pull: dict) -> dict:
    number, head = pull["number"], pull["head"]["sha"]
    author, merged = pull["user"]["login"], pull["merged_at"]
    reviews = pages(f"repos/{repo}/pulls/{number}/reviews")
    comments = pages(f"repos/{repo}/pulls/{number}/comments")
    checks = latest_checks(pages(f"repos/{repo}/commits/{head}/check-runs?filter=all", "check_runs"), merged)
    ends = [run["completed_at"] or "never" for run in checks]
    return {"change_id": f"PR-{number}", "kind": "pull request", "at": merged, "commit": pull["merge_commit_sha"],
            "author": author, "merged_by": entry["actor"]["login"],
            "approvals_by_others": len(approvers(reviews, author, merged)),
            "review_comments": sum(row.get("in_reply_to_id") is None for row in comments), "checks": len(checks),
            "checks_not_passed": sum(run["conclusion"] not in PASSED for run in checks),
            "last_check_finished": max(ends, default=""),
            "checks_before_merge": "yes" if checks and max(ends) <= merged else "no",
            "url": f"https://github.com/{repo}/pull/{number}"}


def push_row(repo: str, entry: dict) -> dict:
    actor = entry["actor"]["login"]
    return {**dict.fromkeys(FIELDS, ""), "change_id": f"PUSH-{entry['after'][:7]}", "kind": entry["activity_type"].replace("_", " "),
            "at": entry["timestamp"], "commit": entry["after"], "author": actor, "merged_by": actor, "approvals_by_others": 0,
            "review_comments": 0, "checks": 0, "checks_not_passed": 0, "checks_before_merge": "no",
            "url": f"https://github.com/{repo}/compare/{entry['before'][:7]}...{entry['after'][:7]}"}


def whole_log(repo: str, start: str) -> list[dict]:
    """Every change from the last one before the start until now, oldest first. A gap at any point, also at both ends, is an error."""
    log = sorted(pages(f"repos/{repo}/activity?ref=refs/heads/main"), key=lambda row: row["timestamp"])
    if not log or log[-1]["after"] != get(f"{API}/repos/{repo}/branches/main")[0]["commit"]["sha"]:
        raise CannotCollect("the activity log doesn't end with the current commit of main")
    before = [row for row in log if row["timestamp"] <= start]
    if not before and set(log[0]["before"]) != {"0"}:
        raise CannotCollect("the activity log begins after the start of the period")
    log = before[-1:] + log[len(before):]
    if broken := [new["after"][:7] for old, new in itertools.pairwise(log) if new["before"] != old["after"]]:
        raise CannotCollect(f"changes are missing before {', '.join(broken)}")
    return log


def collect(repo: str, start: str, end: str) -> list[dict]:
    """All changes after the start, up to and including the end, oldest first."""
    log = whole_log(repo, start)
    log = [row for row in log if start < row["timestamp"] <= end]
    merged = {pull["merge_commit_sha"]: pull for pull in pages(f"repos/{repo}/pulls?state=closed&base=main")
              if pull["merged_at"] and start < pull["merged_at"] <= end}
    merges = [row for row in log if row["activity_type"] == "pr_merge"]
    if {row["after"] for row in merges} != set(merged) or len(merges) != len(merged):
        raise CannotCollect("the activity log and the list of merged pull requests don't match")
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        return list(pool.map(lambda row: pull_row(repo, row, merged[row["after"]]) if row["activity_type"] == "pr_merge"
                             else push_row(repo, row), log))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repo")
    parser.add_argument("--from", dest="start", required=True)
    parser.add_argument("--to", dest="end", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", args.repo) or not all(
            re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", time) for time in (args.start, args.end)):
        parser.error("the repository must look like owner/name and the times like 2026-12-18T08:12:21Z")
    try:
        rows = collect(args.repo, args.start, args.end)
        if not rows:
            raise CannotCollect("no changes in this period")
    except CannotCollect as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    with open(args.out, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} changes written to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
