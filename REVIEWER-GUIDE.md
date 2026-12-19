# Five-minute reviewer guide

**Can an analyst deploy through a more powerful agent?** Follow one request from a written rule to the tool that would carry it out. Then compare two ways to test a cryptography requirement.

You can follow the links on GitHub or run the commands from the repository root. The local walkthrough uses Python 3, Make, OPA 1.x and Conftest. The examples use synthetic data and committed fixtures.

## Minute 1 · Predict the decision

Read [AI Agent Governance, control operations 1 to 3](isms-templates/ai-agent-governance-control.md#control-operation). Compare the [registered identities](engineering/grc-labs/grc-policy-as-code/agent/data/data.json) with the [tool catalog](engineering/mcp-policy-gate/policy/data/tool_catalog.json).

The release agent has `production.change`. Analyst `employee-042` lacks that permission. Release engineer `employee-017` holds it. A manager can approve the engineer's exact request. A signature cannot give the analyst the missing permission.

## Minute 2 · Watch the proxy decide

Run the [MCP simulation](engineering/mcp-policy-gate/demo/run.py). Keep the same shell for the next step. Each run needs a fresh output directory.

```bash
review_dir=$(mktemp -d)
make -C engineering/mcp-policy-gate demo OUT="$review_dir/run"
```

Look for `outside scope` with `deny` and `PASS`. The test passes because the proxy blocked the call. The [Rego policy](engineering/mcp-policy-gate/policy/mcp_gate.rego) reuses the [agent decision](engineering/grc-labs/grc-policy-as-code/agent/policies/decision.rego). The [proxy](engineering/mcp-policy-gate/proxy/server.py) records the decision before it forwards an allowed request.

## Minute 3 · Check what actually ran

```bash
wc -l "$review_dir/run/audit.jsonl" "$review_dir/run/dispatch.jsonl"
grep -F AGENT_HUMAN_SCOPE_EXCEEDED "$review_dir/run/audit.jsonl"
cat "$review_dir/run/dispatch.jsonl"
python3 -B evidence-collector/oscal.py --validate "$review_dir/run/oscal-assessment-results.json"
```

| Evidence | What to look for |
|---|---|
| Proxy audit | Eight rows covering two tool listings and six call attempts. The analyst's release has reason `AGENT_HUMAN_SCOPE_EXCEEDED`. |
| [Mock server](engineering/mcp-policy-gate/demo/mock_corp_mcp.py) log | Two rows, in order. A ticket read and one release of `v1` to `staging`. No release to `production` and no duplicate. |
| [OSCAL finding](engineering/mcp-policy-gate/demo/evidence.py) | Search for `ART-AF60662E.mcp-gate`. Expect `satisfied` with `partial` coverage. Each observation carries an evaluation ID from the audit. The back matter records both log digests. |

The [demo tests](engineering/mcp-policy-gate/tests/test_demo.py) also duplicate a dispatch and change an audit verdict. Each alteration makes the finding `not-satisfied`. The local validator checks document structure and references. [CI](.github/workflows/checks.yml) separately checks the NIST JSON Schema.

The [case study](engineering/mcp-policy-gate/CASE-STUDY.md) explains the trust assumptions. The simulation accepts identities from the launcher and simulates independent approval. Network egress enforcement and microVM isolation are outside its scope.

## Minute 4 · Try a failing cloud change

The [AWS case study](engineering/compliance-pipeline/CASE-STUDY.md) applies A.8.24 to S3 encryption at rest. Run the same SC-28 rule against two committed plans. **The second command should exit nonzero.**

```bash
pipeline=engineering/compliance-pipeline
conftest test --policy "$pipeline/policies" --namespace compliance.sc28_aws "$pipeline/plan.json"
conftest test --policy "$pipeline/policies" --namespace compliance.sc28_aws "$pipeline/evidence/plan-broken-sc28.json"
```

The [broken fixture](engineering/compliance-pipeline/evidence/plan-broken-sc28.json) triggers a failure for each bucket, `log` and `primary`. The check examines the plan. The historical AWS environment has been torn down.

## Minute 5 · Change the evidence

The [collector case study](evidence-collector/CASE-STUDY.md) applies A.8.24 to TLS certificates. Run the offline boundary test.

```bash
python3 -B -m unittest discover -s evidence-collector -p test_collect.py -k test_cryptography_tls_trust_and_expiry -v
```

The [test](evidence-collector/test_collect.py) expects a trusted certificate with exactly 14 days remaining to pass. Move expiry one second earlier and the check fails. The suite should print `OK` because both expectations held.

**What can you conclude?** Search [traceability.json](traceability.json) for `ART-63572055`. The same requirement leads to two different tests. The plan decision tells you about proposed storage settings. The TLS observation tells you about a certificate at a particular time. Neither result establishes the other.

[Portfolio overview](README.md) · [Engineering projects](engineering/README.md) · [Governance documents](portfolio/index.md)
