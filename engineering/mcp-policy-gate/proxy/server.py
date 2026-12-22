"""One trusted launch per human/agent pair. Serve serial MCP requests over stdio."""
import os
import secrets
import stat
import subprocess
import sys
import time

from .approvals import consume
from .canonicalize import args_sha256, canonical, parse
from .evaluator import CATALOG, REGISTRY, evaluate

VERSION = "2025-11-25"
INFO = {"name": "mcp-policy-gate", "version": "1"}


class RPCError(Exception):
    pass


def audit(path, record):
    try:
        flags = os.O_WRONLY | os.O_CREAT | os.O_APPEND | os.O_NOFOLLOW | os.O_NONBLOCK
        with os.fdopen(os.open(path, flags, 0o600), "ab") as log:
            if not stat.S_ISREG(os.fstat(log.fileno()).st_mode):
                raise OSError("expected regular audit file")
            log.write(canonical(dict(record, timestamp=time.time())) + b"\n")
            log.flush()
            os.fsync(log.fileno())
    except OSError:
        raise RPCError(-32001, "audit unavailable") from None


class Gate:
    def __init__(self, human, agent, log, key, upstream):
        self.human, self.agent, self.log = human, agent, log
        self.key, self.upstream = key, upstream
        self.session, self.used = secrets.token_hex(16), set()
        self.initialized = self.ready = self.connected = False

    def policy_input(self, method, tool, digest):
        # Rego requires a typed request even for discovery. Only the catalog binds verbs.
        spec = CATALOG.get(tool, {})
        action, scope = spec.get("action", method), spec.get("required_scope", method)
        request = dict(action=action, requested_scope=scope, modifies_own_controls=False,
                       model_route="nsl-private", data_classification="internal",
                       task_sensitivity="high-impact" if spec.get("impact") == "high" else "routine")
        chain = [dict(type="human", id=self.human), dict(type="agent", id=self.agent)]
        tier = REGISTRY["agents"].get(self.agent, {}).get("autonomy_tier", "unknown")
        return dict(agent_id=self.agent, actor_chain=chain, claimed_autonomy_tier=tier,
                    evaluation_id=secrets.token_hex(16), request=request,
                    mcp=dict(tool=tool, args_sha256=digest))

    def dispatch(self, rid, method, params):
        listing = method == "tools/list"
        tool = "" if listing else params.get("name")
        args = {} if listing else params.get("arguments", {})
        meta = params.get("_meta", {})
        if not (isinstance(tool, str) and isinstance(args, dict) and isinstance(meta, dict)):
            raise RPCError(-32602, "invalid params")
        digest = args_sha256(args)
        context = self.policy_input(method, tool, digest)
        approval = {}
        try:
            if not listing and "approval" in meta:
                approval = consume(meta["approval"], self.key, self.session, tool, digest,
                                   self.human, self.agent, self.used)
                context.update(approval=approval, evaluation_id=approval["evaluation_id"])
        except (ValueError, KeyError, TypeError):
            decision = dict(verdict="deny", reason_codes=["INVALID_APPROVAL"])
        else:
            decision = evaluate(context, listing)
        verdict = decision["verdict"]
        record = dict(session_id=self.session, actor_chain=context["actor_chain"],
                      evaluation_id=context["evaluation_id"], method=method,
                      action=context["request"]["action"], tool=tool, args_sha256=digest,
                      policy_revision=REGISTRY["policy_revision"], approver=approval.get("approver"),
                      justification=approval.get("justification"), verdict=verdict,
                      reason_codes=decision["reason_codes"])
        audit(self.log, record)
        if verdict != "allow":
            raise RPCError(-32000, verdict)
        if not self.connected:
            init = self.send("initialize", dict(protocolVersion=VERSION, capabilities={}, clientInfo=INFO), 0)
            if init["protocolVersion"] != VERSION:
                raise RPCError(-32603, "unsupported upstream version")
            self.send("notifications/initialized", {})
            self.connected = True
        if listing:
            tools = self.send(method, {}, rid)["tools"]
            return {"tools": [t for t in tools if t["name"] in decision["exposed_tools"]]}
        # Evaluation, fsync or the handshake may have exhausted the token lifetime.
        if approval and time.time() >= approval["expires"]:
            audit(self.log, dict(record, verdict="deny", reason_codes=["APPROVAL_EXPIRED"]))
            raise RPCError(-32000, "deny")
        return self.send(method, dict(name=tool, arguments=args), rid)

    def send(self, method, params, rid=None):
        message = dict(jsonrpc="2.0", method=method, params=params)
        if rid is not None:
            message["id"] = rid
        self.upstream.stdin.write(canonical(message) + b"\n")
        self.upstream.stdin.flush()
        if rid is not None:
            response = parse(self.upstream.stdout.readline())
            if response["jsonrpc"] != "2.0" or response["id"] != rid:
                raise RPCError(-32603, "invalid upstream response")
            return response["result"]

    def handle(self, rid, method, params):
        if method == "initialize" and not self.initialized:
            self.initialized = True
            return dict(protocolVersion=VERSION, serverInfo=INFO, capabilities={"tools": {}},
                        _meta={"session_id": self.session})
        if method == "ping":
            return {}
        if method not in ("tools/list", "tools/call"):
            raise RPCError(-32601, "method not found")
        if not self.ready:
            raise RPCError(-32002, "initialize first")
        return self.dispatch(rid, method, params)

    def serve(self):
        for line in sys.stdin.buffer:
            reply = dict(jsonrpc="2.0", id=None)
            try:
                msg = parse(line)
                if (not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0"
                        or not isinstance(msg.get("method"), str)):
                    raise RPCError(-32600, "invalid request")
                if "id" not in msg:  # Never dispatch a tool from a notification.
                    if msg["method"] == "notifications/initialized" and self.initialized:
                        self.ready = True
                    continue
                if type(msg["id"]) not in (str, int) or not isinstance(msg.get("params", {}), dict):
                    raise RPCError(-32600, "invalid request")
                reply["id"] = msg["id"]
                reply["result"] = self.handle(msg["id"], msg["method"], msg.get("params", {}))
            except RPCError as error:
                reply["error"] = dict(code=error.args[0], message=error.args[1])
            except (ValueError, RecursionError):
                reply["error"] = dict(code=-32700, message="parse error")
            except (KeyError, TypeError, OSError):
                reply["error"] = dict(code=-32603, message="upstream error")
            sys.stdout.buffer.write(canonical(reply) + b"\n")
            sys.stdout.buffer.flush()


if __name__ == "__main__":
    human, agent, log, *command = sys.argv[1:]
    key = bytes.fromhex(os.environ.pop("MCP_APPROVAL_KEY"))
    if len(key) < 32 or not command:
        sys.exit("Expected a 32-byte signing key and upstream command")
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as upstream:
        Gate(human, agent, log, key, upstream).serve()
