#!/usr/bin/env python3
"""Pre-publish and CI quality gate for grc-engineering-portfolio.

Exit 0 when all checks pass, 2 when only legal placeholders remain (website deploy held), 1 otherwise.

Checks enforced:
- No unfilled {{PLACEHOLDER}} tokens in served files.
- No private-vault links (isms-evidence/), machine-local paths (/Users/..., /home/...),
  synced-vault paths, tailnet hostnames (.ts.net), or private mailbox addresses.
- Binary .wasm scan confirming zero embedded machine or vault paths.
- No non-example 12-digit AWS account IDs in ARNs or JSON AwsAccountId fields.
- Every local HTML href/src asset resolves.
- Every local Markdown link resolves; zero raw Obsidian [[wikilinks]];
  zero mid-word truncated (...) summaries in portfolio/isms-templates;
  zero extra H1 headings inside isms-templates/.
- All required portfolio entry points, crosswalks, tools, and banners exist.
"""

from __future__ import annotations

import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
IGNORED_DIRS = {".git", ".venv", "node_modules", "__pycache__", "adapted"}

# Synthetic fixture paths intentionally kept to test ITGC redaction logic.
ALLOWED_SYNTHETIC_HOME = {
    "engineering/grc-labs/itgc-workbook/itgc/redact.py",
    "engineering/grc-labs/itgc-workbook/tests/fixtures/lynis-report-synthetic.dat",
}

# Files that legitimately contain regex definitions for blocked patterns.
PATTERN_DEFINITION_FILES = {
    ".gitleaks.toml",
    ".github/workflows/checks.yml",
    "tools/check-site.py",
    "tools/sync-portfolio.py",
}

EXAMPLE_AWS_ACCOUNTS = {"111122223333", "123456789012", "444455556666"}
AWS_ARN_RE = re.compile(r"arn:aws:[a-z0-9-]+:[a-z0-9-]*:(\d{12}):")
AWS_JSON_ACCT_RE = re.compile(r'"(?:AwsAccountId|Id)"\s*:\s*"(\d{12})"')
AWS_MD_ACCT_RE = re.compile(r"(?:\*\*Account:\*\*|\|\s*Account\s*\|)\s*`(\d{12})`")
TAILNET_RE = re.compile(r"\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.ts\.net\b", re.I)
PRIVATE_MAIL_RE = re.compile(
    r"\b[A-Z0-9._%+-]+@(?:gmail\.com|icloud\.com|me\.com|simplelogin\.com|privaterelay\.appleid\.com)\b",
    re.I,
)
TEXT_SUFFIXES = {".html", ".txt", ".md", ".js", ".mjs", ".json", ".xml", ".py", ".sh", ".tf", ".rego", ".yml", ".yaml", ".csv", ".dat"}


