#!/usr/bin/env python3
"""Find text that points at things outside this public repository.

Two kinds of rules:
- Forms, such as a numbered workspace folder, a note about "my" computer or a task ID in a comment.
- Names and pairs of words. They are stored as salted hashes, so this file doesn't publish the list it guards.
  Print the hash of a new one with: python3 tools/private_mentions.py --hash NAME
"""
from __future__ import annotations

from functools import lru_cache
import hashlib
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from public_words import PUBLIC_WORDS  # noqa: E402

FORMS = (
    ("private workspace", re.compile(r"\b(?:private|internal) (?:\w+ )?(?:repo(?:sitory)?|workspace|challenge)\b", re.I)),
    ("workspace folder", re.compile(r"(?<![\w./-])\d{2}_[A-Za-z]\w*/")),
    ("one person's computer", re.compile(r"\b(?:on|from|through) (?:the|this|my) (?:mac|macbook|laptop)\b", re.I)),
    ("synced folder path", re.compile(r"iCloud~|Mobile Documents")),
)
# "// Board 12: why" or "(Board 12)" in a code comment, and "the Board 12 card" anywhere.
TASK_COMMENT = re.compile(r"(?:^|\s)(?://|/\*+|#|\*|<!--|\"\"\"[^\"\n]*\()\s*([A-Z][A-Za-z]+) \d{1,3}[a-z]?(?=:| /| \(|\)| [a-z])", re.M)
TASK_CARD = re.compile(r"\b([A-Z][A-Za-z]+) \d{1,3} card\b")
CODE = {".js", ".mjs", ".css", ".py", ".sh", ".rego", ".tf", ".yml", ".yaml", ".html"}

SALT = b"grc-engineering-portfolio:"
NAMES = frozenset("""
    01bb7533f9c421c64002
    02896cd8f516f13021a5
    1ce0b39ee86bc0b61a2a
    23a6fc09c8e42b0b75cc
    272de3f40cbc9dd589d8
    345a7f8aa41f4e0730e7
    3a3396f61f2384b4a0c9
    72a61fdfe249109fd34c
    80a3e9b5829c85ef02cb
    932040ecd0fa99e347de
    b639b1f5e2112bb2c1e6
    bb8daf4fa4ff191b305c
    bd3d617a5eaa7d48e23d
    cb42407ec0c6ab0e5036
    daeaa772a39a6040b790
    e12e54f82a7786076166
    f7a58a5f2be8dc228a23
    ffc647818dad6a21a150
    07991f44a8ea3d8f26e1
    39babc7a05cf92a2fbfb
    4124085f82efa842a609
    4c8128f5e2624e6bc800
    5547bff236cee6c24742
    6371fdff3e9668a8cd92
    98ba6fe82fe583acdb7b
    9f9d0e15020279df48e8
    a59ad52dcf8f1065fccd
    aaee7ed8be00dc262e26
    b0e15a3021da472d96fa
    c2f24e324a5394584a9e
    c4296f3f41b4799d69fe
    c670d2864b4998cf3278
    c8cc83cff984efff90d4
    e77cbf84e9dd44c3aadd
    f9bf5381f95257e6d563
""".split())
TOKEN = re.compile(r"[A-Za-z0-9._-]*[A-Za-z0-9]")
PAIR = re.compile(r"\b([A-Za-z]+)(?=[\s-]+([A-Za-z]+)\b)")


@lru_cache(maxsize=None)
def digest(name: str) -> str:
    return hashlib.sha256(SALT + name.lower().encode()).hexdigest()[:20]


@lru_cache(maxsize=None)
def private_name(token: str, names: frozenset = NAMES) -> bool:
    """True if the token, or a part of it that starts and ends at a separator, is a listed name."""
    cuts = [0] + [m.end() for m in re.finditer(r"[._-]", token)] + [m.start() for m in re.finditer(r"[._-]", token)]
    starts, ends = sorted(set(cuts)), sorted({m.start() for m in re.finditer(r"[._-]", token)} | {len(token)})
    return any(digest(token[a:b]) in names for a in starts for b in ends if a < b)


def mentions(text: str, suffix: str = "", names: frozenset = NAMES) -> list[tuple[int, str]]:
    """Line number and kind of each finding, never the text itself."""
    found = [(m.start(), kind) for kind, pattern in FORMS for m in pattern.finditer(text)]
    task = [TASK_CARD] + ([TASK_COMMENT] if suffix in CODE else [])
    found += [(m.start(1), "internal task ID") for p in task for m in p.finditer(text)
              if m[1].lower() not in PUBLIC_WORDS]
    found += [(m.start(), "private name") for m in TOKEN.finditer(text)
              if len(m[0]) <= 80 and private_name(m[0].lower(), names)]
    found += [(m.start(), "private name") for m in PAIR.finditer(text)
              if digest(f"{m[1]} {m[2]}".lower()) in names]
    return sorted((text.count("\n", 0, start) + 1, kind) for start, kind in found)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "--hash":
        sys.exit("usage: private_mentions.py --hash NAME")
    print(digest(sys.argv[2]))
