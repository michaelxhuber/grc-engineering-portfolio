"""Run one fixed Rego query per request. Undefined or malformed results deny."""
import os
from pathlib import Path
import subprocess

from .canonicalize import canonical, parse

GATE = Path(__file__).resolve().parents[1]
AGENT = GATE.parent / "grc-labs/grc-policy-as-code/agent"
DATA = AGENT / "data/data.json"
TOOLS = GATE / "policy/data/tool_catalog.json"
REGISTRY = parse(DATA.read_bytes())["nsl"]["agent"]["registry"]
CATALOG = parse(TOOLS.read_bytes())["mcp"]["tool_catalog"]
OPA = ["opa", "eval", "--stdin-input", "--fail", "--format=values",
       "-d", AGENT / "policies", "-d", DATA, "-d", GATE / "policy/mcp_gate.rego", "-d", TOOLS]

# An evaluation takes about 50 ms, but a busy computer can need several hundred.
# The demo and the tests allow more time, so that their result doesn't depend on the speed of the computer.
OPA_TIMEOUT_SECONDS = float(os.environ.get("MCP_OPA_TIMEOUT_SECONDS", "1"))
if not 0 < OPA_TIMEOUT_SECONDS <= 60:
    raise ValueError("MCP_OPA_TIMEOUT_SECONDS must be more than 0 and at most 60")


def strings(value):
    return isinstance(value, list) and all(isinstance(s, str) for s in value)


def evaluate(context, listing=False):
    query = "data.mcp.gate.exposed_tools" if listing else "data.mcp.gate.result"
    deny = dict(verdict="deny", reason_codes=["OPA_ERROR"])
    try:
        proc = subprocess.run([*OPA, query], input=canonical(context), capture_output=True,
                              check=True, timeout=OPA_TIMEOUT_SECONDS)
        values = parse(proc.stdout)
        if not isinstance(values, list) or len(values) != 1:
            return deny
        result = values[0]
        if listing:
            if strings(result) and set(result) <= CATALOG.keys():
                return dict(verdict="allow", exposed_tools=result, reason_codes=[])
            return deny
        if (not isinstance(result, dict) or result.get("verdict") not in ("allow", "deny", "require_approval")
                or result.get("policy_revision") != REGISTRY["policy_revision"]
                or not strings(result.get("reason_codes")) or not strings(result.get("exposed_tools"))):
            return deny
        if result["verdict"] == "allow" and (
                result.get("decision_outcome") != "allow" or result["reason_codes"]
                or context["mcp"]["tool"] not in result["exposed_tools"]):
            return deny
        return result
    except subprocess.TimeoutExpired:
        return dict(verdict="deny", reason_codes=["OPA_TIMEOUT"])
    except (OSError, subprocess.SubprocessError, ValueError, RecursionError, KeyError, TypeError):
        return deny
