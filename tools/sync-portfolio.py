#!/usr/bin/env python3
"""Repeatable, leak-gated sync pipeline for grc-engineering-portfolio.

Assembles the public-ready GRC Engineering Portfolio from local source repositories
without hardcoding machine-local paths or modifying any private source checkout:

1. Re-exports the static ISMS site, 205 ISO/IEC 27001:2022 templates, Markdown pages,
   and llms.txt via prepare-public.py --repo-only.
2. Injects the interactive NIST OSCAL 1.2.2 Assessment Results viewer into site/.
3. Exports the sanitized 84-test Annex A evidence collector + OSCAL 1.2.2 generator.
4. Exports the license-clean CIS Ubuntu 26.04 L1 x 6-framework crosswalk.
5. Exports the sanitized 6-week AWS compliance-as-code pipeline (from git archive).
6. Exports all 8 runnable GRC engineering labs including ITGC workbook (from git archive)
   and rebuilds site/assets/control-room/agent-policy.wasm from relative paths.
7. Packages the offline NIST SP 800-53 Rev 5 OSCAL + OLIR Control Lookup CLI with
   public-domain NIST data compressed deterministically as .json.gz.

All paths are supplied via CLI flags or PORTFOLIO_* environment variables so this
script stays 100% generic and safe to commit in the public repository.
"""

from __future__ import annotations

import argparse
import gzip
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE_AWS_ACCOUNTS = {"111122223333", "123456789012", "444455556666"}

AWS_ACCOUNT_PATTERNS = [
    (re.compile(r"(arn:aws:[a-z0-9-]+:[a-z0-9-]*:)(\d{12})(:)"), r"\g<1>111122223333\g<3>"),
    (re.compile(r'("AwsAccountId"\s*:\s*")(\d{12})(")'), r'\g<1>111122223333\g<3>'),
    (re.compile(r"(AWS::::Account:)(\d{12})"), r"\g<1>111122223333"),
    (re.compile(r"(grc-w5-logs-)(\d{12})"), r"\g<1>111122223333"),
    (re.compile(r"(\|\s*Account\s*\|\s*`)(\d{12})(`)"), r"\g<1>111122223333\g<3>"),
]


def _replace_non_example_aws(text: str) -> str:
    for pat, repl in AWS_ACCOUNT_PATTERNS:
        def _sub(match: re.Match[str], r: str = repl) -> str:
            acct = match.group(2)
            if acct in EXAMPLE_AWS_ACCOUNTS:
                return match.group(0)
            return match.expand(r)
        text = pat.sub(_sub, text)
    return text


def _extract_git_archive(repo: Path, ref: str, dest: Path) -> None:
    """Extract a clean tree from a Git ref without touching the repo's working branch."""
    proc = subprocess.run(
        ["git", "-C", str(repo), "archive", "--format=tar", ref],
        capture_output=True,
        check=True,
    )
    dest.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(proc.stdout), mode="r:") as tf:
        tf.extractall(dest, filter="data")


