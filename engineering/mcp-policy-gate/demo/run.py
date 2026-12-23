"""Exercise the actual stdio boundary with two synthetic human identities."""
import json
from itertools import count
import os
from pathlib import Path
import secrets
import select
import subprocess
import sys
import time

from proxy.approvals import issue
from proxy.canonicalize import args_sha256, parse
from proxy.evaluator import CATALOG, GATE, REGISTRY
from proxy.server import VERSION
from .evidence import assessment_results

DEPLOY = "deploy_release"
RELEASE = {"version": "v1", "target": "staging"}
OPA_LIMIT = "30"  # Seconds. The proxy's default of one second fails the demo on a slow start of OPA.
REPLY_LIMIT = 60


def exercise(out, human, expected, dispatched):
    key = secrets.token_bytes(32)
    ids = count(1)
    audit, log = out / "audit.jsonl", out / "dispatch.jsonl"
    command = [sys.executable, "-B", "-m", "proxy.server", human, "release-agent", audit,
               sys.executable, "-B", "demo/mock_corp_mcp.py", log]
    with subprocess.Popen(command, cwd=GATE, env=dict(os.environ, MCP_APPROVAL_KEY=key.hex(), MCP_OPA_TIMEOUT_SECONDS=OPA_LIMIT),
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as proc:
        def rpc(method, **params):
            msg = dict(jsonrpc="2.0", method=method, params=params)
            if method == "notifications/initialized":
                print(json.dumps(msg), file=proc.stdin, flush=True)
                return
            msg["id"] = next(ids)
            print(json.dumps(msg), file=proc.stdin, flush=True)
            if not select.select([proc.stdout], [], [], REPLY_LIMIT)[0]:
                proc.kill()
                raise TimeoutError(f"No reply to {method}")
            reply = json.loads(proc.stdout.readline())
            if reply["id"] != msg["id"] or reply["jsonrpc"] != "2.0":
                raise ValueError("unexpected RPC response")
            return reply

        init = rpc("initialize", protocolVersion=VERSION, capabilities={},
                   clientInfo={"name": "demo", "version": "1"})
        session = init["result"]["_meta"]["session_id"]
        rpc("notifications/initialized")

        def check(label, tool, args, verdict, reason=None, token=None):
            method = "tools/call" if tool else "tools/list"
            params = dict(name=tool, arguments=args) if tool else {}
            meta = {"_meta": {"approval": token}} if token else {}
            reply = rpc(method, **params, **meta)
            result = reply.get("result", {})
            if not tool:
                names = ["read_ticket"] + ([DEPLOY] if human == "employee-017" else [])
                seen = [t["name"] for t in result.get("tools", [])]
                label = "list " + ", ".join(seen)
                ok = sorted(seen) == sorted(names)
            elif verdict == "allow":
                ok = bool(result.get("content")) and not result.get("isError")
                dispatched.append(params)
            else:
                ok = reply.get("error", {}).get("message") == verdict
            wanted = dict(session_id=session, method=method, tool=tool, verdict=verdict,
                          action=CATALOG[tool]["action"] if tool else method,
                          actor_chain=[dict(type="human", id=human), dict(type="agent", id="release-agent")],
                          args_sha256=args_sha256(args), policy_revision=REGISTRY["policy_revision"])
            if token and reason != "INVALID_APPROVAL":
                wanted.update(approver=token["approver"], evaluation_id=token["evaluation_id"],
                              justification=token["justification"])
            arrived = [parse(line) for line in log.read_bytes().splitlines()]
            expected.append((human, label, wanted, reason, ok and arrived == dispatched))

        check("discovery", "", {}, "allow")
        token = issue(key, session, DEPLOY, RELEASE, "change-manager", "Reviewed synthetic change")
        if human == "employee-042":
            check("ticket", "read_ticket", {"ticket": "T-1"}, "allow")
            check("outside scope", DEPLOY, RELEASE, "deny", "AGENT_HUMAN_SCOPE_EXCEEDED", token)
        else:
            check("no approval", DEPLOY, RELEASE, "require_approval", "AGENT_APPROVAL_REQUIRED")
            check("argument swap", DEPLOY, dict(RELEASE, target="production"), "deny", "INVALID_APPROVAL", token)
            check("approved release", DEPLOY, RELEASE, "allow", token=token)
            check("replay", DEPLOY, RELEASE, "deny", "INVALID_APPROVAL", token)
        extra, _ = proc.communicate(timeout=REPLY_LIMIT)
        if extra or proc.returncode:
            raise RuntimeError("proxy failed")


def run(out):
    start = time.time()
    out.mkdir(parents=True, exist_ok=False)
    (out / "dispatch.jsonl").touch()
    expected, dispatched = [], []
    for human in ("employee-042", "employee-017"):
        exercise(out.resolve(), human, expected, dispatched)
    doc, passed = assessment_results(out, start, expected, dispatched)
    path = out / "oscal-assessment-results.json"
    path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    print(f"OSCAL 1.2.2  {path}")
    if not passed:
        raise SystemExit("Assessment failed. Inspect the audit and dispatch logs.")


if __name__ == "__main__":
    run(Path(sys.argv[1]) if sys.argv[1:] and sys.argv[1] else Path("build") / secrets.token_hex(6))
