#!/usr/bin/env python3
"""Look for personal data in the files of this repository, for a part of A.5.34.

Usage: python3 tools/personal_data_check.py

It reads every file that Git tracks or would add, and looks for email addresses, international phone numbers,
IBANs and payment card numbers. Domains that are reserved for examples pass. Every other value needs an entry
in tools/allowed-personal-data.json with the files it may appear in and the reason.
The output names the file, the line and the kind, never the value, because the logs of a public repository are public.
A pass doesn't prove that there is no personal data: names, addresses, pictures and encoded text aren't recognised.
It finds slips, not values that somebody hides on purpose: "x!name@domain" counts as "name@domain", for example.
"""
from __future__ import annotations

import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import zipfile
import zlib

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = "tools/allowed-personal-data.json"
MAX_BYTES = 100_000_000
EMAIL, PHONE, IBAN, CARD = "email address", "phone number", "IBAN", "payment card number"

SPACE = r"[^\S\n]"  # any space, also a non-breaking one, but not a line break
PATTERNS = {
    # Starts at the @. A pattern for the part before it would take minutes on a very long line.
    EMAIL: re.compile(r"(?<=[\w.!#$%&'*+/=?^`{|}~\"-])@(?:[\w-]+\.)+[^\W\d_](?:[\w-]*\w)?"),
    PHONE: re.compile(rf"(?<![\w.+])(?:\+|(?<!\d{SPACE})00)[1-9]\d{{0,2}}(?:(?:{SPACE}|[()/.-])*\d){{7,14}}(?![\w])"
                      rf"|(?i:\b(?:tel|telefon|phone|telephone|mobile?|handy|fax)\b[\W_]{{0,8}})"
                      rf"\(?0(?:(?:{SPACE}|[()/.-])*\d){{6,14}}(?!\w)"),
    # The next two look ahead, so that a number in front of the value can't hide it.
    IBAN: re.compile(rf"(?<![^\W_])(?=([A-Za-z]{{2}}\d{{2}}(?:(?:{SPACE}|-)?[A-Za-z0-9]){{11,30}}))"),
    CARD: re.compile(rf"(?<![\w.])(?=(\d(?:(?:{SPACE}|-)?\d){{12,18}}))"),
}
# The part before the @ may hold all of these characters (RFC 5322), but most of them usually stand around an address,
# as in "to=name@domain". They count as a part of it only if one of them is right before the @.
MAILBOX = re.compile(r"[\w.%+'-]")
MAILBOX_RARE = re.compile(r"[\w.!#$%&'*+/=?^`{|}~-]")
MAILBOX_QUOTED = re.compile(r'"(?:[^"\\\n]|\\.){1,64}"$')  # up to 64 characters, each with a backslash at most
# RFC 2606 and RFC 6761 reserve these names, so nobody can own a mailbox there.
RESERVED = re.compile(r"[.@](?:example\.(?:com|net|org)|example|test|invalid|localhost)$", re.I)
# Visa, Mastercard, American Express and Discover, by their first digits and length.
CARD_NUMBER = re.compile(r"4\d{12}(?:\d{3}){0,2}|5[1-5]\d{14}|2(?:2[2-9]\d|[3-6]\d\d|7[01]\d|720)\d{12}|3[47]\d{13}|6(?:011|4[4-9]\d|5\d\d)\d{12}")
# Length of an IBAN for each country, from version 101 of the IBAN registry.
IBAN_LENGTH = {
    "AD": 24, "AE": 23, "AL": 28, "AT": 20, "AZ": 28, "BA": 20, "BE": 16, "BG": 22, "BH": 22, "BI": 27,
    "BR": 29, "BY": 28, "CH": 21, "CR": 22, "CY": 28, "CZ": 24, "DE": 22, "DJ": 27, "DK": 18, "DO": 28,
    "EE": 20, "EG": 29, "ES": 24, "FI": 18, "FK": 18, "FO": 18, "FR": 27, "GB": 22, "GE": 22, "GI": 23,
    "GL": 18, "GR": 27, "GT": 28, "HN": 28, "HR": 21, "HU": 28, "IE": 22, "IL": 23, "IQ": 23, "IS": 26,
    "IT": 27, "JO": 30, "KW": 30, "KZ": 20, "LB": 28, "LC": 32, "LI": 21, "LT": 20, "LU": 20, "LV": 21,
    "LY": 25, "MC": 27, "MD": 24, "ME": 22, "MK": 19, "MN": 20, "MR": 27, "MT": 31, "MU": 30, "NI": 28,
    "NL": 18, "NO": 15, "OM": 23, "PK": 24, "PL": 28, "PS": 29, "PT": 25, "QA": 29, "RO": 24, "RS": 22,
    "RU": 33, "SA": 24, "SC": 31, "SD": 18, "SE": 24, "SI": 19, "SK": 24, "SM": 27, "SO": 23, "ST": 25,
    "SV": 28, "TL": 23, "TN": 24, "TR": 26, "UA": 29, "VA": 22, "VG": 24, "XK": 20, "YE": 30,
}


