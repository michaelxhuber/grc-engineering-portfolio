# MCP Policy Gate

A local Model Context Protocol (MCP) stdio proxy enforces parts of [AI Agent Governance](../../isms-templates/ai-agent-governance-control.md) (`ART-AF60662E`, Operations 1–5 and 7). The mock server can read a synthetic ticket or simulate a release.

## Run the demo

From the repository root, use Make, Python 3 and OPA 1.x. The demo needs no network, accounts, API keys or Python packages.

```bash
make -C engineering/mcp-policy-gate demo
```

In under a minute, expect eight decisions and two upstream calls. Each run prints a fresh directory under `build/` containing `audit.jsonl`, `dispatch.jsonl` and `oscal-assessment-results.json`. To choose a new directory, pass `OUT=build/my-run`. Existing directories are rejected so a prior run cannot supply evidence.

The [case study](CASE-STUDY.md) explains the scenarios. The [evidence generator](demo/evidence.py) checks the replies, decisions and exact dispatches. A mismatch fails the command. CI validates the resulting OSCAL 1.2.2 Assessment Results with the same pinned NIST schema as the evidence collector.

## Design

- **Single source of truth (no duplicated verdict logic):** `policy/mcp_gate.rego` imports `data.nsl.agent.decision` and `data.nsl.agent.agent_authorization` from [`engineering/grc-labs/grc-policy-as-code/agent/policies/`](../grc-labs/grc-policy-as-code/agent/policies/).
- **Closed human-attribution & scope-intersection boundary (`Op 1–2`):** `agent_authorization.rego` requires every originating human in `actor_chain` to exist in `registry.humans` with `registered == true`, and enforces `effective_scope = human.assigned_scopes ∩ agent.assigned_scopes`. An analyst without `production.change` cannot escalate via `release-agent`.
- **Minimal verb surface (`Op 7`):** `mcp.gate.exposed_tools` filters `tools/list` so unlisted or unauthorized verbs are never exposed to the agent.
- **Argument binding (Op 3)** ties an approval to the canonical `args_sha256`. The proxy rejects a changed argument before evaluation (`INVALID_APPROVAL`). Rego independently checks the digest (`MCP_APPROVAL_ARGS_MISMATCH`).
- **Fail-closed default:** `default verdict := "deny"`.

## Runtime contract

From this directory a trusted launcher runs `python3 -m proxy.server HUMAN AGENT AUDIT_FILE UPSTREAM [ARGS...]`. For example, the tests use `employee-017`, `release-agent`, and `python3 demo/mock_corp_mcp.py DISPATCH_FILE`. The launcher authenticates the actors, selects the upstream and supplies a random 32-byte key as hex in `MCP_APPROVAL_KEY`. The proxy removes that variable before starting child processes. Protect the launcher, policy files, audit directory and signer from the agent.

1. Use the [MCP 2025-11-25 handshake](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle) over newline-delimited JSON-RPC. Each process serves one session. Read `result._meta.session_id` from `initialize`, then send `notifications/initialized`.
2. The proxy filters the upstream `tools/list` through Rego. For `tools/call`, it takes the tool name and argument object from the client and derives the action and scope from the catalog.
3. For `deploy_release`, an independent signer calls `proxy.approvals.issue(key, session_id, tool, arguments, approver_id, justification)`. Put the returned object in `params._meta.approval`. The HMAC-SHA256 covers the session, tool, argument digest, decision ID, revision, approver, justification and lifetime (at most 300 seconds). Each session consumes a signed decision ID once. A restart generates a new session. Arguments hash as compact UTF-8 JSON with sorted keys and no non-finite numbers.
4. Only an explicit OPA `allow` can dispatch a call. The proxy appends and syncs a JSONL decision before forwarding. OPA errors, a timeout, a missing verdict or an audit failure block dispatch. A decision records authorization. The separate mock log proves which calls actually arrived.

The proxy waits one second for OPA. A trusted launcher can set another limit of up to 60 seconds in `MCP_OPA_TIMEOUT_SECONDS`. The demo and the tests use 30 seconds, so a slow start of OPA doesn't fail them.

This example supports serial requests and a single page of tools. It assumes trusted actor identities and an independent issuer. Coverage is partial. Op 10 covers the Assessment Results for the simulation. A non-bypassable egress proxy (Op 8) and microVM isolation (Op 11) are outside its scope.

## Run the tests

Run from the repository root with Python 3 and OPA 1.x. The [runtime suite](tests/test_proxy.py) starts both processes, creates a temporary signing key and checks the complete dispatch log after shutdown.

```bash
python3 -B -m unittest discover -s engineering/mcp-policy-gate/tests -v
opa test \
  engineering/grc-labs/grc-policy-as-code/agent/policies \
  engineering/grc-labs/grc-policy-as-code/agent/data/data.json \
  engineering/grc-labs/grc-policy-as-code/agent/scenarios/scenarios.json \
  engineering/mcp-policy-gate/policy/mcp_gate.rego \
  engineering/mcp-policy-gate/policy/mcp_gate_test.rego \
  engineering/mcp-policy-gate/policy/data/tool_catalog.json \
  --fail-on-empty -v
```
