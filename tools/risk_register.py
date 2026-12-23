#!/usr/bin/env python3
"""Check the example risk register, generate its page and link every Annex A control to its reasons.

    python3 tools/risk_register.py --check
    python3 tools/risk_register.py --update
    python3 tools/risk_register.py --id EX-04
    python3 tools/risk_register.py --id A.8.13

Edit portfolio/risk-register.json by hand. --update writes portfolio/risk-register.md, the column "Applies because"
in portfolio/soa.md and portfolio/controls.md. --check fails if a link between a risk and a control is broken, if a
treated risk has no control, if a risk is higher after treatment, or if a control has neither a risk nor another
valid reason. All risks are invented, so they never support a conclusion about a control.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools import control_records as cr  # noqa: E402

PAGE = "portfolio/risk-register.md"
CATALOGUE = "isms-templates/information-security-risk-scenario-catalogue.md"
SOA_HEADER = "| Control | Title | Applicable | Status | Justification |"
SOA_COLUMN = "Applies because"

DATA_KEYS = {"schema_version", "invented", "note", "organization", "assessed_on", "criteria", "walkthrough", "risks",
             "other_reasons"}
CRITERIA_KEYS = {"likelihood", "impact", "treat_from", "management", "levels"}
LEVEL_KEYS = {"name", "from", "to", "signers", "accepted_by", "review_months"}
RISK_KEYS = {"id", "title", "scenarios", "because", "event", "leading_to", "inherent", "treatment", "controls",
             "compensating_control", "residual", "owner", "accepted_by", "next_review"}
SCORE_KEYS = {"likelihood", "impact", "reason"}
TREATMENT_KEYS = {"decision", "reason"}
CONTROL_KEYS = {"control", "lowers", "how"}
COMPENSATING_KEYS = {"control", "gap", "measure", "limit", "owner", "review"}
REASON_KEYS = {"control", "type", "justification"}
DECISIONS = {"reduce": "Reduce", "avoid": "Avoid", "share": "Share", "accept": "Accept"}
FACTORS = ("likelihood", "impact")


def score(value: dict) -> int:
    return value["likelihood"] * value["impact"]


def level_of(points: int, levels: list[dict]) -> dict:
    return next(level for level in levels if level["from"] <= points <= level["to"])


def add_months(date: dt.date, months: int) -> dt.date:
    """The same day some months later, or the last day of that month if it is shorter."""
    year, month = divmod(date.year * 12 + date.month - 1 + months, 12)
    following = dt.date(year + (month == 11), (month + 1) % 12 + 1, 1)
    return dt.date(year, month + 1, min(date.day, (following - dt.timedelta(days=1)).day))


def distinct_names(value: object) -> bool:
    """Whether this is a list of tidy names. Case and extra spaces don't make a name different."""
    return (isinstance(value, list) and all(cr.filled(name) and name == " ".join(name.split()) for name in value)
            and len({name.casefold() for name in value}) == len(value))


def text_errors(name: str, value: dict, keys: tuple[str, ...]) -> list[str]:
    return [f"{name}{key} is empty" for key in keys if not cr.filled(value[key])]


def criteria_errors(criteria: object) -> list[str]:
    errors = cr.wrong_keys("criteria", criteria, CRITERIA_KEYS)
    if errors:
        return errors
    for factor in FACTORS:
        if not (isinstance(criteria[factor], list) and len(criteria[factor]) == 5 and all(map(cr.filled, criteria[factor]))):
            errors.append(f"criteria need a description for each of the 5 {factor} values")
    if not criteria["management"] or not distinct_names(criteria["management"]):
        errors.append("management must list different roles")
    levels, limit = criteria["levels"], criteria["treat_from"]
    if not isinstance(levels, list) or not levels or type(limit) is not int:
        return [*errors, "criteria need levels and a number for treat_from"]
    expected = 1
    for level in levels:
        wrong = cr.wrong_keys("a level", level, LEVEL_KEYS)
        if wrong:
            return errors + wrong
        if type(level["from"]) is not int or type(level["to"]) is not int or level["from"] != expected or level["to"] < expected:
            return [*errors, "the levels must cover the scores 1 to 25 without gaps or overlaps"]
        expected = level["to"] + 1
        errors += text_errors("a level: ", level, ("name", "accepted_by"))
        acceptable = level["signers"] in (1, 2) and all(type(level[key]) is int and level[key] > 0
                                                        for key in ("signers", "review_months"))
        if level["to"] < limit and not acceptable:
            errors.append(f"level {level['name']} needs 1 or 2 signers and review_months")
        if level["to"] >= limit and (level["from"] < limit or level["signers"] is not None or level["review_months"] is not None):
            errors.append(f"level {level['name']} must lie on one side of treat_from and can't have signers from there on")
    if expected != 26:
        errors.append("the levels must cover the scores 1 to 25 without gaps or overlaps")
    return errors


