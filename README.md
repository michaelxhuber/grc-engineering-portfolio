# GRC Engineering Portfolio

[![Repository checks](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml/badge.svg)](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml)

Companies write down dozens of security promises — encrypt sensitive data, remove access when someone leaves, verify backups, and control what AI tools are allowed to do. I work in information security governance, risk, and compliance (GRC) and business continuity, and one question drives all of this work: **how do we prove those rules actually work in practice?**

This repository turns written security policies into repeatable checks that anyone can rerun — while stating clearly what software can prove and what still requires human judgment.

**Michael Huber** · [CGRC, SSCP and Security+](portfolio/index.md#certifications)

```mermaid
flowchart TD
  R["93 Written Security Rules (ISO 27001)"]
  R --> P["Preventive Gates: Cloud Plans and AI Guardrail"]
  P --> B["Block Unsafe Changes Before They Happen"]
  R --> E["Ongoing Checks: Live Servers, Company Lists, and Human Audits"]
  E --> Q["One Honest Priority List (Do first / Then / Plan)"]
  Q --> D["Human Decision (Scripts Never Sign Off Alone)"]
```

## What this does, in plain English

The governance library is written for a fictional German GmbH: **205 templates** (**22** policies, **31** procedures, **90** control templates, and **62** records), each citing related clause IDs from up to **11 frameworks** in [framework mappings](portfolio/framework-mappings.md), paired with an [example risk register](portfolio/risk-register.md) for a 250-person B2B software firm, a [Statement of Applicability](portfolio/soa.md), and [18 processes](portfolio/processes.md). The engineering projects demonstrate **three ways** to verify those same ISO/IEC 27001:2022 Annex A controls in practice: **ongoing and detective** (live Linux servers, GitHub, exported company lists, and manual audits), **preventive at runtime** (blocking unauthorized AI tool calls before execution), and **preventive before deployment** (blocking misconfigured cloud plans).

| What it solves | Plain-English idea | Technical implementation |
|---|---|---|
| **Track all 93 security rules honestly** | Combine server checks, company lists (like former staff still holding accounts or laptops), and human audits into one priority list — never faking a "100% green" score | Annex A Control Process ([all 93 controls](portfolio/controls.md) · `./scripts/demo.sh`) |
| **Check live servers every day** | Verify real server settings automatically and store timestamped, locked receipts off-site so silent edits get caught | Evidence Collector ([case study](evidence-collector/CASE-STUDY.md) · parts of 24 Annex A controls, OSCAL 1.2.2, CycloneDX 1.6) |
| **Put a guard in front of AI** | Stop an AI assistant from exceeding a person's permissions and require independent approval for risky actions | Runtime AI Proxy ([case study](engineering/mcp-policy-gate/CASE-STUDY.md) · MCP stdio proxy, OPA) |
| **Check cloud blueprints before building** | Catch missing locks in cloud plans before anything goes live | Cloud Policy-as-Code ([case study](engineering/compliance-pipeline/CASE-STUDY.md) · Terraform, OPA, Conftest) |

*What is real vs. invented:* The governance templates, [risk register](portfolio/risk-register.md), demo exports, MCP simulation, and IAM Terraform fixtures use invented or synthetic data; the evidence collector runs on real Linux hosts and GitHub (with a synthetic sample in Git); six CI checks verify this repository itself (`repository`); and the AWS S3 Terraform fixtures are historical (the AWS resources were torn down). [`traceability.json`](traceability.json) records each check's exact data source.

**Choose how to explore:**
- **2 minutes (non-technical overview):** Look at the diagram above, watch the [walkthrough video](#five-minute-walkthrough), or read [what the demo catches](#what-the-demo-catches).
- **5 minutes (CISO / security leader):** Read the [five-minute reviewer guide](REVIEWER-GUIDE.md) and [threat model](THREAT-MODEL.md), or run `./scripts/demo.sh` with Python 3.10+.
- **Deep dive (engineer / auditor):** Inspect [all 93 controls](portfolio/controls.md), [traceability](traceability.json), [governance templates](portfolio/index.md), and run `./scripts/verify-all.sh`.

## Five-minute walkthrough

I follow three controls from the Statement of Applicability to a test you can rerun: a cloud blueprint check (Terraform), a certificate expiry check on a server, and an AI agent authorization check. Each section ends with what the evidence proves and what it doesn't.

https://github.com/user-attachments/assets/5e42c0b1-b679-4b7d-b7bb-26e5305e5b3b

| Time | Chapter |
|---|---|
| 0:00 | From Annex A to the cloud policy and cryptography control |
| 0:59 | How I review a control in seven steps |
| 1:22 | Cloud infrastructure: would I approve this plan? |
| 2:12 | Evidence collection: is renewal due? |
| 3:25 | AI agent authorization: who can deploy? |
| 4:35 | What the evidence supports |

The video shows the v1.11.0 release and is edited from screen captures. The command output is real; the narration is synthesized with ElevenLabs. The [v1.11.0 release](https://github.com/michaelxhuber/grc-engineering-portfolio/releases/tag/v1.11.0) has the full-quality video and subtitles.

## How I review a control

**Risk → Requirement → Implementation → Test → Evidence → Assessment → Limitation**

I start with what could go wrong and write down what the control needs to do. Once I've built the check, I give it a broken case I know it should reject. If it passes, I need to understand what the test missed.

I keep the evidence with the decision and spell out what I couldn't verify. For example, a script can check that someone other than the author approved the final revision of a change — judging whether that review actually addressed the risk still takes a person.

Compare all three pillars side by side in [engineering projects](engineering/README.md#how-the-three-reviews-work), or walk through the portfolio hands-on in five minutes in the [reviewer guide](REVIEWER-GUIDE.md).

## Three case studies

### [Evidence collection](evidence-collector/CASE-STUDY.md) · A.8.24 and A.8.32

I set a renewal threshold of 14 days for HTTPS certificates. In the [offline test](evidence-collector/test_collect.py#L704-L724 "test_cryptography_tls_trust_and_expiry"), a trusted certificate with exactly 14 days left passes; move its expiry one second earlier and it fails.

The [collector](evidence-collector/README.md) checks parts of 24 Annex A controls using Linux and GitHub data — including change approvals, source-code access, root access, installed software baselines, known exploited vulnerabilities, and a [backup restore drill](evidence-collector/README.md#what-counts-as-evidence). It writes NIST OSCAL 1.2.2 Assessment Results, a CycloneDX 1.6 SBOM, and supports independent off-server timestamps and locked copies. [Configure it](evidence-collector/CONFIGURATION.md) for your own host; all collector tests run offline with Python 3.10+ ([reproduce the boundary](evidence-collector/CASE-STUDY.md#reproduce-the-boundary-offline)).

### [AI agent authorization](engineering/mcp-policy-gate/CASE-STUDY.md) · A.8.2

An analyst asks a release agent to deploy a change. The agent has deployment rights and the request carries a signed approval, but the analyst lacks permission. My Model Context Protocol (MCP) proxy blocks the request before it ever reaches the tool. Checking the mock server's own log confirms only the authorized ticket read and the engineer's approved release went through.

[Run the simulation](engineering/mcp-policy-gate/README.md#run-the-demo) locally with Python 3.10+, Make, and Open Policy Agent (OPA) 1.x.

### [Cloud infrastructure](engineering/compliance-pipeline/CASE-STUDY.md) · A.8.24, A.5.15 and A.8.3

An S3 storage bucket sends its access logs to a second bucket that's easy to overlook. To test my [Rego rule](engineering/compliance-pipeline/policies/sc28_encryption_aws.rego), I removed the encryption settings for both buckets from a copy of the Terraform plan. Conftest flagged each by name, giving a clear reason to reject the plan. Verifying how AWS stored the files afterward would require a separate check.

[Run the plan checks](REVIEWER-GUIDE.md#further-example-cloud-infrastructure-a824) locally with Conftest (the original AWS environment was torn down after the exercise). In the companion [IAM access review](engineering/compliance-pipeline/CASE-STUDY.md#can-the-report-reader-read-more-than-one-file), widening a report reader's object ARN to `*` causes Conftest to reject the plan and record the denial in OSCAL.

## How the governance documents connect to the tests

- **[Statement of Applicability](portfolio/soa.md), [ISMS library](portfolio/library.md), and [processes](portfolio/processes.md):** Design decisions for all 93 ISO/IEC 27001:2022 Annex A controls, 205 templates, 18 processes, and [framework mappings as JSON](portfolio/framework-mappings.md).
- **[Example risk register](portfolio/risk-register.md):** 16 invented risks showing why each control exists, from pre-treatment score to selected controls and residual risk.
- **[Process page for all 93 controls](portfolio/controls.md):** Names what a script checks, what it leaves open, and which manual test applies. A script never marks a control effective on its own.
- **[Traceability records](traceability.json):** Mechanically links requirements to implementations, tests, evidence IDs, coverage, and data sources (`live`, `repository`, `synthetic`, or `historical`), enforced in CI by [`tools/validate_templates.py`](tools/validate_templates.py).
- **[Self-assessment of this repository](audit/README.md):** Eight Annex A controls tested on the repository's own changes, checks and settings, with work papers, evidence and a [one-page report](audit/2026-12/report.md). The owner signed it, so it isn't an independent audit.
- **[Annex A tools and supporting labs](engineering/grc-labs/README.md):** [`export-checks`](engineering/grc-labs/export-checks/README.md) (31 controls via exported lists), [`manual-tests`](engineering/grc-labs/manual-tests/README.md) (due tests and findings), [`control-status`](engineering/grc-labs/control-status/README.md) (one priority page for all 93 controls), [`iam-audit`](engineering/grc-labs/iam-audit/README.md), [`grc-policy-as-code`](engineering/grc-labs/grc-policy-as-code/README.md), and the [offline NIST lookup](engineering/oscal-control-lookup/README.md).

## Adapt or review the templates

The 205 templates in [`isms-templates/`](isms-templates/) are written for a fictional German GmbH. This repository includes the [`adapt-isms-template`](.agents/skills/adapt-isms-template/SKILL.md) agent skill (`.agents/skills/adapt-isms-template/`, linked from `.claude/skills/adapt-isms-template`) and a standalone Python checker so you can tailor them to your own organization or review an already-adapted policy against the original.

1. **Clone this repository** so the agent can read `isms-templates/` and `portfolio/` (on Windows with Claude Code, clone with `git clone -c core.symlinks=true ...` or point the agent directly at `.agents/skills/adapt-isms-template/SKILL.md`).
2. **Open the clone in a coding agent that reads Agent Skills** (Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, or Antigravity) and ask in plain English:
   - Adapt: *"Adapt `access-management-policy.md` for our 40-person UK SaaS company (ISO 27001 only, remote on AWS)."*
   - Review: *"Review our adapted Access Management Policy against the upstream template and check audit readiness."*
3. **Verify adapted files with Python 3.10+** (works with or without an AI agent; writes nothing to `isms-templates/`, and `adapted/` is gitignored):

```bash
python3 .agents/skills/adapt-isms-template/scripts/check_adapted.py \
  adapted/<org-slug> \
  --roles adapted/<org-slug>/role-map.json \
  --exclude change-log.md
```

Pass a single `.md` file for quick checks, `--keep-german` for organizations governed by German law, `--allow-framework NAME` for extra frameworks (such as `HIPAA` or `DORA`), or `--allow-open` to separate hard `[ERROR]` defects from intentional `[OPEN]` handover items.

## Verify the repository

### What the demo catches

Running `./scripts/demo.sh` on invented fixture data produces the full [example priority report](engineering/grc-labs/control-status/reports/example.md) across all 93 Annex A controls:

- **Summary counts:** **35** controls under *Do first*, **5** under *Then*, **1** under *Plan*, and **52** waiting for their first manual test (0 marked effective without human review).
- **Concrete examples flagged in the fixture run:** one person holding both `approve payment` and `create payment` roles (`A.5.3`), a former employee's account still active 18 days after departure (`A.5.18`), and a failed manual test with no recorded follow-up finding (`A.5.19`).

### Run it locally

Try the 93-control Annex A workflow offline with Python 3.10+ (zero external packages, invented fixture data), or run the full verification suite:

```bash
git clone https://github.com/michaelxhuber/grc-engineering-portfolio.git
cd grc-engineering-portfolio
./scripts/demo.sh        # 5-second stdlib demo (export checks + manual tests + 93-control status)
./scripts/verify-all.sh  # full test, policy, privacy, and schema suite
```

[GitHub Actions](.github/workflows/checks.yml) runs the full verification suite on pull requests and every Monday, alongside [GitHub CodeQL](QA.md#automatic-checks). The [QA plan](QA.md) explains the test levels, bug severities, and release checklist; [`THREAT-MODEL.md`](THREAT-MODEL.md) maps every trust boundary in the repository.

[Changelog](CHANGELOG.md) · [Plain-text index](llms.txt) · [Threat model](THREAT-MODEL.md) · [QA plan](QA.md)

## Verify a release

GitHub signs an immutable attestation record for releases after v1.11.0 containing the tag, commit, and attached file checksums:

```bash
gh release verify vX.Y.Z -R michaelxhuber/grc-engineering-portfolio
gh release verify-asset vX.Y.Z path/to/file -R michaelxhuber/grc-engineering-portfolio
```

The record proves nobody changed the tag or attached files after publishing (clone the tag directly rather than relying on GitHub's auto-generated source archives).

## Terms and credits

This independent personal project represents my own work and opinions. It carries no employer endorsement. The examples are provided without warranty and make no claim of certification or regulatory compliance. Seek appropriate legal and compliance advice before using them in production.

Content is licensed under [CC BY 4.0](LICENSE) with credit to Michael Huber. Code is licensed under [MIT](LICENSE-CODE). The [NIST data sources](engineering/oscal-control-lookup/README.md#data-provenance-and-licensing) include provenance, licences, and SHA-256 digests.

The [GRC Engineering Club](https://www.grcengclub.com) provided the six-week AWS project structure. I developed the implementations, tests, and extensions. Standards are referenced by ID and short title. Trademarks belong to their owners.
