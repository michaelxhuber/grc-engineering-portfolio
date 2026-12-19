# GRC engineering projects

[Five-minute reviewer guide](../REVIEWER-GUIDE.md) · [Governance documents](../portfolio/index.md) · [Repository overview](../README.md)

Each project tests a decision. Start with the requested action, find the rule that governs it, then check whether the evidence supports the outcome. The examples share [ISMS templates](../portfolio/library.md) and [traceability records](../traceability.json). They run independently.

## 1. Can an agent act beyond its user's authority?

[AI Agent Governance](../isms-templates/ai-agent-governance-control.md) · A.8.2 · **Local simulation**

The [MCP proxy](mcp-policy-gate/proxy/server.py) checks the permissions of both the human and the agent. Its [Rego policy](mcp-policy-gate/policy/mcp_gate.rego) reuses the [agent authorization rules](grc-labs/grc-policy-as-code/agent/policies/agent_authorization.rego). A signed approval applies only to the specified tool, arguments and session.

```bash
make -C engineering/mcp-policy-gate demo
```

Run from the repository root with Python 3, Make and OPA 1.x. Compare eight decisions with the two calls logged by the mock server. The [runtime tests](mcp-policy-gate/tests/test_demo.py) verify that a changed audit verdict or duplicate dispatch invalidates the OSCAL finding.

[Case study](mcp-policy-gate/CASE-STUDY.md) · [Setup and design](mcp-policy-gate/README.md)

## 2. Would the proposed cloud configuration pass review?

[Cryptography Management and Key Control](../isms-templates/cryptography-management-and-key-control.md) · A.8.24 · **Historical AWS demonstration**

Compare the [passing Terraform plan](compliance-pipeline/plan.json) with the [broken encryption fixture](compliance-pipeline/evidence/plan-broken-sc28.json). The [SC-28 rule](compliance-pipeline/policies/sc28_encryption_aws.rego) reports both buckets missing their encryption configuration.

Terraform implemented four controls. CI runs nine OPA tests and three Conftest gates covering encryption, public access blocking and required tags. Access logging has no separate gate. The original signed bundle was an external artifact, and the cloud resources were torn down the same day.

[Case study](compliance-pipeline/CASE-STUDY.md) · [Run the plan checks](compliance-pipeline/README.md#run-the-checks)

## 3. Is the operating evidence still valid?

[Cryptography Management and Key Control](../isms-templates/cryptography-management-and-key-control.md) · A.8.24 · **Linux and GitHub observations**

The [collector](../evidence-collector/collect.py) applies A.8.24 to TLS trust and expiry. It also checks [change management](../isms-templates/change-control-procedure.md) under A.8.32, distinguishing a merged PR from a verified independent approval. The [OSCAL generator](../evidence-collector/oscal.py) records failed and stale evidence as `not-satisfied`. The public tests use fixtures.

[Case study and offline tests](../evidence-collector/CASE-STUDY.md) · [Collector configuration](../evidence-collector/README.md)

## Supporting projects

- The [seven engineering labs](grc-labs/README.md) include IAM auditing, compliance reporting, an ITGC workbook and the policy used by the MCP proxy.
- The [offline NIST SP 800-53 lookup](oscal-control-lookup/README.md) reaches six target frameworks. The [CIS crosswalk](../portfolio/cis-crosswalk.md) helps locate related controls. Both are reference tools.
- Run [`./scripts/verify-all.sh`](../scripts/verify-all.sh) from the repository root for the full check suite. The summary identifies any optional groups that were skipped.
