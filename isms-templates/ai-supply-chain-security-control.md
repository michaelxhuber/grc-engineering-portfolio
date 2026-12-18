# AI Supply Chain Security Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-945F5471

Ensure the organization's use of artificial intelligence in the AI supply chain is governed.

## Framework mapping

- ISO 27002: 5.7, 5.19, 5.20, 5.21, 5.22, 5.23, 5.30, 5.34, 8.2, 8.3, 8.9, 8.16, 8.25, 8.28
- ISO 42001: A.6 AI system life cycle, A.7 Data for AI systems, A.9 Use of AI systems, A.10 Third-party/customer relationships
- SOC 2: Security (CC), Availability (A1), Confidentiality (C1), Processing Integrity (PI1)

## Template

### Control Objective

Ensure the organization's use of artificial intelligence in the AI supply chain is governed. The supply chain covers foundation-model APIs, self-hosted or open-weight models, inference providers, autonomous agents, and model/data artefacts. Governance must identify and control data-leakage, institutional-judgment leakage, availability, provenance, behavioural, and agent-access risks *before* they cause harm. Configuration-focused assurance is insufficient for some third-party and stochastic AI dependencies. Model behavior must be tested. Supplier and route properties must be governed. Non-human actions must be authorized and attributable. This control closes that gap without assuming every AI component sits outside the organizational boundary.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Chief Information Security Officer (CISO) |
| Operator | System Owner of each model, agent, or AI service (routing, guardrails, provenance, remediation); SOC Lead (spend and agent-activity monitoring); supplier management under [Supplier Security Control](supplier-security-control.md) (AI clauses in supplier agreements) |
| Nature | Preventive (data gating, access, provenance, contractual terms) and detective (spend/behaviour monitoring); automated guardrails with managed exceptions |
| Trigger / frequency | At AI-vendor onboarding and at each renewal; continuous monitoring of token/spend and agent activity; expedited handling for provider policy or export-control changes that threaten availability |
| Coverage | Foundation-model APIs, self-hosted/open-weight models, inference providers, AI agents and their non-human identities, and model/data artefacts within the ISMS scope |
| Required mechanism | Data-classification and task-sensitivity gating of prompts by model/provider, including protection of sensitive institutional judgment even when source data has an ordinary classification; token/spend guardrails (AI FinOps); least-privilege authorization at the agent/aggregation layer; model/artefact provenance verification; adversarial testing of agent behaviour; AI clauses (retention, residency, provenance, assurance) in supplier agreements; a documented model-sovereignty/portability posture |
| Key dependencies | [Supplier Management Policy](supplier-management-policy.md), [Supplier Security Control](supplier-security-control.md) (third-party AI as a supplier), [Access and Identity Security Management](access-and-identity-security-management.md) (non-human/agent identity), [Threat Intelligence Management](threat-intelligence-management.md) (AI attack surface), [Secure Coding Control](secure-coding-control.md) (eval gates in the SDLC), [Business Continuity Policy](business-continuity-policy.md) (provider availability/exit) |

### Control Operation

1. **Classify both data and task sensitivity, then gate prompts.** Define which data classifications and task-sensitivity classes may be sent to which model or provider. Account separately for provider approval, retention, residency, route type, and hosting model. Data classification alone is insufficient. A task can expose sensitive institutional judgment even when its source data is only public or internal. Sensitive institutional judgment includes proprietary prioritisation, risk appetite, investigative reasoning, strategy, and decision criteria. Enforce both dimensions with policy-based routing and DLP/classification gates. Define the organization-approved attribute combination for each sensitive class. For example, require restricted data and sensitive institutional judgment to use an approved private route with zero retention. This applies whether that route is hosted internally or by an approved provider. Human approval may resolve an approval-gated use, but shall not authorize a route prohibited for the data or task sensitivity. *(ISO 27002 5.23, 5.34.)*
2. **Guardrail token consumption (AI FinOps).** Apply per-agent and per-workload token budgets and spend caps with anomaly alerting. Review the token hygiene of small/domain models. Token exhaustion is a genuine cost-and-availability attack vector ("attack their token consumption"). *(ISO 27002 5.30, 8.16.)*
3. **Enforce least-privilege agent access.** Authorize agents at the aggregation layer (e.g. an MCP gateway) scoped to the acting user's permissions, not blanket access; inventory non-human/agent identities and manage their lifecycle with short-lived scoped credentials. *(ISO 27002 8.2, 8.3.)*
4. **Verify model and artefact provenance.** Source models and tooling from trusted registries with model cards. Pin and verify versions. Isolate untrusted models. Guard against hallucinated packages and unverified MCP servers. *(ISO 42001 A.7; ISO 27002 5.21, 8.9.)*
5. **Assure agent behaviour (the stochastic gap).** A stochastic agent cannot be assured by inspecting its configuration. Assure its behaviour through adversarial testing / red-teaming, input-output guardrails, and evaluation gates in the SDLC. Keep a human in the loop for high-impact actions. Require ISO 42001-aligned or comparable documented AI assurance from agent vendors where the use case is material. *(ISO 27002 8.25, 8.28.)*
6. **Manage vendor concentration and sovereignty.** Preserve portability through multi-model routing and open-weight fallback for critical paths. Maintain a documented exit/continuity plan against provider policy or export-control severance. Embed AI clauses (retention, residency, provenance, assurance) in supplier agreements. Raise the assurance ask at renewal. *(ISO 27002 5.19, 5.20, 5.21, 5.22.)*
7. **Monitor and report.** Track AI-supply-chain risk posture (spend, agent activity, provider changes, assurance status) and report it to the CISO. Review the posture at renewal and on material provider change.

