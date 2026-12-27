# Quality assurance

How this repository is tested, what happens when something is wrong, and what must be true before a release.

## What can go wrong

The worst bug in a compliance tool is a check that passes although the control has failed. A crash is annoying, but people notice it. A wrong pass ends up in a report. The severity levels follow from that:

| Severity | Meaning | What happens |
|---|---|---|
| S1 | A check passes although it should fail, or private data is published | Fix it before any other work. No release while one is open. |
| S2 | A crash, or another wrong result | Fix it before the next release, or list it under [known limits](#known-limits). |
| S3 | Wrong or unclear text | Fix it with the next change to that file. |

## Threat-to-test coverage

Use one row per invariant in [the threat model](THREAT-MODEL.md). Link the test by name or enter `No test` and describe the gap.

| Threat | Test | Known gap |
| --- | --- | --- |
| `TM-01.1` Missing collector settings | [`test_missing_settings_fail`](evidence-collector/test_source_code_access.py) | Covers source access settings. |
| `TM-01.2` Unreadable evidence file | [`test_unreadable_memory_fails_closed`](evidence-collector/test_collect.py) | Covers unreadable update state. |
| `TM-01.3` Truncated command output | [`test_owner_merge_with_truncated_check_runs_fails_closed`](evidence-collector/test_collect.py) | Covers change-review check runs. |
| `TM-01.4` Unsupported operating system | [`test_other_systems_fail`](evidence-collector/test_known_exploited.py) | Covers the check for exploited vulnerabilities. Other checks fail only if a command they need is missing. |
| `TM-01.5` Unknown evidence format | [`test_missing_malformed_unknown_and_incomplete_stamps_fail_closed`](evidence-collector/test_collect.py) | Covers SSH stamps. |
| `TM-01.6` Stale evidence timestamp | [`test_stale_update_run_fails`](evidence-collector/test_collect.py) | Covers update runs. |
| `TM-01.7` Future evidence timestamp | [`test_every_time_that_a_check_reads_may_not_be_in_the_future`](evidence-collector/test_evidence_gaps.py) | Covers the listed host and CI sources. |
| `TM-01.8` Unknown network exposure field | [`test_settings_that_nobody_can_read_completely_fail`](evidence-collector/test_recovery_and_tls.py) | Covers Serve configuration. |
| `TM-01.9` Incomplete population check | [`test_first_parent_merges_pass_ignoring_branch_commits`](evidence-collector/test_collect.py) | Covers incomplete change history. |
| `TM-01.10` Secrets or tokens in collector outputs | [`test_the_reason_holds_only_text_from_the_code`](evidence-collector/test_settings_and_files.py) | Covers error messages. No test plants a secret and searches every output for it. |
| `TM-01.11` Temporary files left behind | [`test_a_failed_write_leaves_the_old_file_and_nothing_else`](evidence-collector/test_settings_and_files.py) | Covers atomic-write errors. |
| `TM-01.12` Temporary mounts left behind | No test | The collector creates no mounts today. |
| `TM-01.13` Private account names in collector outputs | [`test_each_new_way_to_become_root_fails_and_no_name_reaches_the_stamp`](evidence-collector/test_root_access.py) | Covers the stamp of the root review. |
| `TM-01.14` Temporary files left after interruption | [`test_a_stopped_drill_deletes_the_data_and_leaves_no_old_pass`](evidence-collector/test_restore_drill.py) | Covers the restore drill. |
| `TM-02.1` Empty or incomplete plan | [`test_empty_plan_fails_closed`](engineering/compliance-pipeline/policies/iam_aws_test.rego) | Covers the IAM gate. |
| `TM-02.2` Wildcard action grant | [`test_wildcard_action`](engineering/compliance-pipeline/policies/iam_aws_test.rego) | None known |
| `TM-02.3` Wildcard resource grant | [`test_wildcard_resource`](engineering/compliance-pipeline/policies/iam_aws_test.rego) | None known |
| `TM-02.4` Unencrypted storage | [`test_unencrypted_bucket_denied`](engineering/compliance-pipeline/policies/sc28_encryption_aws_test.rego) | Covers S3 buckets. |
| `TM-02.5` OPA and Wasm disagree | No test | The [parity check](engineering/grc-labs/grc-policy-as-code/scripts/check-agent-parity.mjs) compares fixtures. No test forces a mismatch. |
| `TM-03.1` Unregistered human | [`test_unknown_human`](engineering/mcp-policy-gate/tests/test_proxy.py) | None known |
| `TM-03.2` Permission outside shared scope | [`test_scope_intersection`](engineering/mcp-policy-gate/tests/test_proxy.py) | None known |
| `TM-03.3` Replayed approval | [`test_approved_deploy_once_even_after_replay`](engineering/mcp-policy-gate/tests/test_proxy.py) | None known |
| `TM-03.4` Expired approval | [`test_invalid_approvals`](engineering/mcp-policy-gate/tests/test_proxy.py) | None known |
| `TM-03.5` Changed signed arguments | [`test_invalid_approvals`](engineering/mcp-policy-gate/tests/test_proxy.py) | None known |
| `TM-03.6` OPA timeout or error | [`test_opa_failures`](engineering/mcp-policy-gate/tests/test_proxy.py) | None known |
| `TM-03.7` Audit log write failure | [`test_unwritable_audit`](engineering/mcp-policy-gate/tests/test_proxy.py) | None known |
| `TM-04.1` Missing export or log | [`test_untrusted_list_is_refused`](engineering/grc-labs/export-checks/tests/test_check_exports.py), [`test_a_log_that_cannot_be_read_gives_no_report`](engineering/grc-labs/manual-tests/tests/test_manual_tests.py) | None known |
| `TM-04.2` Empty export or log | [`test_untrusted_list_is_refused`](engineering/grc-labs/export-checks/tests/test_check_exports.py), [`test_a_log_that_cannot_be_read_gives_no_report`](engineering/grc-labs/manual-tests/tests/test_manual_tests.py) | None known |
| `TM-04.3` Truncated export or log | [`test_untrusted_list_is_refused`](engineering/grc-labs/export-checks/tests/test_check_exports.py), [`test_a_log_that_cannot_be_read_gives_no_report`](engineering/grc-labs/manual-tests/tests/test_manual_tests.py) | None known |
| `TM-04.4` Export or log with a wrong structure | [`test_untrusted_list_is_refused`](engineering/grc-labs/export-checks/tests/test_check_exports.py), [`test_a_log_that_cannot_be_read_gives_no_report`](engineering/grc-labs/manual-tests/tests/test_manual_tests.py) | None known |
| `TM-04.5` Stale export or log | [`test_untrusted_manifest_entry_is_refused`](engineering/grc-labs/export-checks/tests/test_check_exports.py), [`test_the_time_limit_of_the_control_decides`](engineering/grc-labs/manual-tests/tests/test_manual_tests.py) | None known |
| `TM-04.6` Future-dated export or log | [`test_untrusted_manifest_entry_is_refused`](engineering/grc-labs/export-checks/tests/test_check_exports.py), [`test_incomplete_records_do_not_count`](engineering/grc-labs/manual-tests/tests/test_manual_tests.py) | None known |
| `TM-04.7` Missing population rows | [`test_entry_that_a_list_leaves_out_is_found`](engineering/grc-labs/export-checks/tests/test_check_exports.py) | None known |
| `TM-04.8` Spreadsheet formulas in CSV | [`test_csv_has_every_open_item_and_no_formula`](engineering/grc-labs/manual-tests/tests/test_manual_tests.py) | Covers manual-test CSV. |
| `TM-04.9` Markup in reports | [`test_free_text_of_an_exception_cannot_change_the_report`](engineering/grc-labs/export-checks/tests/test_check_exports.py), [`test_text_from_an_input_cannot_change_the_page`](engineering/grc-labs/control-status/tests/test_control_status.py) | The report of the manual tests has no such test. |
| `TM-04.10` Changed or out-of-root evidence | [`test_missing_or_changed_evidence_does_not_count`](engineering/grc-labs/manual-tests/tests/test_manual_tests.py) | None known |
| `TM-04.11` Expired exception hides a finding | [`test_exception_ends`](engineering/grc-labs/export-checks/tests/test_check_exports.py) | None known |
| `TM-04.12` Broad exception hides a finding | [`test_exception_must_name_the_problem`](engineering/grc-labs/export-checks/tests/test_check_exports.py) | Covers imprecise problem matches. |
| `TM-04.13` Incomplete work-paper signature | [`test_a_signature_needs_a_person_a_date_and_every_decision`](audit/tests/test_audit.py) | None known |
| `TM-05.1` Markup in IAM reports | [`test_markdown_escapes_pipes_in_cells`](engineering/grc-labs/iam-audit/tests/test_cli.py) | Covers table pipes. |
| `TM-05.2` Spreadsheet formulas in IAM CSV | [`test_write_reports_neutralizes_csv_formula_injection`](engineering/grc-labs/iam-audit/tests/test_cli.py) | None known |
| `TM-05.3` Invalid input structure | [`test_damaged_data_files_give_an_error_message`](engineering/oscal-control-lookup/tests/test_lookup_control.py), [`test_boolean_fields_cannot_be_strings_or_numbers`](engineering/grc-labs/iam-audit/tests/test_cli.py) | The IAM test covers one field. |
| `TM-05.4` Lookup claims control satisfaction | No test | No test reads the output for such a claim. |
| `TM-06.1` Floating GitHub Action | [`test_pin_search_finds_a_floating_version`](tools/test_pipeline_check.py) | None known |
| `TM-06.2` Unverified CI download | [`test_download_search_needs_a_checksum_test_of_the_same_file`](tools/test_pipeline_check.py) | Covers download and verification wiring. |
| `TM-06.3` Missing or unsuccessful QA job | [`test_gate_requires_positive_results`](tools/test_qa_gates.py) | Covers gate results. Suite wiring is checked separately. |
| `TM-06.4` Frozen template changes | [`test_changed_added_and_removed_files_fail`](tools/test_check_frozen.py) | None known |
| `TM-06.5` Working-tree scan skips files | [`test_a_file_that_cannot_be_read_fails`](tools/test_personal_data_check.py) | Covers unreadable files in the personal-data scan. |
| `TM-06.6` History scan skips commits | [`test_unreadable_or_empty_history_fails`](tools/test_check_commits.py) | Covers commit texts and authors. No test proves that the Gitleaks step in CI reads the whole history. |
| `TM-06.7` Unexplained security lint suppression | [`test_a_weaker_search_for_security_mistakes_fails`](tools/test_pipeline_check.py) | None known |

## Test levels

| Level | Question | Where |
|---|---|---|
| Static checks | Does the code contain typical mistakes, including security mistakes? | [`scripts/lint.sh`](scripts/lint.sh): ruff, ShellCheck and actionlint |
| Unit tests | Does each check pass and fail when it should? | `test_*.py` and `*_test.rego` next to the code |
| Negative tests | Does a broken Terraform plan, an empty file or a missing tool lead to a failure? | Conftest steps in [`checks.yml`](.github/workflows/checks.yml), [`test_fail_closed.py`](evidence-collector/test_fail_closed.py), [`test_evidence_gaps.py`](evidence-collector/test_evidence_gaps.py) |
| End-to-end tests | Do the parts work together? | [MCP demo](engineering/mcp-policy-gate/README.md#run-the-demo), [`scripts/demo.sh`](scripts/demo.sh), [policy lab](engineering/grc-labs/grc-policy-as-code/README.md#run-the-foundation) |
| Tests on a real system | Do the reviews that need root understand the tools of a current Ubuntu version? | [`try_reviews.py`](tools/try_reviews.py) |
| Format tests | Does the output match the published standard? | NIST OSCAL 1.2.2 JSON Schema |
| Document tests | Are links, counts, clause IDs and settings in the documents true? | [`tools/`](tools/) |

The functional tests use synthetic data and need no cloud account. CI downloads tools, providers and reference schemas. The advisory checks query the Python and npm advisory services and OSV.

## Automatic checks

[Repository checks](.github/workflows/checks.yml) starts when a pull request opens, reopens, receives new commits or becomes ready for review. Drafts and documentation changes are included. A new run cancels an older run on the same PR. It also runs for merge queues, pushes to `main` and manual dispatches. The Monday schedule is 05:17 UTC on the default branch. The weekly run can catch a newly published advisory or a broken download.

| Job | What it protects against |
|---|---|
| Repository, Python tests, and OSCAL 1.2.2 schema | Bugs in the tools, broken links, personal data in files, invalid OSCAL files |
| Static checks and collector coverage | Typical code mistakes, collector code without tests (at least 88% combined statement and branch coverage) |
| Collector tests on the oldest supported Python | Code that needs a newer Python than the documentation says |
| Root reviews with the real tools of Ubuntu 26.04 | A new version of `apt`, `sudo`, `sshd` or `systemctl` that answers differently from the prepared examples in the unit tests |
| OPA / Rego and Conftest fail-closed checks | Policies that let a broken configuration pass |
| Terraform, Rego and Wasm parity | Terraform code that no longer validates, a browser policy that decides differently from OPA |
| Python and npm dependency advisories | Known vulnerabilities in the resolved Python requirements, the policy lab lockfile and the pinned OPA, Conftest, Gitleaks and Terraform releases, and a licence from the [approved list](tools/approved-licences.json) for every package |
| Gitleaks 8.30.1 and byte-level privacy scan | Secrets and private data, also in old commits, and changes to frozen files |
| QA gate | A missing, failed, cancelled or skipped job being mistaken for a successful review |

GitHub CodeQL default code scanning also runs separately on pull requests and `main` across Python, JavaScript, and GitHub Actions workflow files (part of A.8.28).

**Merge enforcement.** In a branch protection rule or ruleset for `main`, require the `QA gate` status check from GitHub Actions once the workflow has run, with administrator bypass disabled. Only the branch rule makes this check mandatory for merging. Require `Check pull request conventions` separately to enforce the pull request rules. That workflow runs on non-draft pull requests.

The [pull request template](.github/pull_request_template.md) asks for the security impact, the way back and what could go wrong or be misused. Consider that last question during the design of a new tool. A line or two is enough for a small change, and “None, because ...” is a valid answer. The conventions check requires all three answers. Reviewers assess the answers. Dependabot pull requests still follow the commit rules and skip the template requirements.

Resolve merge conflicts before relying on a PR run. A fork may need a maintainer to authorize its first run. Never switch to a privileged trigger to execute proposed code.

[`pipeline_check.py`](tools/pipeline_check.py) checks the trigger block, job dependencies, success rule, suite commands, action references, download checksums, Python and npm lock files and audited manifests. It also checks that the search for security mistakes covers all Python code and that every accepted finding has a reason. It also checks that Dependabot covers every folder with dependencies. These are the checks for parts of A.5.21, A.8.8, A.8.25 and A.8.28 on the [process page](portfolio/controls.md). It reads files and can't see GitHub's settings. [`test_qa_gates.py`](tools/test_qa_gates.py) checks the job table and runs the success rule with failed, skipped and missing jobs. The audit includes every Python package in the lock files, also the indirect ones. Advisory checks cannot rule out unknown issues.

## Run the checks yourself

```bash
python3 -m venv .venv
.venv/bin/pip install --require-hashes -r tools/requirements-build.txt
.venv/bin/pip install --require-hashes --no-build-isolation -r tools/requirements-dev.txt
PATH="$PWD/.venv/bin:$PATH" ./scripts/verify-all.sh
```

The runner lists any skips. To include the licence check, set `LICENCE_PYTHON` to the Python of its environment. To include schema checks, set `OSCAL_SCHEMA_PATH` to the NIST 1.2.2 assessment results schema, `MCP_OSCAL_PATH` to the [demo output](engineering/mcp-policy-gate/README.md#run-the-demo), `OSCAL_MODEL_SCHEMA_DIR` to the [component and profile schema directory](engineering/compliance-pipeline/oscal/README.md) and `CYCLONEDX_SCHEMA_DIR` to the CycloneDX 1.6.2 schema directory. CI separately runs the root reviews on a real system, the dependency audits, Terraform plan, Wasm comparison, minimum Python version and full-history secret scan.

To repeat the online dependency checks from a clean checkout, use a separate environment.

```bash
python3 -m venv tools/.venv
tools/.venv/bin/pip install --require-hashes -r tools/requirements-audit.txt
tools/.venv/bin/pip-audit --strict --require-hashes --disable-pip -r tools/requirements-audit.txt \
  -r tools/requirements-build.txt -r tools/requirements-dev.txt \
  -r engineering/compliance-pipeline/oscal/requirements.txt \
  -r engineering/grc-labs/iam-audit/requirements.txt
(cd engineering/grc-labs/grc-policy-as-code && npm audit --ignore-scripts --audit-level=low)
python3 tools/tool_advisories.py
```

[`try_reviews.py`](tools/try_reviews.py) adds a root account and other risky changes. It runs only on a runner that GitHub hosts and deletes after the job.

### Python packages with checksums

Each `requirements*.in` file names the packages that this repository uses directly. The `requirements*.txt` file next to it is the lock file. It lists every package with its version and SHA-256 checksums. pip stops if a package is missing from the list or its file differs. The checksums come from PyPI, so they notice a file that was swapped later. They don't notice a version that was harmful from the start.

To change a package, edit the `.in` file and write all lock files again. The lock files are made for Python 3.12, the version of the CI runner, and need Python 3.12 or newer.

```bash
python3.12 -m venv .venv
.venv/bin/pip install --require-hashes -r tools/requirements-build.txt
PATH="$PWD/.venv/bin:$PATH" ./scripts/lock-python.sh
```

`actionlint-py` has no ready-made package, so pip builds it. `requirements-build.txt` locks the tools for that, and `--no-build-isolation` makes pip use them. The pip that comes with Python itself has no checksum here.

For the licences, follow the steps at the top of [`licence_check.py`](tools/licence_check.py). If a package isn't approved, replace it, or add its licence to the list in a pull request that says why. If the licence can't be read, read the package's licence file and add the result with the SHA-256 of the file under `reviewed`.

If an audit fails, check the advisory and its dependency chain. Upgrade or remove the affected dependency, then run that audit again. A failed download leaves the result unknown and blocks the gate.

The OSV check reads the tool versions from [the CI workflow](.github/workflows/checks.yml), queries both Gitleaks module paths and requires a known advisory for an older OPA release as a control. It covers advisories for the tools’ own releases. Libraries built into the tools are outside its scope. A hit prints the affected tool, version and advisory IDs. Review the advisory, update the version and the pinned SHA-256 to a fixed release, and rerun the check. If no fixed release exists, the gate stays blocked while the affected tool is in use.

While you work on a fix, run only the test folder you changed. Run everything once before you open the pull request.

## When a change is done

1. A new check has a test that passes and one that fails. A bug fix has a test that fails on the old code.
2. If the same mistake could happen elsewhere, the test or a CI check covers all those places.
3. Missing, old, damaged or future-dated input leads to `fail` or `error`.
4. A claim that something restarts or recovers by itself has a test that stops it. The test shows a new process with the earlier data, and the pull request names what the test leaves open.
5. Documents, counts and the [changelog](CHANGELOG.md) match the change.
6. All jobs are green, and the pull request says what was tested and what wasn't.

Don't skip or loosen a test to get a green run. If a test is wrong, explain why in the pull request that changes it.

## Report a problem

Open a [bug report](https://github.com/michaelxhuber/grc-engineering-portfolio/issues/new?template=bug_report.yml). It asks for the severity, the steps and the expected result. Issues are public, so remove host names, account IDs and secrets first. Keep security details out of public issues. If private vulnerability reporting is enabled, use the repository’s Security tab. Otherwise give only the affected tool and use “withheld for security” for the reproduction and result.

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
- [ ] Release immutability is on in the repository settings. GitHub then signs a record of the tag, the commit and the attached files.
- [ ] The release starts as a draft, and all files are attached before it is published. After that, neither the files nor the tag can change. A mistake needs a new version.
- [ ] After publishing, `gh release verify vX.Y.Z` succeeds, and so does `gh release verify-asset vX.Y.Z FILE` for each attached file. If not, say so in the release notes.
- [ ] After publishing, clone the tag into an empty folder and run `./scripts/verify-all.sh` there.

## Verify a release

For releases after v1.11.0, use the GitHub CLI to check the signed record for the tag and commit, then check each attached file. Replace the version and file path with the ones you want to verify.

```bash
gh release verify vX.Y.Z -R michaelxhuber/grc-engineering-portfolio
gh release verify-asset vX.Y.Z path/to/file -R michaelxhuber/grc-engineering-portfolio
```

Clone the tag directly to inspect the source. GitHub's generated source archives are outside the signed record.

## Updates

[Dependabot](.github/dependabot.yml) looks for new versions of the GitHub Actions, Python packages, npm packages and Terraform providers once a month. It opens one pull request for each of these four types. If security updates are on in the repository settings, a fix for a known vulnerability gets its own pull request as soon as GitHub reports it. Nothing merges by itself: every update needs a green QA gate and a merge by the owner. If an update breaks a check, fix the cause or leave the pull request open. Don't loosen the check.

Dependabot can't update the tools that CI downloads with a checksum: OPA, Conftest, gitleaks, Terraform and the reference schemas. Look for newer versions of them every three months, and update them in one pull request. The checksums are in [`checks.yml`](.github/workflows/checks.yml), not downloaded with the tools, so a replaced download fails. For a new version, download the file, compare its SHA-256 with the one that the project publishes, and write it into the workflow.

## Known limits

- The tests use invented hosts and accounts. They show how a check decides, not that a real host is configured correctly.
- The IAM audit doesn't judge `Allow` statements with `NotAction`, or `AdministratorAccess` on roles.
- Terraform is checked up to the plan. Nothing is created in AWS.
- Live modes that read AWS are tested against recorded or invented answers only.
- One person maintains this repository, so there is no independent review of a change. The owner [accepts this risk](audit/risk-acceptance-f-03.md) until 31 March 2027. The automatic checks reduce that risk but don't replace a second reviewer. Neither does an automatic code review by an AI model: it follows the [review rules](AGENTS.md#code-review-rules) and [threat model](THREAT-MODEL.md), only advises, and doesn't count as an approval. [`tools/check_threat_model.py`](tools/check_threat_model.py) fails CI if a new code or governance directory is left out of `THREAT-MODEL.md`.
