# Quality assurance

How this repository is tested, what happens when something is wrong, and what must be true before a release.

## What can go wrong

The worst bug in a compliance tool is a check that passes although the control has failed. A crash is annoying, but people notice it. A wrong pass ends up in a report. The severity levels follow from that:

| Severity | Meaning | What happens |
|---|---|---|
| S1 | A check passes although it should fail, or private data is published | Fix it before any other work. No release while one is open. |
| S2 | A crash, or another wrong result | Fix it before the next release, or list it under [known limits](#known-limits). |
| S3 | Wrong or unclear text | Fix it with the next change to that file. |

## Test levels

| Level | Question | Where |
|---|---|---|
| Static checks | Does the code contain typical mistakes? | [`scripts/lint.sh`](scripts/lint.sh): ruff, ShellCheck and actionlint |
| Unit tests | Does each check pass and fail when it should? | `test_*.py` and `*_test.rego` next to the code |
| Negative tests | Does a broken Terraform plan, an empty file or a missing tool lead to a failure? | Conftest steps in [`checks.yml`](.github/workflows/checks.yml), [`test_fail_closed.py`](evidence-collector/test_fail_closed.py), [`test_evidence_gaps.py`](evidence-collector/test_evidence_gaps.py) |
| End-to-end tests | Do the parts work together? | [MCP demo](engineering/mcp-policy-gate/README.md#run-the-demo), [GitLab gate](engineering/grc-labs/gitlab-ci-gate/README.md), [policy lab](engineering/grc-labs/grc-policy-as-code/README.md#run-the-foundation) |
| Format tests | Does the output match the published standard? | NIST OSCAL 1.2.2 JSON Schema |
| Document tests | Are links, counts, clause IDs and settings in the documents true? | [`tools/`](tools/) |

All tests run offline with invented data. They need no cloud account and no real host.

## Automatic checks

These jobs run on every pull request, on `main` and once a week. The weekly run finds checks that break without a change here, for example because a date has passed or a download has moved.

| Job | What it protects against |
|---|---|
| Site, Python tests, and OSCAL 1.2.2 schema | Bugs in the tools, broken links, invalid OSCAL files |
| Static checks and collector coverage | Typical code mistakes, collector code without tests (at least 88% of lines and branches must be reached) |
| Collector tests on the oldest supported Python | Code that needs a newer Python than the documentation says |
| OPA / Rego and Conftest fail-closed checks | Policies that let a broken configuration pass |
| Terraform, Rego and Wasm parity | Terraform code that no longer validates, a browser policy that decides differently from OPA |
| Gitleaks 8.30.1 and byte-level privacy scan | Secrets and private data, also in old commits, and changes to frozen files |

A separate workflow checks the branch name, title, description, label and commits of each pull request.

[`test_qa_gates.py`](tools/test_qa_gates.py) checks the checks. It fails if a test folder doesn't run in CI and in `verify-all.sh`, if an action or tool has no fixed version, or if this table misses a job.

## Run the checks yourself

```bash
python3 -m venv .venv
.venv/bin/pip install -r tools/requirements-dev.txt -r engineering/grc-labs/compliance-reporter/requirements.txt
PATH="$PWD/.venv/bin:$PATH" ./scripts/verify-all.sh
```

The runner lists what it skipped because a tool is missing. While you work on a fix, run only the test folder you changed. Run everything once before you open the pull request.

## When a change is done

1. A new check has a test that passes and one that fails. A bug fix has a test that fails on the old code.
2. If the same mistake could happen elsewhere, the test or a CI check covers all those places.
3. Missing, old, damaged or future-dated input leads to `fail` or `error`.
4. Documents, counts and the [changelog](CHANGELOG.md) match the change.
5. All jobs are green, and the pull request says what was tested and what wasn't.

Don't skip or loosen a test to get a green run. If a test is wrong, explain why in the pull request that changes it.

## Report a problem

Open a [bug report](https://github.com/michaelxhuber/grc-engineering-portfolio/issues/new?template=bug_report.yml). It asks for the severity, the steps and the expected result. Issues are public, so remove host names, account IDs and secrets first. For a security problem, write only that you found one and which tool it affects.

Each bug goes through the same steps:

1. Reproduce it with invented data.
2. Set the severity.
3. Write the failing test, then the fix.
4. Look for the same mistake in the other tools.
5. Link the issue in the pull request with `Fixes #N`.

## Release checklist

- [ ] No open S1 bug. Every open S2 bug is listed under known limits.
- [ ] All jobs are green on the commit that gets the tag.
- [ ] `./scripts/verify-all.sh` ends with `OK`, or the release notes say what was skipped.
- [ ] The changelog has a dated heading for the version, and the tag has the same number.
- [ ] The README and the reviewer guide still describe what the tools do. Follow the [reviewer guide](REVIEWER-GUIDE.md) once.
- [ ] After publishing, clone the tag into an empty folder and run `./scripts/verify-all.sh` there.

Every three months, look for newer versions of the pinned tools and actions. Update them in one pull request, so that a new failure has one possible cause.

## Known limits

- The tests use invented hosts and accounts. They show how a check decides, not that a real host is configured correctly.
- The IAM audit doesn't judge `Allow` statements with `NotAction`, or `AdministratorAccess` on roles.
- Terraform is checked up to the plan. Nothing is created in AWS.
- Live modes that read AWS or send data to KaitoSec are tested against recorded or invented answers only.
- One person maintains this repository, so there is no independent review of a change. The automatic checks reduce that risk but don't replace a second reviewer.