### Evidence

- Data-classification-and-task-sensitivity-to-model routing rules, including explicit treatment of sensitive institutional judgment, and DLP configuration for prompt egress.
- Machine-readable model-routing decision records showing the requested route, classification, task sensitivity, outcome, stable reason code, and approved alternative where applicable.
- Token budgets, spend caps, and anomaly-alert records (AI FinOps).
- Non-human/agent identity inventory and least-privilege authorization policies at the aggregation layer.
- Model/artefact provenance records (trusted registries, model cards, pinned versions).
- Adversarial-test / evaluation results and SDLC guardrail gates for agent behaviour.
- Supplier agreements with AI clauses and ISO 42001-aligned or comparable AI assurance evidence; documented sovereignty/exit plan.

### Test Procedure

1. Confirm policy-based routing prevents disallowed data classifications and task sensitivities from reaching non-approved models/providers, and that retention/residency terms are contracted. Test an internal-data task containing sensitive institutional judgment against a shared route. Confirm it is denied or rerouted to an approved private path, even when a human approval record is present.
2. Sample AI workloads and verify token budgets, spend caps, and anomaly alerting are enforced.
3. Verify agents authorize at the aggregation layer scoped to the acting user (no blanket standing access) and that non-human identities are inventoried with short-lived credentials.
4. Trace a sample of models/artefacts to trusted-registry provenance and pinned, verified versions.
5. Confirm agent behaviour is gated by adversarial testing / evals in the SDLC, and that material agent vendors provide ISO 42001-aligned or comparable AI assurance.
6. Verify a documented portability/exit plan exists and that supplier agreements carry the required AI clauses.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Foundation-model APIs, self-hosted/open-weight models, inference providers, AI agents and their non-human identities, and model/data artefacts within the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At AI-vendor onboarding and at each renewal; continuous monitoring of token/spend and agent activity; expedited handling for provider policy or export-control changes that threaten availability) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size. Two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- No disallowed data classification or task sensitivity reaches a non-approved model or provider. Sensitive institutional judgment uses an approved private route regardless of ordinary source-data classification. Retention and residency are contracted.
- Token consumption is budgeted and monitored; runaway spend is prevented and alerted.
- Agents operate under least privilege at the aggregation layer; non-human identities are inventoried and short-lived.
- Models and artefacts have verified provenance and pinned versions.
- Agent behaviour is assured by testing/evals, not configuration inspection; material agent vendors provide ISO 42001-aligned or comparable AI assurance.
- Vendor concentration is bounded by portability and a tested exit plan; supplier agreements carry AI clauses.

### Exceptions and Remediation

A workload that must use a provider whose retention or residency terms fall short of policy requires a documented exception. The exception must name compensating mitigation (data minimisation, redaction, approved private or on-prem inference), an owner, approval by the CISO, and a remediation date. This approval does not accept residual risk. Approval cannot authorize the disclosure of restricted data or sensitive institutional judgment through a route explicitly prohibited for that classification or task sensitivity. The workload must be reduced, redacted, or rerouted. Sole-sourcing a business-critical capability on a single frontier provider without a portability or exit plan is not an acceptable standing state. The concentration risk shall be treated (open-weight fallback, documented exit) or formally risk-accepted by all signers for its risk level under [Risk Acceptance Criteria](risk-acceptance-criteria.md). An agent granted blanket standing access, or a model of unverifiable provenance in a production path, shall be remediated immediately. Recurring findings shall drive systemic fixes (baseline agent-authZ patterns, registry allow-listing, eval gates as policy-as-code) rather than repeated point corrections.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