def iban(text: str) -> str | None:
    """Return the IBAN at the start of the text. The pattern can also catch the words after it."""
    compact = re.sub(r"[\s-]", "", text).upper()
    value = compact[:IBAN_LENGTH.get(compact[:2], 0)]
    if len(value) < 15 or len(value) != IBAN_LENGTH[compact[:2]]:
        return None
    number = "".join(str(int(char, 36)) for char in value[4:] + value[:4])
    return value if int(number) % 97 == 1 else None


def card(text: str) -> str | None:
    """Return the card number at the start of the text. It ends where a group of digits ends."""
    for end in [match.end() for match in re.finditer(r"\d+", text)][::-1]:
        digits = re.sub(r"\D", "", text[:end])
        total = sum(sum(divmod(int(digit) * (1 + index % 2), 10)) for index, digit in enumerate(reversed(digits)))
        if CARD_NUMBER.fullmatch(digits) and total % 10 == 0:
            return digits
    return None


def email(text: str, at: int, end: int) -> str | None:
    """Return the email address with its @ at this position."""
    if RESERVED.search(text[at:end]):
        return None
    if text[at - 1] == '"':
        quoted = MAILBOX_QUOTED.search(text[max(at - 130, 0):at])
        return (quoted[0] + text[at:end]).lower() if quoted and re.search(r"\w", quoted[0]) else None
    start = at
    allowed = MAILBOX if re.match(r"[\w%+-]", text[at - 1]) else MAILBOX_RARE
    while start and allowed.match(text[start - 1]):
        start -= 1
    return text[start:end].lower() if re.search(r"\w", text[start:at]) else None


def find(text: str) -> list[tuple[int, str, str]]:
    """Return line number, kind and value of everything that looks like personal data."""
    found = []
    for kind, pattern in PATTERNS.items():
        line = last = 0
        for match in pattern.finditer(text):
            line, last = line + text.count("\n", last, match.start()), match.start()
            value: str | None = match[0]
            if kind == EMAIL:
                value = email(text, match.start(), match.end())
            elif kind == PHONE:
                value = re.sub(r"[^\d+]", "", match[0])
            elif kind == IBAN:
                value = iban(match[1])
            elif kind == CARD:
                value = card(match[1])
            if value:
                found.append((line + 1, kind, value))
    return found


def gzip_notes(data: bytes) -> list[str]:
    """The original file name and other notes in the header of a gzip file (RFC 1952)."""
    flags, start, notes = data[3], 10, []
    if flags & 4:
        start = 12 + int.from_bytes(data[10:12], "little")
        notes.append(data[12:start])
    for flag in (8, 16):
        if flags & flag:
            end = data.index(b"\0", start)
            notes.append(data[start:end])
            start = end + 1
    return [note.decode("latin-1") for note in notes]


def spend(budget: list[int], size: int) -> None:
    budget[0] -= size
    if budget[0] < 0:
        raise ValueError("too large")


def read(path: Path) -> bytes:
    """Read a file up to the size limit. Git stores only the target of a link, and the file behind it has its own name."""
    if path.is_symlink():
        return os.fsencode(os.readlink(path))
    with path.open("rb") as handle:
        data = handle.read(MAX_BYTES + 1)
    spend([MAX_BYTES], len(data))
    return data


def unpack(data: bytes, bits: int, budget: list[int]) -> bytes:
    """Unpack one stream. Data after its end would stay unread, so it is an error."""
    stream = zlib.decompressobj(bits)
    content = stream.decompress(data, budget[0] + 1)
    spend(budget, len(content))
    if not stream.eof or stream.unused_data:
        raise ValueError("cut off, or data after the end")
    return content


