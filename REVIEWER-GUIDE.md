# Five-minute reviewer guide

Walk through the three core capabilities of this portfolio offline: the 93-control Annex A priority queue, the fail-closed evidence collector, and the runtime AI agent proxy. A fourth section covers the historical Terraform and Conftest cloud plan check. The [video walkthrough](#five-minute-walkthrough) shows the v1.11.0 release.

## How I review a control

I start with a risk, define the requirement and build a check. Then I give the check a broken case it should reject. I keep the evidence with the decision and record what remains open.

**Risk → Requirement → Implementation → Test → Evidence → Assessment → Limitation**

The [engineering projects](engineering/README.md#how-the-three-reviews-work) compare all seven stages across three examples.

Clone the repository and run the commands from its root. Steps 1 and 2 need only Python 3.10+, Step 3 adds Make and Open Policy Agent (OPA) 1.x, and the further example adds Conftest.

## 1. Track all 93 Annex A controls (60 seconds)

Start with the unified workflow across all 93 ISO/IEC 27001:2022 Annex A controls. It joins exported-list checks, due manual control tests, and host-check records into one priority queue without letting any script mark a control effective on its own.

```bash
./scripts/demo.sh
python3 -B tools/control_records.py --id A.5.18
```

`./scripts/demo.sh` runs on invented company exports and sample manual test records, printing the priority summary and top *Do first* items (matching the committed [example priority report](engineering/grc-labs/control-status/reports/example.md)). The example flags an account still active 18 days after departure (A.5.18), a person who can both create and approve payments (A.5.3), and a failed manual test with no finding (A.5.19).

Inspect the summary counts (**35** under *Do first*, **5** under *Then*, **1** under *Plan*, **52** under *Only the manual test is missing*, **0** under *Nothing to do now*, **0** under *Don't apply* — and the report sets no effectiveness conclusion automatically) and the `A.5.18` control record: `script.checks_now` states what the script checks, `script.not_proven` states what it leaves open, `manual.test` names the human review procedure, and `conclusion.status` remains `"not concluded"` until a person reviews it.

**Limitation:** The demo uses invented fixtures to show how missing, stale, and conflicting inputs surface. Real assurance still requires live exports and documented human test results.

## 2. Verify collector boundaries and OSCAL 1.2.2 output (2 minutes)

Next, inspect how the [evidence collector](evidence-collector/README.md) enforces fail-closed thresholds and binds machine-readable results to NIST OSCAL 1.2.2. These offline tests exercise two concrete boundaries: a trusted TLS certificate with exactly 14 days left passes while one second less fails (`A.8.24`), and a squash merge without approval fails in the default configuration (`A.8.32`). The [collector guide](evidence-collector/README.md#what-counts-as-evidence) explains the optional owner exception.

```bash
python3 -B -m unittest discover -s evidence-collector -p test_collect.py -v \
  -k test_cryptography_tls_trust_and_expiry \
  -k test_squash_merge_requires_independent_approval
python3 -B evidence-collector/oscal.py --validate evidence-collector/sample/oscal-assessment-results.json
```

Expect two passing tests and a valid OSCAL 1.2.2 document. In the [sample OSCAL report](evidence-collector/sample/oscal-assessment-results.json#L1674-L1720 "A.8.24 trust and expiry of served TLS certificates: pass"), finding `A.8.24.tls-certificates` (`coverage: partial`) links by UUID to its [observation](evidence-collector/sample/oscal-assessment-results.json#L446-L497 "A.8.24 Use of cryptography automated check"), which records **60 days** of remaining certificate validity and a 24-hour freshness window. [CI](.github/workflows/checks.yml) also validates the sample against the pinned NIST JSON Schema and checks that the collector reproduces it.

To see how the collector guards against silent post-hoc edits by a privileged host user, inspect the [off-server proof diagram and workflow](evidence-collector/README.md#how-an-auditor-can-check-the-result) (`evidence_copy.py` and `evidence_proof.py`).

**Limitation:** The sample OSCAL report describes a synthetic host. On a live server, a passing observation expires after its freshness window, and verifying that past daily registers were not altered requires running `evidence_proof.py` on another machine against the locked copy and independently fetched RFC 3161 root certificates.

## 3. Watch the runtime AI agent proxy enforce human ∩ agent scope (2 minutes)

In the [AI agent authorization demo](engineering/mcp-policy-gate/CASE-STUDY.md), an analyst asks a release agent to deploy a change. The agent holds the deployment scope and carries a signed approval, but the analyst lacks deployment rights. With Python 3.10+, Make, and OPA 1.x installed, run the stdio proxy and compare every policy decision (`audit.jsonl`) with what actually reached the mock server (`dispatch.jsonl`).

```bash
review_dir=$(mktemp -d)
make -C engineering/mcp-policy-gate demo OUT="$review_dir/run"
wc -l "$review_dir/run/audit.jsonl" "$review_dir/run/dispatch.jsonl"
grep -F AGENT_HUMAN_SCOPE_EXCEEDED "$review_dir/run/audit.jsonl"
cat "$review_dir/run/dispatch.jsonl"
python3 -B evidence-collector/oscal.py --validate "$review_dir/run/oscal-assessment-results.json"
```

You will see **8** decisions in `audit.jsonl` and only **2** tool calls in `dispatch.jsonl`: the analyst's `read_ticket` call and the release engineer's single approved `deploy_release` to `staging`. The analyst's out-of-scope release (`AGENT_HUMAN_SCOPE_EXCEEDED`), the engineer's unapproved call (`AGENT_APPROVAL_REQUIRED`), a swapped target (`production`), and a replayed approval (`INVALID_APPROVAL`) all stop before reaching the mock server. See the [request sequence diagram](engineering/mcp-policy-gate/CASE-STUDY.md#what-the-proxy-enforces) for the exact check order.

**Limitation:** Coverage of [AI Agent Governance](isms-templates/ai-agent-governance-control.md) (`ART-AF60662E`) is partial. The simulation trusts identities passed by the launcher and targets a mock server rather than a production deployment endpoint.

## Further example: Cloud infrastructure (A.8.24)

To inspect the preventive policy-as-code gate for cloud blueprints, start with the [S3 logging configuration](engineering/compliance-pipeline/terraform/main.tf#L107-L113 "aws_s3_bucket_logging") and the [two encryption resources](engineering/compliance-pipeline/terraform/main.tf#L46-L64 "aws_s3_bucket_server_side_encryption_configuration"). The [SC-28 Rego rule](engineering/compliance-pipeline/policies/sc28_encryption_aws.rego#L13-L44 "configuration.root_module.resources") checks that both `primary` and `log` carry an explicit encryption configuration in the Terraform plan.

Run Conftest on the [saved passing plan](engineering/compliance-pipeline/plan.json), then on the [broken copy](engineering/compliance-pipeline/evidence/plan-broken-sc28.json) with both encryption resources removed:

```bash
pipeline=engineering/compliance-pipeline
conftest test --policy "$pipeline/policies" --namespace compliance.sc28_aws "$pipeline/plan.json"
conftest test --policy "$pipeline/policies" --namespace compliance.sc28_aws "$pipeline/evidence/plan-broken-sc28.json"
```

The first command passes; the second exits with code 1 and names both `aws_s3_bucket.log` and `aws_s3_bucket.primary`. Search [traceability.json](traceability.json) for `ART-63572055` to see how both this plan check (`compliance.sc28_aws`) and the collector's TLS check (`A.8.24.tls-certificates`) map to the same cryptography control.

**Limitation:** The [AWS environment](engineering/compliance-pipeline/CASE-STUDY.md) was torn down after the exercise, so these fixtures prove only what the plan check rejects — not how files are stored in a live AWS account.

## Five-minute walkthrough

I follow three checks from the [Statement of Applicability](portfolio/soa.md) to a test you can rerun. The examples cover a Terraform plan, certificate expiry and AI agent authorization. Each section ends with the limits of the evidence.

https://github.com/user-attachments/assets/5e42c0b1-b679-4b7d-b7bb-26e5305e5b3b

| Time | Chapter |
|---|---|
| 0:00 | From Annex A to the cloud policy and cryptography control |
| 0:59 | How I review a control in seven steps |
| 1:22 | Would I approve this cloud plan? |
| 2:12 | Is certificate renewal due? |
| 3:25 | Who can deploy through the agent? |
| 4:35 | What the evidence supports |

The video shows the v1.11.0 release and is edited from screen captures. The command output is real; the narration is synthesized with ElevenLabs. The [v1.11.0 release](https://github.com/michaelxhuber/grc-engineering-portfolio/releases/tag/v1.11.0) has the full-quality video and subtitles.

[Portfolio overview](README.md) · [Engineering projects](engineering/README.md) · [Governance documents](portfolio/index.md)
