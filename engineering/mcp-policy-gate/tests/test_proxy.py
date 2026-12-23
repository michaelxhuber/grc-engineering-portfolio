"""Exercise the stdio boundary and count calls in the upstream process."""
import hashlib
import json
import os
import secrets
import select
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

GATE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GATE))
from proxy.approvals import issue
from proxy.evaluator import REGISTRY
from proxy.server import Gate, RPCError, VERSION

DEPLOY = "deploy_release"
ARGS = {"version": "v1", "target": "staging"}


def records(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


class ProxyTests(unittest.TestCase):
    def setUp(self):
        self.key = secrets.token_bytes(32)

    @contextmanager
    def proxy(self, human="employee-017", agent="release-agent", bad_audit=False, opa=None,
              opa_limit="30"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.audit = root if bad_audit else root / "audit.jsonl"
            dispatch = root / "dispatch.jsonl"
            dispatch.touch()
            env = dict(os.environ, MCP_APPROVAL_KEY=self.key.hex(), MCP_OPA_TIMEOUT_SECONDS=opa_limit)
            if opa is not None:
                env["PATH"] = tmp  # Empty directory simulates a missing binary.
                if opa:
                    stub = root / "opa"
                    stub.write_text(f"#!/bin/sh\n{opa}\n")
                    stub.chmod(0o700)
            command = [sys.executable, "-B", "-m", "proxy.server", human, agent, self.audit,
                       sys.executable, "-B", "demo/mock_corp_mcp.py", dispatch]
            self.expected, self.seq = [], 0
            with subprocess.Popen(command, cwd=GATE, env=env, stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE, text=True) as self.proc:
                try:
                    init = self.rpc("initialize", protocolVersion="2025-11-25", capabilities={},
                                    clientInfo={"name": "tests", "version": "1"})
                    self.session = init["result"]["_meta"]["session_id"]
                    self.rpc("notifications/initialized")
                    yield
                    self.assertEqual(self.proc.communicate(timeout=60)[0], "")
                    self.assertEqual(self.proc.returncode, 0)
                finally:
                    if self.proc.poll() is None:
                        self.proc.kill()
            # Check after EOF so even a delayed or duplicate dispatch fails the test.
            self.assertEqual(records(dispatch), self.expected)

    def rpc(self, method, **params):
        message = {"jsonrpc": "2.0", "method": method, "params": params}
        if not method.startswith("notifications/"):
            self.seq += 1
            message["id"] = self.seq
        print(json.dumps(message), file=self.proc.stdin, flush=True)
        if "id" in message:
            self.assertTrue(select.select([self.proc.stdout], [], [], 60)[0], "no response")
            reply = json.loads(self.proc.stdout.readline())
            self.assertEqual((reply["jsonrpc"], reply["id"]), ("2.0", self.seq))
            return reply

    def approval(self, who="change-manager"):
        return issue(self.key, self.session, DEPLOY, ARGS, who, "Checked release plan")

    def call(self, tool=DEPLOY, args=ARGS, token=None, error="deny"):
        params = {"name": tool, "arguments": args}
        meta = {"_meta": {"approval": token}} if token is not None else {}
        reply = self.rpc("tools/call", **params, **meta)
        if error:
            self.assertEqual(reply["error"]["message"], error)
        else:
            self.assertIn("result", reply, records(self.audit)[-1]["reason_codes"])
            self.assertFalse(reply["result"].get("isError"))
            self.expected.append(params)

    def test_unknown_human(self):
        with self.proxy("unknown-human"):
            self.assertEqual(self.rpc("tools/list")["result"]["tools"], [])
            self.call("read_ticket", {})
            self.assertIn("AGENT_ACTOR_CHAIN_INVALID", records(self.audit)[-1]["reason_codes"])

    def test_scope_intersection(self):
        with self.proxy("employee-042"):
            tools = self.rpc("tools/list")["result"]["tools"]
            self.assertEqual([t["name"] for t in tools], ["read_ticket"])
            self.call(token=self.approval())
            self.assertIn("AGENT_HUMAN_SCOPE_EXCEEDED", records(self.audit)[-1]["reason_codes"])

    def test_unlisted_and_unapproved(self):
        with self.proxy():
            tools = self.rpc("tools/list")["result"]["tools"]
            self.assertCountEqual([t["name"] for t in tools], ["read_ticket", DEPLOY])
            self.call("delete_database")
            self.assertIn("MCP_TOOL_NOT_EXPOSED", records(self.audit)[-1]["reason_codes"])
            self.call(error="require_approval")
            self.call(token={"status": "approved"})

    def test_bad_arguments_and_forged_identity(self):
        with self.proxy("employee-042"):
            self.call("read_ticket", [], error="invalid params")
            reply = self.rpc("tools/call", name=DEPLOY, arguments=ARGS, _meta={
                "approval": self.approval(), "actor_chain": [{"type": "human", "id": "employee-017"}]})
            self.assertEqual(reply["error"]["message"], "deny")
            self.assertIn("AGENT_HUMAN_SCOPE_EXCEEDED", records(self.audit)[-1]["reason_codes"])

    def test_read_ticket_once(self):
        with self.proxy("employee-042", "research-agent"):
            self.call("read_ticket", {"ticket": "T-1"}, error=None)

    def test_approved_deploy_once_even_after_replay(self):
        with self.proxy():
            token = self.approval()
            self.call(args=dict(reversed(ARGS.items())), token=token, error=None)
            allowed = records(self.audit)[-1]
            self.assertEqual(allowed["approver"], "change-manager")
            expected = hashlib.sha256(b'{"target":"staging","version":"v1"}').hexdigest()
            self.assertEqual(allowed["args_sha256"], expected)
            self.call(token=token)
            self.assertEqual([r["verdict"] for r in records(self.audit)], ["allow", "deny"])
            self.assertNotIn(token["signature"], self.audit.read_text())

    def test_invalid_approvals(self):
        with self.proxy():
            with self.assertRaises(ValueError):
                issue(self.key, self.session, DEPLOY, ARGS, "change-manager", "Reviewed", ttl=301)
            with patch("time.time", return_value=1):
                expired = self.approval()
            self.call(token=expired)
            self.call(token=self.approval("employee-017"))
            self.call(token=self.approval("release-agent"))
            self.call(token=self.approval(), args={**ARGS, "target": "production"})
            self.call(token=self.approval(), tool="read_ticket")
            self.call(token={**self.approval(), "justification": "tampered"})
            unused = self.approval()
        with self.proxy():
            self.call(token=unused)

    def test_expiry_during_handshake(self):
        with tempfile.TemporaryDirectory() as tmp, patch("time.time", return_value=1000) as clock:
            log = Path(tmp) / "audit"
            gate = Gate("employee-017", "release-agent", log, self.key, None)
            self.session = gate.session
            params = dict(name=DEPLOY, arguments=ARGS, _meta={"approval": self.approval()})
            sent = []

            def handshake(method, *_):
                self.assertEqual(records(log)[0]["verdict"], "allow")  # Audit precedes first send.
                sent.append(method)
                clock.return_value += 300
                return {"protocolVersion": VERSION}

            gate.send = handshake
            with self.assertRaises(RPCError):
                gate.dispatch(1, "tools/call", params)
            self.assertEqual(sent, ["initialize", "notifications/initialized"])
            self.assertEqual(records(log)[-1]["reason_codes"], ["APPROVAL_EXPIRED"])

    def test_opa_failures(self):
        with self.proxy(opa="echo '[{}]'"):
            self.assertEqual(self.rpc("tools/list")["error"]["message"], "deny")
        allow = json.dumps([dict(verdict="allow", decision_outcome="allow", reason_codes=[],
                                 policy_revision=REGISTRY["policy_revision"],
                                 exposed_tools=[DEPLOY, "read_ticket"])])
        emit = f"echo '{allow}'\n"
        failures = {"missing": "", "malformed": "echo '{'", "undefined": "echo '[{}]'",
                    "crash": "kill -KILL $$", "exit": emit + "exit 1",
                    "timeout": emit + "exec /bin/sleep 2"}
        for case, stub in failures.items():
            with self.subTest(case=case), self.proxy(opa=stub, opa_limit="0.5" if case == "timeout" else "30"):
                self.call(token=self.approval())
                reason = "OPA_TIMEOUT" if case == "timeout" else "OPA_ERROR"
                self.assertEqual(records(self.audit)[-1]["reason_codes"], [reason])

    def test_a_busy_computer_does_not_turn_an_allowed_call_into_a_denial(self):
        opa = shutil.which("opa")
        self.assertIsNotNone(opa, "opa not found on PATH")
        with self.proxy(opa=f"/bin/sleep 1.1\nexec '{opa}' \"$@\""):
            self.assertIn("result", self.rpc("tools/list"))
            self.assertEqual(records(self.audit)[-1]["verdict"], "allow")

    def test_opa_time_limit_is_one_second_unless_a_valid_limit_is_set(self):
        for value, wanted in ((None, "1.0"), ("30", "30.0"), ("0", None), ("-1", None), ("61", None), ("nan", None),
                              ("inf", None), ("soon", None), ("", None)):
            env = {k: v for k, v in os.environ.items() if k != "MCP_OPA_TIMEOUT_SECONDS"}
            if value is not None:
                env["MCP_OPA_TIMEOUT_SECONDS"] = value
            with self.subTest(value=value):
                done = subprocess.run([sys.executable, "-B", "-c", "from proxy.evaluator import OPA_TIMEOUT_SECONDS as s; print(s)"],
                                      cwd=GATE, env=env, capture_output=True, text=True)
                self.assertEqual(done.stdout.strip() or None, wanted)
                self.assertEqual(done.returncode == 0, wanted is not None)

    def test_unwritable_audit(self):
        with self.proxy(bad_audit=True):
            self.call(token=self.approval(), error="audit unavailable")
