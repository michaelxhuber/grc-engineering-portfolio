#!/usr/bin/env python3
"""Compare exported lists, such as people and accounts, with the rules in rules.json.

    python3 check_exports.py fixtures/example --as-of 2026-12-01
    python3 check_exports.py path/to/exports --json
    python3 check_exports.py path/to/exports --rule leaver-devices --rule leaver-badges

The folder holds CSV files and a manifest.json that says when each list was exported and how many rows it has.
A list that is missing, empty, cut off, old or unreadable is an error and never a pass. The output names IDs of
people, accounts, devices and badges, so treat a report on real data as confidential.

Exit code: 0 if every rule passed or has only accepted findings, 1 if a rule has findings, 2 if a rule couldn't be tested.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import platform
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TIME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}Z")
ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
# IDs and role names end up in a report. This leaves out line breaks and characters with a meaning in Markdown.
SAFE_TEXT = re.compile(r"[\w.@:/+-](?:[\w.@:/+ -]{0,98}[\w.@:/+-])?")
# A line with a total under the table would count as an entry.
TOTAL = re.compile(r"(?:grand )?(?:total|sum|count|summe|gesamt|anzahl)\s*[:=]?\s*[0-9., ]*", re.I)
CONTROL_ID = re.compile(r"A\.[5-8]\.[1-9][0-9]?")
PROBLEM_MIN_LETTERS = 5  # shortest part of a finding's text that an exception can name
EXCEPTION_KEYS = {"evidence_id", "entry", "problem", "reason", "approved_by", "until"}
EXCEPTION_MAX_DAYS = 365
PLACEHOLDERS = {"tbd", "todo", "tba", "na", "none", "x", "xx", "xxx", "unknown", "test", ""}
SHOWN_IN_ERRORS = 5
SHOWN_ON_PAGE = 50  # findings of one rule. The JSON report has all of them
LIST_KEYS = {"file", "exported_on", "rows"}
LIST_DETAILS = {"from", "source", "exported_by"}
DATA_KINDS = ("synthetic", "real")

RULES_KEYS = {"schema_version", "max_export_age_days", "rules"}
COMMON_KEYS = {"id", "controls", "title", "type", "list", "not_proven"}
TYPE_KEYS = {"closed_after_leaving": {"key", "open", "closed", "closed_on", "grace_days", "late_within_days"},
             "no_activity_after_leaving": {"key", "date"},
             "forbidden_pairs": {"catalogue", "conflicts"},
             "row_values": {"key", "only", "known", "require", "population"},
             "same_entries": {"key", "only", "known", "other", "other_key", "missing", "extra"},
             "done_in_time": {"key", "only", "known", "start", "end", "limit_by", "limit_hours"},
             "within_retention": {"key", "only", "known", "date", "limit_by", "limits", "limit_days"},
             "no_shared_values": {"key", "columns", "other"},
             "one_group_only": {"key", "group", "known"}}
COUNTS_PEOPLE = {"closed_after_leaving", "no_activity_after_leaving", "forbidden_pairs"}
# What a rule of type row_values can ask of a column, with the lowest and highest number it accepts.
TESTS = {"is": None, "in_list": None, "not_past": None, "within_days": (1, 3660), "at_least": (1, 10**9), "at_most": (0, 10**9)}


class CannotTest(ValueError):
    """The rule has no reliable answer. This never counts as a pass."""


def exact_keys(name: str, value: object, keys: set[str]) -> dict:
    if not isinstance(value, dict):
        raise CannotTest(f"{name} must be an object")
    if wrong := sorted(set(value) ^ keys):
        raise CannotTest(f"{name} must have exactly these fields: {', '.join(sorted(keys))} (unknown or missing: {', '.join(map(repr, wrong))[:200]})")
    return value


def text(name: str, value: object) -> str:
    if not isinstance(value, str) or not value.strip():
        raise CannotTest(f"{name} must be text")
    return value


def number(name: str, value: object, low: int, high: int) -> int:
    if type(value) is not int or not low <= value <= high:
        raise CannotTest(f"{name} must be a whole number from {low} to {high}")
    return value


def date(name: str, value: object) -> dt.date:
    if isinstance(value, str) and ISO_DATE.fullmatch(value):
        try:
            return dt.date.fromisoformat(value)
        except ValueError:
            pass
    raise CannotTest(f"{name} must be a date such as 2026-12-01" + (f", not {shown(value)}" if isinstance(value, str) else ""))


def time(name: str, value: str) -> dt.datetime:
    if TIME.fullmatch(value):
        try:
            return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            pass
    raise CannotTest(f"{name} must be a UTC time such as 2026-12-01T08:30Z, not {shown(value)}")


def shown(value: str) -> str:
    """A value from a list for a message. Unusual characters could break the report, so they stay out."""
    return repr(value) if SAFE_TEXT.fullmatch(value) else "an empty cell" if not value.strip() else "a value with unusual characters"


def columns_of(header: list[str]) -> str:
    """Without column names, the first line is an entry, which can hold personal data."""
    if not header or any(char.isdigit() or char == "@" for cell in header for char in cell):
        return "Line 1 doesn't look like column names"
    return f"The file has in line 1: {', '.join(map(shown, header))}"


def unknown_value(name: str, item: str, column: str, value: str, known: list[str]) -> CannotTest:
    return CannotTest(f"{name}: {item} has an unknown value in {column}: {shown(value)}. Accepted: {', '.join(known)}")


def read_json(path: Path) -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as error:
        raise CannotTest(f"can't read {path.name}: {error.msg} in line {error.lineno}, column {error.colno}") from error
    except (OSError, ValueError) as error:
        raise CannotTest(f"can't read {path.name}: {type(error).__name__}") from error


def check_filter(name: str, only: object, known: object) -> None:
    """`known` names every value that a column can have. Without it, a misspelled status would drop out unnoticed."""
    for label, value in (("only", only), ("known", known)):
        if not isinstance(value, dict) or not all(
                isinstance(items, list) and items and all(isinstance(item, str) for item in items) for items in value.values()):
            raise CannotTest(f"{name}: {label} must name columns, each with a list of values")
    for column, values in only.items():
        if not set(values) < set(known.get(column, ())):
            raise CannotTest(f"{name}: known must have the values of {column} in only, and at least one more")


def check_row_rule(name: str, rule: dict) -> None:
    kind = rule["type"]
    check_filter(name, rule.get("only", {}), rule.get("known", {}))
    if kind == "within_retention":
        for key in ("date", "limit_by", "limits", "limit_days"):
            text(f"{name}: {key}", rule[key])
    elif kind == "no_shared_values":
        text(f"{name}: other", rule["other"])
        if not isinstance(rule["columns"], list) or not rule["columns"]:
            raise CannotTest(f"{name}: columns must be a list")
        for column in rule["columns"]:
            text(f"{name}: columns", column)
    elif kind == "one_group_only":
        if len(rule["known"].get(text(f"{name}: group", rule["group"]), ())) < 2:
            raise CannotTest(f"{name}: known must have at least two values of {rule['group']}")
    elif kind == "same_entries":
        for key in ("other", "other_key", "missing", "extra"):
            text(f"{name}: {key}", rule[key])
    elif kind == "done_in_time":
        for key in ("start", "end", "limit_by"):
            text(f"{name}: {key}", rule[key])
        limits = rule["limit_hours"]
        if not isinstance(limits, dict) or not limits or set(limits) != set(rule["known"].get(rule["limit_by"], ())):
            raise CannotTest(f"{name}: limit_hours needs one limit for each known value of {rule['limit_by']}")
        for value, hours in limits.items():
            number(f"{name}: limit_hours for {value}", hours, 1, 24 * 366)
    else:
        if not isinstance(rule["require"], list) or not rule["require"]:
            raise CannotTest(f"{name}: require must be a list")
        for item in rule["require"]:
            test = next((key for key in TESTS if key in item), "") if isinstance(item, dict) else ""
            exact_keys(f"{name}: each entry of require", item, {"column", "problem", test})
            text(f"{name}: column", item["column"])
            text(f"{name}: problem", item["problem"])
            if TESTS[test]:
                number(f"{name}: {test}", item[test], *TESTS[test])
            elif test == "is":
                check_filter(name, {item["column"]: item["is"]}, rule["known"])
            elif test == "in_list":
                target = exact_keys(f"{name}: in_list", item["in_list"], {"list", "column"})
                text(f"{name}: in_list", target["list"])
                text(f"{name}: in_list", target["column"])
            elif item["not_past"] is not True:
                raise CannotTest(f"{name}: not_past must be true")
        if rule["population"] is not None:
            source = exact_keys(f"{name}: population", rule["population"], {"list", "key", "only", "known", "until", "report_extra"})
            for key in ("list", "key", "until") if source["until"] is not None else ("list", "key"):
                text(f"{name}: population", source[key])
            if not isinstance(source["report_extra"], bool):
                raise CannotTest(f"{name}: report_extra must be true or false")
            check_filter(f"{name}: population", source["only"], source["known"])


def load_rules(path: Path) -> dict:
    data = exact_keys(path.name, read_json(path), RULES_KEYS)
    if data["schema_version"] != 1:
        raise CannotTest(f"{path.name} has an unknown schema_version")
    number("max_export_age_days", data["max_export_age_days"], 1, 31)
    if not isinstance(data["rules"], list) or not data["rules"]:
        raise CannotTest(f"{path.name} has no rules")
    seen = set()
    for rule in data["rules"]:
        kind = rule.get("type") if isinstance(rule, dict) else None
        if not isinstance(kind, str) or kind not in TYPE_KEYS:
            raise CannotTest(f"unknown rule type {kind!r}")
        name = f"rule {rule.get('id')!r}"
        exact_keys(name, rule, COMMON_KEYS | TYPE_KEYS[kind])
        for key in ("id", "title", "list", "not_proven", *(TYPE_KEYS[kind] & {"key", "closed_on", "date", "catalogue",
                                                                              "conflicts"})):
            text(f"{name}: {key}", rule[key])
        if rule["id"] in seen:
            raise CannotTest(f"{name} exists twice")
        seen.add(rule["id"])
        controls = rule["controls"]
        if not (isinstance(controls, list) and controls and len(set(map(str, controls))) == len(controls)
                and all(isinstance(item, str) and CONTROL_ID.fullmatch(item) for item in controls)):
            raise CannotTest(f"{name}: controls must be a list of Annex A IDs")
        if kind == "closed_after_leaving":
            number(f"{name}: grace_days", rule["grace_days"], 0, 90)
            number(f"{name}: late_within_days", rule["late_within_days"], 1, 3660)
            if text(f"{name}: open", rule["open"]) == text(f"{name}: closed", rule["closed"]):
                raise CannotTest(f"{name}: open and closed must differ")
        elif kind not in COUNTS_PEOPLE:
            check_row_rule(name, rule)
    return data


class Exports:
    """Reads the lists of one folder and refuses every list that it can't trust."""

    def __init__(self, folder: Path, as_of: dt.date, max_age_days: int):
        self.folder, self.as_of, self.max_age_days = folder, as_of, max_age_days
        if not (folder / "manifest.json").is_file():
            raise CannotTest(f"{folder.name or folder} must be a folder with a manifest.json and the CSV files. See README.md")
        manifest = exact_keys("manifest.json", read_json(folder / "manifest.json"), {"schema_version", "data", "lists"})
        if manifest["schema_version"] != 1:
            raise CannotTest("manifest.json has an unknown schema_version")
        if manifest["data"] not in DATA_KINDS:
            raise CannotTest(f"manifest.json: data must be one of: {', '.join(DATA_KINDS)}")
        if not isinstance(manifest["lists"], dict):
            raise CannotTest("manifest.json: lists must be an object")
        self.data, self.lists = manifest["data"], manifest["lists"]
        self.without_last_day: int | None = None
        self.used: dict[str, dict] = {}  # what the report says about each list that a rule read

    def exported_on(self, name: str) -> dt.date:
        """The day of the export. A list from the future or an old one is refused."""
        if name not in self.lists:
            raise CannotTest(f"manifest.json has no list {name!r}")
        entry = self.lists[name]
        if not isinstance(entry, dict) or set(entry) - LIST_DETAILS != LIST_KEYS:
            raise CannotTest(f"{name}: the manifest entry needs file, exported_on and rows. It can also have from, source and exported_by")
        day = date(f"{name}: exported_on", entry["exported_on"])
        if day > self.as_of:
            raise CannotTest(f"{name}: the export date is in the future")
        if (self.as_of - day).days > self.max_age_days:
            raise CannotTest(f"{name}: the export is older than {self.max_age_days} days")
        return day

    def starts_on(self, name: str) -> dt.date:
        """The first day that a log covers. Without it, a log without entries for a period would look clean."""
        end = self.exported_on(name)
        start = date(f"{name}: from", self.lists[name].get("from"))
        if start > end:
            raise CannotTest(f"{name}: the log starts after its export date")
        return start

    def rows(self, name: str, columns: tuple[str, ...]) -> list[dict[str, str]]:
        """All rows with these columns. Other columns are ignored and never reported."""
        self.exported_on(name)
        entry = self.lists[name]
        file = text(f"{name}: file", entry["file"])
        if Path(file).name != file or "\\" in file:
            raise CannotTest(f"{name}: file must be a file name in the same folder")
        expected = number(f"{name}: rows", entry["rows"], 1, 10_000_000)
        try:
            data = (self.folder / file).read_bytes()
            content = data.decode("utf-8-sig")
            first = content.split("\n", 1)[0]
            # Excel uses a semicolon in countries with a decimal comma.
            reader = csv.reader(io.StringIO(content, newline=""), strict=True, delimiter=";" if ";" in first and "," not in first else ",")
            header = next(reader, [])
            # Excel can add rows of empty cells. In a list with one column, such a row could be a lost entry.
            found = [(reader.line_num, row) for row in reader if row and (len(header) == 1 or any(cell.strip() for cell in row))]
        except UnicodeDecodeError as error:
            raise CannotTest(f"{name}: can't read {file}, because it isn't UTF-8. In Excel, save it as 'CSV UTF-8'") from error
        except (OSError, csv.Error) as error:
            raise CannotTest(f"{name}: can't read {file}: {type(error).__name__}") from error
        if not content.strip():
            raise CannotTest(f"{name}: {file} is empty")
        missing = [column for column in columns if header.count(column) != 1]
        if missing:
            raise CannotTest(f"{name}: these columns must exist exactly once: {', '.join(missing)}. {columns_of(header)}")
        for number_of_line, row in found:
            if TOTAL.fullmatch(" ".join(row).strip(" ,;")):
                raise CannotTest(f"{name}: line {number_of_line} looks like a total and not like an entry. Remove it from the list")
            if len(row) != len(header):
                raise CannotTest(f"{name}: line {number_of_line} has {len(row)} cells, but the header has {len(header)}")
        if len(found) != expected:
            raise CannotTest(f"{name}: {len(found)} rows, but the manifest says {expected}. The list may be cut off")
        self.used[name] = {"list": name, "file": file, "exported_on": entry["exported_on"], "rows": len(found), "sha256": hashlib.sha256(data).hexdigest(),
                           **{key: text(f"{name}: {key}", entry[key]) if key in entry else None for key in ("source", "exported_by")}}
        places = [header.index(column) for column in columns]
        return [dict(zip(columns, (row[place] for place in places), strict=True)) for _, row in found]