def _clean_replace_dir(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store", "*.pyc"))


def sync_isms_site(vault_site: Path, isms_repo: Path, out: Path) -> None:
    """Run prepare-public.py --repo-only and inject the interactive OSCAL 1.2.2 viewer."""
    prepare = vault_site / "prepare-public.py"
    if not prepare.is_file():
        raise FileNotFoundError(f"prepare-public.py not found at {prepare}")

    with tempfile.TemporaryDirectory(prefix="sync-isms-site-") as tmp:
        stage = Path(tmp) / "repo"
        subprocess.run(
            [sys.executable, str(prepare), str(stage), "--repo-only", "--force"],
            check=True,
        )
        for folder in ("site", "portfolio", "isms-templates"):
            _clean_replace_dir(stage / folder, out / folder)
        for single in ("llms.txt", "LICENSE", "LICENSE-CODE"):
            if (stage / single).is_file():
                shutil.copy2(stage / single, out / single)

    # Strip entry-level CC certification from public site-data.js and portfolio/index.md
    # so the public portfolio displays only CGRC, SSCP, and Security+.
    site_data_path = out / "site" / "assets" / "site-data.js"
    if site_data_path.is_file():
        sd_text = site_data_path.read_text(encoding="utf-8")
        m_cfg = re.search(r"const siteConfig = (\{.*?\});\n", sd_text, re.S)
        if m_cfg:
            cfg = json.loads(m_cfg.group(1))
            certs = cfg.get("profile", {}).get("certifications", [])
            filtered = [c for c in certs if c.get("label") != "CC"]
            if len(filtered) != len(certs):
                cfg["profile"]["certifications"] = filtered
                replacement = "const siteConfig = " + json.dumps(cfg, ensure_ascii=False) + ";\n"
                sd_text = sd_text[:m_cfg.start()] + replacement + sd_text[m_cfg.end():]
                site_data_path.write_text(sd_text, encoding="utf-8")

    idx_path = out / "portfolio" / "index.md"
    if idx_path.is_file():
        idx_lines = [
            line for line in idx_path.read_text(encoding="utf-8").splitlines()
            if "Certified in Cybersecurity (CC)" not in line
        ]
        idx_path.write_text("\n".join(idx_lines) + "\n", encoding="utf-8")

    # Inject the interactive NIST OSCAL 1.2.2 Assessment Results viewer from isms-portfolio.
    oscal_src = isms_repo / "assets" / "learning-artifacts" / "applied-oscal"
    oscal_dst = out / "site" / "assets" / "learning-artifacts" / "applied-oscal"
    if oscal_src.is_dir():
        _clean_replace_dir(oscal_src, oscal_dst)

    eng_js_src = isms_repo / "assets" / "site-engineering.js"
    if eng_js_src.is_file():
        shutil.copy2(eng_js_src, out / "site" / "assets" / "site-engineering.js")

    # Append .oscal-* CSS block idempotently.
    isms_css = (isms_repo / "assets" / "site.css").read_text(encoding="utf-8")
    marker = "/* NIST OSCAL 1.2.2 Assessment Results viewer"
    if marker in isms_css:
        oscal_css = "\n\n    " + isms_css[isms_css.index(marker):].strip() + "\n"
        site_css_path = out / "site" / "assets" / "site.css"
        site_css = site_css_path.read_text(encoding="utf-8")
        if marker not in site_css:
            site_css_path.write_text(site_css.rstrip() + oscal_css, encoding="utf-8")

    # Inject <section id="eng-oscal"> into site/engineering.html idempotently.
    shell_html = (isms_repo / "tools" / "site-shell.html").read_text(encoding="utf-8")
    m = re.search(
        r'(<section class="eng-feature eng-oscal page-jump-target" id="eng-oscal".*?</section>)',
        shell_html,
        re.S,
    )
    if not m:
        raise RuntimeError("Could not find #eng-oscal section in isms-portfolio/tools/site-shell.html")
    oscal_section = m.group(1)
    oscal_section = oscal_section.replace("Applied ISMS · NIST OSCAL 1.2.2", "NIST OSCAL 1.2.2")
    oscal_section = oscal_section.replace("<code>evidence/oscal.py</code>", "<code>evidence-collector/oscal.py</code>")
    oscal_section = oscal_section.replace("<code>evidence/collect.py</code>", "<code>evidence-collector/collect.py</code>")

    eng_html_path = out / "site" / "engineering.html"
    eng_html = eng_html_path.read_text(encoding="utf-8")
    if 'id="eng-oscal"' not in eng_html:
        anchor = '<div class="eng-destinations">'
        if anchor not in eng_html:
            raise RuntimeError("Anchor <div class=\"eng-destinations\"> missing in site/engineering.html")
        eng_html = eng_html.replace(anchor, oscal_section + "\n      " + anchor, 1)
        eng_html_path.write_text(eng_html, encoding="utf-8")

    print("[ok] ISMS site (205 templates + interactive OSCAL 1.2.2 viewer) synced.")


def sync_cis_crosswalk(isms_repo: Path, out: Path) -> None:
    """Export the license-clean CIS Ubuntu 26.04 L1 x 6-framework crosswalk."""
    md_src = isms_repo / "isms" / "cis-crosswalk.md"
    json_src = isms_repo / "isms" / "cis-crosswalk.json"
    if not md_src.is_file() or not json_src.is_file():
        raise FileNotFoundError("cis-crosswalk.{md,json} missing in isms-portfolio/isms/")

    md_text = md_src.read_text(encoding="utf-8")
    md_text = md_text.replace(
        "Applies to: the server baseline in [`soa.md`](soa.md) A.8.9, the CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0, Level 1 Server (274 recommendations).",
        "Applies to: a hardened Linux server baseline mapped to [Statement of Applicability](soa.md) A.8.9, based on the CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0, Level 1 Server (274 recommendations).",
    )
    md_text = md_text.replace(
        "Look an ID up in the benchmark, or in the gap assessment, which holds the result per recommendation for the server.",
        "Look an ID up in the official CIS benchmark.",
    )
    md_text = md_text.replace("the gap assessment and the SoA use", "the ISMS Statement of Applicability uses")
    md_text = md_text.replace("by the owner's local crosswalk tool", "by an automated crosswalk generator")

    (out / "portfolio" / "cis-crosswalk.md").write_text(md_text, encoding="utf-8")
    shutil.copy2(json_src, out / "portfolio" / "cis-crosswalk.json")

    # Wire into portfolio/index.md and llms.txt if not already linked.
    idx_path = out / "portfolio" / "index.md"
    idx_text = idx_path.read_text(encoding="utf-8")
    if "cis-crosswalk.md" not in idx_text:
        idx_text = idx_text.replace(
            "- [ISMS processes](processes.md)",
            "- [ISMS processes](processes.md)\n- [CIS Ubuntu 26.04 L1 multi-framework crosswalk](cis-crosswalk.md) (274 recommendations mapped across ISO 27001, NIST CSF 2.0, NIS2, PCI DSS v4.0.1, BSI IT-Grundschutz 2023/++, and CIS Controls v8)",
        )
        idx_path.write_text(idx_text, encoding="utf-8")

    llms_path = out / "llms.txt"
    llms_text = llms_path.read_text(encoding="utf-8")
    if "cis-crosswalk.md" not in llms_text:
        llms_text = llms_text.replace(
            "- [ISMS processes](portfolio/processes.md): owners, inputs, steps and outputs",
            "- [ISMS processes](portfolio/processes.md): owners, inputs, steps and outputs\n"
            "- [CIS benchmark crosswalk](portfolio/cis-crosswalk.md): 274 CIS Ubuntu 26.04 L1 recommendations mapped to ISO 27001 Annex A, NIST CSF 2.0, NIS2 Art. 21(2), PCI DSS v4.0.1, BSI IT-Grundschutz, and CIS Controls v8\n"
            "- [Engineering projects](engineering/README.md): AWS compliance-as-code pipeline, 7 GRC engineering labs (including ITGC testing workbook), and offline NIST SP 800-53 Rev 5 OSCAL/OLIR lookup CLI\n"
            "- [Evidence collector](evidence-collector/README.md): 14 Annex A checks + NIST OSCAL 1.2.2 Assessment Results generator",
        )
        llms_path.write_text(llms_text, encoding="utf-8")

    print("[ok] CIS Ubuntu 26.04 L1 x 6-framework crosswalk synced.")


def sync_evidence_collector(isms_repo: Path, out: Path) -> None:
    """Export and neutralize the 84-test Annex A evidence collector + OSCAL 1.2.2 generator."""
    src_dir = isms_repo / "evidence"
    dst_dir = out / "evidence-collector"
    dst_dir.mkdir(parents=True, exist_ok=True)

    files = [
        "collect.py",
        "oscal.py",
        "dashboard.py",
        "design_tokens.py",
        "test_collect.py",
        "test_oscal.py",
        "test_dashboard.py",
        "test_trend.py",
    ]
    replacements = {
        "collect.py": [
            ('ENV("ISMS_CI_WORKFLOW", "vault-quality.yml")', 'ENV("ISMS_CI_WORKFLOW", "ci.yml")'),
            ('ENV("ISMS_TEST_JOB", "Local vault checks")', 'ENV("ISMS_TEST_JOB", "tests")'),
            ('ENV("ISMS_MERGE_AUDIT_JOB", "Merged PR passed kb/pr-check")', 'ENV("ISMS_MERGE_AUDIT_JOB", "merge-audit")'),
            ('ENV("ISMS_BRIDGE_AUTHOR", "kb-sync bridge")', 'ENV("ISMS_BRIDGE_AUTHOR", "sync-bot")'),
            ('".knowledge-base-sync.log"', '".sync-bridge.log"'),
            ('ENV("ISMS_BRIDGE_UNIT", "kb-sync-bridge.service")', 'ENV("ISMS_BRIDGE_UNIT", "sync-bridge.service")'),
            ("Prometheus textfile for Obsidian Sync client metrics", "Prometheus textfile for sync client metrics"),
            ("no completed vps-config CI run on main", "no completed config-repo CI run on main"),
            ("latest vps-config CI on main:", "latest config-repo CI on main:"),
            ("kb_sync_client_", "sync_client_"),
            ("(Obsidian on desktop and phone)", "(GitHub or any local Markdown viewer)"),
            ("docs/evidence-automation.md", "README.md"),
        ],
        "oscal.py": [
            ("https://github.com/michaelxhuber/isms-portfolio/evidence/oscal", "https://github.com/michaelxhuber/grc-engineering-portfolio/evidence-collector/oscal"),
            ("live socket & tailscale serve probe", "live socket & VPN reverse-proxy probe"),
            ("applied ISMS evidence collector", "ISMS evidence collector"),
        ],
        "test_collect.py": [
            ('"VPS config CI"', '"Config CI"'),
            ("vps-restic-backup", "offsite-backup"),
            ("kb_sync_client_", "sync_client_"),
            ("vps-config CI", "config-repo CI"),
        ],
        "test_dashboard.py": [
            ('REPO_ROOT / "evidence" / "dashboard.py"', 'REPO_ROOT / "evidence-collector" / "dashboard.py"'),
            ("evidence/dashboard.py must read", "evidence-collector/dashboard.py must read"),
            ('REPO_ROOT / "assets" / "design-system" / "tokens.css"', 'REPO_ROOT / "site" / "assets" / "design-system" / "tokens.css"'),
            ('REPO_ROOT / "assets" / "fonts"', 'REPO_ROOT / "site" / "assets" / "fonts"'),
        ],
        "test_oscal.py": [
            ('/ "assets" / "learning-artifacts" / "applied-oscal" / "assessment-results-sample.json"', '/ "site" / "assets" / "learning-artifacts" / "applied-oscal" / "assessment-results-sample.json"'),
        ],
    }

    for name in files:
        text = (src_dir / name).read_text(encoding="utf-8")
        for old, new in replacements.get(name, []):
            text = text.replace(old, new)
        (dst_dir / name).write_text(text, encoding="utf-8")

    print("[ok] Evidence collector (OSCAL 1.2.2 + 84-test suite) synced and neutralized.")


def sync_compliance_pipeline(challenge_repo: Path, out: Path) -> None:
    """Export sanitized 6-week AWS compliance-as-code pipeline from git archive."""
    dst = out / "engineering" / "compliance-pipeline"
    with tempfile.TemporaryDirectory(prefix="sync-challenge-") as tmp:
        stage = Path(tmp) / "challenge"
        _extract_git_archive(challenge_repo, "origin/main", stage)

        # Move workflow to ci/grc-gate.yml as a reference copy.
        wf_src = stage / ".github" / "workflows" / "grc-gate.yml"
        if wf_src.is_file():
            (stage / "ci").mkdir(exist_ok=True)
            shutil.copy2(wf_src, stage / "ci" / "grc-gate.yml")
        shutil.rmtree(stage / ".github", ignore_errors=True)
        (stage / ".gitleaks.toml").unlink(missing_ok=True)

        # Discover all non-example 12-digit AWS account IDs dynamically from ARNs / AwsAccountId
        # so every occurrence (including plain "Id" or "**Account:**" lines) is replaced cleanly
        # without hardcoding any real account ID in this script.
        detected_accounts: set[str] = set()
        acct_discover = re.compile(r'(?:arn:aws:[a-z0-9-]+:[a-z0-9-]*:|"AwsAccountId"\s*:\s*")(\d{12})')
        for path in stage.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".json", ".tf", ".rego", ".sh", ".yml", ".yaml", ".txt"}:
                txt = path.read_text(encoding="utf-8", errors="replace")
                for m in acct_discover.finditer(txt):
                    if m.group(1) not in EXAMPLE_AWS_ACCOUNTS:
                        detected_accounts.add(m.group(1))

        # Strip NextToken from Security Hub findings JSON (triggers generic token scanners).
        sh_findings = stage / "evidence" / "security-hub-findings.json"
        if sh_findings.is_file():
            payload = json.loads(sh_findings.read_text(encoding="utf-8"))
            payload.pop("NextToken", None)
            text = json.dumps(payload, indent=4) + "\n"
            for acct in detected_accounts:
                text = text.replace(acct, "111122223333")
            sh_findings.write_text(_replace_non_example_aws(text), encoding="utf-8")

        # Sanitize remaining text/JSON/MD files.
        for path in stage.rglob("*"):
            if not path.is_file() or path.suffix not in {".md", ".json", ".tf", ".rego", ".sh", ".yml", ".yaml", ".txt"}:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            updated = text
            for acct in detected_accounts:
                updated = updated.replace(acct, "111122223333")
            updated = _replace_non_example_aws(updated)
            # Replace private repo PR/run links with plain references.
            updated = re.sub(
                r"\[PR #(\d+)\]\(https://github\.com/michaelxhuber/grc-eng-club-challenge/pull/\1\)",
                r"(original private challenge PR #\1)",
                updated,
            )
            updated = re.sub(
                r"\[(\d+)\]\(https://github\.com/michaelxhuber/grc-eng-club-challenge/actions/runs/\1\)",
                r"run `\1` (original private challenge)",
                updated,
            )
            updated = re.sub(
                r"Run:\s*https://github\.com/michaelxhuber/grc-eng-club-challenge/actions/runs/(\d+)",
                r"Run: run `\1` (original private challenge)",
                updated,
            )
            updated = re.sub(
                r"PR:\s*https://github\.com/michaelxhuber/grc-eng-club-challenge/pull/(\d+)",
                r"PR: original private challenge PR #\1",
                updated,
            )
            updated = re.sub(
                r"https://github\.com/michaelxhuber/grc-eng-club-challenge/pull/(\d+)",
                r"original private challenge PR #\1",
                updated,
            )
            updated = updated.replace(
                "- Repo: https://github.com/michaelxhuber/grc-eng-club-challenge (private)",
                "- Source: six-week compliance-as-code pipeline (`engineering/compliance-pipeline/`)",
            )
            updated = updated.replace(
                "https://github.com/michaelxhuber/grc-eng-club-challenge",
                "`engineering/compliance-pipeline/`",
            )
            if updated != text:
                path.write_text(updated, encoding="utf-8")

        # Polish README intro (credit GRC Engineering Club, completed 6-week pipeline, no private vault references).
        readme = stage / "README.md"
        if readme.is_file():
            rt = readme.read_text(encoding="utf-8")
            rt = re.sub(
                r"^# grc-eng-club-challenge\n+Working repo for the \*\*GRC Engineering Club Week 1–3 challenge\*\*:",
                "# AWS Compliance-as-Code Pipeline\n\nBuilt from the six-week GRC Engineering Club pipeline challenge:",
                rt,
            )
            rt = re.sub(r"> Reference copies of the briefs.*?(?=\n## )", "", rt, flags=re.S)
            rt = rt.replace(".github/workflows/grc-gate.yml", "ci/grc-gate.yml")
            readme.write_text(rt, encoding="utf-8")

        _clean_replace_dir(stage, dst)

    print("[ok] AWS compliance-as-code pipeline synced and sanitized.")


