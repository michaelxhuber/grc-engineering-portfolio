"""Reconcile this demo's responses, audit decisions and independent mock log."""
from datetime import datetime, timezone
from hashlib import sha256
from time import time
from uuid import uuid4

from proxy.canonicalize import parse

OBJECTIVE = "ART-AF60662E.mcp-gate"


def uid():
    return str(uuid4())


def utc(timestamp):
    return datetime.fromtimestamp(timestamp, timezone.utc).isoformat().replace("+00:00", "Z")


def assessment_results(out, start, expected, dispatched):
    title = "MCP policy gate simulation"
    plan = ("Compare two actors' discovery and six tool requests with the audit and mock logs. "
            "Expect only the ticket read and the independently approved release to reach the mock.")
    resources = [dict(uuid=uid(), title="Local test plan", description=plan)]
    evidence, logs = [], []
    for name in ("audit.jsonl", "dispatch.jsonl"):
        data = (out / name).read_bytes()
        logs.append([parse(line) for line in data.splitlines()])
        link = dict(href=name, hashes=[dict(algorithm="SHA-256", value=sha256(data).hexdigest())])
        resources.append(dict(uuid=uid(), title=name, rlinks=[link]))
        evidence.append(dict(href="#" + resources[-1]["uuid"], description=name))

    audit, calls = logs
    passed = len(audit) == len(expected) == 8 and calls == dispatched and len(calls) == 2
    passed = passed and len({row["evaluation_id"] for row in audit}) == len(audit)
    observations = []
    end = time()
    for row, (human, label, wanted, reason, matched) in zip(audit, expected, strict=False):  # passed already requires equal lengths
        ok = (matched and all(row[k] == v for k, v in wanted.items())
              and isinstance(row["reason_codes"], list)
              and (reason in row["reason_codes"] if reason else row["reason_codes"] == [])
              and start <= row["timestamp"] <= end)
        passed = passed and ok
        summary = f"{human}  {label:34} {row['verdict']:18} {'PASS' if ok else 'FAIL'}"
        print(summary)
        observations.append({"uuid": uid(), "description": summary, "methods": ["TEST"],
                             "collected": utc(row["timestamp"]), "relevant-evidence": evidence,
                             "props": [{"name": "evaluation-id", "value": row["evaluation_id"]},
                                       {"name": "verdict", "value": row["verdict"]},
                                       {"name": "operation", "value": row["tool"] or row["method"]}]})
    if not observations:
        raise ValueError("no audit observations")
    status = {"state": "satisfied" if passed else "not-satisfied", "reason": "pass" if passed else "fail"}
    detail = f"{len(audit)} decisions and {len(calls)} mock calls. Partial coverage of ART-AF60662E."
    print(f"{status['state']}  {detail}")
    finding = {"uuid": uid(), "title": title, "description": detail,
               "props": [{"name": "artefact-id", "value": "ART-AF60662E"},
                         {"name": "coverage", "value": "partial"}],
               "target": {"type": "objective-id", "target-id": OBJECTIVE, "status": status},
               "related-observations": [{"observation-uuid": o["uuid"]} for o in observations]}
    selection = {"include-controls": [{"control-id": "A.8.2"}]}
    result = {"uuid": uid(), "title": title, "description": detail, "start": utc(start), "end": utc(end),
              "reviewed-controls": {"control-selections": [selection]},
              "observations": observations, "findings": [finding]}
    return {"assessment-results": {
        "uuid": uid(), "metadata": {"title": title, "version": "1", "oscal-version": "1.2.2",
                                   "last-modified": utc(end)},
        "import-ap": {"href": "#" + resources[0]["uuid"]}, "results": [result],
        "back-matter": {"resources": resources},
    }}, passed