def identifier(name: str, value: str) -> str:
    """An ID or role as written. Outer spaces are refused, because they would silently break a comparison."""
    if not SAFE_TEXT.fullmatch(value):
        raise CannotTest(f"{name} is empty, too long, or has outer spaces or unusual characters")
    return value


def unique(name: str, values: list[str]) -> list[str]:
    counts = Counter(value.casefold() for value in values)
    if len(counts) != len(values):
        double = sorted({value for value in values if counts[value.casefold()] > 1})
        raise CannotTest(f"{name}: these entries exist twice, or differ only in upper and lower case: {', '.join(map(shown, double[:SHOWN_IN_ERRORS]))}"
                         + (f" and {len(double) - SHOWN_IN_ERRORS} more" if len(double) > SHOWN_IN_ERRORS else ""))
    return values


class People(dict[str, dt.date | None]):
    """The last working day of each person, or None. Mail addresses and IDs match in upper and lower case."""

    def __init__(self, rows: dict[str, dt.date | None]):
        super().__init__(rows)
        self.spelling = {person.casefold(): person for person in rows}

    def known_as(self, value: str) -> str:
        """The spelling of the people list, or the value itself for an unknown person."""
        return self.spelling.get(value.casefold(), value)


def last_days(exports: Exports, name: str) -> People:
    """The last working day of each person, or None. A people list older than the other list would miss new leavers."""
    if exports.exported_on("people") < exports.exported_on(name):
        raise CannotTest(f"people: the export is older than the list {name!r}")
    rows = exports.rows("people", ("person_id", "last_day"))
    ids = unique("people", [identifier("people: person_id", row["person_id"]) for row in rows])
    exports.without_last_day = sum(not row["last_day"] for row in rows)
    return People({person: date(f"people: last_day of {person}", row["last_day"]) if row["last_day"] else None
                   for person, row in zip(ids, rows, strict=True)})