def sync_grc_labs(labs_repo: Path, out: Path) -> None:
    """Export the 7 curated runnable GRC engineering labs from origin/main and rebuild browser Wasm."""
    dst = out / "engineering" / "grc-labs"
    keep_dirs = [
        "grc-automation",
        "grc-policy-as-code",
        "iam-audit",
        "compliance-reporter",
        "gitlab-ci-gate",
        "assurance-dashboard",
        "itgc-workbook",
    ]
    with tempfile.TemporaryDirectory(prefix="sync-labs-") as tmp:
        stage = Path(tmp) / "labs"
        _extract_git_archive(labs_repo, "origin/main", stage)

        clean_stage = Path(tmp) / "clean"
        clean_stage.mkdir()
        for meta in (".gitattributes", ".gitignore"):
            if (stage / meta).is_file():
                shutil.copy2(stage / meta, clean_stage / meta)
        for folder in keep_dirs:
            if (stage / folder).is_dir():
                shutil.copytree(
                    stage / folder,
                    clean_stage / folder,
                    ignore=shutil.ignore_patterns("__pycache__", ".DS_Store", "*.wasm", "node_modules", ".ruff_cache"),
                )

        # Strip Obsidian vault YAML frontmatter from lab Markdown files.
        for md in clean_stage.rglob("*.md"):
            text = md.read_text(encoding="utf-8", errors="replace")
            if text.startswith("---\n"):
                end = text.find("\n---\n", 4)
                if end != -1:
                    md.write_text(text[end + 5:].lstrip("\n"), encoding="utf-8")

        # Fix relative reference to compliance-pipeline in gitlab-ci-gate/README.md.
        gl_readme = clean_stage / "gitlab-ci-gate" / "README.md"
        if gl_readme.is_file():
            gl_text = gl_readme.read_text(encoding="utf-8")
            gl_text = gl_text.replace("`~/grc-eng-club-challenge/`", "[`../../compliance-pipeline/`](../../compliance-pipeline/README.md)")
            gl_readme.write_text(gl_text, encoding="utf-8")

        # Keep GRC Engineering Club attribution without job-search framing in itgc-workbook.
        itgc_readme = clean_stage / "itgc-workbook" / "README.md"
        if itgc_readme.is_file():
            ir_text = itgc_readme.read_text(encoding="utf-8")
            ir_text = ir_text.replace(
                "Built for GRC Engineering Club Get Hired Month, Project 1.",
                "Built from a GRC Engineering Club ITGC project brief.",
            )
            itgc_readme.write_text(ir_text, encoding="utf-8")

        # Clean empty HTML-comment placeholder sections in ITGC exception sheets while
        # preserving the facts table parsed by integrations/kaitosec_push.py.
        exc_dir = clean_stage / "itgc-workbook" / "workbook" / "exceptions"
        if exc_dir.is_dir():
            for exc_file in sorted(exc_dir.glob("EXC-*.md")):
                exc_text = exc_file.read_text(encoding="utf-8")
                exc_text = re.sub(
                    r"> Author: Michael\. The KaitoSec push copies this facts table.*?\n",
                    "> Facts sheet for the documented risk acceptance. When pushed via `integrations/kaitosec_push.py`, these facts seed the finding task with the five audit write-up headings (Condition, Criteria, Cause, Effect, Management response and remediation).\n",
                    exc_text,
                )
                exc_text = re.sub(r"\n## Condition\n.*", "\n", exc_text, flags=re.S)
                exc_file.write_text(exc_text.rstrip() + "\n", encoding="utf-8")

        # Keep existing curated public README if present, otherwise write a clean one later.
        existing_readme = dst / "README.md"
        saved_readme = existing_readme.read_text(encoding="utf-8") if existing_readme.is_file() else None
        _clean_replace_dir(clean_stage, dst)
        if saved_readme is not None:
            (dst / "README.md").write_text(saved_readme, encoding="utf-8")

    # Rebuild site/assets/control-room/agent-policy.wasm from relative paths (zero embedded host paths).
    pac_dir = dst / "grc-policy-as-code"
    wasm_target = out / "site" / "assets" / "control-room" / "agent-policy.wasm"
    opa_bin = shutil.which("opa")
    if opa_bin and (pac_dir / "agent" / "policies").is_dir() and wasm_target.parent.is_dir():
        with tempfile.TemporaryDirectory(prefix="opa-wasm-") as tmp:
            bundle = Path(tmp) / "bundle.tar.gz"
            subprocess.run(
                [opa_bin, "test", "agent/policies", "agent/data/data.json", "agent/scenarios/scenarios.json", "--fail-on-empty"],
                cwd=pac_dir,
                check=True,
                capture_output=True,
            )
            subprocess.run(
                [
                    opa_bin,
                    "build",
                    "--target",
                    "wasm",
                    "--entrypoint",
                    "nsl/agent/decision/result",
                    "--output",
                    str(bundle),
                    "agent/policies",
                    "agent/data/data.json",
                ],
                cwd=pac_dir,
                check=True,
                capture_output=True,
            )
            with tarfile.open(bundle, "r:gz") as tf:
                member = next((m for m in tf.getmembers() if m.name.endswith("policy.wasm")), None)
                if member is None:
                    raise RuntimeError("policy.wasm not found in OPA bundle")
                extracted = tf.extractfile(member)
                assert extracted is not None
                wasm_bytes = extracted.read()
                if re.search(rb"/(Users|home)/[A-Za-z]", wasm_bytes):
                    raise RuntimeError("Machine path detected in rebuilt agent-policy.wasm!")
                wasm_target.write_bytes(wasm_bytes)
        print("[ok] GRC labs (7 projects incl. itgc-workbook) synced + agent-policy.wasm tested & rebuilt cleanly.")
    else:
        print("[ok] GRC labs (7 projects incl. itgc-workbook) synced (opa not on PATH; existing wasm kept).")