def main() -> int:
    problems: list[str] = []
    all_files = [
        p for p in ROOT.rglob("*")
        if p.is_file() and not (set(p.relative_to(ROOT).parts) & IGNORED_DIRS)
    ]

    for p in all_files:
        rel = p.relative_to(ROOT).as_posix()
        is_pattern_def = rel in PATTERN_DEFINITION_FILES

        if p.suffix == ".wasm":
            raw = p.read_bytes()
            for pat, what in (
                (rb"/(Users|home)/[A-Za-z]", "machine path in binary"),
                (rb"iCloud~md~obsidian|Mobile Documents", "synced vault path in binary"),
                (rb"\.ts\.net", "tailnet host in binary"),
            ):
                if re.search(pat, raw):
                    problems.append(f"{rel}: {what}")
            continue

        if p.suffix not in TEXT_SUFFIXES and p.name != "_headers":
            continue

        text = p.read_text(encoding="utf-8", errors="replace")

        # Unfilled template placeholders (only outside workflows/scripts that may use GitHub ${{ }} syntax).
        if not rel.startswith((".github/", "tools/", "scripts/", "engineering/")):
            for m in re.finditer(r"\{\{[A-Z_]+\}\}", text):
                problems.append(f"{rel}: unfilled placeholder {m.group(0)}")

        if not is_pattern_def:
            if re.search(r"isms-evidence/", text):
                problems.append(f"{rel}: private dashboard link")
            if re.search(r"iCloud~md~obsidian", text):
                problems.append(f"{rel}: synced vault path")
            if re.search(r"/Users/[A-Za-z]", text):
                problems.append(f"{rel}: macOS machine path")
            if rel not in ALLOWED_SYNTHETIC_HOME and re.search(r"/home/[A-Za-z]", text):
                problems.append(f"{rel}: Linux machine path")
            if TAILNET_RE.search(text):
                problems.append(f"{rel}: tailnet hostname")
            if PRIVATE_MAIL_RE.search(text):
                problems.append(f"{rel}: private mailbox address")

            for acct_re in (AWS_ARN_RE, AWS_JSON_ACCT_RE, AWS_MD_ACCT_RE):
                for m in acct_re.finditer(text):
                    if m.group(1) not in EXAMPLE_AWS_ACCOUNTS:
                        problems.append(f"{rel}: non-example AWS account ID {m.group(1)}")

    # HTML asset/link resolution.
    for page in list(ROOT.glob("*.html")) + list(ROOT.glob("site/*.html")):
        for u in re.findall(r'(?:href|src)="([^"]+)"', page.read_text(encoding="utf-8")):
            if u.startswith(("http://", "https://", "#", "mailto:", "data:", "javascript:")):
                continue
            rel_u = urllib.parse.unquote(u.split("#")[0].split("?")[0])
            if not rel_u:
                continue
            target = (ROOT / rel_u.lstrip("/")) if rel_u.startswith("/") else (page.parent / rel_u)
            if not target.resolve().exists():
                problems.append(f"{page.relative_to(ROOT).as_posix()}: missing {u}")

    # Markdown link, wikilink, summary, and heading integrity checks.
    for md in [p for p in all_files if p.suffix == ".md"]:
        rel_md = md.relative_to(ROOT)
        rel_str = rel_md.as_posix()
        in_fence = False
        for idx, line in enumerate(md.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if re.match(r"^\s*(```|~~~)", line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            if "[[" in line and "]]" in line and re.search(r"\[\[[^\]]+\]\]", line):
                problems.append(f"{rel_str}:{idx}: raw Obsidian wikilink")
            if rel_md.parts[0] in {"isms-templates", "portfolio"} and re.search(r"[A-Za-z]\.\.\.$", line.strip()):
                problems.append(f"{rel_str}:{idx}: truncated mid-word summary (...)")
            if rel_md.parts[0] == "isms-templates" and idx > 1 and line.startswith("# "):
                problems.append(f"{rel_str}:{idx}: extra H1 heading inside template")
            for u in re.findall(r"\[[^\]]*\]\(([^)]+)\)", line):
                u = u.strip()
                if u.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                rel_u = urllib.parse.unquote(u.split("#")[0].split("?")[0])
                if not rel_u:
                    continue
                target = (ROOT / rel_u.lstrip("/")) if rel_u.startswith("/") else (md.parent / rel_u)
                if not target.resolve().exists():
                    problems.append(f"{rel_str}:{idx}: missing Markdown link {u}")

    website = (ROOT / "wrangler.jsonc").exists()
    required = (
        ["_headers", ".well-known/security.txt", "robots.txt", "sitemap.xml", "404.html", "imprint.html", "privacy.html", "terms.html"]
        if website
        else [
            "README.md",
            "LICENSE",
            "LICENSE-CODE",
            ".gitleaks.toml",
            "site/index.html",
            "site/engineering.html",
            "site/assets/learning-artifacts/applied-oscal/assessment-results-sample.json",
            "portfolio/index.md",
            "portfolio/cis-crosswalk.md",
            "portfolio/cis-crosswalk.json",
            "isms-templates",
            "evidence-collector/collect.py",
            "evidence-collector/oscal.py",
            "engineering/compliance-pipeline/CASE-STUDY.md",
            "engineering/grc-labs/itgc-workbook/README.md",
            "engineering/oscal-control-lookup/lookup_control.py",
            "tools/validate_templates.py",
            "scripts/verify-all.sh",
        ]
    )
    for need in ["llms.txt"] + required:
        if not (ROOT / need).exists():
            problems.append(f"missing {need}")

    blocking = [p for p in problems if "unfilled placeholder" not in p]
    pending = [p for p in problems if "unfilled placeholder" in p]
    if blocking:
        print("\n".join(blocking[:60]))
        return 1
    if pending:
        print("Deploy held: legal details still missing.\n" + "\n".join(sorted(set(pending))[:20]))
        return 2
    print(f"All repository and privacy checks passed ({len(all_files)} files scanned).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