def person_of(name: str, row: dict[str, str], people: People) -> str | None:
    return people.known_as(identifier(f"{name}: person_id", row["person_id"])) if row["person_id"] else None


def closed_after_leaving(rule: dict, exports: Exports) -> tuple[int, list[tuple[str, str]]]:
    """Accounts, devices or badges of leavers must be closed in time. An open one needs a known person."""
    name = rule["list"]
    people = last_days(exports, name)
    today, grace = exports.exported_on(name), dt.timedelta(days=rule["grace_days"])
    rows = exports.rows(name, (rule["key"], "person_id", "status", rule["closed_on"]))
    unique(name, [identifier(f"{name}: {rule['key']}", row[rule["key"]]) for row in rows])
    findings = []
    for row in rows:
        item, person, closed_on = row[rule["key"]], person_of(name, row, people), row[rule["closed_on"]]
        if row["status"] not in (rule["open"], rule["closed"]):
            raise unknown_value(name, item, "status", row["status"], [rule["open"], rule["closed"]])
        is_open = row["status"] == rule["open"]
        if is_open == bool(closed_on):
            raise CannotTest(f"{name}: {item} needs {rule['closed_on']} if it is {rule['closed']}, and only then")
        closed = None if is_open else date(f"{name}: {rule['closed_on']} of {item}", closed_on)
        if closed and closed > today:
            raise CannotTest(f"{name}: {item} has a date after the export")
        if person not in people:
            if is_open:
                findings.append((item, f"{rule['open']}, but its person isn't in the people list"))
            continue
        left = people[person]
        if left is None:
            continue
        if is_open and today - left > grace:
            findings.append((item, f"still {rule['open']} {(today - left).days} days after the last day of {person}"))
        elif closed and closed - left > grace and (today - closed).days <= rule["late_within_days"]:
            findings.append((item, f"{rule['closed']} {(closed - left).days} days after the last day of {person}"))
    return sum(left is not None and today - left > grace for left in people.values()), findings


