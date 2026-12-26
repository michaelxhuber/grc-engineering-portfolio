# Can a release agent deploy for an analyst?

An analyst asks a release agent to deploy a change. The agent holds the production scope. The analyst does not. Even with a signed approval, that request must stop before it reaches the release tool.

## What the proxy enforces

The [stdio proxy](proxy/server.py) takes the human and agent identities from a trusted launcher. [Rego](policy/mcp_gate.rego) intersects their permissions and checks the agent's autonomy tier. This limits both the visible menu and direct calls to a hidden tool.

For a release, a separate signer authorizes one tool and one set of arguments in one session. Changing the target changes the argument digest. Replaying a consumed approval also fails. The proxy waits at most one second for OPA and syncs its decision to disk before forwarding. Either failure blocks the call.

```mermaid
sequenceDiagram
  participant Client as Client (Human + Agent)
  participant Proxy as MCP Proxy (server.py)
  participant OPA as OPA Policy (mcp_gate.rego)
  participant Audit as Audit Log (audit.jsonl)
  participant Mock as Mock Server (dispatch.jsonl)

  Note over Client,Mock: 1. Analyst calls deploy_release with a signed approval
  Client->>Proxy: tools/call deploy_release (staging, signed token)
  Proxy->>Proxy: consume() verifies signature, TTL, session, digest, independence, single-use
  Proxy->>OPA: Evaluate human ∩ agent scope and exposed tools
  OPA-->>Proxy: deny (AGENT_HUMAN_SCOPE_EXCEEDED, MCP_TOOL_NOT_EXPOSED)
  Proxy->>Audit: Append and fsync decision
  Proxy-->>Client: RPC error (-32000, deny) — never forwarded

  Note over Client,Mock: 2. Release engineer submits approved staging release
  Client->>Proxy: tools/call deploy_release (staging, signed token)
  Proxy->>Proxy: consume() verifies token and marks ID used
  Proxy->>OPA: Evaluate human ∩ agent scope + approval
  OPA-->>Proxy: allow
  Proxy->>Audit: Append and fsync decision
  Proxy->>Proxy: Re-check approval expiry before forward
  Proxy->>Mock: Forward deploy_release (staging)
  Mock-->>Proxy: Tool result (recorded in dispatch.jsonl)
  Proxy-->>Client: Validated JSON-RPC result

  Note over Client,Mock: 3. Engineer swaps target to production or replays token
  Client->>Proxy: tools/call deploy_release (swapped args or reused token)
  Proxy->>Proxy: consume() rejects digest mismatch or reused ID
  Proxy->>Audit: Append and fsync deny (INVALID_APPROVAL)
  Proxy-->>Client: RPC error (-32000, deny) — never forwarded
```

## Reproduce the result

Run `make demo` in this directory with Python 3, OPA 1.x and Make. The demo supplies synthetic identities and generates temporary signing keys locally.

| Acting human | Tools listed | Calls attempted | Calls received by the mock |
|---|---|---|---|
| Analyst | `read_ticket` | Read a ticket, then request an approved release outside the analyst's scope | One ticket read |
| Release engineer | `read_ticket`, `deploy_release` | Try without approval, swap the target, submit the approved change, then replay it | One approved release |

Two listings and six calls produce eight decisions. After each request, the demo checks exactly what reached the mock. At shutdown, it checks both logs against all eight expected outcomes. A denial passes the test only when the proxy returns the expected verdict and reason and no extra call arrives.

## What the evidence covers

The [traceability record](../../traceability.json) links [ART-AF60662E](../../isms-templates/ai-agent-governance-control.md) to the [runtime test](tests/test_demo.py) and OSCAL objective `ART-AF60662E.mcp-gate`. The finding links to each observation by UUID. Evaluation IDs identify audit rows, and SHA-256 digests identify both logs. CI checks the generated Assessment Results against the pinned NIST 1.2.2 schema.

**Coverage is partial.** A satisfied finding applies to this simulation only. It assumes trusted actor identities and simulates independent approval. It provides assessment evidence for Op 10. It does not test a human oversight program or implement a non-bypassable egress proxy (Op 8) or microVM sandbox (Op 11).