def score_errors(name: str, value: object) -> list[str]:
    errors = cr.wrong_keys(name, value, SCORE_KEYS)
    if errors:
        return errors
    errors = [f"{name} {factor} must be a number from 1 to 5" for factor in FACTORS
              if type(value[factor]) is not int or not 1 <= value[factor] <= 5]
    return errors + text_errors(f"{name} ", value, ("reason",))


def control_errors(risk: dict) -> list[str]:
    """Whether the chosen controls exist and explain exactly the change from the inherent to the residual score."""
    controls, decision = risk["controls"], risk["treatment"]["decision"]
    if not isinstance(controls, list):
        return ["controls must be a list"]
    errors: list[str] = []
    for item in controls:
        wrong = cr.wrong_keys("a control link", item, CONTROL_KEYS)
        if wrong:
            return wrong
        if item["control"] not in cr.CONTROL_IDS:
            errors.append(f"unknown control {item['control']!r}")
        if item["lowers"] not in FACTORS:
            errors.append(f"{item['control']}: lowers must be likelihood or impact")
        errors += text_errors(f"{item['control']}: ", item, ("how",))
    ids = [item["control"] for item in controls]
    if len(set(ids)) != len(ids):
        errors.append("a control is linked twice")
    if errors:
        return errors
    if decision == "accept":
        return ["an accepted risk can't list controls. Choose another decision"] if controls else []
    if not controls:
        return ["a treated risk needs at least one Annex A control"]
    lowered = {item["lowers"] for item in controls}
    for factor in FACTORS:
        falls = risk["residual"][factor] < risk["inherent"][factor]
        if falls and factor not in lowered:
            errors.append(f"the {factor} falls, but no control lowers it")
        if factor in lowered and not falls:
            errors.append(f"a control lowers the {factor}, but the {factor} stays the same")
    return errors


def compensating_errors(risk: dict, assessed: dt.date, months: int) -> list[str]:
    item = risk["compensating_control"]
    if item is None:
        return []
    errors = cr.wrong_keys("compensating_control", item, COMPENSATING_KEYS)
    if errors:
        return errors
    if item["control"] not in [link["control"] for link in risk["controls"]]:
        errors.append("compensating_control must name a control of this risk")
    errors += text_errors("compensating_control ", item, ("gap", "measure", "limit", "owner"))
    return errors + review_errors("the review of the compensating control", item["review"], assessed, months)


def review_errors(name: str, value: object, assessed: dt.date, months: int) -> list[str]:
    date = cr.past_date(value, dt.date.max)
    if date is None or not assessed < date <= add_months(assessed, months):
        return [f"{name} must be a date within {months} months after the assessment"]
    return []