def no_activity_after_leaving(rule: dict, exports: Exports) -> tuple[int, list[tuple[str, str]]]:
    """A log must have no entry of a leaver after the last day, and no entry of an unknown person."""
    name = rule["list"]
    people = last_days(exports, name)
    start, end = exports.starts_on(name), exports.exported_on(name)
    counts: dict[tuple[str, str], int] = {}
    for row in exports.rows(name, (rule["key"], "person_id", rule["date"])):
        item, person = identifier(f"{name}: {rule['key']}", row[rule["key"]]), person_of(name, row, people)
        day = date(f"{name}: {rule['date']} of {item}", row[rule["date"]])
        if not start <= day <= end:
            raise CannotTest(f"{name}: an entry is outside the period of the log")
        left = people.get(person)
        if person not in people:
            reason = "used by somebody who isn't in the people list"
        elif left is not None and day > left:
            reason = f"used after the last day of {person}"
        else:
            continue
        counts[item, reason] = counts.get((item, reason), 0) + 1
    findings = [(item, f"{reason} ({count} {'entry' if count == 1 else 'entries'})")
                for (item, reason), count in counts.items()]
    return sum(left is not None and left < end for left in people.values()), findings


def forbidden_pairs(rule: dict, exports: Exports) -> tuple[int, list[tuple[str, str]]]:
    """No person may hold two roles that exclude each other. Every role must be in the catalogue."""
    name = rule["list"]
    people = last_days(exports, name)
    catalogue = set(unique(rule["catalogue"], [identifier(f"{rule['catalogue']}: role", row["role"])
                                               for row in exports.rows(rule["catalogue"], ("role",))]))
    pairs = {tuple(sorted((row["role_a"], row["role_b"])))
             for row in exports.rows(rule["conflicts"], ("role_a", "role_b"))}
    if any(first == second for first, second in pairs):
        raise CannotTest(f"{rule['conflicts']}: a role can't exclude itself")
    held: dict[str, set[str]] = {}
    findings = []
    for row in exports.rows(name, ("person_id", "role")):
        person = people.known_as(identifier(f"{name}: person_id", row["person_id"]))
        held.setdefault(person, set()).add(row["role"])
    # A misspelled role would never match, so the pair would silently protect nothing.
    if not {role for pair in pairs for role in pair} <= catalogue:
        raise CannotTest(f"{rule['conflicts']}: a role isn't in the catalogue. Check the spelling")
    if not set().union(*held.values()) <= catalogue:
        raise CannotTest(f"{name}: a role isn't in the catalogue. Check the spelling")
    for person, roles in held.items():
        if person not in people:
            findings.append((person, "has a role, but isn't in the people list"))
        findings += [(person, f"holds both {first} and {second}") for first, second in pairs
                     if first in roles and second in roles]
    return len(held), findings


