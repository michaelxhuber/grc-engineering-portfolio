# When does a passing control stop being good evidence?

A service has a trusted TLS certificate with exactly 14 days left. The collector accepts it. One second later, the same certificate falls below the renewal threshold. A reviewer needs to know **what was observed, when it was checked and how long the result can be used**.

## The requirement and the decision

[Cryptography Management and Key Control](../isms-templates/cryptography-management-and-key-control.md) (`ART-63572055`, A.8.24) covers several uses of cryptography. This check covers trust and expiry for served TLS endpoints. The 14-day threshold is a choice in this implementation.

In [collect.py](collect.py), `cryptography()` reads the Tailscale Serve web inventory. It connects to each listed endpoint using the system trust store and checks the certificate against the requested hostname. The check requires at least one endpoint and at least 14 full days of validity on every verified certificate.

| Input to the check | Expected result | Why |
|---|---|---|
| Trusted certificate with exactly 14 days left | `pass` | The certificate meets the threshold. |
| Same certificate with 13 days, 23 hours, 59 minutes and 59 seconds left | `fail` | Only 13 full days remain. |
| Certificate verification error | `fail` | The trust check failed. |
| Empty inventory or failed inventory command | `fail` | There is no usable observation of a served endpoint. |

**Two clocks matter.** The 14-day threshold concerns the certificate at collection time. The 24-hour freshness window concerns the age of the observation. A saved result records the original decision. A new measurement can fail before the old observation expires.

## Reproduce the boundary offline

Run these tests from the repository root with Python 3. They use fixtures for the host, certificate, clock and GitHub responses. No host configuration or credentials are required.

```bash
python3 -B -m unittest discover -s evidence-collector -p test_collect.py -v \
  -k test_cryptography_tls_trust_and_expiry \
  -k test_squash_merge_requires_independent_approval
python3 -B -m unittest discover -s evidence-collector -p test_oscal.py -v \
  -k test_fail_closed_status_and_freshness_expiry_mapping \
  -k test_builds_valid_oscal_122_document_with_referential_integrity
```

Expect two passing tests per command. The first pair checks [how the collector handles good and bad inputs](test_collect.py). The second pair checks [how a separate synthetic register becomes OSCAL](test_oscal.py).

## A second failure mode · A merged change without approval

The [Change Control Procedure](../isms-templates/change-control-procedure.md) (`ART-AEDD4A08`, A.8.32) raises a different question. Can a reviewer verify who approved the final revision?

For each first-parent commit on `main` in the last 30 days, `change_management()` looks for one matching merged pull request. The test starts with a squash merge and an independent approval of the final head. It then removes the approval, changes the approved commit or moves the review past merge time. Each case still has a merged PR. Each fails the approval check.

The [collector guide](README.md#what-counts-as-evidence) describes the GitHub permissions, matching rules and limits. A recorded approval cannot tell you how thoroughly someone reviewed the change.

## What a reviewer can inspect

1. **Register.** Each entry in `evidence-register.json` includes the control ID, decision, detail, evidence time and freshness window. A collection error becomes `fail`. A successful check based on evidence older than its window becomes `stale`.
2. **Assessment.** [The OSCAL generator](oscal.py) links findings to observations. It maps `pass` to `satisfied`. Both `fail` and `stale` become `not-satisfied`, with a separate explanation for expired evidence. The generated back matter includes the source register's SHA-256 digest.
3. **Traceability.** In [the control mappings](../traceability.json), find `A.8.24_obj` and `A.8.32_obj`. Each record names the governing template, implementation and behavioral test. The [published sample](../site/assets/learning-artifacts/applied-oscal/assessment-results-sample.json) illustrates the document format. It predates the current approval checks.

The [AWS case study](../engineering/compliance-pipeline/CASE-STUDY.md) uses the same cryptography template to examine S3 encryption in a Terraform plan. The TLS check has partial coverage and makes no claim about stored data or the state of an AWS account.

[Five-minute reviewer guide](../REVIEWER-GUIDE.md) · [All 14 collector checks](README.md#what-it-checks) · [Portfolio overview](../README.md)