def risk_errors(risk: dict, criteria: dict, assessed: dt.date, scenarios: set[str]) -> list[str]:
    errors = cr.wrong_keys("the risk", risk, RISK_KEYS)
    if errors:
        return errors
    errors = (text_errors("", risk, ("title", "because", "event", "leading_to", "owner"))
              + score_errors("inherent", risk["inherent"]) + score_errors("residual", risk["residual"])
              + cr.wrong_keys("treatment", risk["treatment"], TREATMENT_KEYS))
    if errors:
        return errors
    inherent, residual, decision = risk["inherent"], risk["residual"], risk["treatment"]["decision"]
    if not (isinstance(risk["scenarios"], list) and risk["scenarios"] and all(s in scenarios for s in risk["scenarios"])):
        errors.append(f"scenarios must be a list of IDs from {CATALOGUE}")
    elif len(set(risk["scenarios"])) != len(risk["scenarios"]):
        errors.append("a scenario is listed twice")
    if not isinstance(decision, str) or decision not in DECISIONS:
        return [*errors, f"unknown decision {decision!r}, use one of: {', '.join(DECISIONS)}"]
    errors += text_errors("treatment ", risk["treatment"], ("reason",))
    if any(residual[factor] > inherent[factor] for factor in FACTORS):
        return [*errors, "the residual likelihood, impact or score is higher than the inherent one"]
    if decision == "accept":
        if score(inherent) >= criteria["treat_from"]:
            errors.append(f"a score of {score(inherent)} must be treated. Acceptance ends below {criteria['treat_from']}")
        if score(residual) != score(inherent):
            errors.append("an accepted risk keeps its score")
    elif score(residual) == score(inherent):
        errors.append("a treated risk must end with a lower score")
    errors += control_errors(risk)
    if errors:
        return errors
    if score(residual) >= criteria["treat_from"]:
        return [f"the residual score {score(residual)} can't be accepted. Add treatment"]
    level = level_of(score(residual), criteria["levels"])
    signers = risk["accepted_by"]
    valid = distinct_names(signers) and len(signers) == level["signers"] and risk["owner"] in signers
    if not valid:
        errors.append(f"accepted_by must list {level['signers']} different roles for the level {level['name']}, "
                      "including the risk owner")
    elif len(signers) == 2 and not any(role in criteria["management"] for role in signers if role != risk["owner"]):
        errors.append(f"accepted_by needs the risk owner and one of: {', '.join(criteria['management'])}")
    return (errors + review_errors("next_review", risk["next_review"], assessed, level["review_months"])
            + compensating_errors(risk, assessed, level["review_months"]))


def reason_errors(reasons: object) -> list[str]:
    if not isinstance(reasons, list):
        return ["other_reasons must be a list"]
    errors: list[str] = []
    seen = set()
    for item in reasons:
        wrong = cr.wrong_keys("an entry in other_reasons", item, REASON_KEYS)
        if wrong:
            return wrong
        key = (str(item["control"]), str(item["type"]))
        if item["control"] not in cr.CONTROL_IDS:
            errors.append(f"other_reasons: unknown control {item['control']!r}")
        if item["type"] not in tuple(cr.REASON_TYPES):
            errors.append(f"{item['control']}: unknown reason {item['type']!r}, use one of: {', '.join(cr.REASON_TYPES)}")
        if key in seen:
            errors.append(f"{item['control']}: the reason {item['type']} is listed twice")
        seen.add(key)
        errors += text_errors(f"{item['control']}: ", item, ("justification",))
    return errors


def check(root: Path, data: object) -> list[str]:
    errors = cr.wrong_keys("the risk register", data, DATA_KEYS)
    if errors:
        return errors
    if type(data["schema_version"]) is not int or data["schema_version"] != 1:
        errors.append("schema_version must be 1")
    if data["invented"] is not True:
        errors.append("invented must be true. This repository holds no real risks")
    errors += text_errors("", data, ("note", "organization")) + criteria_errors(data["criteria"])
    assessed = cr.past_date(data["assessed_on"], dt.date.max)
    if assessed is None:
        errors.append("assessed_on must be a valid date")
    risks = data["risks"]
    if not isinstance(risks, list) or not all(isinstance(risk, dict) for risk in risks):
        errors.append("risks must be a list of objects")
    if errors:
        return errors
    ids = [risk.get("id") for risk in risks]
    if not ids or ids != [f"EX-{number:02}" for number in range(1, len(ids) + 1)]:
        return ["the risk IDs must run from EX-01 upwards without gaps"]
    scenarios = set(re.findall(r"^\| (RS-\d+) \|", (root / CATALOGUE).read_text(encoding="utf-8"), re.M))
    for risk in risks:
        errors += [f"{risk['id']}: {error}" for error in risk_errors(risk, data["criteria"], assessed, scenarios)]
    errors += reason_errors(data["other_reasons"])
    if errors:
        return errors
    linked = cr.applies_because(data)
    errors += [f"{control}: no risk and no other reason. State why the control applies"
               for control in cr.CONTROL_IDS if control not in linked]
    walk = data["walkthrough"]
    errors += cr.wrong_keys("walkthrough", walk, {"risk", "control"})
    if not errors and walk["risk"] not in [r["id"] for r in linked.get(str(walk["control"]), {}).get("risks", [])]:
        errors.append("walkthrough must name a risk and one of its controls")
    return errors


