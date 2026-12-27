"""Check the pull request event against the contribution rules in AGENTS.md."""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python3 -I leaves this folder out
import check_commits  # noqa: E402

LABELS = {"documentation", "bug", "enhancement", "evidence-collector", "accessibility"}
BRANCH = re.compile(r"(?:feat|fix|docs|test|chore)/[A-Za-z0-9][A-Za-z0-9._/-]*")
NUMBER = r"(?:0|[1-9][0-9]*)"
VERSION = re.compile(rf" \(v({NUMBER}\.{NUMBER}\.{NUMBER})\)$")
TOOL = r"\b(?:Conftest|Docker|GitHub Actions|Linux|OPA|Open Policy Agent|Python|Rego|Terraform)\b"
# GitHub sets the account of a pull request, and no person can register a name with brackets.
DEPENDABOT = {"login": "dependabot[bot]", "id": 49699333, "type": "Bot"}
CHANGELOG = Path(__file__).resolve().parents[1] / "CHANGELOG.md"
SECURITY_QUESTIONS = ("Security impact", "Way back", "What could go wrong or be misused")


def markdown_lines(text: str, *, include_code: bool = True):
    """Yield visible lines and ATX heading levels. Fenced examples are never headings."""
    fence, in_list = "", False
    for line in re.sub(r"<!--.*?(?:-->|\Z)", "", text, flags=re.S).splitlines():
        if fence:
            marker = line.strip()
            if marker.startswith(fence) and not marker.strip(fence[0]):
                fence = ""
            elif include_code:
                yield 0, line.strip()
            continue
        if line.expandtabs(4).startswith("    "):
            # Below a list item, an indented line is part of the item and not a code block.
            if not include_code and not in_list:
                continue
        elif line.strip():
            in_list = bool(re.match(r" {0,3}[-*+][ \t]", line)) or in_list and line.startswith(" ")
        # A list item can hold a fenced block at any depth, also right after its bullet.
        opening = re.match((r"\s*(?:[-*+]\s+)*" if in_list else r" {0,3}") + r"(`{3,}(?=[^`]*$)|~{3,})", line)
        if opening:
            fence = opening[1]
            continue
        heading = re.match(r" {0,3}(#{1,6})[ \t]+", line)
        yield len(heading[1]) if heading else 0, line.strip()


def has_verification(body: str) -> bool:
    in_section = False
    for level, line in markdown_lines(body):
        if level in (1, 2):
            in_section = level == 2 and line == "## Verification"
        elif in_section and not level:
            content = line.strip(" -*_[]~`.")
            if re.search(r"\w", content) and content.lower() not in {"todo", "tbd", "pending"}:
                return True
    return False


def security_problems(body: str) -> list[str]:
    """Questions without an answer. An answer may follow its label or stand on the next lines."""
    known = {question.casefold() for question in SECURITY_QUESTIONS}
    in_section, question, answered = False, "", set()
    for level, line in markdown_lines(body, include_code=False):
        if level in (1, 2):
            if in_section:
                break
            in_section = level == 2 and line[2:].strip().casefold() == "security questions"
        elif in_section:
            if re.fullmatch(r"([-*_])( *\1){2,}", line):  # a divider ends the answer above it
                question = ""
            answer = re.sub(r"^[-*+]\s+", "", line.strip())
            label, colon, rest = answer.partition(":")
            label = label.strip(" *_").casefold()
            if level or colon and label in known:
                question, answer = "" if level else label, rest
            answer = re.sub(r"<[^>]*>", "", answer).strip(" \t*_`.").casefold()
            # Dots, dashes and other text without a letter or digit are no answer.
            if question and re.search(r"[^\W_]", answer) and answer not in {"todo", "tbd", "pending"}:
                answered.add(question)
    if not in_section:
        return ["Add a ## Security questions section with all three answers."]
    return [f"Answer '{item}' under ## Security questions."
            for item in SECURITY_QUESTIONS if item.casefold() not in answered]


