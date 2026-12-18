# AWS Compliance-as-Code Pipeline

Built from the six-week GRC Engineering Club pipeline challenge: a complete
compliance-as-code pipeline — Terraform that *implements* five NIST 800-53
controls, Rego/OPA policies that *prove* them, and a GitHub Actions gate that
*enforces* them on every pull request.


## Layout (what Week 3 expects)

```
terraform/                        # Week 1: the compliant bucket build (5 TODO controls)
policies/                         # Week 2: three Rego policies + their test specs
plan.json                         # committed `terraform show -json` of the compliant plan
evidence/                         # plan JSON + conftest results (gate artifacts)
ci/grc-gate.yml    # Week 3: the fail-closed PR gate (TODO steps)
```

## Status

- [x] Week 1 — five controls implemented in `terraform/main.tf`, `terraform validate` green, `evidence/plan.json` captured
- [x] Week 2 — `opa test policies/ -v` shows **6/6**, Conftest passes `plan.json`, SC-28 fails on `evidence/plan-broken-sc28.json`
- [x] Week 3 — `grc-gate.yml` pins Conftest v0.69.0, fail-closed, evidence upload `if: always()`. Green + red PRs opened against `main`.
- [x] Week 4 — keyless Cosign sign of `evidence.tar.gz`. `./verify-evidence.sh evidence.tar.gz` prints `CHAIN INTACT`. One-byte append fails integrity.
- [x] Week 5 — CloudTrail + Security Hub NIST 800-53 Rev. 5. 50 findings. Same-day destroy. (original private challenge PR #5)
- [x] Week 6 — OSCAL component + profile for SC-28, AC-3, CM-6, AU-3. `trestle validate` returns VALID. Case study: `CASE-STUDY.md`

## Tooling

```bash
brew install terraform opa conftest cosign
```

### Verify a signed evidence bundle (Week 4)

Download the `grc-evidence-signed` artifact from a **successful** `grc-gate` run into this directory, then:

```bash
./verify-evidence.sh evidence.tar.gz
# expected: CHAIN INTACT

cp evidence.tar.gz /tmp/tampered-evidence.tar.gz
printf 'junk' >> /tmp/tampered-evidence.tar.gz
./verify-evidence.sh /tmp/tampered-evidence.tar.gz
# expected: non-zero exit (integrity fail)
```

## Controls enforced

| NIST 800-53 | Meaning here | Implemented by | Proven by |
|---|---|---|---|
| SC-28 | Encryption at rest on both buckets | `aws_s3_bucket_server_side_encryption_configuration` | `policies/sc28_encryption_aws.rego` |
| AC-3 | All four public-access flags true | public access block resource | `policies/ac3_no_public_aws.rego` |
| CM-6 | Versioning + 4 required tags | versioning resource + provider `default_tags` | `policies/cm6_required_tags_aws.rego` |
| AU-3/AU-6 | Access logs to a dedicated log bucket | ownership controls → ACL → logging | (gate evidence artifact) |