def points(value: dict, levels: list[dict]) -> str:
    return f"{value['likelihood']} × {value['impact']} = **{score(value)}** ({level_of(score(value), levels)['name']})"


def statement(risk: dict) -> str:
    return f"Because {risk['because']}, {risk['event']}, leading to {risk['leading_to']}."


def control_link(control: str) -> str:
    name = cr.THEMES[control.rsplit(".", 1)[0]][0]
    return f"[{control}](controls.md#{cr.slug(name)})"


def risk_section(risk: dict, levels: list[dict], titles: dict[str, str]) -> list[str]:
    decision = DECISIONS[risk["treatment"]["decision"]]
    lines = [f"### {risk['id']}: {risk['title']}", "", statement(risk), "",
             f"- **Before treatment:** {points(risk['inherent'], levels)}. {risk['inherent']['reason']}",
             f"- **Decision: {decision.lower()}.** {risk['treatment']['reason']}",
             f"- **After treatment:** {points(risk['residual'], levels)}. {risk['residual']['reason']}",
             f"- **Risk owner:** {risk['owner']}. **Accepted by:** {' and '.join(risk['accepted_by'])}. "
             f"**Next review:** {risk['next_review']}",
             "- **Scenario in the [catalogue](../" + CATALOGUE + "):** " + ", ".join(risk["scenarios"]), ""]
    if risk["controls"]:
        lines += ["| Chosen control | Lowers | How |", "|---|---|---|",
                  *(f"| {control_link(item['control'])} {cr.cell(titles[item['control']])} | {item['lowers'].capitalize()} "
                    f"| {cr.cell(item['how'])} |" for item in risk["controls"]), ""]
    else:
        lines += ["No control is chosen for this risk.", ""]
    extra = risk["compensating_control"]
    if extra:
        lines += [f"**Compensating control for {extra['control']}**", "",
                  f"- **What is missing:** {extra['gap']}", f"- **What replaces it:** {extra['measure']}",
                  f"- **What stays open:** {extra['limit']}",
                  f"- **Owner:** {extra['owner']}. **Next review:** {extra['review']}", ""]
    return lines


def walkthrough(data: dict, record: dict, titles: dict[str, str]) -> list[str]:
    risk = next(r for r in data["risks"] if r["id"] == data["walkthrough"]["risk"])
    link = next(item for item in risk["controls"] if item["control"] == record["control"])
    criteria, control = data["criteria"], record["control"]
    levels, script = criteria["levels"], record["script"]
    first, last = score(risk["inherent"]), score(risk["residual"])
    if first < criteria["treat_from"]:
        compared = f"{first} is below that limit, but the company treats the risk anyway"
    else:
        compared = f"{first} {'is above' if first > criteria['treat_from'] else 'reaches'} that limit"
    checks = (f"A script checks a part of the control: {script['checks_now'][0].lower()}{script['checks_now'][1:]}."
              if script["checks_now"] else "No script checks this control today.")
    return [
        f"1. **Risk:** {statement(risk)}",
        f"2. **Score before treatment:** {points(risk['inherent'], levels)}. {risk['inherent']['reason']}",
        f"3. **Compared with the criteria:** a score of {criteria['treat_from']} or more must be treated. "
        f"{compared}.",
        f"4. **Decision:** {risk['treatment']['decision']}. {risk['treatment']['reason']}",
        f"5. **Controls:** {len(risk['controls'])} controls are chosen. One of them is {control}, "
        f"{titles[control]}. {link['how']}",
        f"6. **Score after treatment:** {points(risk['residual'], levels)}. {risk['residual']['reason']} "
        f"{last} is below {criteria['treat_from']}, so {' and '.join(f'the {role}' for role in risk['accepted_by'])} can accept what is left.",
        f"7. **Statement of Applicability:** the row of {control} in the [Statement of Applicability](soa.md) names "
        f"{risk['id']} as a reason why the control applies.",
        f"8. **Check of the control:** {checks} The [record of {control}]({control_link(control).split('](')[1]} also says "
        f"what the script leaves open: {script['not_proven'][0].lower()}{script['not_proven'][1:]}.",
        f"9. **And back:** the same record links to {risk['id']}. If the check fails, the reader sees which risk "
        "grows.", ""]


