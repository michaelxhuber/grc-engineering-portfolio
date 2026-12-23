#!/usr/bin/env python3
"""Quarterly access review of a GitHub repository, started by its owner (part of A.8.4).

  python3 access_review.py --repo OWNER/NAME --draft > approved-access.json
  python3 access_review.py --repo OWNER/NAME --approved approved-access.json --stamp access-review.json

It compares collaborators, open invitations, deploy keys and the actors that may bypass the rules on main
with an approved list. Reading them needs administration rights. The daily collector shouldn't have those, so
the owner runs this script and gives the collector only the stamp. The stamp holds counts and no names.

--draft prints the current access as a list. Check every entry, remove what isn't justified, and set approved_on
to the date of your approval. The exit code is 0 only if the review found no difference.
"""
import argparse
import base64
import datetime as dt
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import collect

SCHEMA = 1
APPROVAL_MAX_DAYS = 366
PARTS = ("collaborators", "invitations", "deploy_keys", "bypass_actors")


def rows(resource):
    """Every page of a list. Anything else raises an error, so an unread page can't look like "nobody"."""
    pages = collect.gh_json(["api", f"{resource}?per_page=100", "--paginate", "--slurp"])
    if not isinstance(pages, list) or not pages or not all(isinstance(page, list) for page in pages):
        raise ValueError(f"invalid GitHub response for {resource.rsplit('/', 1)[-1]}")
    return [row for page in pages for row in page]


def key_fingerprint(key):
    return "SHA256:" + base64.b64encode(hashlib.sha256(base64.b64decode(key.split()[1])).digest()).decode().rstrip("=")


def current_access(repo):
    """The access that GitHub reports now, one {who: right} mapping for each part."""
    info = collect.gh_json(["api", f"repos/{repo}"])
    if info["full_name"].lower() != repo.lower():
        raise ValueError("the repository was renamed or moved")
    if info["permissions"].get("admin") is not True:
        raise ValueError("this GitHub account has no administration rights on the repository")
    access = {part: {} for part in PARTS}

    def add(part, who, right):
        if not isinstance(who, str) or not who or not isinstance(right, str) or not right or who in access[part]:
            raise ValueError(f"invalid or duplicate entry in {part}")
        access[part][who] = right

    for row in rows(f"repos/{repo}/collaborators"):
        add("collaborators", row["login"].lower(), row["role_name"])
    for row in rows(f"repos/{repo}/invitations"):
        who = row["invitee"]["login"].lower() if row.get("invitee") else f"invitation {row['id']}"
        add("invitations", who, row["permissions"])
    for row in rows(f"repos/{repo}/keys"):
        add("deploy_keys", key_fingerprint(row["key"]), "read" if row["read_only"] is True else "write")
    for ruleset in sorted({rule["ruleset_id"] for rule in rows(f"repos/{repo}/rules/branches/main")}):
        actors = collect.gh_json(["api", f"repos/{repo}/rulesets/{ruleset}"]).get("bypass_actors")
        if not isinstance(actors, list):
            raise ValueError("GitHub doesn't show who may bypass the rules")
        for actor in actors:
            add("bypass_actors", f"{ruleset}:{actor['actor_type']}:{actor['actor_id']}", actor["bypass_mode"])
    return access


def unique(pairs):
    """A JSON object without repeated names. json.loads would silently keep only the last one."""
    if len(dict(pairs)) != len(pairs):
        raise ValueError("the approved list names an entry twice")
    return dict(pairs)


def read_list(path, today, parts, extra=()):
    """An approved list with these parts. One that is incomplete or out of date raises ValueError."""
    data = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(data, dict) or set(data) != {"schema", "approved_on", *extra, *parts} \
            or type(data["schema"]) is not int or data["schema"] != SCHEMA:
        raise ValueError("the approved list has an unknown format")
    if not isinstance(data["approved_on"], str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", data["approved_on"]):
        raise ValueError("the approved list has no approval date")
    if not 0 <= (today - dt.date.fromisoformat(data["approved_on"])).days <= APPROVAL_MAX_DAYS:
        raise ValueError("the approval date is in the future or out of date")
    for part in parts:
        if not isinstance(data[part], dict) or not all(isinstance(right, str) for right in data[part].values()):
            raise ValueError(f"{part} must be an object with one right for each entry")
    return data


def read_approved(path, repo, today):
    """The approved list for this repository."""
    data = read_list(path, today, PARTS, extra=("repository",))
    if not isinstance(data["repository"], str) or data["repository"].lower() != repo.lower():
        raise ValueError("the approved list belongs to another repository")
    # GitHub logins ignore case, so "Example" and "example" are one account and may have only one right.
    names = ("collaborators", "invitations")
    return {part: unique([(who.lower() if part in names else who, right) for who, right in data[part].items()])
            for part in PARTS}


def differences(approved, current):
    """Per part: entries that nobody approved, that have another right than approved, and that no longer exist."""
    found = {}
    for part, have in current.items():
        want = approved[part]
        found[part] = ([f"not approved: {who} ({have[who]})" for who in sorted(have.keys() - want.keys())]
                       + [f"approved as {want[who]}, has {have[who]}: {who}"
                          for who in sorted(have.keys() & want.keys()) if have[who] != want[who]]
                       + [f"approved, but no longer present: {who}" for who in sorted(want.keys() - have.keys())])
    return found


def write_stamp(path, stamp):
    """Replace the stamp in one step, so the collector never reads half a file."""
    target = Path(path)
    with tempfile.NamedTemporaryFile("w", dir=target.parent, delete=False, encoding="utf-8") as new:
        new.write(json.dumps(stamp, indent=2) + "\n")
    os.chmod(new.name, 0o644)
    os.replace(new.name, target)


def add_arguments(parser):
    parser.add_argument("--draft", action="store_true", help="print the current access as a draft list")
    parser.add_argument("--approved", metavar="FILE")
    parser.add_argument("--stamp", metavar="FILE")


def run_review(parser, args, head, read_list_file, read_current):
    """Print a draft list, or compare the current access with the approved list and write the stamp."""
    if args.draft == bool(args.approved and args.stamp) or (args.draft and (args.approved or args.stamp)):
        parser.error("use either --draft, or --approved together with --stamp")
    if args.draft:
        try:
            access = read_current()
        except Exception as exc:  # no draft at all is better than one that leaves out a part
            print(f"Can't read the current access: {exc}", file=sys.stderr)
            return 1
        print(json.dumps({"schema": SCHEMA, **head, "approved_on": None, **access}, indent=2))
        return 0
    stamp = {"schema": SCHEMA, **head, "ok": False, "generated_at": collect.NOW.isoformat(timespec="seconds")}
    try:
        approved = read_list_file(args.approved)
        current = read_current()
        found = differences(approved, current)
        stamp.update(ok=not any(found.values()), counts={part: len(current[part]) for part in current},
                     differences={part: len(found[part]) for part in current})
        for part in current:
            print(f"{part}: {len(current[part])} found, {len(found[part])} differences")
            for line in found[part]:
                print(f"  {line}")
    except Exception as exc:  # a review that can't finish is a failed review
        print(f"Review failed: {exc}", file=sys.stderr)
    write_stamp(args.stamp, stamp)
    return 0 if stamp["ok"] else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo", required=True, metavar="OWNER/NAME")
    add_arguments(parser)
    args = parser.parse_args(argv)
    return run_review(parser, args, {"repository": args.repo},
                      lambda path: read_approved(path, args.repo, collect.NOW.date()),
                      lambda: current_access(args.repo))


if __name__ == "__main__":
    sys.exit(main())
