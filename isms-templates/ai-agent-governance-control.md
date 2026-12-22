# AI Agent Governance Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-AF60662E

Ensure that every autonomous or agentic AI system able to take actions on the organization's systems or data operates under a named human owner, a bounded authorization, and independent oversight, so that no agent acts beyond its intended scope, no agent action is unattributable, and no self-modifying automation can alter its own guardrails.

## Framework mapping

- ISO 27002: 5.3, 5.15, 5.16, 5.17, 5.18, 8.2, 8.3, 8.9, 8.12, 8.15, 8.16, 8.20, 8.22, 8.23, 8.28
- ISO 42001: A.6 AI system life cycle, A.9 Use of AI systems
- NIS2: Article 21(2)(i), Article 21(2)(j)
- SOC 2: CC5.2, CC6.1, CC6.2, CC6.3, CC7.2, CC8.1

## Template

### Control Objective

Ensure that every autonomous or agentic AI system able to take actions on the organization's systems or data operates under a **named human owner, a bounded authorization, and independent oversight**, so that no agent acts beyond its intended scope, no agent action is unattributable, and no self-modifying automation can alter its own guardrails. Classic ISMS controls assume a human actor whose identity, intent, and pace a reviewer can reconstruct after the fact; an agent acts faster than a human can review, receives new objectives continuously, and — being stochastic — cannot be assured by inspecting its configuration. This control closes that gap by governing the *authority and oversight* of agent behaviour, and by requiring the control set, agent implementations, and assessment evidence to be expressed as machine-readable data (NIST OSCAL — Open Security Controls Assessment Language) so that oversight is continuous and the audit trail is a structural property of the data rather than reconstructed at audit time. It builds on the identity mechanics of [Access and Identity Security Management](access-and-identity-security-management.md) and complements the third-party focus of [AI Supply Chain Security Control](ai-supply-chain-security-control.md).

### Control Specification

| Attribute | Value |
|---|---|
| Governing policy | [Access Management Policy](access-management-policy.md) |
| Risk(s) addressed | Autonomous agents acting beyond intended scope; unattributable agent actions; privilege escalation via non-human identities; self-modifying automation without segregation of duties (populate with risk-register IDs on instantiation) |
| Control owner (Accountable) | Chief Information Security Officer (CISO) |
| Control operator (Responsible) | System Owner of each agent (the named human owner: registration, tool list, oversight loop, remediation); SOC Lead (activity monitoring and anomaly alerting) |
| Control type | Preventive (authorization, autonomy tiering, human-approval gates) and Detective (activity monitoring, attribution audit); Corrective via kill switch |
| Nature | Hybrid — automated guardrails enforced in the tool-call path with human oversight and managed exceptions |
| Trigger / frequency | At agent registration and at each change to an agent's autonomy tier, scope, tool list, **or underlying model version**; on every high-impact action (approval gate); continuous activity monitoring; access recertification each quarter |
| Coverage | All autonomous / agentic AI systems (internal, self-hosted, and third-party) that can act on the organization systems or data within the ISMS scope, and their non-human identities |

### Control Operation