def sentence_case(title: str) -> bool:
    # Screen for obvious title case. Reviewers judge imperative mood and proper nouns.
    if not title or not title[0].isupper() or title.isupper():
        return False
    prose = re.sub(TOOL, "TOOL", title)
    connectors = {"a", "an", "the", "of", "for", "in", "on", "with", "and", "to", "from", "or"}
    words = [w for w in re.findall(r"\b[A-Za-z]+\b", prose)[1:]
             if w.lower() not in connectors and (w.islower() or w.istitle())]
    return len(words) < 2 or any(w.islower() for w in words)


def misplaced_version(summary: str) -> bool:
    # The optional release suffix has already been removed.
    if re.search(r"\(\s*(?:v\s*\d|\d+\.\d+\.\d+)", summary, re.I):
        return True
    # A bare version can end a tool reference or an upgrade such as "to v0.69.0".
    bare = re.search(r"\bv\d+\.\d+\.\d+$", summary, re.I)
    return bool(bare and not re.search(rf"(?:{TOOL}|\bfrom|\bto)\s+$", summary[:bare.start()]))


def from_dependabot(pr: dict) -> bool:
    """Whether Dependabot opened this from its own branch in this repository. The branch name alone proves nothing."""
    user = pr.get("user") or {}
    head, base = (((pr.get(side) or {}).get("repo") or {}).get("full_name") for side in ("head", "base"))
    return (all(user.get(key) == value for key, value in DEPENDABOT.items())
            and bool(head) and head == base and pr["head"]["ref"].startswith("dependabot/"))


def problems(pr: dict, changelog: str) -> list[str]:
    if from_dependabot(pr):
        return []  # Dependabot writes its own texts, with quotes from release notes. main() still checks the commits.
    errors = []
    if not BRANCH.fullmatch(pr["head"]["ref"]):
        errors.append("Start the branch with feat/, fix/, docs/, test/ or chore/ and add a descriptive slug.")

    title = pr["title"].strip()
    version = VERSION.search(title)
    summary = title[:version.start()] if version else title
    if not sentence_case(summary):
        errors.append("Use sentence case for the title, starting with a capitalized verb.")
    if misplaced_version(summary):
        errors.append("Put a single release version at the end of the title in the form (v1.2.3).")
    elif version:
        heading = f"## [{version[1]}]"
        if not any(level == 2 and (line == heading or line.startswith(heading + " - "))
                   for level, line in markdown_lines(changelog)):
            errors.append("Add a matching version heading to CHANGELOG.md, such as ## [1.2.3] - Unreleased.")

    body = pr["body"] or ""
    errors.extend(security_problems(body))
    if not has_verification(body):
        errors.append("Add a ## Verification section with the checks you ran and their results.")
    errors += (check_commits.branch_problems(pr["head"]["ref"]) + check_commits.title_problems(title)
               + check_commits.body_problems(body))
    if LABELS.isdisjoint(label["name"] for label in pr["labels"]):
        errors.append("Add at least one supported label (" + ", ".join(sorted(LABELS)) + ").")
    return errors


def commits(pr: dict, repo: Path) -> list[str]:
    base, head = pr["base"]["sha"], pr["head"]["sha"]
    if not all(re.fullmatch(r"[0-9a-f]{40}", sha) for sha in (base, head)):
        raise ValueError("invalid SHA")
    return check_commits.commit_problems([f"{base}..{head}"], repo)


def main(repo: Path = check_commits.ROOT) -> int:
    # Never echo event fields or file contents into the workflow log.
    try:
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_bytes())
        errors = problems(event["pull_request"], CHANGELOG.read_text(encoding="utf-8"))
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        print("Could not read the pull request event or CHANGELOG.md.", file=sys.stderr)
        return 1
    try:
        errors += commits(event["pull_request"], repo)
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        errors.append("Could not read the commits of the pull request.")
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print("Pull request conventions passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
