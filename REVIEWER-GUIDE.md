# Five-minute reviewer guide

**Would you approve a change to the S3 log bucket because A.8.24 is marked `satisfied`?** Follow the two records behind that question and make your own decision.

Read along on GitHub or [clone the repository](README.md#verify-the-repository) and run the commands from its root. The main walkthrough uses Conftest and Python 3. It reads committed fixtures and makes no AWS requests.

## 1. Risk

A service writes access logs to a second bucket. Someone reviewing only the primary bucket could miss sensitive information in the logs. Start with the [logging destination](engineering/compliance-pipeline/terraform/main.tf) and identify both resources, `primary` and `log`.

## 2. Requirement

Find A.8.24 in the [Statement of Applicability](portfolio/soa.md#a8-technological-controls-34-of-34-applicable). The [cryptography template](isms-templates/cryptography-management-and-key-control.md) covers several uses of encryption. For this demonstration, the acceptance criterion is specific. **Every planned S3 bucket must have an explicit encryption configuration that references it.**

## 3. Implementation

Open [Terraform](engineering/compliance-pipeline/terraform/main.tf) and find the two `aws_s3_bucket_server_side_encryption_configuration` resources. Follow their `bucket` references. Then read [the SC-28 policy](engineering/compliance-pipeline/policies/sc28_encryption_aws.rego). It looks for a matching reference for each bucket. The rule checks the reference, so a pass alone says nothing about the selected algorithm.

## 4. Test

First run the [passing plan](engineering/compliance-pipeline/plan.json). Expect two passing checks.

```bash
pipeline=engineering/compliance-pipeline
conftest test --policy "$pipeline/policies" --namespace compliance.sc28_aws "$pipeline/plan.json"
```

In the same shell, run the [broken plan](engineering/compliance-pipeline/evidence/plan-broken-sc28.json). Both encryption resources are absent. **Expect exit code 1 and two SC-28 failures** naming `aws_s3_bucket.log` and `aws_s3_bucket.primary`. A missing executable or unreadable file would be a different failure.

```bash
conftest test --policy "$pipeline/policies" --namespace compliance.sc28_aws "$pipeline/evidence/plan-broken-sc28.json"
```

## 5. Evidence

Now open the collector's [OSCAL finding](site/assets/learning-artifacts/applied-oscal/assessment-results-sample.json#L980-L1024) for `A.8.24_obj`. Follow its `related-observations` UUID to the [observation](site/assets/learning-artifacts/applied-oscal/assessment-results-sample.json#L332-L378). The description identifies the thing that passed.

```bash
sample=site/assets/learning-artifacts/applied-oscal/assessment-results-sample.json
grep -A 5 '"target-id": "A.8.24_obj"' "$sample"
grep -A 1 '"title": "A.8.24 Use of cryptography automated check"' "$sample"
python3 -B evidence-collector/oscal.py --validate "$sample"
```

The observation reports trusted HTTPS certificates with at least **64 days** remaining. It was collected on 4 December 2026 at 10:50 UTC and expired 24 hours later. The local validator checks document structure and references. [CI](.github/workflows/checks.yml) also validates the pinned NIST schema.

## 6. Assessment

| Record | Decision | Basis |
|---|---|---|
| Passing Terraform plan | Accept for this plan check | Each bucket has a matching encryption resource. |
| Broken Terraform plan | Reject | Both references are missing. |
| Historical TLS observation | Accept for its recorded time and scope | The endpoints passed certificate verification. The evidence window has since closed. |

The plan test and the certificate observation share `ART-63572055` in [traceability.json](traceability.json). They have different evidence IDs and cover different systems. The collector did not assess the Terraform plan.

## 7. Limitation

**Withhold sign-off on the live bucket.** The [AWS environment](engineering/compliance-pipeline/CASE-STUDY.md) was torn down. For a live review, request the deployed bucket configuration and encryption evidence for the stored objects in scope. Record the resource identifiers and collection time so someone else can check the same claim.

## Try the method on another decision

- **[Operational assurance](evidence-collector/CASE-STUDY.md).** What happens one second below the TLS renewal threshold? Compare certificate lifetime with the freshness of the evidence.
- **[Agent authorization](engineering/mcp-policy-gate/CASE-STUDY.md).** Can an analyst deploy through a more powerful agent? With Make, Python 3 and OPA 1.x, compare the proxy's decisions with the mock server's independent log.

```bash
review_dir=$(mktemp -d)
make -C engineering/mcp-policy-gate demo OUT="$review_dir/run"
wc -l "$review_dir/run/audit.jsonl" "$review_dir/run/dispatch.jsonl"
grep -F AGENT_HUMAN_SCOPE_EXCEEDED "$review_dir/run/audit.jsonl"
cat "$review_dir/run/dispatch.jsonl"
python3 -B evidence-collector/oscal.py --validate "$review_dir/run/oscal-assessment-results.json"
```

Expect eight decisions and two mock calls, one ticket read and one approved release to staging. The analyst's denied request adds no call. The [runtime test](engineering/mcp-policy-gate/tests/test_demo.py) also checks that a duplicate dispatch or altered verdict invalidates the simulated finding.

[Portfolio overview](README.md) · [Engineering projects](engineering/README.md) · [Governance documents](portfolio/index.md)