1. **Register and attribute every agent.** The organization shall inventory every in-scope agent as a non-human identity with a **named human owner**, issue it **short-lived, scoped credentials** (no long-lived static keys), and record an **actor chain** so that a request flowing across multiple agents (user → agent → sub-agent) retains its lineage and every action is attributable to an originating human. No agent shall operate without a registered owner. *(ISO 27002 5.16, 5.17, 8.15.)*
2. **Authorize at least privilege with an explicit autonomy tier.** The System Owner shall propose, and the CISO shall approve, an **autonomy tier** for each agent loop (the "dial"): low-impact actions may run autonomously; high-impact actions require a human-approval gate before execution. An agent's effective authorization shall be the **intersection of the acting human's permissions and the agent's granted scope**, never blanket standing access. *(ISO 27002 5.15, 5.18, 8.2, 8.3.)*
3. **Gate high-impact actions on human approval.** The organization shall define impact thresholds (for example: data destruction, production change, financial transaction, external communication, privilege change). An agent shall obtain explicit human authorization before executing any action at or above the threshold, and each approval shall be logged with the approver, the action, and the justification. *(ISO 27002 5.18, 8.2.)*
4. **Keep the evaluator and permission controls outside the loop.** The component that evaluates or approves an agent's actions, and the component that grants its permissions, shall be **independent of the agent and of the agent's operator** (segregation of duties). A self-modifying or self-improving agent shall not be able to alter its own guardrails, autonomy tier, credentials, or the evaluator that judges it. *(ISO 27002 5.3.)*
5. **Operate a human-owned oversight loop.** The System Owner of each agent shall set its goals, allocate its resources, and retire ("cull") agents that are no longer needed — an oversight function with no automated exit condition. The organization shall maintain a tested **STOP / kill-switch** capability able to halt any agent, and shall verify it each quarter. *(ISO 27002 5.3; ISO 42001 A.9.)*
6. **Monitor agent activity and detect anomalies.** The SOC team, coordinated by the SOC Lead, shall continuously monitor agent actions, consumption, and deviations from expected behaviour, with alerting on anomalies and on any action attempted outside an agent's authorized scope. *(ISO 27002 8.16.)*
7. **Constrain the tool list to the minimum verb set — remove capability rather than gating it.** For each agent, the organization shall enumerate the tools and, within each tool, the individual **actions (verbs)** it may invoke, and shall remove from the agent's tool list every verb it does not require — destructive and one-way verbs (delete, purge, send-external, transfer, permission-change) in particular — rather than relying solely on an approval gate to intercept them. An approval gate is a control on an action the agent can still attempt; **an absent verb is an action the agent cannot attempt at all**, and is therefore the stronger control wherever the capability is genuinely not needed. Where a destructive verb is required, it is retained *and* gated under operation 3. Tool lists shall be version-controlled and re-approved on change. *(ISO 27002 8.2, 8.9; ISO 42001 A.9.)*
8. **Isolate the agent's execution environment and allowlist its egress.** The environment in which an agent loop executes shall hold **no durable credential worth stealing**: connector and resource credentials shall be injected at call time by a component the agent cannot read (for example a reverse proxy or broker), so that compromise of the loop does not yield a reusable secret. All traffic leaving the execution environment shall pass through a proxy the environment **cannot reconfigure or bypass**, and only allowlisted destinations shall be reachable. This is the organization's primary structural control against prompt injection: an agent subverted by content it has read must still exfiltrate, and where outbound requests can only reach chosen destinations there is no attacker-controlled endpoint to reach. Egress allowlists shall be owned and changed independently of the agent's operator (see operation 4). *(ISO 27002 8.12, 8.20, 8.22, 8.23.)*
9. **Re-authorize on model change.** A change to an agent's underlying model version shall be treated as a **change of scope**, not as maintenance: capability gained in an upgrade can produce behaviour the original authorization did not contemplate, without any change to tools, permissions or prompts. The agent's autonomy tier, tool list, and egress allowlist shall be re-reviewed and re-approved before the new version is promoted, and the deployment shall be bounded by what it should *ever* be permitted to do rather than by the assessed capability of the model in use at authorization time. Every re-authorization (model version, tool list, scope, or autonomy tier) shall also reopen each risk acceptance whose recorded assumptions name the agent's previous configuration ([Risk Acceptance Criteria](risk-acceptance-criteria.md), Assumptions). *(ISO 27002 8.9, 8.32; ISO 42001 A.6.)*
10. **Express the control set and its evidence as machine-readable data.** The organization shall express these agent-governance controls, each agent's implementation, and the results of assessing them in **OSCAL** (a Control-layer catalog/profile of agent-governance controls, a Component/System-Security-Plan description of each agent implementation, and Assessment-Results/POA&M for findings), so that control coverage, agent authorization, and assessment findings are queryable, traceable end-to-end by identifier, and continuously assessable rather than reconstructed at audit time. Evaluation gates in the development lifecycle (adversarial testing of agent behaviour) shall be enforced as policy-as-code against this machine-readable control set. *(ISO 27002 8.28; ISO 42001 A.6.)*

11. **Contain untrusted and model-generated code behind a minimal-surface boundary.** Where an agent runs model-generated or otherwise untrusted code, that code shall run behind an isolation boundary with a minimal attack surface, for example a purpose-built microVM, with no shared display, file system or network path beyond what the task needs. An in-process language isolate alone is not sufficient: the native code that copies values across such a boundary can be memory-unsafe. The System Owner shall record the boundary type, the runtime version and patch state, and the objects and channels that cross the boundary. The sandbox runtime and its host kernel shall be patched as critical components under [Technical Vulnerability Management Procedure](technical-vulnerability-management-procedure.md). *(ISO 27002 8.22; ISO 42001 A.9.)*

### Evidence

- Non-human / agent identity inventory with a named owner and short-lived scoped credentials per agent, and recorded actor chains for multi-agent requests.
- Autonomy-tier register mapping each agent loop to its tier and impact thresholds.
- Human-approval-gate logs (approver, action, justification, timestamp) for high-impact actions.
- Segregation-of-duties configuration showing the evaluator and permission-control components are independent of the agent and its operator.
- Oversight-loop records: goal-setting and allocation decisions, agent retirement (cull) records, and quarterly kill-switch test results.
- Agent-activity monitoring and anomaly-alert records.
- Per-agent tool-and-verb manifests under version control, with change approvals, showing which verbs were removed as unnecessary and which are retained under an approval gate.
- Execution-environment isolation evidence: proof that credentials are injected at call time rather than resident in the loop, the egress proxy configuration and destination allowlist, and change records showing the allowlist is maintained independently of the agent's operator.
- Model-change re-authorization records: the version promoted, the re-review of autonomy tier / tool list / egress allowlist, and the approval preceding promotion, and the risk acceptances reopened because of the change.
- Code-execution boundary records per agent that runs untrusted or model-generated code: boundary type, runtime version and patch state, and the objects and channels that cross the boundary.
- The OSCAL artefacts expressing the above — control catalog/profile, per-agent component/SSP descriptions, and assessment results / POA&M — as the authoritative machine-readable evidence set.

