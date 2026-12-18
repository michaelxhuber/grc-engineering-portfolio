# Synthetic Agent Policy Verification

Record type: synthetic verification summary

Operational assurance evidence: no

## Observed local result

- OPA 1.18.2 passed 37 of 37 authorization, actor-chain, autonomy-tier, routing, approval-binding, retention, decision-contract, malformed-input, and precedence tests.
- OPA compiled `data.nsl.agent.decision.result` to WebAssembly.
- The OPA CLI and OPA Wasm 1.10.0 runtime returned identical decisions for four scenarios:
  - internal read: `allow`
  - production change: `require_approval`
  - self-permission widening: `deny`
  - institutional judgment on a shared model: `deny`, with `nsl-private` recommended
- Playwright 1.61.1 exercised the generated page in headless Chromium, including keyboard scenario selection, exact decision records, JSON download, mobile layout, and reduced-motion preference.

## Claim boundary

This verifies the same Rego logic across two local evaluation runtimes and the static page that presents it. It does not demonstrate a live agent gateway, approval service, identity provider, model router, or enforcement integration.