def render(data: dict, records: dict[str, dict]) -> str:
    criteria, risks = data["criteria"], data["risks"]
    levels = criteria["levels"]
    titles = {control: record["title"] for control, record in records.items()}
    linked = cr.applies_because(data)
    by_risk = sum(bool(item["risks"]) for item in linked.values())
    lines = [
        "<!-- Generated by tools/risk_register.py. Edit risk-register.json, not this page. -->",
        "# Example risk register", "",
        "This page shows how risks lead to controls: which risks were chosen, what was decided for each one and which "
        "ISO/IEC 27001:2022 Annex A controls were chosen for that reason.", "",
        "> **Everything here is invented:** the company, the risks, the scores and the decisions. The page shows the "
        "method. It supports no conclusion about a control.", "",
        f"**The company:** {data['organization']}", "",
        "## When a risk must be treated", "",
        "Likelihood and impact each get a value from 1 to 5. The score is likelihood × impact.", "",
        "| Value | Likelihood | Impact |", "|---|---|---|",
        *(f"| {n} | {cr.cell(a)} | {cr.cell(b)} |" for n, (a, b) in
          enumerate(zip(criteria["likelihood"], criteria["impact"], strict=True), 1)), "",
        "| Score | Level | Who can accept it | Review |", "|---|---|---|---|",
        *(f"| {level['from']} to {level['to']} | {level['name']} | {level['accepted_by']} | "
          + (f"Within {level['review_months']} months |" if level["review_months"] else "None |") for level in levels), "",
        f"**The limit is {criteria['treat_from']}.** From this score on, a risk must be treated. Below it, the company "
        "may accept the risk if it writes down why. "
        f"The members of the management are the {', '.join(criteria['management'][:-1])} and {criteria['management'][-1]}. The score before treatment assumes that no control works. The score "
        "after treatment is what the company expects once the chosen controls work.", "",
        "A treated risk is reduced, avoided or shared:", "",
        "- **Reduce:** controls make the event less likely or less harmful.",
        "- **Avoid:** the company stops the activity that causes the risk.",
        "- **Share:** somebody else carries a part of the damage, for example an insurer.", "",
        "The scales and roles follow the templates [Risk Assessment Criteria](../isms-templates/risk-assessment-criteria.md) "
        "and [Risk Acceptance Criteria](../isms-templates/risk-acceptance-criteria.md). This company is stricter than the "
        "template: it accepts no high risk.", "",
        "## The risks at a glance", "",
        f"Assessed on {data['assessed_on']}.", "",
        "| Risk | Before | Decision | Chosen controls | After |", "|---|---|---|---|---|",
    ]
    for risk in risks:
        anchor = cr.risk_anchor(risk)
        chosen = ", ".join(item["control"] for item in risk["controls"]) or "None"
        lines.append(f"| [{risk['id']}](#{anchor}) {cr.cell(risk['title'])} | {score(risk['inherent'])} "
                     f"| {DECISIONS[risk['treatment']['decision']]} | {chosen} | {score(risk['residual'])} |")
    walk = data["walkthrough"]
    lines += ["", "## Follow one risk from start to end", "",
              *walkthrough(data, records[walk["control"]], titles),
              "## From a control back to its risks", "",
              f"The [Statement of Applicability](soa.md) lists all {len(linked)} controls and says why each one applies. "
              f"{by_risk} controls treat at least one risk on this page. The other {len(linked) - by_risk} apply for one of "
              "these reasons:", "",
              *(f"- **{label}:** {meaning}" for label, meaning in cr.REASON_TYPES.values()), "",
              "A control can have a risk and one of these reasons at the same time. The "
              "[process page](controls.md) shows the same links next to the check and the manual test of each control.", "",
              "## Every risk in detail", ""]
    for risk in risks:
        lines += risk_section(risk, levels, titles)
    lines += [
        "## Use the data", "",
        "The same register is available as [JSON](risk-register.json).", "",
        "```bash", "# Show one risk, or everything that explains why a control applies",
        f"python3 tools/risk_register.py --id {walk['risk']}", f"python3 tools/risk_register.py --id {walk['control']}",
        "```", "",
        "To change a risk, edit `risk-register.json` and run `python3 tools/risk_register.py --update`. CI rejects a "
        "broken link, a treated risk without a control, a score that is higher after treatment, an accepted risk above "
        "the limit, and a control without a reason.", "",
        "---", "Licence: content CC BY 4.0 · Author: Michael Huber", ""]
    return "\n".join(lines)


