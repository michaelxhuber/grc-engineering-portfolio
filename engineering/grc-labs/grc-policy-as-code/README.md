# GRC Policy-as-Code Foundation

This project implements a synthetic control chain. Source exercises and learning notes stay in the private knowledge vault:

```text
control requirement
  → Terraform configuration
  → Terraform plan JSON
  → Rego policy decision
  → Conftest/CI enforcement point
  → synthetic policy-result record
  → remediation
```

OPA is the decision engine in this implementation. It is not synonymous with GRC Engineering: GRC Engineering is the broader practice of expressing requirements as reliable systems, integrations, tests, evidence, and operating feedback.

## Safety boundary

- No AWS account, live resource, credential, approval system, or production agent is used.
- `terraform plan` runs with fake process-local credentials and provider checks disabled.
- Nothing runs `terraform apply`.
- Binary plans and plan JSON remain temporary and gitignored because they can contain sensitive values.
- Retained JSON files are **synthetic policy-evaluation records**, not operational assurance evidence.

## Tested toolchain

| Tool | Pinned/tested version | Note |
|---|---:|---|
| Terraform CLI | 1.15.8 | Pinned in `required_version` |
| OPA CLI | 1.18.2 | Rego unit tests and Wasm compilation |
| Conftest | 0.68.2 | Homebrew build reports `Conftest: dev` |
| OPA embedded in Conftest | 1.15.2 | Disclosed because it differs from the standalone CLI |
| `@open-policy-agent/opa-wasm` | 1.10.0 | Browser and Node Wasm evaluation |
| Node.js | 25.2.1 | JavaScript parity checks |
| npm | 11.7.0 | Exact dependency lock generation |

The AWS provider version is locked by `terraform/.terraform.lock.hcl` after initialization.

## Foundation controls

The synthetic S3 configuration implements:

- SC-28: server-side encryption at rest.
- AC-3: all four S3 public-access-block settings.
- CM-6: required tags and enabled versioning.
- AU-3: S3 server-access-log generation to a separately controlled log bucket.
- AU-6: supported only as a future analysis input; this lab does not implement log review, correlation, alerting, or operational follow-up.

Three Rego packages make the first three control groups enforceable across root and child modules while ignoring data sources. Access-log generation is configured and visible in the plan, but it is not yet a fourth policy package and does not establish AU-6 review or analysis; that boundary is deliberate so the project completes and explains the supplied three-policy learning arc before expanding it.

## Run the foundation

```bash
cd engineering/grc-labs/grc-policy-as-code
./scripts/run-foundation-checks.sh
```

The script:

1. formats and validates Terraform;
2. runs `opa test --fail-on-empty`;
3. creates a temporary Terraform plan and JSON representation;
4. checks the compliant plan with Conftest;
5. creates four temporary, deliberately broken plan variants;
6. confirms encryption, public-access, tagging, and versioning failures are denied;
7. writes only `evidence/terraform-policy-results.json`, including a sanitized failure record if the gate stops early.

## Agent policy parity

After installing the exact JavaScript dependency:

```bash
npm ci
./scripts/build-agent-wasm.sh
node scripts/check-agent-parity.mjs
```

The browser gate now lives in the knowledge vault at `04_outputs/site/test-control-room-browser.mjs`. That gate tests the generated site. [GitHub Actions](../../../.github/workflows/checks.yml) runs the Rego tests of the agent policy. Run the Terraform checks and the Wasm parity check yourself with the commands above.

The agent policy produces one decision contract with `allow`, `require_approval`, or `deny`. `deny` overrides approval. Approval never permits self-modification or an unapproved route for sensitive institutional judgment.

## Explain one control before calling it mastered

For SC-28:

- **Input:** Terraform plan JSON containing configuration references and planned values.
- **Rule:** every S3 bucket must have a matching encryption configuration.
- **Decision:** OPA returns no denial for compliant input or a stable `SC28_ENCRYPTION_REQUIRED` denial.
- **Enforcement point:** Conftest exits non-zero in the local script.
- **Evidence chain:** control requirement → Terraform resource → plan digest → policy result → retained synthetic decision record.

The implementation can be working while the learning status remains unmastered. Mastery requires being able to reconstruct that chain without relying on the README.
