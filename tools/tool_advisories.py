#!/usr/bin/env python3
"""Check the workflow's pinned tool releases against OSV."""

from __future__ import annotations

import json
import re
import time
from http.client import HTTPException
from pathlib import Path
from urllib.request import Request, urlopen

CHECKS = ".github/workflows/checks.yml"
ROOT = Path(__file__).resolve().parents[1]
OSV = "https://api.osv.dev/v1/querybatch"
# The download URL ties each audited version to the artifact that CI installs.
TOOLS = {
    "OPA": ("https://github.com/open-policy-agent/opa/releases/download/v${OPA_VERSION}/opa_linux_amd64_static",
            ("github.com/open-policy-agent/opa",)),
    "CONFTEST": ("https://github.com/open-policy-agent/conftest/releases/download/v${CONFTEST_VERSION}/${asset}",
                 ("github.com/open-policy-agent/conftest",)),
    "GITLEAKS": ("https://github.com/gitleaks/gitleaks/releases/download/v${GITLEAKS_VERSION}/${asset}",
                 ("github.com/gitleaks/gitleaks/v8", "github.com/zricethezav/gitleaks/v8")),
    "TERRAFORM": ("https://releases.hashicorp.com/terraform/${TERRAFORM_VERSION}/${asset}",
                  ("github.com/hashicorp/terraform",)),
}


def pinned_versions(workflow: str) -> dict[str, str]:
    # Read the workflow-level env block in the repository's fixed layout.
    env = re.search(r"^env:\n((?:[ #][^\n]*\n|\n)*)", workflow, re.M)
    versions = {}
    for tool in TOOLS:
        pins = re.findall(rf"^  {tool}_VERSION: (.*)$", env[1] if env else "", re.M)
        if len(pins) != 1 or not re.fullmatch(r'"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}"', pins[0]):
            raise ValueError(f"{tool}: expected one quoted major.minor.patch pin in {CHECKS}")
        versions[tool] = pins[0][1:-1]
    return versions


def query_batch(queries: list[dict]) -> object:
    request = Request(OSV, data=json.dumps({"queries": queries}).encode(),
                      headers={"Content-Type": "application/json"})
    for wait in (2, 5, None):  # only a failed request is repeated, never an answer
        try:
            with urlopen(request, timeout=30) as response:  # noqa: S310 - fixed HTTPS endpoint
                return json.load(response)
        except (OSError, HTTPException):
            if wait is None:
                raise
            time.sleep(wait)


def audit(workflow: str) -> list[str]:
    versions = pinned_versions(workflow)
    questions = [(tool, module, versions[tool]) for tool, (_, modules) in TOOLS.items() for module in modules]
    questions.append(("OPA control", "github.com/open-policy-agent/opa", "0.60.0"))
    labels = [f"{tool} {version} ({module})" for tool, module, version in questions]
    queries = [{"package": {"name": module, "ecosystem": "Go"}, "version": version}
               for _, module, version in questions]
    try:
        answer = query_batch(queries)
    except (OSError, ValueError, HTTPException) as error:
        return [f"{', '.join(versions)}: OSV request failed: {error}"]

    results = answer.get("results") if isinstance(answer, dict) else None
    if not isinstance(results, list) or len(results) != len(queries):
        return [f"{', '.join(labels)}: expected {len(queries)} OSV results, "
                f"got {len(results) if isinstance(results, list) else 'no result list'}"]

    problems = []
    for index, (label, result) in enumerate(zip(labels, results, strict=True)):
        if not isinstance(result, dict) or result.keys() - {"vulns", "next_page_token"}:
            problems.append(f"{label}: malformed OSV result")
            continue
        vulns = result.get("vulns", [])
        if not isinstance(vulns, list):
            problems.append(f"{label}: malformed OSV advisory list")
            continue
        ids = []
        for vuln in vulns:
            advisory = vuln.get("id") if isinstance(vuln, dict) else None
            if not isinstance(advisory, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", advisory):
                problems.append(f"{label}: missing or malformed OSV advisory ID")
            else:
                ids.append(advisory)
        if "next_page_token" in result:
            problems.append(f"{label}: incomplete OSV answer (next_page_token)")
        if index == len(questions) - 1:
            if not {"GHSA-c77r-fh37-x2px", "GO-2024-3141"}.intersection(ids):
                problems.append(f"{label}: expected GHSA-c77r-fh37-x2px or GO-2024-3141")
        elif ids:
            problems.append(f"{label}: OSV advisories: {', '.join(sorted(set(ids)))}")
    return problems


def main(workflow: Path = ROOT / CHECKS) -> int:
    try:
        problems = audit(workflow.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        problems = [f"{', '.join(TOOLS)}: {error}"]
    for problem in problems:
        print(f"FAIL: {problem}")
    if not problems:
        print("PASS: OSV returned no advisories for the pinned OPA, Conftest, Gitleaks and Terraform releases.")
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