def selected(exports: Exports, name: str, key: str, only: dict, known: dict,
             columns: tuple[str, ...] = ()) -> tuple[list[dict[str, str]], list[str]]:
    """The rows that the filter `only` picks, and the IDs of all rows. Every row must have known values and its own ID."""
    rows = exports.rows(name, tuple(dict.fromkeys((key, *only, *known, *columns))))
    ids = unique(name, [identifier(f"{name}: {key}", row[key]) for row in rows])
    for row, item in zip(rows, ids, strict=True):
        for column, values in known.items():
            if row[column] not in values:
                raise unknown_value(name, item, column, row[column], values)
    return [row for row in rows if all(row[column] in values for column, values in only.items())], ids


def meets(name: str, item: dict, value: str, today: dt.date, catalogue: set[str]) -> bool:
    """Whether the value of one cell is acceptable. A date or number that can't be read is an error."""
    if "is" in item:
        return value in item["is"]
    if "in_list" in item:
        return value in catalogue
    if "at_least" in item or "at_most" in item:
        if not re.fullmatch(r"[0-9]{1,9}", value):
            raise CannotTest(f"{name}: {item['column']} must be a whole number")
        return int(value) >= item["at_least"] if "at_least" in item else int(value) <= item["at_most"]
    if not value:  # something that never happened, or has no date
        return False
    day = date(f"{name}: {item['column']}", value)
    if "not_past" in item:
        return day >= today
    if day > today:
        raise CannotTest(f"{name}: {item['column']} has a date after the export")
    return (today - day).days <= item["within_days"]


def spelled_like(known: list[str], items: list[str]) -> list[str]:
    """The items in the spelling of another list. No list holds two entries that differ only in upper and lower case."""
    spelling = {item.casefold(): item for item in known}
    return [spelling.get(item.casefold(), item) for item in items]


def row_values(rule: dict, exports: Exports) -> tuple[int, list[tuple[str, str]]]:
    """Every row must have acceptable values. The population finds entries that the list leaves out."""
    name, key, today = rule["list"], rule["key"], exports.exported_on(rule["list"])
    rows, _ = selected(exports, name, key, rule["only"], rule["known"], tuple(item["column"] for item in rule["require"]))
    findings, expected = [], set()
    if rule["population"]:
        source = rule["population"]
        other, until = source["list"], source["until"]
        if exports.exported_on(other) < today:
            raise CannotTest(f"{other}: the export is older than the list {name!r}")
        members, ids = selected(exports, other, source["key"], source["only"], source["known"], (until,) if until else ())
        expected = {row[source["key"]] for row in members
                    if not until or not row[until] or date(f"{other}: {until} of {row[source['key']]}", row[until]) >= today}
        rows = [{**row, key: item} for row, item in zip(rows, spelled_like(ids, [row[key] for row in rows]), strict=True)]
        present = {row[key] for row in rows}
        findings += [(item, f"is missing. The list {other} expects it") for item in expected - present]
        if source["report_extra"]:
            findings += [(item, f"isn't expected by the list {other}") for item in present - expected]
    counts = {row[key] for row in rows}
    if rule["population"] and not rule["population"]["report_extra"]:
        counts &= expected  # for example without the old training of people who left
    for item in rule["require"]:
        catalogue: set[str] = set()
        if "in_list" in item:
            target, column = item["in_list"]["list"], item["in_list"]["column"]
            catalogue = set(unique(target, [identifier(f"{target}: {column}", row[column])
                                            for row in exports.rows(target, (column,))]))
        # meets() refuses a value that nobody can read, also in a row that doesn't count.
        findings += [(row[key], item["problem"]) for row in rows
                     if not meets(f"{name}: {row[key]}", item, row[item["column"]], today, catalogue) and row[key] in counts]
    return len(expected | counts), findings


def same_entries(rule: dict, exports: Exports) -> tuple[int, list[tuple[str, str]]]:
    """Two lists must name the same entries."""
    rows, _ = selected(exports, rule["list"], rule["key"], rule["only"], rule["known"])
    _, other = selected(exports, rule["other"], rule["other_key"], {}, {})
    first, second = set(spelled_like(other, [row[rule["key"]] for row in rows])), set(other)
    findings = [(item, rule["missing"]) for item in first - second] + [(item, rule["extra"]) for item in second - first]
    return len(first | second), findings