def zip_texts(data: bytes, budget: list[int]) -> list[str]:
    """Read every member, and as plain text every byte that belongs to no member: names, comments, other notes and gaps."""
    result, end = [], 0
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for member in sorted(archive.infolist(), key=lambda item: item.header_offset):
            header = data[member.header_offset:member.header_offset + 30]
            start = member.header_offset + 30 + sum(int.from_bytes(header[at:at + 2], "little") for at in (26, 28))
            packed = data[start:start + member.compress_size]
            if member.compress_type == zipfile.ZIP_DEFLATED:
                content = unpack(packed, -15, budget)
            else:
                spend(budget, len(packed))
                content = packed
            if zlib.crc32(content) != member.CRC:
                raise ValueError("damaged, encrypted or in an unknown format")
            result += [data[end:start].decode("latin-1"), member.filename, *texts(content, budget)]
            end = start + member.compress_size
    return [*result, data[end:].decode("latin-1")]


def texts(data: bytes, budget: list[int] | None = None) -> list[str]:
    """Return the readable text of a file. Raises ValueError for a format that the check can't read.

    All archives inside one file share one budget of unpacked bytes, so that a small file can't fill the memory.
    """
    budget = [MAX_BYTES] if budget is None else budget
    if data.startswith(b"\x1f\x8b"):
        content = unpack(data, 31, budget)
        return [*gzip_notes(data), *texts(content, budget)]
    if data.startswith(b"PK\x03\x04"):  # also Word, Excel and PowerPoint files
        return zip_texts(data, budget)
    if b"\0" in data:
        raise ValueError("not text")
    return [data.decode("utf-8")]


def load_allowed(root: Path) -> list[dict]:
    entries = json.loads((root / ALLOWED).read_text(encoding="utf-8"))["allowed"]
    for entry in entries:
        if set(entry) != {"kind", "value", "files", "reason"} or entry["kind"] not in PATTERNS:
            raise ValueError("every entry needs a known kind, a value, files and a reason, and nothing else")
        if not all(isinstance(entry[key], str) and entry[key].strip() for key in ("value", "reason")):
            raise ValueError("value and reason must be text")
        if not isinstance(entry["files"], list) or not entry["files"] or not all(
                isinstance(name, str) and name and "*" not in name for name in entry["files"]):
            raise ValueError("files must name each file in full")
        # "*@domain" is the only wildcard, for names such as algorithms that only look like an address.
        if "*" in entry["value"] and not re.fullmatch(r"\*@(?:[\w-]+\.)+[a-z]+", entry["value"]):
            raise ValueError("the only wildcard is *@ in front of a full domain")
    return entries


def shown(name: str) -> str:
    """The path for the output. A folder or file name that holds personal data itself is hidden."""
    path = "/".join("[hidden name]" if find(part) else part for part in name.split("/"))
    return "[hidden path]" if find(path) else path


def problems(root: Path = ROOT) -> tuple[list[str], int]:
    """Return the problems and the number of files that were read."""
    listed = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                            cwd=root, capture_output=True, check=True, timeout=60).stdout
    names = sorted({os.fsdecode(name) for name in listed.split(b"\0") if name})
    if not names:
        return ["Git lists no files, so nothing was checked"], 0
    allowed = load_allowed(root)
    used: set[tuple[int, str]] = set()
    result = []
    for name in names:
        path = root / name
        try:
            parts = [name, *texts(read(path))]
        except (OSError, EOFError, ValueError, RuntimeError, NotImplementedError, zipfile.BadZipFile, zlib.error) as exc:
            result.append(f"{shown(name)}: can't be read as text ({type(exc).__name__}), so it wasn't checked")
            continue
        for part in parts:
            for line, kind, value in find(part):
                matches = [index for index, entry in enumerate(allowed)
                           if entry["kind"] == kind and (name in entry["files"] or name == ALLOWED)
                           and entry["value"].lower() in (value.lower(), "*@" + value.rpartition("@")[2])]
                used.update((index, name) for index in matches)
                if not matches:
                    result.append(f"{shown(name)}:{line}: {kind} that isn't in {ALLOWED}")
    for index, entry in enumerate(allowed):
        result += [f"{ALLOWED}: entry {index + 1} isn't needed for {shown(name)}. Remove it"
                   for name in entry["files"] if (index, name) not in used]
    return list(dict.fromkeys(result)), len(names)


def main() -> int:
    try:
        found, count = problems()
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as exc:
        print(f"Personal data check: error: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    if found:
        print("\n".join(["Personal data check: fail", *found]), file=sys.stderr)
        print("Replace the value with an invented one, such as an address at example.com. "
              "If it was real and already pushed, treat it as disclosed.", file=sys.stderr)
        return 1
    print(f"Personal data check: pass, {count} files read. It doesn't recognise names, postal addresses or pictures.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
