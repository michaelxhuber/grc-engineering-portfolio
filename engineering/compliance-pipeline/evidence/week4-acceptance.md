# Week 4 acceptance — 2026-08-14

| Criterion | Result |
|---|---|
| Workflow identity | `id-token: write`; no signing key stored |
| Integrity | SHA-256 of `evidence.tar.gz` matches sidecar |
| Authenticity | `cosign verify-blob` OK against pinned workflow identity + GitHub issuer |
| Negative test | `printf junk` append → exit 1 at integrity (did not reach Cosign) |
| Success output | `CHAIN INTACT` only after every check |
| Evidence retention | artifacts `grc-evidence` and `grc-evidence-signed` on run 31829891663 |

Run: run `31829891663` (original private challenge)  
PR: original private challenge PR #4

Identity on this PR run:

``engineering/compliance-pipeline/`/.github/workflows/grc-gate.yml@refs/pull/4/merge`