def sync_oscal_lookup(lookup_script: Path, lookup_test: Path, standards_dir: Path, out: Path) -> None:
    """Package offline NIST SP 800-53 Rev 5 OSCAL + OLIR Control Lookup CLI with .json.gz data."""
    dst = out / "engineering" / "oscal-control-lookup"
    data_dir = dst / "data"
    tests_dir = dst / "tests"
    data_dir.mkdir(parents=True, exist_ok=True)
    tests_dir.mkdir(parents=True, exist_ok=True)

    # Upgrade lookup_control.py with transparent .json / .json.gz reading and local data/ defaults.
    src_code = lookup_script.read_text(encoding="utf-8")
    src_code = src_code.replace("import argparse\n", "import argparse\nimport gzip\n", 1)
    src_code = src_code.replace(
        'STANDARDS_DIR = Path(__file__).resolve().parent.parent / "standards"\n'
        'DEFAULT_CATALOG = STANDARDS_DIR / "nist-800-53-rev5-oscal.json"\n'
        'DEFAULT_CROSSWALKS = STANDARDS_DIR / "nist-olir-crosswalks.json"',
        'DATA_DIR = Path(__file__).resolve().parent / "data"\n'
        'DEFAULT_CATALOG = DATA_DIR / "nist-800-53-rev5-oscal.json.gz"\n'
        'DEFAULT_CROSSWALKS = DATA_DIR / "nist-olir-crosswalks.json"\n\n\n'
        'def _read_json(path: Path) -> Any:\n'
        '    if path.suffix == ".gz":\n'
        '        with gzip.open(path, "rt", encoding="utf-8") as fh:\n'
        '            return json.load(fh)\n'
        '    return json.loads(path.read_text(encoding="utf-8"))',
    )
    src_code = src_code.replace(
        'data = json.loads(catalog_path.read_text(encoding="utf-8"))',
        "data = _read_json(catalog_path)",
    )
    src_code = src_code.replace(
        'data = json.loads(crosswalk_path.read_text(encoding="utf-8"))',
        "data = _read_json(crosswalk_path)",
    )
    (dst / "lookup_control.py").write_text(src_code, encoding="utf-8")
    os.chmod(dst / "lookup_control.py", 0o755)

    # Compress public-domain NIST SP 800-53 Rev 5 OSCAL JSON deterministically (mtime=0).
    oscal_json = standards_dir / "nist-800-53-rev5-oscal.json"
    olir_json = standards_dir / "nist-olir-crosswalks.json"
    gz_out = data_dir / "nist-800-53-rev5-oscal.json.gz"
    with gz_out.open("wb") as raw_fh:
        with gzip.GzipFile(filename="nist-800-53-rev5-oscal.json", mode="wb", fileobj=raw_fh, mtime=0) as gz_fh:
            gz_fh.write(oscal_json.read_bytes())
    shutil.copy2(olir_json, data_dir / "nist-olir-crosswalks.json")

    # Export adapted unit test suite + mutation proofs.
    test_code = lookup_test.read_text(encoding="utf-8")
    test_code = test_code.replace(
        '"""Unit tests and mutation proofs for .kb/scripts/lookup-control.py."""',
        '"""Unit tests and mutation proofs for lookup_control.py."""',
    )
    test_code = test_code.replace(
        'SCRIPTS_DIR = Path(__file__).resolve().parent.parent\n'
        'SCRIPT_PATH = SCRIPTS_DIR / "lookup-control.py"\n'
        'STANDARDS_DIR = SCRIPTS_DIR.parent / "standards"',
        'MODULE_DIR = Path(__file__).resolve().parent.parent\n'
        'SCRIPT_PATH = MODULE_DIR / "lookup_control.py"\n'
        'DATA_DIR = MODULE_DIR / "data"',
    )
    (tests_dir / "test_lookup_control.py").write_text(test_code, encoding="utf-8")
    (tests_dir / "__init__.py").write_text("", encoding="utf-8")

    print(f"[ok] OSCAL control lookup CLI packaged ({gz_out.stat().st_size // 1024} KB gzipped NIST 800-53 Rev 5 catalog).")


