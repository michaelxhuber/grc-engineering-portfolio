# GRC Engineering Portfolio

[![Repository checks](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml/badge.svg)](https://github.com/michaelxhuber/grc-engineering-portfolio/actions/workflows/checks.yml)

I work in information security governance and business continuity. One question I keep coming back to is how we know whether the controls we document actually work.

In this portfolio I test proposed changes to cloud infrastructure, collect evidence from running systems and check what an AI agent can do on someone's behalf. For each review, I want someone else to be able to repeat the test and see how I reached my decision.

**Michael Huber** · [CGRC, SSCP and Security+](portfolio/index.md#certifications)

[Governance documents](portfolio/index.md) · [Engineering projects](engineering/README.md) · [Adapt the templates](#adapt-or-review-the-templates) · [Five-minute reviewer guide](REVIEWER-GUIDE.md) · [Verify the repository](#verify-the-repository)

## Five-minute walkthrough

I follow three controls from the Statement of Applicability to a test you can rerun: a Terraform plan check, a certificate expiry check and an AI agent authorization check. Each section ends with what the evidence supports and what it doesn't.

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

## Run three checks in your browser

On the [demo page](https://michaelxhuber.github.io/grc-engineering-portfolio/), you can disable the account of a leaver, remove the encryption of a storage bucket or let an AI agent ask for a deployment, and see how each check decides. You need no account and no installation. The page runs [the same code](engineering/browser-demo/README.md) as the command line, on invented data.

## How I review a control

**Risk → Requirement → Implementation → Test → Evidence → Assessment → Limitation**

I start with what could go wrong and write down what the control needs to do. Once I've built the check, I give it a case I know it should reject. If it passes, I need to understand what the test missed.

I keep the evidence with the decision and spell out what I couldn't verify. For example, I can automate the check that someone other than the author approved the final revision of a pull request. Judging whether the review addressed the risk still takes a person.

You can [compare the three projects at each stage](engineering/README.md#how-the-three-reviews-work). The [reviewer guide](REVIEWER-GUIDE.md) works through one example, A.8.24, using saved Terraform plans and a sample certificate report.

## Three case studies

### [Cloud infrastructure](engineering/compliance-pipeline/CASE-STUDY.md) · A.8.24, A.5.15 and A.8.3

An S3 bucket sends its access logs to a second bucket that's easy to overlook. To test my [Rego rule](engineering/compliance-pipeline/policies/sc28_encryption_aws.rego), I removed the encryption settings for both buckets from a copy of the Terraform plan. Conftest flagged each by name, which gives me a reason to reject the plan. Verifying how AWS stored the files would require a separate check.

[Run the plan checks](REVIEWER-GUIDE.md#4-test) locally with Conftest. I took the original AWS environment down after the exercise.

A reporting job needs one CSV file. In the [IAM access review](engineering/compliance-pipeline/CASE-STUDY.md#can-the-report-reader-read-more-than-one-file), I keep the role and action fixed and change the object ARN to `*`. Run both plans offline to see why Conftest rejects the second one and how the denial appears in OSCAL.

### [Evidence collection](evidence-collector/CASE-STUDY.md) · A.8.24 and A.8.32

I set a renewal threshold of 14 days for HTTPS certificates. In the [offline test](evidence-collector/test_collect.py#L704-L724 "test_cryptography_tls_trust_and_expiry"), a trusted certificate with exactly 14 days left passes. Move its expiry one second earlier and it fails. Even during the 24-hour evidence window, a certificate can cross that threshold.

The [collector](evidence-collector/README.md) checks parts of 24 Annex A controls using Linux and GitHub data, including approval of merged changes. For source code access, root access and installed software, it compares the real state with a list that a person approved. A [restore drill](evidence-collector/README.md#what-counts-as-evidence) shows whether a backup can be used. [Configure it](evidence-collector/CONFIGURATION.md) for your own host. It writes NIST OSCAL 1.2.2 Assessment Results and a CycloneDX 1.6 SBOM. All 403 collector tests run offline. [Run the certificate and approval tests](evidence-collector/CASE-STUDY.md#reproduce-the-boundary-offline) with Python 3.

### [AI agent authorization](engineering/mcp-policy-gate/CASE-STUDY.md) · A.8.2

An analyst asks a release agent to deploy a change. The agent has deployment rights and the request has a signed approval, but the analyst lacks permission. My Model Context Protocol (MCP) proxy blocks the request. I check the mock server's own log to verify what reached it. It records the analyst's ticket read and the release engineer's approved deployment.

[Run the simulation](engineering/mcp-policy-gate/README.md#run-the-demo) locally with Python 3, Make and Open Policy Agent (OPA) 1.x. The result covers the simulated session.

## How the governance documents connect to the tests

The [Statement of Applicability](portfolio/soa.md) records design decisions for all 93 Annex A controls in ISO/IEC 27001:2022. The [ISMS library](portfolio/library.md) contains 205 templates, and [18 processes](portfolio/processes.md) describe who performs the work.

The [traceability records](traceability.json) show which parts I've tested. Each entry links a requirement to its implementation, test, evidence ID, coverage and data source. The data source is `live` for checks that read a real system, `repository` for checks of this repository's own files, `synthetic` for invented data and `historical` for an AWS environment that no longer exists. No entry claims full coverage: each check tests a part of its control. For example, A.8.2 has separate entries for the agent's policy and the runtime test that checks whether the tool received a call. [CI checks these links](tools/validate_templates.py).

The [process page](portfolio/controls.md) has a record for every one of the 93 controls: what a script checks, what the script leaves open and which manual test covers the control. A script result never sets a conclusion, and no control has one yet.

The [example risk register](portfolio/risk-register.md) shows why each control was chosen. It has 16 invented risks for an invented company, from the score before treatment to the chosen controls and the remaining risk. The Statement of Applicability and the process page link every control back to its risks or to another reason, such as a law.

The [framework mappings](portfolio/framework-mappings.md) of all templates are also available as JSON, with a lookup command for scripts and AI agents.

The [ten engineering labs](engineering/grc-labs/README.md) include IAM auditing, an IT general controls workbook and a tool that [compares exported lists](engineering/grc-labs/export-checks/README.md), for example leavers with active accounts. Another tool [tracks the manual control tests](engineering/grc-labs/manual-tests/README.md) that no script can do, and [one page](engineering/grc-labs/control-status/README.md) shows what needs attention for all 93 controls. I use the [offline NIST lookup](engineering/oscal-control-lookup/README.md) to find related requirements.

## Adapt or review the templates

The 205 templates in [`isms-templates/`](isms-templates/) are written for a fictional German GmbH. This repository includes the [`adapt-isms-template`](.agents/skills/adapt-isms-template/SKILL.md) agent skill (`.agents/skills/adapt-isms-template/`, linked from `.claude/skills/adapt-isms-template`) and a standalone Python checker so you can tailor them to your own organization or review an already-adapted policy against the original.

1. **Clone this repository** so the agent can read `isms-templates/` and `portfolio/` (on Windows with Claude Code, clone with `git clone -c core.symlinks=true ...` or point the agent directly at `.agents/skills/adapt-isms-template/SKILL.md`).
2. **Open the clone in a coding agent that reads Agent Skills** (Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI or Antigravity) and ask in plain English:
   - Adapt: *"Adapt `access-management-policy.md` for our 40-person UK SaaS company (ISO 27001 only, remote on AWS)."*
   - Review: *"Review our adapted Access Management Policy against the upstream template and check audit readiness."*
3. **Verify adapted files with Python 3** (works with or without an AI agent; writes nothing to `isms-templates/`, and `adapted/` is gitignored):

```bash
python3 .agents/skills/adapt-isms-template/scripts/check_adapted.py \
  adapted/<org-slug> \
  --roles adapted/<org-slug>/role-map.json \
  --exclude change-log.md
```

Pass a single `.md` file for quick checks, `--keep-german` for organizations governed by German law, `--allow-framework NAME` for extra frameworks (such as `HIPAA` or `DORA`), or `--allow-open` to separate hard `[ERROR]` defects from intentional `[OPEN]` handover items.

## Verify the repository

```bash
git clone https://github.com/michaelxhuber/grc-engineering-portfolio.git
cd grc-engineering-portfolio
./scripts/verify-all.sh
```

The [runner](scripts/verify-all.sh) lists each group that passed or was skipped. `OK` means every group passed. `PARTIAL` exits successfully when optional checks were skipped. A failed check stops the run with a nonzero exit. [GitHub Actions](.github/workflows/checks.yml) runs on pull requests and every Monday. Its `QA gate` summarizes the tests, dependency audits, policy checks, privacy scans and NIST OSCAL schema validation. The [QA plan](QA.md) explains the test levels, how bugs are handled and what must be true before a release.

[Changelog](CHANGELOG.md) · [Plain-text index](llms.txt)

## Verify a release

GitHub signs a record of each release after v1.11.0. It holds the tag, the commit and the checksums of the attached files. With the [GitHub CLI](https://cli.github.com/), you can check that a release and a downloaded file still match it:

```bash
gh release verify vX.Y.Z -R michaelxhuber/grc-engineering-portfolio
gh release verify-asset vX.Y.Z path/to/file -R michaelxhuber/grc-engineering-portfolio
```

The record shows that nobody changed the tag or the files after the release was published. The title and the notes can still change. It doesn't show that the code is free of errors. GitHub's automatic source code archives can't be verified this way. Clone the tag instead and compare its commit with the one in the record.

## Terms and credits

This independent personal project represents my own work and opinions. It carries no employer endorsement. The examples are provided without warranty and make no claim of certification or regulatory compliance. Seek appropriate legal and compliance advice before using them in production.

Content is licensed under [CC BY 4.0](LICENSE) with credit to Michael Huber. Code is licensed under [MIT](LICENSE-CODE). The [NIST data sources](engineering/oscal-control-lookup/README.md#data-provenance-and-licensing) include provenance, licences and SHA-256 digests.

The [GRC Engineering Club](https://www.grcengclub.com) provided the six-week AWS project structure and the [ITGC workbook](engineering/grc-labs/itgc-workbook/README.md) brief. I developed the implementations, tests and extensions. Standards are referenced by ID and short title. Trademarks belong to their owners.
