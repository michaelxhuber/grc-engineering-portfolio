# A.8.24 · How long can a reviewer rely on a passing TLS check?

A certificate has exactly 14 days of validity left. The collector accepts it. Run the same check one second later and it fails. The original observation still has almost 24 hours left in its evidence window. How can both decisions be right?

## 1. Risk

An operator might rely on an earlier pass while a certificate crosses the renewal threshold. The reviewer needs the endpoint scope, the observation time and the rule used to judge the result.

## 2. Requirement

The [cryptography control](../isms-templates/cryptography-management-and-key-control.md) (`ART-63572055`) covers data in transit and at rest. For TLS I require a trusted certificate with at least 14 full days left on every listed web endpoint. The 14-day threshold and 24-hour evidence window are project choices.

## 3. Implementation

In [collect.py](collect.py), `cryptography()` reads the Tailscale Serve web inventory. It connects to each listed endpoint, uses the system trust store and checks the requested hostname. The check requires at least one endpoint. The shortest remaining lifetime determines whether all certificates meet the threshold.

## 4. Test

The [offline TLS test](test_collect.py) holds the clock fixed and changes the certificate expiry time. It also exercises failed and missing probes.

| Fixture | Expected result | Why |
|---|---|---|
| Trusted certificate with exactly 14 days left | `pass` | It meets the threshold. |
| Expiry one second earlier | `fail` | Only 13 full days remain. |
| Certificate verification error | `fail` | Trust could not be established. |
| Empty inventory or failed inventory command | `fail` | There is no usable endpoint observation. |

## 5. Evidence

The collector also ran against a synthetic host. The [OSCAL observation](sample/oscal-assessment-results.json#L382-L428 "A.8.24 Use of cryptography automated check") in that sample records **60 days** of remaining certificate validity at 12:00 UTC on 15 January 2026. Its evidence window ends 24 hours later. The [linked finding](sample/oscal-assessment-results.json#L1142-L1188 "A.8.24 trust and expiry of served TLS certificates: pass") records `satisfied` for `A.8.24.tls-certificates`, the part of A.8.24 that this check covers. Host, certificate and dates are invented. The sample shows the format and the decision, not a real endpoint.

## 6. Assessment

**The certificate threshold and the evidence window answer different questions.** The first determines whether the endpoint passes at collection time. The second limits how long the observation can support a review. A new measurement can fail before the older observation expires.

The [OSCAL generator](oscal.py) links each finding to an observation and records the source register's SHA-256 digest. It maps `pass` to `satisfied` and both `fail` and `stale` to `not-satisfied`. A saved file retains its original result after the window closes.

## 7. Limitation

Request a fresh observation for a current TLS decision. For encryption at rest, inspect the [S3 plan check](../engineering/compliance-pipeline/CASE-STUDY.md) and obtain separate evidence of the deployed state. The [traceability records](../traceability.json) distinguish those two checks.

## Reproduce the boundary offline

Run these tests from the repository root with Python 3.10 or later. They use fixtures for the host, certificate, clock and GitHub responses. No host configuration or credentials are required.

```bash
python3 -B -m unittest discover -s evidence-collector -p test_collect.py -v \
  -k test_cryptography_tls_trust_and_expiry \
  -k test_squash_merge_requires_independent_approval
python3 -B -m unittest discover -s evidence-collector -p test_oscal.py -v \
  -k test_fail_closed_status_and_freshness_expiry_mapping \
  -k test_builds_valid_oscal_122_document_with_referential_integrity
```

Expect two passing tests per command. The first pair checks [how the collector handles good and bad inputs](test_collect.py). The second pair checks [how a separate synthetic register becomes OSCAL](test_oscal.py).

## A second example · A merged change without approval

The [Change Control Procedure](../isms-templates/change-control-procedure.md) (`ART-AEDD4A08`, A.8.32) raises a similar question. Once you have matched a commit to a merged pull request, can you show that a separate reviewer approved the final revision?

For each first-parent commit on `main` in the last 30 days, `change_management()` looks for one matching merged PR. The test removes the approval, changes the approved commit or moves the review past merge time. Each case still has a merged PR. Each fails the approval check.

The [collector guide](README.md#what-counts-as-evidence) describes the GitHub permissions, matching rules and limits. A recorded approval cannot tell you how thoroughly someone reviewed the change. In the synthetic sample, the invented change has such an approval.

[Five-minute reviewer guide](../REVIEWER-GUIDE.md) · [All 16 collector checks](README.md#what-it-checks) · [Portfolio overview](../README.md)
