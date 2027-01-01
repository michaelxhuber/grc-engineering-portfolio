#!/usr/bin/env python3
"""Check the process record of every ISO/IEC 27001:2022 Annex A control and generate portfolio/controls.md.

    python3 tools/control_records.py --check
    python3 tools/control_records.py --update
    python3 tools/control_records.py --id A.8.13
    python3 tools/control_records.py --check-register path/to/evidence-register.json

Edit portfolio/control-records.json by hand. --check fails if a control has no record, if a record doesn't say what
its script leaves open, or if a conclusion has no complete manual test. A script result never sets a conclusion.
--check-register reads the output of the evidence collector and lists each "effective" control whose live check
failed, is stale or is missing. Set those to "needs review".
"""
from __future__ import annotations

import argparse
import datetime as dt
import functools
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = "portfolio/control-records.json"
PAGE = "portfolio/controls.md"
MANUAL_TESTS = "portfolio/control-tests.md"
SOA = "portfolio/soa.md"
MAPPINGS = "portfolio/framework-mappings.json"
TRACEABILITY = "traceability.json"
RISKS = "portfolio/risk-register.json"
RISK_PAGE = "risk-register.md"
PLACEHOLDERS = {"", "tbd", "tba", "todo", "na", "none", "null", "nil", "x", "xx", "xxx", "unknown", "pending"}
ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
SLUG_DROP = re.compile(r"[^\w\- ]")
FENCE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^(#{1,6}) (.+)$", re.M)
STEP = re.compile(r"^(\d+)\. ", re.M)

THEMES = {"A.5": ("Organizational controls", 37), "A.6": ("People controls", 8),
          "A.7": ("Physical controls", 14), "A.8": ("Technological controls", 34)}
CONTROL_IDS = [f"{theme}.{number}" for theme, (_, count) in THEMES.items() for number in range(1, count + 1)]
STATUSES = ("not concluded", "effective", "not effective", "needs review")
# Reasons why a control applies without a risk: label and meaning. tools/risk_register.py checks them.
REASON_TYPES = {"legal": ("Law", "a law requires the control or a part of it."),
                "contractual": ("Contract", "a contract or licence requires it."),
                "isms_baseline": ("ISMS", "ISO/IEC 27001 itself requires it to run the management system.")}
DATA_SOURCES = ("live", "repository", "synthetic", "historical")
MAX_TEST_AGE_DAYS = 365
REGISTER_MAX_AGE = dt.timedelta(hours=24)

RECORD_KEYS = {"control", "title", "template", "script", "manual", "conclusion", "follow_up"}
SCRIPT_KEYS = {"checks_now", "planned", "waits_for_real_system", "not_proven"}
MANUAL_KEYS = {"test", "steps", "extra_step", "max_age_days"}
CONCLUSION_KEYS = {"status", "reason", "test", "review"}
TEST_KEYS = {"tester", "date", "evidence", "data_source", "result"}
REVIEW_KEYS = {"reviewer", "date", "decision"}
FOLLOW_UP_KEYS = {"finding", "owner", "due", "retest"}


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def soa_titles(root: Path) -> dict[str, str]:
    rows = re.findall(r"^\| (A\.\d+\.\d+) \| (.*?) \|", (root / SOA).read_text(encoding="utf-8"), re.M)
    return dict(rows)


def recorded_checks(root: Path) -> dict[str, list[dict]]:
    checks: dict[str, list[dict]] = {}
    for row in read_json(root / TRACEABILITY)["mappings"]:
        checks.setdefault(row["control_id"], []).append(row)
    return checks


def slug(heading: str) -> str:
    return SLUG_DROP.sub("", heading.strip().lower()).replace(" ", "-")


def strip_fences(text: str) -> str:
    """Blank out fenced code block lines so headings or lists inside examples are ignored."""
    out: list[str] = []
    fence: tuple[str, int] | None = None
    for line in text.splitlines(keepends=True):
        match = FENCE.match(line.rstrip("\r\n"))
        if fence is None:
            if match:
                char = match.group(1)[0]
                if char != "`" or "`" not in match.group(2):
                    fence = (char, len(match.group(1)))
                    out.append("\n")
                    continue
            out.append(line)
        else:
            if match and match.group(1)[0] == fence[0] and len(match.group(1)) >= fence[1] and not match.group(2).strip():
                fence = None
            out.append("\n")
    return "".join(out)


def _section_clean(clean: str, anchor: str, *, stop_at_any_heading: bool = False) -> str | None:
    headings = list(HEADING.finditer(clean))
    for index, heading in enumerate(headings):
        if slug(heading[2]) == anchor:
            end = next(
                (h.start() for h in headings[index + 1:] if stop_at_any_heading or len(h[1]) <= len(heading[1])),
                len(clean),
            )
            return clean[heading.end():end]
    return None


def section(text: str, anchor: str, *, stop_at_any_heading: bool = False) -> str | None:
    """The text below the heading with this GitHub anchor, up to the next heading of the same or a higher level."""
    return _section_clean(strip_fences(text), anchor, stop_at_any_heading=stop_at_any_heading)


@functools.lru_cache(maxsize=256)
def _steps_in_text(raw: str, anchor: str) -> frozenset[int]:
    """Step numbers under `anchor` in Markdown text. Changed text is parsed again."""
    clean = strip_fences(raw)
    if anchor == "test-procedure":
        text = _section_clean(clean, anchor, stop_at_any_heading=True)
    else:
        text = _section_clean(clean, anchor)
        if text is not None:
            text = _section_clean(text, "test-procedure", stop_at_any_heading=True)
    return frozenset(int(number) for number in STEP.findall(text or ""))


def manual_test_belongs(control: str, link: str, mapped: set[str]) -> bool:
    """Whether a manual test link points to a template mapped to this control or its section in control-tests.md."""
    path, sep, anchor = link.partition("#")
    if not sep or not anchor or "#" in anchor:
        return False
    if path == MANUAL_TESTS:
        return anchor.startswith(f"{slug(control)}-")
    return path in mapped and anchor == "test-procedure"


def test_steps(root: Path, link: str) -> set[int]:
    """The step numbers of a manual test. Raises ValueError if the link doesn't lead to one."""
    path, _, anchor = link.partition("#")
    file = (root / path).resolve()
    if not file.is_relative_to(root.resolve()) or not file.is_file():
        raise ValueError(f"manual test file {path!r} doesn't exist")
    steps = set(_steps_in_text(file.read_text(encoding="utf-8"), anchor))
    if not steps:
        raise ValueError(f"manual test {link!r} has no numbered test procedure")
    return steps


def filled(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def answered(value: object) -> bool:
    """Text that says something. A placeholder such as TBD or n/a only fills the field."""
    return filled(value) and "".join(char for char in value.casefold() if char.isalnum()) not in PLACEHOLDERS


def past_date(value: object, today: dt.date) -> dt.date | None:
    """The YYYY-MM-DD date, or None if it isn't a valid date or lies in the future."""
    if not isinstance(value, str) or not ISO_DATE.fullmatch(value):
        return None
    try:
        date = dt.date.fromisoformat(value)
    except ValueError:
        return None
    return date if date <= today else None


def parse_timestamp(value: object) -> dt.datetime:
    """Parse an ISO-8601 timestamp with a time zone, accepting trailing Z on Python 3.10+."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("collected_at must be an ISO-8601 timestamp")
    normalized = f"{value[:-1]}+00:00" if value.endswith(("Z", "z")) else value
    parsed = dt.datetime.fromisoformat(normalized)
    if parsed.tzinfo is None:
        raise ValueError("collected_at has no time zone")
    return parsed


def wrong_keys(name: str, value: object, keys: set[str]) -> list[str]:
    if not isinstance(value, dict):
        return [f"{name} must be an object"]
    unknown, missing = sorted(set(value) - keys), sorted(keys - set(value))
    if not unknown and not missing:
        return []
    found = [f"{what}: {', '.join(repr(key)[:60] for key in rows)}" for what, rows in (("unknown", unknown), ("missing", missing)) if rows]
    return [f"{name} must have exactly these fields: {', '.join(sorted(keys))} ({'; '.join(found)})"]


def conclusion_errors(record: dict, today: dt.date) -> list[str]:
    conclusion, status = record["conclusion"], record["conclusion"]["status"]
    test, review, follow_up = conclusion["test"], conclusion["review"], record["follow_up"]
    errors = []
    if status not in STATUSES:
        return [f"unknown conclusion {status!r}, use one of: {', '.join(STATUSES)}"]
    if status == "not concluded" and (test is not None or review is not None):
        errors.append("a control with a test or review needs a conclusion")
    if status == "needs review":
        if not answered(conclusion["reason"]):
            errors.append('"needs review" needs a reason')
    elif conclusion["reason"] is not None and not answered(conclusion["reason"]):
        errors.append("reason must be text or null")
    if status in ("effective", "not effective") and test is None:
        errors.append(f'"{status}" needs a manual test record')
    tested: dt.date | None = None
    if test is not None:
        wrong = wrong_keys("the manual test record", test, TEST_KEYS)
        errors += wrong
        if not wrong:
            tested = past_date(test["date"], today)
            if not answered(test["tester"]):
                errors.append("the manual test record has no tester")
            if tested is None:
                errors.append("the manual test record needs a date that isn't in the future")
            elif status in ("effective", "not effective") and (today - tested).days > record["manual"]["max_age_days"]:
                errors.append('the manual test is out of date. Repeat it or set the conclusion to "needs review"')
            if not (isinstance(test["evidence"], list) and test["evidence"] and all(map(filled, test["evidence"]))):
                errors.append("the manual test record has no evidence")
            if test["data_source"] != "live":
                errors.append("only a test of a real system (data_source live) supports a conclusion")
            if test["result"] not in ("passed", "failed"):
                errors.append('the result of the manual test must be "passed" or "failed"')
            elif (status, test["result"]) in {("effective", "failed"), ("not effective", "passed")}:
                errors.append(f'"{status}" contradicts the test result "{test["result"]}"')
    if review is not None:
        wrong = wrong_keys("the review", review, REVIEW_KEYS)
        errors += wrong
        if not wrong:
            reviewed = past_date(review["date"], today)
            if not (answered(review["reviewer"]) and answered(review["decision"]) and reviewed):
                errors.append("the review needs a reviewer, a decision and a date that isn't in the future")
            else:
                if tested is not None and reviewed < tested:
                    errors.append("the review date can't be earlier than the manual test date")
                elif status in ("effective", "not effective") and (today - reviewed).days > record["manual"]["max_age_days"]:
                    errors.append('the review is out of date. Repeat it or set the conclusion to "needs review"')
    if not isinstance(follow_up, list):
        return [*errors, "follow_up must be a list"]
    if status == "not effective" and not follow_up:
        errors.append('"not effective" needs a follow-up action')
    for action in follow_up:
        wrong = wrong_keys("a follow-up action", action, FOLLOW_UP_KEYS)
        errors += wrong
        if not wrong:
            if not (answered(action["finding"]) and answered(action["owner"])):
                errors.append("a follow-up action needs a finding and an owner")
            for key in ("due", "retest"):
                if past_date(action[key], dt.date.max) is None:
                    errors.append(f"a follow-up action needs a valid {key} date")
    return errors


def record_errors(record: dict, root: Path, title: str | None, checks: list[dict], mapped: set[str],
                  today: dt.date) -> list[str]:
    errors = wrong_keys("the record", record, RECORD_KEYS)
    if errors:
        return errors
    script, manual = record["script"], record["manual"]
    errors = (wrong_keys("script", script, SCRIPT_KEYS) + wrong_keys("manual", manual, MANUAL_KEYS)
              + wrong_keys("conclusion", record["conclusion"], CONCLUSION_KEYS))
    if errors:
        return errors
    if record["title"] != title:
        errors.append(f"the title differs from {SOA}: {title!r}")
    if record["template"] not in mapped:
        errors.append(f"template {record['template']!r} isn't mapped to this control")
    if not answered(script["not_proven"]):
        errors.append("not_proven is empty. State what the script leaves open")
    for key in ("checks_now", "planned"):
        if script[key] is not None and not filled(script[key]):
            errors.append(f"{key} must be text or null")
    if checks and not script["checks_now"]:
        errors.append(f"{TRACEABILITY} has a check for this control, but checks_now is empty")
    if script["checks_now"] and not checks:
        errors.append(f"checks_now needs an entry in {TRACEABILITY}")
    if not isinstance(script["waits_for_real_system"], bool):
        errors.append("waits_for_real_system must be true or false")
    elif script["waits_for_real_system"] and not script["planned"]:
        errors.append("waits_for_real_system needs a planned check")
    age = manual["max_age_days"]
    if type(age) is not int or not 0 < age <= MAX_TEST_AGE_DAYS:
        errors.append(f"max_age_days must be a number from 1 to {MAX_TEST_AGE_DAYS}")
        return errors
    if manual["extra_step"] is not None and not filled(manual["extra_step"]):
        errors.append("extra_step must be text or null")
    try:
        link = manual["test"] if filled(manual["test"]) else ""
        available = test_steps(root, link)
        if not manual_test_belongs(record["control"], link, mapped):
            errors.append(f"manual test {link!r} doesn't belong to {record['control']}")
        steps = manual["steps"]
        if steps is not None and not (
            isinstance(steps, list)
            and steps
            and all(type(step) is int for step in steps)
            and len(set(steps)) == len(steps)
            and steps == sorted(steps)
            and set(steps) <= available
        ):
            errors.append(
                f"steps must be null or a list of unique, sorted step numbers from the manual test: {sorted(available)}"
            )
    except (TypeError, ValueError) as error:
        errors.append(str(error))
    return errors + conclusion_errors(record, today)


def check(root: Path, data: dict, today: dt.date) -> list[str]:
    if not isinstance(data, dict):
        return ["control records file must be a JSON object"]
    records = data.get("controls")
    if not isinstance(records, list) or not all(isinstance(record, dict) for record in records):
        return ["controls must be a list of records"]
    ids = [record.get("control") for record in records]
    if ids != CONTROL_IDS:
        missing = [item for item in CONTROL_IDS if item not in ids]
        extra = [item for item in ids if item not in CONTROL_IDS]
        return [f"expected one record for each of the {len(CONTROL_IDS)} controls, in order. "
                f"Missing: {missing or 'none'}. Unknown: {extra or 'none'}"]
    titles, checks = soa_titles(root), recorded_checks(root)
    templates = read_json(root / MAPPINGS)["templates"]
    errors = []
    for record in records:
        control = record["control"]
        mapped = {row["path"] for row in templates
                  if control.removeprefix("A.") in row["mappings"].get("ISO 27002", [])}
        errors += [f"{control}: {error}" for error in
                   record_errors(record, root, titles.get(control), checks.get(control, []), mapped, today)]
    return errors


def register_findings(root: Path, data: dict, register: dict, now: dt.datetime) -> list[str]:
    """Each "effective" control whose live check doesn't pass. A missing check or an old register counts too."""
    if not isinstance(register, dict):
        raise ValueError("evidence register must be a JSON object")
    collected = parse_timestamp(register.get("collected_at"))
    if collected > now:
        raise ValueError("collected_at is in the future")
    current = now - collected <= REGISTER_MAX_AGE
    rows = register.get("controls")
    if not isinstance(rows, list):
        raise ValueError("evidence register controls must be a list")
    results: dict[str, list[str]] = {}
    for row in rows:
        if not isinstance(row, dict) or not filled(row.get("control")) or not filled(row.get("status")):
            raise ValueError("each register row needs a control ID and a status")
        results.setdefault(row["control"], []).append(row["status"])
    findings = []
    for control, checks in recorded_checks(root).items():
        record = next(row for row in data["controls"] if row["control"] == control)
        live_count = sum(c["data_source"] == "live" for c in checks)
        if record["conclusion"]["status"] != "effective" or not live_count:
            continue
        if not current:
            statuses = ["stale"]
        else:
            statuses = list(results.get(control, []))
            if len(statuses) < live_count:
                statuses.extend(["missing"] * (live_count - len(statuses)))
        if any(status != "pass" for status in statuses):
            findings.append(f'{control}: live check is {", ".join(statuses)}. Set the conclusion to "needs review". '
                            "Only a documented review clears it.")
    return findings


def cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def risk_anchor(risk: dict) -> str:
    return slug(f"{risk['id']}: {risk['title']}")


def applies_because(register: dict) -> dict[str, dict]:
    """For each control with a reason: the example risks it treats and the other reasons."""
    found: dict[str, dict] = {}
    for risk in register["risks"]:
        for item in risk["controls"]:
            found.setdefault(item["control"], {"risks": [], "other": []})["risks"].append(risk)
    for reason in register["other_reasons"]:
        found.setdefault(reason["control"], {"risks": [], "other": []})["other"].append(reason)
    return found


def reasons_cell(reasons: dict, *, explain: bool = False) -> str:
    """Links to the example risks and the other reasons, with their justification if explain is set."""
    risks = ", ".join(f"[{risk['id']}]({RISK_PAGE}#{risk_anchor(risk)})" for risk in reasons["risks"])
    parts = [f"Risk {risks}"] if risks else []
    for reason in reasons["other"]:
        label = REASON_TYPES[reason["type"]][0]
        parts.append(f"**{label}:** {cell(reason['justification'])}" if explain else label)
    return "<br>".join(parts) if explain else ", ".join(parts)


def sources(checks: list[dict]) -> str:
    found = {row["data_source"] for row in checks}
    return ", ".join(source for source in DATA_SOURCES if source in found)


def manual_cell(record: dict) -> str:
    manual = record["manual"]
    path, _, anchor = manual["test"].partition("#")
    link = f"../{path}" if not path.startswith("portfolio/") else path.removeprefix("portfolio/")
    steps = manual["steps"]
    label = "Test" if steps is None else f"Test, step{'s' if len(steps) > 1 else ''} {', '.join(map(str, steps))}"
    extra = f"<br>**Also:** {cell(manual['extra_step'])}" if manual["extra_step"] else ""
    return f"[{label}]({link}#{anchor}){extra}"


def script_cell(record: dict, checks: list[dict]) -> str:
    script = record["script"]
    lines = []
    if script["checks_now"]:
        lines.append(f"**Now ({sources(checks)}):** {cell(script['checks_now'])}")
    if script["planned"]:
        label = "Open, needs a real system" if script["waits_for_real_system"] else "Planned"
        lines.append(f"**{label}:** {cell(script['planned'])}")
    return "<br>".join(lines) or "None"


def render(data: dict, checks: dict[str, list[dict]], reasons: dict[str, dict]) -> str:
    records = data["controls"]
    by_source = {source: sum(any(c["data_source"] == source for c in rows) for rows in checks.values())
                 for source in DATA_SOURCES}
    now = [r for r in records if r["script"]["checks_now"]]
    planned = [r for r in records if not r["script"]["checks_now"] and r["script"]["planned"]]
    waiting = sum(r["script"]["waits_for_real_system"] for r in planned)
    none = len(records) - len(now) - len(planned)
    status = {name: sum(r["conclusion"]["status"] == name for r in records) for name in STATUSES}
    lines = [
        "<!-- Generated by tools/control_records.py. Edit control-records.json, not this page. -->",
        "# Process for each Annex A control", "",
        f"Each of the {len(records)} controls in ISO/IEC 27001:2022 Annex A has one record. It says what a script "
        "checks, what the script leaves open and which manual test covers the control. The "
        "[Statement of Applicability](soa.md) explains why each control applies.", "",
        f"**Applies because** links each control to the risks it treats in the [example risk register]({RISK_PAGE}). "
        "Those risks are invented and support no conclusion.", "",
        "## How a control is tested", "",
        "1. **Requirement:** a [template](library.md) states what the organization has to do.",
        "2. **Script:** where possible, a script checks a part of the control.",
        "3. **Manual test:** a person follows the linked test procedure and examines what the script leaves open.",
        "4. **Conclusion:** the tester decides from the manual test, with the script result as one input.",
        "5. **Follow-up:** each finding gets an owner, a due date and a retest.", "",
        "The [manual test routine](../engineering/grc-labs/manual-tests/README.md) lists the tests that are due, the "
        "records with gaps and the findings that are still open. The [overview](../engineering/grc-labs/control-status/README.md) "
        "joins them with the script results and shows what to do first.", "",
        "**Rules:**", "",
        "- A script result never sets a conclusion.",
        "- If a live check fails or becomes stale, an effective control needs a review. Only a documented review "
        "clears it.",
        "- Invented data never supports a conclusion.",
        '- "Effective" and "not effective" need a manual test record with tester, date, evidence and result. The test '
        f"can't be older than {MAX_TEST_AGE_DAYS} days.",
        "- A manual test needs a real organization. Each linked test was compared with the topic of its control. "
        "That comparison doesn't test the control.", "",
        "## Current state", "",
        "| Script | Controls |", "|---|---|",
        f"| A check exists for a part of the control | {len(now)} |",
        f"| A check is planned | {len(planned) - waiting} |",
        f"| A check is possible, but it needs a real system that this repository doesn't include | {waiting} |",
        f"| No useful script, manual test only | {none} |", "",
        "The existing checks use different data. One control can have checks of more than one kind:", "",
        "| Data | Meaning | Controls |", "|---|---|---|",
        f"| Live | The check reads a real system when you run it | {by_source['live']} |",
        "| Repository | The check reads the files of this repository. CI runs it for every change "
        f"| {by_source['repository']} |",
        f"| Synthetic | The check uses invented data and shows only that the check works | {by_source['synthetic']} |",
        f"| Historical | The evidence comes from a real environment that no longer exists | {by_source['historical']} |",
        "", "| Conclusion | Controls |", "|---|---|",
        *(f"| {name.capitalize()} | {count} |" for name, count in status.items()), "",
    ]
    for theme, (name, _) in THEMES.items():
        lines += [f"## {name}", "",
                  "| Control | Script | What the script leaves open | Manual test | Conclusion |", "|---|---|---|---|---|"]
        for record in (r for r in records if r["control"].startswith(f"{theme}.")):
            open_part = cell(record["script"]["not_proven"])
            if script_cell(record, []) == "None":
                open_part = f"The whole control, for example {open_part[0].lower()}{open_part[1:]}"
            lines.append(f"| **{record['control']}** [{cell(record['title'])}](../{record['template']})"
                         f"<br>Applies because: {reasons_cell(reasons[record['control']])} "
                         f"| {script_cell(record, checks.get(record['control'], []))} | {open_part} "
                         f"| {manual_cell(record)} | {record['conclusion']['status'].capitalize()} |")
        lines.append("")
    lines += [
        "## Use the records", "",
        "The same records are available as [JSON](control-records.json). The exact tests and evidence IDs of the "
        "existing checks are in [`traceability.json`](../traceability.json).", "",
        "```bash",
        "# Show one record together with its recorded checks",
        "python3 tools/control_records.py --id A.8.13", "",
        "# List effective controls that need a review after a collector run",
        "python3 tools/control_records.py --check-register path/to/evidence-register.json",
        "```", "",
        "To change a record, edit `control-records.json` and run `python3 tools/control_records.py --update`. CI "
        "rejects a missing record, an empty field for what the script leaves open, a conclusion without a complete "
        "manual test, and a page that differs from the records.", "",
        "---", "Licence: content CC BY 4.0 · Author: Michael Huber", ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--update", action="store_true")
    mode.add_argument("--id", metavar="CONTROL")
    mode.add_argument("--check-register", metavar="PATH", type=Path)
    args = parser.parse_args(argv)
    try:
        now = dt.datetime.now(dt.timezone.utc)
        data = read_json(ROOT / DATA)
        errors = check(ROOT, data, now.date())
        register = read_json(ROOT / RISKS)
        if args.check or args.update:  # the page also shows the example risks, so those have to be valid too
            sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
            from tools import risk_register  # imported here, because that tool imports this one
            errors += risk_register.check(ROOT, register)
        if errors:
            raise ValueError("\n".join(errors))
        checks = recorded_checks(ROOT)
        if args.id:
            record = next((r for r in data["controls"] if r["control"] == args.id), None)
            if record is None:
                raise ValueError(f"no control {args.id!r} in {DATA}")
            reasons = applies_because(register).get(args.id, {"risks": [], "other": []})
            print(json.dumps({**record, "recorded_checks": checks.get(args.id, []),
                              "example_risks": [risk["id"] for risk in reasons["risks"]],
                              "other_reasons": reasons["other"]}, indent=2, ensure_ascii=False))
        elif args.check_register:
            findings = register_findings(ROOT, data, read_json(args.check_register), now)
            print("\n".join(findings) or "No effective control needs a review because of its live check.")
            return 1 if findings else 0
        else:
            page = render(data, checks, applies_because(register))
            if args.update:
                (ROOT / PAGE).write_text(page, encoding="utf-8")
            elif (ROOT / PAGE).read_text(encoding="utf-8") != page:
                raise ValueError(f"{PAGE} is out of date. Run: python3 tools/control_records.py --update")
            print(f"{PAGE} matches the {len(data['controls'])} control records.")
    except (OSError, KeyError, TypeError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