def done_in_time(rule: dict, exports: Exports) -> tuple[int, list[tuple[str, str]]]:
    """The time between two steps must stay within the limit. An open entry counts once its limit passed before the export."""
    name = rule["list"]
    first, last = exports.starts_on(name), exports.exported_on(name)
    export_midnight = dt.datetime.combine(last, dt.time(), dt.timezone.utc)
    rows, _ = selected(exports, name, rule["key"], rule["only"], rule["known"], (rule["start"], rule["end"]))
    findings = []
    for row in rows:
        item, limit = row[rule["key"]], rule["limit_hours"][row[rule["limit_by"]]]
        start = time(f"{name}: {rule['start']} of {item}", row[rule["start"]])
        end = time(f"{name}: {rule['end']} of {item}", row[rule["end"]]) if row[rule["end"]] else None
        if not first <= start.date() <= last or end and not start <= end or end and end.date() > last:
            raise CannotTest(f"{name}: {item} has times in the wrong order or outside the period of the list")
        allowed = dt.timedelta(hours=limit)
        if end is None and export_midnight - start > allowed:
            findings.append((item, f"{rule['end']} is still empty after the limit of {limit} hours"))
        elif end and end - start > allowed:
            hours = -((start - end) // dt.timedelta(hours=1))
            findings.append((item, f"{rule['end']} came after {hours} hours, and the limit is {limit}"))
    return len(rows), findings


def within_retention(rule: dict, exports: Exports) -> tuple[int, list[tuple[str, str]]]:
    """No record may be older than the limit of its store. A store without a limit is an error."""
    name, today = rule["list"], exports.exported_on(rule["list"])
    limits: dict[str, int] = {}
    table = exports.rows(rule["limits"], (rule["limit_by"], rule["limit_days"]))
    unique(rule["limits"], [identifier(f"{rule['limits']}: {rule['limit_by']}", row[rule["limit_by"]]) for row in table])
    for row in table:
        if not re.fullmatch(r"[1-9][0-9]{0,4}", row[rule["limit_days"]]):
            raise CannotTest(f"{rule['limits']}: {rule['limit_days']} must be a number of days")
        limits[row[rule["limit_by"]]] = int(row[rule["limit_days"]])
    rows, _ = selected(exports, name, rule["key"], rule["only"], rule["known"], (rule["date"], rule["limit_by"]))
    findings = []
    for row in rows:
        item, store, day = row[rule["key"]], row[rule["limit_by"]], date(f"{name}: {rule['date']} of {row[rule['key']]}", row[rule["date"]])
        if store not in limits:
            raise CannotTest(f"{name}: {item} is in a store without a limit in {rule['limits']}")
        if day > today:
            raise CannotTest(f"{name}: {item} has a date after the export")
        if (today - day).days > limits[store]:
            findings.append((item, f"is {(today - day).days} days old, and {store} keeps records for {limits[store]} days"))
    return len(rows), findings


def no_shared_values(rule: dict, exports: Exports) -> tuple[int, list[tuple[str, str]]]:
    """No value of a real dataset may appear in the other list. The report names the record and column, never the value."""
    name, columns = rule["list"], tuple(rule["columns"])

    def plain(value: str) -> str:  # "+49 30 1" and "0049-30-1" stay different, but spaces, case and signs don't count
        return "".join(char for char in value.casefold() if char.isalnum())

    if exports.exported_on(rule["other"]) < exports.exported_on(name):
        raise CannotTest(f"{rule['other']}: the export is older than the list {name!r}")
    real = {column: {plain(row[column]) for row in exports.rows(rule["other"], columns)} - {""} for column in columns}
    empty = [column for column in columns if not real[column]]
    if empty:
        raise CannotTest(f"{rule['other']}: no values to compare in {', '.join(empty)}")
    rows, _ = selected(exports, name, rule["key"], {}, {}, columns)
    if not any(plain(row[column]) for row in rows for column in columns):  # looks like a broken export
        raise CannotTest(f"{name}: no values to compare in {', '.join(columns)}")
    anywhere = set().union(*real.values())  # a real address in the phone column is still a real address
    return len(rows), [(row[rule["key"]], f"has a real value in {column}") for row in rows for column in columns
                       if plain(row[column]) in anywhere]


def one_group_only(rule: dict, exports: Exports) -> tuple[int, list[tuple[str, str]]]:
    """Each account, network or credential may belong to one environment only."""
    name, group = rule["list"], rule["group"]
    groups: dict[str, set[str]] = {}
    spelling: dict[str, str] = {}
    for row in exports.rows(name, tuple(dict.fromkeys((rule["key"], group, *rule["known"])))):
        item = identifier(f"{name}: {rule['key']}", row[rule["key"]])
        for column, values in rule["known"].items():
            if row[column] not in values:
                raise unknown_value(name, item, column, row[column], values)
        groups.setdefault(item.casefold(), set()).add(row[group])
        spelling.setdefault(item.casefold(), item)
    missing = set(rule["known"][group]) - set().union(*groups.values())
    if missing:  # a list of one environment alone would always look separate
        raise CannotTest(f"{name}: no entry for {', '.join(sorted(missing))}")
    return len(groups), [(spelling[item], f"is used in {' and '.join(sorted(used))}")
                         for item, used in groups.items() if len(used) > 1]


CHECKS = {"closed_after_leaving": closed_after_leaving, "no_activity_after_leaving": no_activity_after_leaving,
          "forbidden_pairs": forbidden_pairs, "row_values": row_values, "same_entries": same_entries,
          "done_in_time": done_in_time, "within_retention": within_retention, "no_shared_values": no_shared_values,
          "one_group_only": one_group_only}


def load_exceptions(folder: Path, rules: dict, as_of: dt.date) -> list[dict]:
    """Findings that somebody accepted for a limited time. One entry that isn't complete refuses the whole file."""
    path = folder / "exceptions.json"
    if not (path.exists() or path.is_symlink()):
        return []
    rows, known, seen = read_json(path), {f"{control}.{rule['id']}": rule["id"] for rule in rules["rules"] for control in rule["controls"]}, set()
    if not isinstance(rows, list):
        raise CannotTest("exceptions.json must be a list")
    for position, row in enumerate(rows, 1):
        name = f"exceptions.json: exception {position}"
        for key, value in exact_keys(name, row, EXCEPTION_KEYS).items():
            if "".join(char for char in text(f"{name}: {key}", value).casefold() if char.isalnum()) in PLACEHOLDERS:
                raise CannotTest(f"{name}: {key} is only a placeholder")
        if row["evidence_id"] not in known:
            raise CannotTest(f"{name}: unknown evidence ID {shown(row['evidence_id'])}")
        if (date(f"{name}: until", row["until"]) - as_of).days > EXCEPTION_MAX_DAYS:
            raise CannotTest(f"{name}: until must be within {EXCEPTION_MAX_DAYS} days, so that somebody decides again")
        row["rule"] = known[row["evidence_id"]]
        same = (row["rule"], row["entry"], row["problem"])
        if same in seen:
            raise CannotTest(f"{name}: the same finding is accepted twice")
        seen.add(same)
    return rows


def names_problem(problem: str, finding: str) -> bool:
    """Whether the text names this finding. A part such as "e" would fit nearly every finding, also a new one."""
    enough = sum(char.isalpha() for char in problem) >= PROBLEM_MIN_LETTERS
    return enough and re.search(rf"(?<!\w){re.escape(problem)}(?!\w)", finding) is not None


def accept(rule: dict, findings: list[tuple[str, str]], exceptions: list[dict], as_of: dt.date) -> tuple[list, list, list]:
    """Split the findings of a rule into open and accepted ones. The third list names the exceptions without effect.

    An exception names the problem, so a new problem of the same entry is never accepted with the old one.
    """
    accepted, without_effect = {}, []
    for row in (row for row in exceptions if row["rule"] == rule["id"]):
        own = [(item, reason) for item, reason in findings if item == row["entry"]]
        hits = [finding for finding in own if names_problem(row["problem"], finding[1])]
        if not hits and any(row["problem"] in reason for _, reason in own):
            why = f"problem must be whole words of the finding with at least {PROBLEM_MIN_LETTERS} letters"
        elif not hits:
            why = "no finding matches it any more"
        elif row["until"] < as_of.isoformat():
            why = f"it expired on {row['until']}"
        elif len(hits) > 1:  # each accepted finding needs its own decision
            why = "problem matches more than one finding of the entry. Use a longer part of the text"
        elif hits[0] in accepted:
            raise CannotTest(f"exceptions.json: two exceptions accept the same finding of {row['entry']}")
        else:
            accepted[hits[0]] = row
            continue
        without_effect.append({**{key: row[key] for key in ("evidence_id", "entry", "reason", "until")}, "why": why})
    return [finding for finding in findings if finding not in accepted], [
        {"id": item, "reason": reason, "accepted_because": row["reason"], "approved_by": row["approved_by"], "until": row["until"]}
        for (item, reason), row in sorted(accepted.items())], without_effect


def evaluate(folder: Path, rules: dict, as_of: dt.date, only: list[str] | None = None) -> dict:
    exports = Exports(folder, as_of, rules["max_export_age_days"])
    exceptions = load_exceptions(folder, rules, as_of)
    names = [rule["id"] for rule in rules["rules"]]
    for name in only or []:
        if name not in names:
            raise CannotTest(f"unknown rule {name!r}. The rules are: {', '.join(names)}")
    results, unused = [], []
    for rule in rules["rules"]:
        if only and rule["id"] not in only:
            continue
        accepted: list[dict] = []
        cases, findings, status, error = 0, [], "error", None
        try:
            cases, findings = CHECKS[rule["type"]](rule, exports)
            findings, accepted, without_effect = accept(rule, sorted(set(findings)), exceptions, as_of)
            unused += without_effect
            status = "fail" if findings else "accepted" if accepted else "pass" if cases else "not tested"
        except CannotTest as problem:
            error = str(problem)
        results.append({"evidence_ids": [f"{control}.{rule['id']}" for control in rule["controls"]],
                        "rule": rule["id"], "limits": limits(rule), "title": rule["title"], "status": status, "cases": cases,
                        "counted": "people" if rule["type"] in COUNTS_PEOPLE else "entries", "error": error,
                        "findings": [{"id": item, "reason": reason} for item, reason in findings],
                        "accepted": accepted,
                        "not_proven": rule["not_proven"]})
    return {"schema_version": 1, "as_of": as_of.isoformat(), "data": exports.data, "notice": NOTICES[exports.data], "made": None,
            "rules_in_file": len(names), "lists": [exports.used[name] for name in sorted(exports.used)],
            "people_without_last_day": exports.without_last_day, "results": results,
            "exceptions_without_effect": unused, "rules_left_out": [name for name in names if only and name not in only]}


def limits(rule: dict) -> dict[str, int]:
    """Every number of a rule. A report with a looser limit than the last one must show it."""
    found = {key: value for key, value in rule.items() if type(value) is int}
    found |= {f"{key} {name}": value for key, group in rule.items() if isinstance(group, dict)
              for name, value in group.items() if type(value) is int}
    return found | {f"{item['column']} {key}": item[key] for item in rule.get("require", []) for key in ("within_days", "at_least", "at_most") if key in item}


def made(rules: Path) -> dict:
    """When, where and with which program and rules somebody made a report on real data. Examples stay the same on every computer."""
    return {"at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "ran_on": platform.node(),
            "check_exports_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "rules_sha256": hashlib.sha256(rules.read_bytes()).hexdigest()}


NOTICES = {"synthetic": "Invented data. The results show that the rules work, not that a real control does.",
           "real": "Real data. The IDs belong to real people. Keep this report confidential."}


def line(value: str) -> str:
    """Free text on one line, without characters that start a link, code or HTML in Markdown."""
    return re.sub(r"([\\`*_\[\]<>|])", r"\\\1", " ".join("".join(char if char.isprintable() else " " for char in value).split()))


def render(report: dict) -> str:
    kind = "**{}.** {}".format(*report["notice"].split(". ", 1))
    lines = ["# Export checks", "", f"As of {report['as_of']}. {kind}", ""]
    if report["made"]:
        lines += [f"Made on {report['made']['at']} on `{line(report['made']['ran_on'])}` with `check_exports.py` {report['made']['check_exports_sha256'][:12]} "
                  f"and the rules {report['made']['rules_sha256'][:12]} (start of the SHA-256).", ""]
    lines += [f"{len(report['results'])} of {report['rules_in_file']} rules ran on {len(report['lists'])} lists.", "",
             "| Check | Result | Compared | Evidence IDs |", "|---|---|---|---|"]
    lines += [f"| {row['title']} | {row['status'].capitalize()} | {row['cases']} {row['counted']} | {', '.join(row['evidence_ids'])} |"
              for row in report["results"]]
    if report["rules_left_out"]:
        lines += ["", f"**Only {len(report['results'])} of {len(report['results']) + len(report['rules_left_out'])} rules ran.** "
                      f"Left out: {', '.join(report['rules_left_out'])}."]
    if report["exceptions_without_effect"]:
        lines += ["", "## Exceptions without effect", ""]
        lines += [f"- `{line(row['entry'])}` in {row['evidence_id']}: {row['why']}. Reason given: {line(row['reason'])}"
                  for row in report["exceptions_without_effect"]]
    if report["lists"]:
        lines += ["", "## Lists", "", "| List | Exported on | Rows | Source | Exported by | SHA-256 |", "|---|---|---|---|---|---|"]
        lines += [f"| {line(row['list'])} | {row['exported_on']} | {row['rows']} | {line(row['source'] or 'not named')} | "
                  f"{line(row['exported_by'] or 'not named')} | `{row['sha256'][:12]}` |" for row in report["lists"]]
        if len({row["exported_on"] for row in report["lists"]}) > 1:
            lines += ["", "The lists are from different days, so a rule on two of them can miss what changed in between."]
        lines += ["", "Every row of these lists was read. Nobody can tell from a list whether the source has more entries."]
    if report["people_without_last_day"]:
        lines += [f"{report['people_without_last_day']} people have no last day and count as employed. A leaver without a date stays unseen."]
    for row in report["results"]:
        lines += ["", f"## {row['title']}", ""]
        if row["error"]:
            lines += [f"**Not tested:** {row['error']}.", ""]
        elif row["status"] == "not tested":
            lines += ["**Not tested:** the lists have no case for this rule.", ""]
        lines += [f"- `{item['id']}`: {item['reason']}" for item in row["findings"][:SHOWN_ON_PAGE]]
        if len(row["findings"]) > SHOWN_ON_PAGE:
            lines.append(f"- and {len(row['findings']) - SHOWN_ON_PAGE} more of {len(row['findings'])}. The JSON report lists all of them")
        lines += [""] if row["findings"] else []
        if row["accepted"]:
            lines += ["Accepted for now:", ""]
            lines += [f"- `{item['id']}`: {item['reason']}. Accepted until {item['until']} by {line(item['approved_by'])}: "
                      f"{line(item['accepted_because'])}" for item in row["accepted"]] + [""]
        if row["limits"]:
            lines += ["Limits: " + ", ".join(f"{name.replace('_', ' ')} {value}" for name, value in row["limits"].items()) + ".", ""]
        lines.append(f"Not proven: {row['not_proven']}.")
    return "\n".join([*lines, ""])


def exit_code(report: dict) -> int:
    statuses = {row["status"] for row in report["results"]}
    return 2 if statuses - {"pass", "accepted", "fail"} or not statuses else int("fail" in statuses)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path, help="folder with manifest.json and the CSV files")
    parser.add_argument("--rules", type=Path, default=HERE / "rules.json")
    parser.add_argument("--as-of", help="test as of this date instead of today (UTC)")
    parser.add_argument("--rule", action="append", metavar="ID", help="run only this rule. Can be used more than once")
    parser.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    args = parser.parse_args(argv)
    try:
        as_of = date("--as-of", args.as_of) if args.as_of is not None else dt.datetime.now(dt.timezone.utc).date()
        report = evaluate(args.folder, load_rules(args.rules), as_of, args.rule)
        if report["data"] == "real":
            report["made"] = made(args.rules)
    except CannotTest as error:
        print(f"Not tested: {error}", file=sys.stderr)
        return 2
    return exit_code(report) if write_out(json.dumps(report, indent=2) + "\n" if args.json else render(report)) else 2


def write_out(content: str) -> bool:
    """Print a report in UTF-8, also from a scheduler without a language setting. False if it didn't arrive as a whole."""
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(content, end="", flush=True)
    except OSError as error:
        print(f"Can't write the report: {error.strerror}", file=sys.stderr)
        sys.stdout = None  # Python would try to write the rest again at the end
        return False
    return True


if __name__ == "__main__":
    sys.exit(main())
