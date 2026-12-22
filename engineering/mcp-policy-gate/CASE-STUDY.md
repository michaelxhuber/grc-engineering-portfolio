# Can a release agent deploy for an analyst?

An analyst asks a release agent to deploy a change. The agent holds the production scope. The analyst does not. Even with a signed approval, that request must stop before it reaches the release tool.

## What the proxy enforces

The [stdio proxy](proxy/server.py) takes the human and agent identities from a trusted launcher. [Rego](policy/mcp_gate.rego) intersects their permissions and checks the agent's autonomy tier. This limits both the visible menu and direct calls to a hidden tool.

For a release, a separate signer authorizes one tool and one set of arguments in one session. Changing the target changes the argument digest. Replaying a consumed approval also fails. The proxy waits at most one second for OPA and syncs its decision to disk before forwarding. Either failure blocks the call.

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
