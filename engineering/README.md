# GRC engineering projects

[Five-minute reviewer guide](../REVIEWER-GUIDE.md) · [Governance documents](../portfolio/index.md) · [Repository overview](../README.md)

A.8.24 appears twice in [traceability.json](../traceability.json). One policy checks encryption settings in a proposed S3 configuration. A separate collector checks TLS certificates. Comparing them shows why the system, the test and the time of collection matter.

## One review method, three case studies

| Stage | [Cloud policy](compliance-pipeline/CASE-STUDY.md) · A.8.24 | [Operational assurance](../evidence-collector/CASE-STUDY.md) · A.8.24 | [Agent authorization](mcp-policy-gate/CASE-STUDY.md) · A.8.2 |
|---|---|---|---|
| **Risk** | Reviewers overlook the log bucket. | A certificate approaches expiry unnoticed. | An analyst borrows an agent's deployment rights. |
| **Requirement** | Configure encryption for both buckets. | Verify trust and require 14 full days of validity. | Limit the agent to the human's authority and require independent release approval. |
| **Implementation** | [Terraform](compliance-pipeline/terraform/main.tf) and [Rego](compliance-pipeline/policies/sc28_encryption_aws.rego) | [Python TLS probe](../evidence-collector/collect.py) | [MCP proxy](mcp-policy-gate/proxy/server.py) and [agent policy](grc-labs/grc-policy-as-code/agent/policies/agent_authorization.rego) |
| **Test** | [Omit both encryption resources](compliance-pipeline/evidence/plan-broken-sc28.json). | [Shorten validity by one second](../evidence-collector/test_collect.py). | [Try an out-of-scope release, change the target and replay an approval](mcp-policy-gate/demo/run.py). |
| **Evidence** | Conftest names both buckets. | The register records the shortest remaining lifetime. | The proxy records eight decisions. The mock records two tool calls. |
| **Assessment** | Reject the broken plan. | Fail the probe below 14 days. | Only the ticket read and the authorized release reached the tool. |
| **Limitation** | These fixtures show proposed settings. | A certificate result expires and covers only the observed endpoints. | The simulation trusts launcher identities and uses a mock server. |

## Inspect the three implementations

### Cloud policy enforcement

The [historical AWS project](compliance-pipeline/README.md#run-the-checks) implemented four controls in Terraform. CI runs nine OPA tests and three Conftest gates covering encryption, public access blocking and required tags. Access logging has no separate gate. The original signed evidence bundle was an external artifact. The resources were torn down the same day.

### Operational assurance

The [collector](../evidence-collector/README.md) checks Linux and GitHub evidence. Its [OSCAL generator](../evidence-collector/oscal.py) records both failed and stale evidence as `not-satisfied`. The [offline tests](../evidence-collector/CASE-STUDY.md#reproduce-the-boundary-offline) also check whether independent approval covered the final revision of a merged change (A.8.32).

### Agent authorization

The [Model Context Protocol simulation](mcp-policy-gate/README.md#run-the-demo) binds a signed approval to one tool, set of arguments and session. The [runtime tests](mcp-policy-gate/tests/test_demo.py) verify that a changed audit verdict or duplicate dispatch invalidates the finding. Coverage of [AI Agent Governance](../isms-templates/ai-agent-governance-control.md) is partial.

## Supporting projects

- The [seven engineering labs](grc-labs/README.md) include IAM auditing, compliance reporting, an ITGC workbook and the policy used by the MCP proxy.
- The [offline NIST SP 800-53 lookup](oscal-control-lookup/README.md) reaches six target frameworks. The [CIS crosswalk](../portfolio/cis-crosswalk.md) helps locate related controls. Both are reference tools.
- Run [`./scripts/verify-all.sh`](../scripts/verify-all.sh) from the repository root for the full check suite. The summary identifies any optional groups that were skipped.
