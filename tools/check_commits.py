#!/usr/bin/env python3
"""Check commits, branch names and pull request texts for things that must not become public.

  python3 tools/check_commits.py                      # commits on this branch that origin/main lacks
  python3 tools/check_commits.py --body-file pr.md    # also a pull request description
  git config core.hooksPath .githooks                 # check every push before it leaves your computer

Messages name the commit and the rule, never the offending text, because CI logs are public.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python3 -I leaves this folder out
from private_mentions import mentions  # noqa: E402
from public_words import PUBLIC_WORDS  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
NOREPLY = re.compile(r"(?:\d+\+)?[A-Za-z0-9-]+(?:\[bot\])?@users\.noreply\.github\.com")
WEB_COMMITTER = "noreply@github.com"  # GitHub commits merges and web edits with this address
AGENTS = r"(?:claude|codex|copilot|cursor|gemini|agy|antigravity)"
AGENT_BRANDS = rf"(?:{AGENTS}|anthropic|openai)"
AGENT_TRAILER = re.compile(rf"^[ \t]*(?:co-authored-by[ \t]*:.*{AGENT_BRANDS}|claude-session[ \t]*:)", re.I | re.M)
AGENT_ATTRIBUTION = re.compile(
    rf"^[^\nA-Za-z0-9]*(?:generated|created|authored|written)[ \t]+(?:by|with)\b"
    rf"(?:[ \t*_`~:\"'(\[\]-]|(?:the|github|anthropic|openai|google)\b){{1,24}}{AGENT_BRANDS}\b",
    re.I | re.M,
)
AGENT_COMMENT = re.compile(
    rf"<!--\s*(?:[a-z0-9_-]*[-_])?{AGENT_BRANDS}[a-z0-9_-]*(?:attribution|session)\b.*?(?:-->|\Z)",
    re.I | re.S,
)
PERSON_TRAILER = re.compile(r"^[ \t]*[a-z-]+-by[ \t]*:(.*)$", re.I | re.M)
ADDRESS = re.compile(r"[^\s<>\"'()]+@[^\s<>\"'()]+\.[^\s<>\"'()]+")
SESSION_LINK = re.compile(r"claude\.ai/\S*(?:session|project|chat|share|thread|cse_|chan_|cmsg_)", re.I)
REQUEST_LINE = re.compile(r"^[\W_]*requested by\b.*\bthread\b", re.I | re.M)

# A capitalized word and a short number, such as "Board 57", looks like a task on a private board.
# Extend tools/public_words.py when a real product name fails.
KEY = re.compile(r"\b([A-Z][A-Z0-9]*)-\d+\b")
NUMBERED = re.compile(r"\b([A-Z][A-Za-z]+) #?\d{1,4}(?=\s*(?:$|[),:;\]]|\.(?!\d)))", re.M)
CARD = re.compile(r"\b(?:card|task|ticket|story)s? (?:id )?#?(?:[A-Z][A-Za-z]* ?-?)?\d+\b", re.I)
BRANCH_KEY = re.compile(r"(?:^|/)([A-Za-z]{2,})-\d{1,4}(?=-|$)")


def has_task_id(text: str) -> bool:
    words = [m[1] for pattern in (KEY, NUMBERED) for m in pattern.finditer(text)]
    return bool(CARD.search(text)) or any(w.lower() not in PUBLIC_WORDS for w in words)


def message_problems(message: str) -> list[str]:
    message = message.replace("\r", "\n")
    errors = []
    if AGENT_TRAILER.search(message) or AGENT_ATTRIBUTION.search(message) or AGENT_COMMENT.search(message):
        errors.append("remove the AI attribution, co-author or session line")
    if SESSION_LINK.search(message):
        errors.append("remove the link to an AI session")
    if any(not NOREPLY.fullmatch(a) for t in PERSON_TRAILER.findall(message) for a in ADDRESS.findall(t)
           if not a.lower().endswith("@anthropic.com")):
        errors.append("use a GitHub noreply address in the trailer")
    if has_task_id(message):
        errors.append("remove the internal task ID (a public product name belongs in tools/public_words.py)")
    if mentions(message):
        errors.append("remove the mention of something outside this repository")
    return errors


def identity_problems(author: str, committer: str) -> list[str]:
    errors = []
    if not NOREPLY.fullmatch(author):
        errors.append("the author address is not a GitHub noreply address (git config user.email)")
    if committer != WEB_COMMITTER and not NOREPLY.fullmatch(committer):
        errors.append("the committer address is not a GitHub noreply address (git config user.email)")
    return errors


def branch_problems(branch: str) -> list[str]:
    errors = []
    if re.search(rf"^{AGENTS}\b|/{AGENTS}/", branch, re.I):
        errors.append("Do not name the branch after an AI agent.")
    if any(w.lower() not in PUBLIC_WORDS for w in BRANCH_KEY.findall(branch)):
        errors.append("Remove the internal task ID from the branch name.")
    if mentions(branch):
        errors.append("Remove the private name from the branch name.")
    return errors


def title_problems(title: str) -> list[str]:
    errors = ["Remove the internal task ID from the title."] if has_task_id(title) else []
    if mentions(title):
        errors.append("Remove the mention of something outside this repository from the title.")
    return errors


def body_problems(body: str) -> list[str]:
    body = body.replace("\r", "\n")
    errors = []
    if AGENT_TRAILER.search(body) or AGENT_ATTRIBUTION.search(body) or AGENT_COMMENT.search(body):
        errors.append("Remove the AI attribution, co-author or session line from the description.")
    if REQUEST_LINE.search(body):
        errors.append("Remove the line about who requested the change in which thread from the description.")
    if SESSION_LINK.search(body):
        errors.append("Remove the link to an AI session from the description.")
    if mentions(body):
        errors.append("Remove the mention of something outside this repository from the description.")
    return errors


def commit_problems(revisions: list[str], repo: Path = ROOT, allow_none: bool = False) -> list[str]:
    result = subprocess.run(["git", "log", "-z", "--no-use-mailmap", "--format=%h%n%ae%n%ce%n%B", *revisions, "--"],
                            cwd=repo, capture_output=True)
    if result.returncode:
        raise ValueError("cannot read the commits")
    records = [r for r in result.stdout.decode("utf-8", "replace").split("\0") if r.strip()]
    if not records and not allow_none:
        raise ValueError("no commits to check")
    errors = []
    for record in records:
        sha, author, committer, message = record.split("\n", 3)
        errors += [f"Commit {sha}: {e}." for e in identity_problems(author, committer) + message_problems(message)]
    return errors


def pushed_problems(remote: str, lines: list[str], repo: Path) -> list[str]:
    """Read what Git tells a pre-push hook: local ref, local SHA, remote ref, remote SHA."""
    errors = []
    for line in lines:
        _, local_sha, remote_ref, _ = line.split()
        if not local_sha.strip("0"):  # deletes the remote branch
            continue
        if remote_ref.startswith("refs/heads/"):
            errors += branch_problems(remote_ref.removeprefix("refs/heads/"))
        errors += commit_problems([local_sha, "--not", f"--remotes={remote}"], repo, allow_none=True)
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("range", nargs="?", default="origin/main..HEAD", help="Git revision range")
    parser.add_argument("--title", default="")
    parser.add_argument("--body-file", type=Path)
    parser.add_argument("--pre-push", metavar="REMOTE", help="read pushed refs from standard input, as a Git hook")
    args = parser.parse_args(argv)
    try:
        if args.pre_push:
            errors = pushed_problems(args.pre_push, sys.stdin.read().splitlines(), Path.cwd())
        else:
            if args.range.startswith("-"):
                raise ValueError("invalid range")
            errors = commit_problems([args.range], allow_none=True) + title_problems(args.title)
            if args.body_file:
                errors += body_problems(args.body_file.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"Commit check failed: {exc}.", file=sys.stderr)
        return 1
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print("Commit check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
