# Synthetic CI Gate Verification

Record type: synthetic implementation summary

Operational assurance evidence: no

## Implemented gate

The path-scoped GitHub Actions workflow:

- pins the Ubuntu runner, GitHub Actions by immutable commit SHA, Node.js 25.2.1, Terraform 1.15.8, OPA 1.18.2, Conftest 0.68.2, and Playwright 1.61.1;
- verifies downloaded OPA and Conftest release assets with SHA-256 checksums;
- runs Terraform formatting, validation, plan generation, OPA tests, and Conftest evaluation;
- builds the agent policy to Wasm and checks CLI/Wasm parity;
- rebuilds the static portfolio, runs its structural tests, and exercises the Control Room in pinned headless Chromium;
- writes a machine-readable CI decision record under `if: always()`;
- uploads only JSON result records, never Terraform plan files.

## Claim boundary

The workflow is authored and locally reviewable. No successful or failed GitHub-hosted run, required status check, merge block, or branch-protection change is claimed until the workflow is exercised in a pull request.