def main(argv: list[str] | None = None) -> int:
    env = os.environ.get
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vault-site", type=Path, default=Path(env("PORTFOLIO_VAULT_SITE", "")))
    ap.add_argument("--isms-repo", type=Path, default=Path(env("PORTFOLIO_ISMS_REPO", "")))
    ap.add_argument("--labs-repo", type=Path, default=Path(env("PORTFOLIO_LABS_REPO", "")))
    ap.add_argument("--challenge-repo", type=Path, default=Path(env("PORTFOLIO_CHALLENGE_REPO", "")))
    ap.add_argument("--standards-dir", type=Path, default=Path(env("PORTFOLIO_STANDARDS_DIR", "")))
    ap.add_argument("--lookup-script", type=Path, default=Path(env("PORTFOLIO_LOOKUP_SCRIPT", "")))
    ap.add_argument("--lookup-test", type=Path, default=Path(env("PORTFOLIO_LOOKUP_TEST", "")))
    ap.add_argument("--out", type=Path, default=ROOT)
    args = ap.parse_args(argv)

    out = args.out.resolve()
    if str(args.vault_site) and str(args.isms_repo):
        sync_isms_site(args.vault_site.resolve(), args.isms_repo.resolve(), out)
        sync_cis_crosswalk(args.isms_repo.resolve(), out)
        sync_evidence_collector(args.isms_repo.resolve(), out)
    if str(args.challenge_repo):
        sync_compliance_pipeline(args.challenge_repo.resolve(), out)
    if str(args.labs_repo):
        sync_grc_labs(args.labs_repo.resolve(), out)
    if str(args.lookup_script) and str(args.lookup_test) and str(args.standards_dir):
        sync_oscal_lookup(args.lookup_script.resolve(), args.lookup_test.resolve(), args.standards_dir.resolve(), out)

    print("Sync complete. Run ./scripts/verify-all.sh before committing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