def soa_page(text: str, data: dict) -> str:
    """The Statement of Applicability with a fresh last column. Everything else stays as it is.

    Raises ValueError unless every control has exactly one row with the expected columns."""
    linked, lines, updated = cr.applies_because(data), [], []
    columns = 0  # columns of the current table, 0 outside of one
    delimiter_next = False
    for number, line in enumerate(text.splitlines(), 1):
        if delimiter_next:
            if line != "|---" * columns + "|":
                raise ValueError(f"{cr.SOA}:{number}: the line below the table header must have {columns} columns of |---")
            line, delimiter_next = "|---" * 6 + "|", False
        elif line in (SOA_HEADER, f"{SOA_HEADER} {SOA_COLUMN} |"):
            columns, delimiter_next = (5 if line == SOA_HEADER else 6), True
            line = f"{SOA_HEADER} {SOA_COLUMN} |"
        elif not line.strip():
            columns = 0
        elif columns:
            if not re.fullmatch(r"\| A\.\d+\.\d+ \|.*(?<!\\)\|", line):
                raise ValueError(f"{cr.SOA}:{number}: not a complete control row: {line[:60]!r}")
            cells = re.split(r"(?<!\\)\|", line)[1:-1]
            control = cells[0].strip()
            if len(cells) != columns:
                raise ValueError(f"{cr.SOA}:{number}: the row of {control} has {len(cells)} columns, expected {columns}")
            if control not in linked:
                raise ValueError(f"{cr.SOA}:{number}: unknown control {control!r}")
            updated.append(control)
            line = "|" + "|".join(cells[:5]) + f"| {cr.reasons_cell(linked[control], explain=True)} |"
        lines.append(line)
    if set(updated) != set(cr.CONTROL_IDS) or len(updated) != len(cr.CONTROL_IDS):
        missing = [control for control in cr.CONTROL_IDS if control not in updated]
        twice = sorted({control for control in updated if updated.count(control) > 1})
        raise ValueError(f"{cr.SOA} needs one row for each control below the header {SOA_HEADER!r}. "
                         f"Missing: {missing or 'none'}. Listed twice: {twice or 'none'}")
    return "\n".join(lines) + "\n"


def lookup(data: dict, wanted: str) -> dict:
    risk = next((r for r in data["risks"] if r["id"] == wanted), None)
    if risk:
        return {**risk, "invented": True}
    if wanted not in cr.CONTROL_IDS:
        raise ValueError(f"no risk or control {wanted!r}")
    found = cr.applies_because(data)[wanted]
    return {"control": wanted, "invented": True,
            "risks": [{"id": r["id"], "title": r["title"],
                       **next(item for item in r["controls"] if item["control"] == wanted)} for r in found["risks"]],
            "other_reasons": found["other"]}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--update", action="store_true")
    mode.add_argument("--id", metavar="RISK_OR_CONTROL")
    args = parser.parse_args(argv)
    try:
        data, controls = cr.read_json(ROOT / cr.RISKS), cr.read_json(ROOT / cr.DATA)
        errors = check(ROOT, data)
        if not args.id:  # the pages also show the control records, so those have to be valid too
            errors += cr.check(ROOT, controls, dt.datetime.now(dt.timezone.utc).date())
        if errors:
            raise ValueError("\n".join(errors))
        if args.id:
            print(json.dumps(lookup(data, args.id), indent=2, ensure_ascii=False))
            return 0
        pages = {PAGE: render(data, {record["control"]: record for record in controls["controls"]}),
                 cr.SOA: soa_page((ROOT / cr.SOA).read_text(encoding="utf-8"), data),
                 cr.PAGE: cr.render(controls, cr.recorded_checks(ROOT), cr.applies_because(data))}
        for path, page in pages.items():
            if args.update:
                (ROOT / path).write_text(page, encoding="utf-8")
            elif (ROOT / path).read_text(encoding="utf-8") != page:
                raise ValueError(f"{path} is out of date. Run: python3 tools/risk_register.py --update")
        print(f"{', '.join(pages)} match the {len(data['risks'])} example risks.")
    except (OSError, KeyError, TypeError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