### Test Procedure

1. Sample in-scope agents and confirm each has a named owner, short-lived scoped credentials (no static long-lived keys), and an attributable actor chain.
2. Attempt a high-impact action above the defined threshold and confirm it is blocked pending logged human approval; confirm a low-impact action within tier runs without a gate.
3. Verify the evaluator and permission-control components are owned independently of the sampled agent's operator, and attempt (in a test environment) to have an agent widen its own scope or disable its evaluator — confirm this is prevented.
4. Execute the STOP / kill-switch against a running test agent and confirm it halts; confirm the quarterly kill-switch test is recorded.
5. Inject an out-of-scope or anomalous agent action and confirm monitoring detects and alerts within the defined threshold.
6. Sample agents and reconcile the live tool list against the approved manifest; attempt to invoke a verb that should have been removed (for example a delete) and confirm the agent has no such action available, rather than being merely blocked at approval.
7. From within a test agent's execution environment, attempt to reach a destination outside the allowlist and confirm the egress proxy blocks it; attempt to reconfigure or bypass the proxy from inside the environment and confirm this fails; inspect the environment for durable credentials and confirm none are resident.
8. Select a model-version change from the period and confirm re-authorization occurred before promotion, with the autonomy tier, tool list and egress allowlist re-reviewed and approved.
9. Confirm the OSCAL control catalog/profile, per-agent component/SSP, and assessment results exist, are current, and that a sampled assessment finding traces by identifier back to the control it concerns.
10. For a sampled agent that runs untrusted or model-generated code, confirm the code runs behind the recorded minimal-surface boundary and not only in an in-process isolate; confirm the runtime and host kernel are at the patched versions; and from inside the boundary, attempt to reach a shared file system, display or network path that the task does not need, and confirm it is not available.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | All autonomous / agentic AI systems (internal, self-hosted, and third-party) that can act on the organization systems or data within the ISMS scope, and their non-human identities |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (At agent registration and at each change to an agent's autonomy tier, scope, tool list, or underlying model version; on every high-impact action (approval gate); continuous activity monitoring; access recertification each quarter) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Every in-scope agent is attributable to a named human owner and uses short-lived scoped credentials; no agent runs unattributed or with standing blanket access.
- No high-impact action executes without a logged human approval; autonomy tiers are enforced.
- No agent or agent operator can modify its own guardrails, autonomy tier, credentials, or evaluator.
- The kill switch halts any agent and is tested each quarter.
- Anomalous or out-of-scope agent actions are detected and alerted within the defined threshold.
- No agent holds a verb it does not require; destructive and one-way verbs are absent from the tool list unless explicitly required and gated.
- No agent execution environment holds a durable credential, and no environment can reach a destination outside its egress allowlist or reconfigure the proxy enforcing it.
- No model version reaches production without re-authorization of the agent's tier, tool list and egress allowlist.
- The OSCAL-expressed control set, agent implementations, and assessment results are current and traceable end-to-end by identifier.
- Untrusted and model-generated code runs only behind a recorded, patched, minimal-surface boundary.

### Exceptions and Remediation

An agent that must hold standing high-impact autonomy requires a documented exception with compensating monitoring, a named owner, approval by the CISO, and a review date. This approval does not accept residual risk. A self-modifying agent able to alter its own permissions, autonomy tier, or evaluator is **not an acceptable standing state** and shall be remediated immediately or formally risk-accepted by all signers for its risk level under [Risk Acceptance Criteria](risk-acceptance-criteria.md). An unattributable agent action shall trigger immediate investigation and revocation of the agent's credentials. An agent execution environment holding a durable credential, or able to reach arbitrary outbound destinations, is **not an acceptable standing state** where the agent ingests any untrusted content, and shall be remediated or formally risk-accepted, with compensating monitoring, by all signers for its risk level under [Risk Acceptance Criteria](risk-acceptance-criteria.md). Promotion of a new model version without re-authorization shall be treated as an unapproved change. Recurring findings shall drive systemic fixes — baseline agent-authorization patterns, approval gates enforced as policy-as-code, and the OSCAL-expressed control set — rather than repeated point corrections, and shall feed risk reassessment under [Risk Management Policy](risk-management-policy.md) and incident handling under [Incident Management Policy](incident-management-policy.md).

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
