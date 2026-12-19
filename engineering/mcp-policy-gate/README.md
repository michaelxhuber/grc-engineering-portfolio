# MCP Policy Gate

Fail-closed policy contract (PR 1 of 3) enforcing [`isms-templates/ai-agent-governance-control.md`](../../isms-templates/ai-agent-governance-control.md) (`ART-AF60662E`, Operations 1–5 and 7) at the Model Context Protocol (MCP) tool-call boundary.

## Design

- **Single source of truth (no duplicated verdict logic):** `policy/mcp_gate.rego` imports `data.nsl.agent.decision` and `data.nsl.agent.agent_authorization` from [`engineering/grc-labs/grc-policy-as-code/agent/policies/`](../grc-labs/grc-policy-as-code/agent/policies/).
- **Closed human-attribution & scope-intersection boundary (`Op 1–2`):** `agent_authorization.rego` requires every originating human in `actor_chain` to exist in `registry.humans` with `registered == true`, and enforces `effective_scope = human.assigned_scopes ∩ agent.assigned_scopes`. An analyst without `production.change` cannot escalate via `release-agent`.
- **Minimal verb surface (`Op 7`):** `mcp.gate.exposed_tools` filters `tools/list` so unlisted or unauthorized verbs are never exposed to the agent.
- **TOCTOU digest binding (`Op 3`):** High-impact tool calls (`deploy_release`) require an independent human approval bound to the request's canonical 64-hex `args_sha256`. Any mismatch resolves to `deny` (`MCP_APPROVAL_ARGS_MISMATCH`).
- **Fail-closed default:** `default verdict := "deny"`.

## Honest scope & coverage (`partial`)

- **Implemented in PR 1 (`policy-only`):** OPA/Rego policy contract, minimal-verb `tool_catalog.json`, and 16 adversarial `opa test` cases.
- **Planned in PR 2–3:** Fail-closed Python stdio MCP proxy (`zero dispatch` on deny/timeout/audit failure), signed short-lived approval tokens, and NIST OSCAL 1.2.2 Assessment Results (`Op 10`).
- **Explicitly out of scope for a local stdio proxy:** Non-bypassable network egress proxy (`Op 8`) and microVM code-execution isolation (`Op 11`).

## Run policy tests

From the repository root:

```bash
opa test \
  engineering/grc-labs/grc-policy-as-code/agent/policies \
  engineering/grc-labs/grc-policy-as-code/agent/data/data.json \
  engineering/grc-labs/grc-policy-as-code/agent/scenarios/scenarios.json \
  engineering/mcp-policy-gate/policy/mcp_gate.rego \
  engineering/mcp-policy-gate/policy/mcp_gate_test.rego \
  engineering/mcp-policy-gate/policy/data/tool_catalog.json \
  --fail-on-empty -v
```
