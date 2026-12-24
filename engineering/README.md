# GRC engineering projects

[Five-minute reviewer guide](../REVIEWER-GUIDE.md) · [Governance documents](../portfolio/index.md) · [Repository overview](../README.md)

The Terraform check runs before deployment. The collector examines a running system at a point in time. The MCP proxy makes a decision each time an agent requests a tool. The [traceability records](../traceability.json) link each check to its requirement, test and evidence.

## How the three reviews work

Read down a column to follow one review, or across a row to compare the evidence behind each decision.

| Stage | [Cloud infrastructure](compliance-pipeline/CASE-STUDY.md) · A.8.24 | [Evidence collection](../evidence-collector/CASE-STUDY.md) · A.8.24 | [AI agent authorization](mcp-policy-gate/CASE-STUDY.md) · A.8.2 |
|---|---|---|---|
| **Risk** | Reviewers overlook the log bucket. | A certificate approaches expiry unnoticed. | An analyst borrows an agent's deployment rights. |
| **Requirement** | Require an explicit encryption configuration for each bucket in the root module. | Verify trust and require 14 full days of validity. | Limit the agent to the human's authority and require independent release approval. |
| **Implementation** | [Terraform](compliance-pipeline/terraform/main.tf) and [Rego](compliance-pipeline/policies/sc28_encryption_aws.rego) | [Python TLS probe](../evidence-collector/collect.py) | [MCP proxy](mcp-policy-gate/proxy/server.py) and [agent policy](grc-labs/grc-policy-as-code/agent/policies/agent_authorization.rego) |
| **Test** | [Omit both encryption resources](compliance-pipeline/evidence/plan-broken-sc28.json). | [Shorten validity by one second](../evidence-collector/test_collect.py). | [Try an out-of-scope release, change the target and replay an approval](mcp-policy-gate/demo/run.py). |
| **Evidence** | Conftest names both buckets. | The register records the shortest remaining lifetime. | The proxy records eight decisions. The mock records two tool calls. |
| **Assessment** | Reject the broken plan. | Flag the certificate for renewal below 14 days. | Only the ticket read and the authorized release reached the tool. |
| **Limitation** | These fixtures show proposed settings. | A new check can fail while the earlier observation is still within its 24-hour window. | The simulation trusts identities from the launcher and uses a mock server. |

## Inspect the three implementations

### Cloud infrastructure

CI runs 24 OPA tests and checks four Conftest namespaces. Fourteen tests cover the three S3 checks for encryption, public access blocking and required tags. Ten tests cover the fourth check, which limits the [report reader’s IAM grant](compliance-pipeline/CASE-STUDY.md#can-the-report-reader-read-more-than-one-file) to one object.

The [historical AWS project](compliance-pipeline/README.md#run-the-checks) implemented four controls in Terraform. Access logging has no separate gate. The original signed evidence bundle was an external artifact. The resources were torn down the same day.

### Evidence collection

The [collector](../evidence-collector/README.md) checks Linux and GitHub evidence. Its [OSCAL generator](../evidence-collector/oscal.py) records both failed and stale evidence as `not-satisfied`. For access to source code, root access and installed software, it compares the real state with a list that a person approved. The [offline tests](../evidence-collector/CASE-STUDY.md#reproduce-the-boundary-offline) also check whether independent approval covered the final revision of a merged change (A.8.32).

### AI agent authorization

The [Model Context Protocol simulation](mcp-policy-gate/README.md#run-the-demo) binds a signed approval to one tool, set of arguments and session. The [runtime tests](mcp-policy-gate/tests/test_demo.py) verify that a changed audit verdict or duplicate dispatch invalidates the finding. Coverage of [AI Agent Governance](../isms-templates/ai-agent-governance-control.md) is partial.

## Supporting projects

- The [browser demo](browser-demo/README.md) runs a list comparison, the bucket encryption rule and the agent policy on [one page](https://michaelxhuber.github.io/grc-engineering-portfolio/), without an installation.
- The [eight engineering labs](grc-labs/README.md) include IAM auditing, comparisons of exported lists, compliance reporting, an ITGC workbook and the policy used by the MCP proxy.
- The [offline NIST SP 800-53 lookup](oscal-control-lookup/README.md) reaches six target frameworks. It is a reference tool.
- Run [`./scripts/verify-all.sh`](../scripts/verify-all.sh) from the repository root for the full check suite. The summary identifies any optional groups that were skipped.
