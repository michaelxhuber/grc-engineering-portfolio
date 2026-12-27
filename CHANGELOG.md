# Changelog

All notable changes to this portfolio are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- [Supplier list](audit/suppliers.md) with ratings, and a record of the first [access review](audit/access-reviews.md), for findings F-09 and F-10 of the self-assessment. Both are due again by 27 March 2027.

### Changed
- Pull requests must describe the security impact, how to undo the change or recover, and what could go wrong or be misused.
- The restore drill accepts only SQLite table names made of ASCII letters, digits and underscores, and stops before the restore if a plan names anything else.
- CI checks the pinned OPA, Conftest, Gitleaks and Terraform releases for known advisories using OSV.
- Every Python package, also the indirect ones, has a fixed version and SHA-256 checksums. pip stops if a file differs, and CI fails if an install skips the checksums.
- The test plan lists every threat from the threat model with its test and the known gap. CI fails if a threat has no row or a named test doesn't exist.

## [1.14.0] - 2026-12-27

### Added
- [Risk acceptance for finding F-03](audit/risk-acceptance-f-03.md): no second person approves changes. It ends on 31 March 2027 and names the controls that lower the risk, the known gaps and the part of the finding that stays open.
- [`audit/`](audit/README.md) holds a self-assessment of this repository against eight ISO/IEC 27001 controls, with a [report](audit/2026-12/report.md), work papers and evidence. AI prepares the evidence and proposes a result, and a person decides on every item and signs. The complete list of changes can be collected again from the public GitHub API.
- [`scripts/demo.sh`](scripts/demo.sh) runs the offline 93-control Annex A workflow (exported-list checks, due manual tests with owners, and the unified control-status queue) in a few seconds using Python 3.10+ (standard library only).
- [`THREAT-MODEL.md`](THREAT-MODEL.md) defines six architecture-level trust boundaries (`TM-01` to `TM-06`) across every code, lab, workflow, skill, and governance surface in the repository, wired into `AGENTS.md` and the pull request template and checked for directory coverage by [`tools/check_threat_model.py`](tools/check_threat_model.py).
- [`evidence_copy.py`](evidence-collector/evidence_copy.py) gets an outside timestamp (RFC 3161) for the stored registers and copies them to storage that refuses changes. [`evidence_proof.py`](evidence-collector/evidence_proof.py) lets an auditor check both on another machine. With `ISMS_COPY_STAMP` set, A.5.28 also fails if the copy differs, isn't locked or is missing.
- The register and the OSCAL file name the version of the evidence collector that wrote them, and [`collector_version.py`](evidence-collector/collector_version.py) compares it with a fresh copy. Each result also says how many items the check looked at, where the list comes from and what it leaves out.
- [`manual_tests.py`](engineering/grc-labs/manual-tests/README.md) runs the routine around the manual control tests. It lists the tests that are due, the test records with gaps, failed tests without a finding, and findings without a fix or a passed retest. A person still does each test and draws the conclusion.
- [`check_exports.py`](engineering/grc-labs/export-checks/README.md) has 27 more rules, for parts of 26 more controls. They read lists such as managed devices, incidents, sensors and test data. Seven rules also find entries that a list leaves out, because they compare it with a second source. All data is invented.
- The evidence collector checks parts of A.5.30 and A.8.21: whether the last restore drill met a target time, and whether the served endpoints refuse TLS 1.0 and 1.1. A.5.30 fails until `ISMS_RESTORE_TARGET_MINUTES` is set.
- The evidence collector checks parts of A.5.7 and A.5.36: whether an installed Debian or Ubuntu package has a known exploited vulnerability, and whether a check of a policy has been open for more than 14 days. A.5.7 sends the names and versions of the installed packages to OSV.
- The evidence collector stores one register per day with linked hashes. New checks for parts of A.5.28 and A.5.33 find changed, missing or unlisted records, recent gaps and missing write protection. They need no settings, but only the owner may be able to write to `ISMS_STATE`.
- [`tools/personal_data_check.py`](tools/personal_data_check.py) looks for email addresses, phone numbers, IBANs and payment card numbers in every file of this repository, for a part of A.5.34. CI fails for a value that isn't on a [list with reasons](tools/allowed-personal-data.json) and for a file that it can't read. The output never shows the value.
- [`check_exports.py`](engineering/grc-labs/export-checks/README.md) compares exported lists with rules from one file. The first five rules find accounts, devices and badges of leavers, badge use after the last day, and people who hold two roles that exclude each other. They cover parts of A.5.3, A.5.11, A.5.18, A.6.5 and A.7.2 with invented data. A list that is missing, cut off, old or unreadable never passes.
- The evidence collector checks part of A.8.6: space and inodes of every disk file system, the memory that programs can still get, and whether a disk would be full within 30 days at its average growth. It needs no settings.
- CI searches all Python code for typical security mistakes, such as a command that is started through a shell with outside input. An accepted finding needs a reason in the code. [`tools/pipeline_check.py`](tools/pipeline_check.py) checks these rules for a part of A.8.28.
- [`tools/licence_check.py`](tools/licence_check.py) compares the licence of every Python and npm package with an [approved list](tools/approved-licences.json), for a part of A.5.32. CI fails for a licence that isn't on the list, is missing or can't be read.
- [`control_status.py`](engineering/grc-labs/control-status/README.md) joins the results of the evidence collector, the exported lists and the manual tests into one page for all 93 controls. It shows what to do first and never sets a conclusion.
- [`draw_sample.py`](engineering/grc-labs/manual-tests/draw_sample.py) draws the sample for a manual test. The same list and seed always give the same sample, so another tester can repeat it.
- `manual_tests.py` compares evidence files with their checksums (`--evidence`). A test record with missing or changed evidence doesn't count.
- `manual_tests.py` lists old test records and findings that somebody changed or deleted (`--previous`). It also asks about the same evidence for several controls and about many tests on one day.
- `manual_tests.py` can show the work of one person (`--owner`), write the open work as CSV (`--csv`) and spread the missing tests over the coming months (`--plan`).
- `manual_tests.py` accepts a list of controls that don't apply, with a reason and an approver. It rejects placeholders such as `TBD` as evidence, tester or owner, and so does `control_records.py`.
- `check_exports.py` can accept a finding for a limited time, with a reason, an approver and an end date. The report still shows it. With `--rule`, only the chosen rules run.
- [Dependabot](.github/dependabot.yml) opens one pull request a month for each type of dependency: GitHub Actions, Python, npm and Terraform. [`tools/pipeline_check.py`](tools/pipeline_check.py) fails if a folder with dependencies is missing from its settings, for a part of A.8.8. Nothing merges by itself.
- [`evidence_records.py`](evidence-collector/evidence_records.py) shows the stored results of a period: how often each check passed, which days have no record, and whether a limit, the program files or the computer changed. The register names the computer and every limit that applied.
- The reports of `check_exports.py`, `manual_tests.py` and `control_status.py` name the files behind them with dates and SHA-256. A report on real data also says when and on which computer it was made.

### Changed
- The [README](README.md) now leads with the self-assessment, evidence checks and template library. The [reviewer guide](REVIEWER-GUIDE.md#five-minute-walkthrough) holds the video walkthrough and the [QA guide](QA.md#verify-a-release) covers release verification.
- The guide for the [outside copy of the evidence](evidence-collector/README.md#how-an-auditor-can-check-the-result) names four setup steps, and the notes on capacity (A.8.6) name rules for scripts that free memory. [QA.md](QA.md#when-a-change-is-done) asks for a test behind every claim that something recovers by itself.
- CI compares OPA, Conftest and gitleaks with checksums from this repository. Before, the checksums came from the same place as the files, so a replaced release would have passed. [`tools/pipeline_check.py`](tools/pipeline_check.py) rejects such a download.
- One list, [`scripts/test-python.sh`](scripts/test-python.sh), names the Python test suites. CI and `verify-all.sh` both run it.
- `README.md` now highlights the full ISO/IEC 27001:2022 governance library (205 templates across policies, procedures, control templates, and records with cross-framework references up to 11 frameworks, plus the example 250-person German GmbH risk register), the three verification modes (ongoing/detective, preventive at runtime, preventive before deployment), and an explicit real-vs.-invented data provenance note above the fold.
- `REVIEWER-GUIDE.md` now leads with the 93-control offline demo, evidence collector boundary and OSCAL 1.2.2 checks, and runtime MCP proxy simulation (moving the historical AWS Terraform/Conftest check to a further example), aligned with `engineering/README.md`, `README.md`, and `llms.txt`; added Mermaid architecture diagrams for the MCP proxy check sequence (`engineering/mcp-policy-gate/CASE-STUDY.md`) and off-server tamper-evidence boundary (`evidence-collector/README.md`).
- `README.md` now opens with a plain-English architecture diagram, table, and choose-your-path guide (non-technical, CISO/security leader, and engineer/auditor), leads with the evidence collector and AI agent proxy case studies, summarizes `./scripts/demo.sh` with a link to the example priority report, and specifies Python 3.10+.
- A.5.7 displays the CVSS base score and version (CVSS 3.1, 3.0 or 2.0) from OSV next to each known exploited vulnerability hit, or `no CVSS score available` when unavailable. The score is informational for triage only and never turns a hit into a pass.
- `manual_tests.py --csv` fills the `owner` column of due tests from the newest dated test record for the control or an optional `owner` field on the control record, and writes `unknown` when neither names one. `--owner` uses the same rule, and `--json` includes `owner` on each control.
- `control_status.py` shows passed checks next to a finding, and names each rule or report that is missing. A control that doesn't apply no longer shows gaps.
- `check_exports.py` names the line, the value or the double entries behind an error, and refuses a line with a total. It compares people in upper and lower case, and its page shows at most 50 findings of a rule.
- The evidence collector stops with the name of the setting if a number or switch is wrong, such as `24h`. Before, it stopped with a Python error, and `nan` could turn a failed check into a passed one. It also names a setting that looks misspelled, a program that isn't installed, and the reason of a failed collection.
- `check_exports.py` reads lists that Excel saved with semicolons, a byte order mark or empty rows. Its messages name the entry, the value and the accepted values, or the line of a mistake in the manifest.

### Removed
- Removed five superseded or zero-traceability standalone labs (`grc-automation`, `assurance-dashboard`, `compliance-reporter`, `gitlab-ci-gate`, and `itgc-workbook`), eliminating the `pandas` dependency chain while preserving full 93-control Annex A coverage (all five remain in Git history and `v1.13.0`).

### Fixed
- The [policies for AI agents](engineering/grc-labs/grc-policy-as-code/README.md) deny a request when the register doesn't say that a model is approved, whether its route is private, or whether an agent has a kill switch. Before, a missing entry could let a sensitive request or a high-impact action through.
- [`check_adapted.py`](.agents/skills/adapt-isms-template/scripts/check_adapted.py) checks every "Framework mapping" section of a document. Before, it read only the first one.
- [`check_exports.py`](engineering/grc-labs/export-checks/README.md) no longer stops with a Python error when a deadline falls after the year 9999.
- The [IAM audit](engineering/grc-labs/iam-audit/README.md) no longer passes a role that trusts everyone except a `NotPrincipal` list, or a policy that allows all actions, or all actions of a service, except on a `NotResource` list.
- The [Terraform policies](engineering/grc-labs/grc-policy-as-code/README.md) check a bucket in a module against the controls of that module. Before, a bucket with the same name in the root module could make it pass, and a module bucket with its own controls failed.
- 14 of 60 faults planted in the code went unnoticed by the tests ([work paper A.8.29](audit/2026-12/work-papers/A.8.29.md)). One was in a lab that is gone now. New tests notice 11 of the other 13: those that can change a result. `tools/check_repo.py` had no tests of its own before.
- The evidence collector's A.8.24 and A.8.21 TLS probes now explicitly require `TLSVersion.TLSv1_2` on normal client contexts, and the A.8.28 control record documents GitHub CodeQL alongside Ruff security scanning.
- The CycloneDX SBOM now includes held, half-configured and other Debian or Ubuntu packages that may still have files on disk, skipping only `not-installed` and `config-files` entries, and fails closed on an unrecognized `dpkg-query` status.
- A.8.20 also finds a public Funnel that somebody started for a short time or for a named service. A.8.21 and A.8.24 also test those services and forwarded ports with TLS. A field in the settings of Tailscale Serve that the check doesn't know is an error.
- A.8.33 and A.8.11 also find a real value in another column, such as a mail address in the phone column.
- An exception in `check_exports.py` must name the problem with whole words of at least 5 letters together. A single letter would have accepted nearly every finding.
- `evidence_records.py` refuses a second record for one day, and an invented record no longer changes the limits of a real period. The report names a limit that disappeared.
- `evidence_copy.py` always tests the lock of the index and the timestamps. `evidence_proof.py` finds a record that is missing on the system or was changed before its first copy.
- `collect.py` and `evidence_copy.py` ignore the compiled copies in `__pycache__`, which could differ from the source files that the version names.
- `control_status.py` counts the age of a report from its oldest list. It refuses a register that doesn't say whether its data is real, a rule that is there twice, findings that don't fit the status, and evidence from after the run.
- `check_exports.py` refuses test data without any value to compare, real data that is older than the test data, two exceptions for one finding, and a value that nobody can read in a row that doesn't count.
- `manual_tests.py` takes the owner of a control only from a dated record, refuses a folder as evidence and checks the list of controls that don't apply when it reads the log.
- `collector_version.py` also names a package folder or compiled module that Python would load instead of a file of the collector.
- `evidence_records.py` compares the first day of a period with the last record before it, and lists the limits of the last day.
- `control_status.py` still shows a finding that isn't closed when its control no longer applies, and refuses a register with an unknown kind of data.
- A full disk or a power cut no longer leaves half an output file of the evidence collector, and half a line in `history.log` no longer swallows the next run.
- A temporary file that disappears during the search for set-ID files no longer fails A.8.7.

## [1.13.0] - 2026-12-24

### Added
- The MCP proxy reads its time limit for OPA from `MCP_OPA_TIMEOUT_SECONDS`. The default is still one second.
- Every entry in [`traceability.json`](traceability.json) now has a `data_source`: `live`, `repository`, `synthetic` or `historical`. CI rejects an entry without one, and only the evidence collector's checks can be `live`.
- `traceability.json` records the [IAM audit lab](engineering/grc-labs/iam-audit/README.md) for A.5.16, A.5.17 and A.5.18. The lab uses an invented AWS account.
- The [process page](portfolio/controls.md) shows for all 93 Annex A controls what a script checks, what the script leaves open and which manual test covers the control. The records are also available as [JSON](portfolio/control-records.json). No control has a conclusion yet.
- [Manual tests](portfolio/control-tests.md) for A.5.2, A.5.17, A.5.34 and A.7.13. No control template had a fitting test procedure for them.
- [`tools/control_records.py`](tools/control_records.py) creates the page and checks the records. CI rejects a missing record, a record that doesn't say what the script leaves open, and a conclusion without a complete manual test from the last 365 days. With `--check-register`, the script lists effective controls that need a review because their live check failed or is stale.
- The evidence collector checks part of A.8.4: whether active rules protect `main`, and whether the owner's quarterly access review found only approved access. [`access_review.py`](evidence-collector/access_review.py) runs that review. The check fails until you set `ISMS_ACCESS_REQUIRED_CHECKS` and `ISMS_ACCESS_STAMP`.
- The [example risk register](portfolio/risk-register.md) shows how risks lead to controls, with 16 invented risks for an invented company. It covers the acceptance limit, the scores before and after treatment, the decision, the chosen controls and one compensating control. The [Statement of Applicability](portfolio/soa.md) and the [process page](portfolio/controls.md) name for each of the 93 controls the risks it treats, or a law, a contract or a requirement of the management system.
- [`tools/risk_register.py`](tools/risk_register.py) creates the page and the links. CI rejects a broken link, a treated risk without a control, a score that is higher after treatment, and a control without a reason.
- The evidence collector compares the main ways to become root with an approved list for A.8.2, and the `sudo` rights for A.8.18. [`root_access_review.py`](evidence-collector/root_access_review.py) does the comparison as root and gives the collector only counts. Both checks fail until you set `ISMS_ROOT_ACCESS_STAMP`.
- A restore drill for A.8.13. [`restore_drill.py`](evidence-collector/restore_drill.py) restores the newest `restic` snapshot on another machine, checks files and databases, and deletes the data again. If you set `ISMS_RESTORE_STAMP`, A.8.13 also needs a drill from the last 92 days.
- The evidence collector checks part of A.8.19. [`software_review.py`](evidence-collector/software_review.py) compares requested packages, package sources, npm, pip, snap and Flatpak packages, and programs without a package with an approved list. The check fails until you set `ISMS_SOFTWARE_STAMP`. It works with `apt` 2 and 3.
- [`tools/pipeline_check.py`](tools/pipeline_check.py) checks the build pipeline of this repository for a part of A.5.21 and A.8.25: fixed versions, checksums, dependency audits and a gate that requires every test. Its traceability entries have the new `data_source` value `repository`.
- Releases after v1.11.0 get a signed record from GitHub. The [QA guide](QA.md#verify-a-release) shows how to verify a release and its files.
- CI runs the two reviews that need root on Ubuntu 26.04 with its real tools. [`tools/try_reviews.py`](tools/try_reviews.py) changes every part that they compare and expects them to name each change. The unit tests use prepared answers, so they can't notice a new version of `apt` or `sudo` that answers differently.

### Changed
- A pull request description may end with the footer that Claude Code on the web adds. Commit messages and every other AI line, session link or requester line are still rejected.
- The OSCAL target ID for A.8.2 is now `A.8.2.collector-privileges-and-root-access`, because the check covers more than the collector process.
- The OSCAL target IDs of the evidence collector name the tested part of a control, for example `A.8.24.tls-certificates` instead of `A.8.24_obj`. The properties `controls-total`, `controls-pass`, `controls-fail` and `controls-stale` are now `checks-total`, `checks-pass`, `checks-fail` and `checks-stale`. Update any script that reads the old names.

### Fixed
- The evidence collector counted an approval from any GitHub account for A.8.32. In a public repository, anybody can submit one. Now it counts only approvals from accounts with write access.
- The collector's outputs said that controls passed or were satisfied, although each check tests only part of a control. The OSCAL report, the Markdown page and the dashboard now count checks and state this limit. The Markdown page no longer shows a percentage of passed checks.
- The IAM audit counted a new access key as activity. A user who never signed in and never used the key passed IAM-010 for another 90 days. Now only a recorded use counts, or the creation of the user itself.
- The MCP demo and its tests could fail on a slow computer, because the proxy denies a call when OPA needs more than one second. They now allow 30 seconds, and a test runs the demo with a slow OPA.

## [1.12.0] - 2026-12-23

### Added
- [`portfolio/framework-mappings.json`](portfolio/framework-mappings.json) holds the framework mappings of all 205 templates for scripts and AI agents. [`tools/framework_mappings.py`](tools/framework_mappings.py) searches it by framework ID or by template, and CI checks that it matches the templates. The [guide](portfolio/framework-mappings.md) explains both.

### Changed
- `tools/validate_templates.py` and `check_adapted.py` now reject framework IDs that don't exist, such as NIS2 Article 99 or CIS safeguard 17.10. Before, they only checked the format. They also reject titles after ISO 42001 IDs, so write `A.6` instead of `A.6 AI system life cycle`. NIS2 and GDPR references are checked down to paragraphs and points. Empty mappings, stray commas, duplicate IDs and duplicate framework lines are errors, and `--allow-framework` can't switch off the ID check of a known framework.

### Fixed
- Corrected the framework mapping of 51 templates. Every ID existed, but some didn't fit the text of the template. For example, eight templates about in-house development or access cited NIS2 Article 21(3), which is about suppliers. The capacity templates lacked NIST CSF PR.IR-04, which covers capacity.
- The Statement of Applicability now states 79 mapped control artefacts instead of 78, because Network Architecture Documentation Control gained an ISO 27002 mapping. A test compares the number with the mappings.
- The GRC automation lab now cites ISO 22301 8.5 for continuity exercises, SOC 2 CC6.2 for access provisioning and CC6.3 for privileged access reviews.

## [1.11.1] - 2026-12-23

### Changed
- The [portfolio overview](README.md) opens with a new narrated walkthrough of the v1.11.0 release. It replaces the v1.3.0 video.

## [1.11.0] - 2026-12-22

### Added
- 201 of the 205 templates now list related SOC 2 Trust Services Criteria next to their other framework references. The IDs cover Security, Availability and Confidentiality, and each of these 38 criteria appears in at least one template. [`tools/test_soc2_references.py`](tools/test_soc2_references.py) checks this.

### Removed
- The CIS benchmark crosswalk (`portfolio/cis-crosswalk.md` and `.json`). Each template lists its own framework references.
- The offline site (`site/`). GitHub shows the templates, the Statement of Applicability, the processes, the case studies and the labs directly. Release [v1.10.0](https://github.com/michaelxhuber/grc-engineering-portfolio/tree/v1.10.0/site) still contains the site.

## [1.10.0] - 2026-12-22

### Added
- `adapt-isms-template` (`SKILL.md`): explicit review-against-original workflow (audit-readiness diffing, `"shall"` weakening checks, cross-section contradiction checks and Segregation of Duties review), standalone workspace pre-flight check, small-team governance/risk-acceptance fallbacks, Clause 7.5.2 document-control guidance, and `ISO 27002` to `ISO 27001: A.*` mapping guidance.
- `README.md` and `portfolio/library.md`: added an "Adapt or review the templates" quickstart showing how to run the skill inside a clone (including the Windows symlink note for Claude Code) or invoke `check_adapted.py` standalone.
- `check_adapted.py`: single-file `.md` target support, `--roles -` stdin support, `--keep-german` for organizations governed by German law, `--allow-framework NAME` for extra frameworks, `--allow-open` to separate `[ERROR]` defects from `[OPEN]` handover items, and Segregation of Duties collision checks on `role-map.json` (ISO/IEC 27001 9.2.2 auditor independence and `ISMS Manager`/`CISO` merge review).
- CI: `scripts/lint.sh` now explicitly includes `.agents/skills` in Ruff checks, and the Python 3.10 job runs the `adapt-isms-template` unit tests.

### Fixed
- `check_adapted.py` no longer silently skips framework validation when executed outside the repository; it bundles the 11 framework regexes with unit-tested parity against `tools/validate_templates.py`.
- `check_adapted.py` now catches spelled-out executive titles (`Chief Information Security Officer`, `Data Protection Officer`, etc.), lowercase/hyphenated canonical roles (`Control owner`, `line-manager`), table-copied role keys (`COO (Chief Operating Officer)`), chained role-map targets, square-bracket placeholders and extended template markers (`[EXAMPLE …]`, `[TEMPLATE …]`, `[Fictional …]`, `[website removed]`, `+XX…`, unfilled-template notices), multiline curly placeholders, title/space/angle-bracket/reference Markdown links, links escaping the adapted directory back into `isms-templates/`, case-insensitive `## Framework mapping` headings and `* ` bullets, empty mapping sections, German legal references (`AGG`, `BSI TR-*`, inflected terms), unclosed or nested CommonMark code fences, canonical roles inside unlabelled form blocks, and CC BY 4.0 attribution missing creator credit or negated.
- `check_adapted.py` no longer false-positives on NIST RMF `AO` (Authorizing Official), SPDX `CC-BY-4.0`, or inline code braces (URL templates, `${VAR}`, JSON), and handles broken symlinks, `.md` directories, non-UTF-8 files and empty/prose role-map values cleanly without tracebacks.
- `tools/validate_templates.py`: `SOC 2` now accepts `PI1.1`–`PI1.5` and `P1.1`–`P8.9` while rejecting out-of-range IDs; `ISO 42001` rejects copied normative prose while preserving official Annex A domain titles and sub-control IDs.
- `SKILL.md`: corrected factual mismatches about `portfolio/library.md` (titles/types/descriptions only), native `SOC 2` template coverage, mixed UK/US template spelling, quick-draft vs. role-map ordering, and gitignored `role-map.json` placement inside `adapted/<org-slug>/`.

## [1.9.1] - 2026-12-22

### Fixed
- `ISMS_CHANGE_OWNER_MERGE` now supports GitHub fine-grained personal access tokens (which cannot grant `Checks: Read` and fail `/commits/{sha}/check-runs` with HTTP 403) by falling back fail-closed to Actions workflow runs (`actions/runs`) and Commit Statuses (`commits/{sha}/statuses`) on the final commit, reporting the fallback visibility limit in the A.8.32 detail line. Non-PAT errors continue to fail closed.

## [1.9.0] - 2026-12-22

### Added
- `ISMS_NPM_PREFIXES` lets A.8.8 scan additional global npm prefixes alongside the default prefix, failing closed when a configured prefix is invalid, missing or cannot be scanned because `npm` is absent.
- Standard-library CycloneDX 1.6 JSON SBOM output (`evidence-collector/sbom.py`, `ISMS_SBOM=1`, `--check --sbom`, `sample/sbom.cdx.json`) inventorying installed Debian packages (`dpkg-query`) and global npm packages across all scanned prefixes, bound by SHA-256 to `evidence-register.json` and validated in CI against the checksum-pinned CycloneDX 1.6.2 JSON Schema.

## [1.8.0] - 2026-12-22

### Added
- `ISMS_VULN_IGNORE` accepts optional `@YYYY-MM-DD` expiry dates (inclusive UTC date). Expired acceptances stop suppressing OSV findings and fail A.8.8 even when no matching advisory remains; malformed or duplicate entries fail A.8.8 closed. Bare vulnerability IDs remain supported.

## [1.7.1] - 2026-12-22

### Fixed
- The evidence collector checks the current configuration commit and every reported workflow, verifies the named test job across runs and rejects checks still pending at owner merge. SSH, backup and package checks reject incomplete evidence. A service exit cannot refresh an expired backup stamp.
- The IAM audit, compliance reporter, assurance dashboard and automation labs reject missing policies, ambiguous flags, incomplete pages, unmapped findings, unescaped summary/trend output and inconsistent dates.
- The S3 policies reject incomplete public access blocks, missing or mismatched planned resources and blank or missing planned tag evidence. The Conftest runner checks the actual denial reasons. A tool error cannot count as a denial.
- The GitLab fixture gate checks fresh reports, decisions and command exits in both CI systems. The ITGC client refuses redirects, checks bulk replies and verifies content before skipping an upload.
- The OSCAL examples use the pinned NIST component and profile schemas, removing the optional validator that pulled in an affected JSON library.

### Added
- Python and npm advisory checks and a single `QA gate` for pull requests, merge queues, the main branch and Monday runs. Tests cover the triggers, dependencies and final result.
- AI generator-credit and co-author attribution checks across both commit messages and pull request descriptions (`tools/check_commits.py`).

## [1.7.0] - 2026-12-22

### Added
- [QA.md](QA.md): the test plan with test levels, bug severities, a definition of done, a release checklist and known limits. A bug report form asks for the same information.
- CI also runs static checks for Python, shell scripts and workflows, a coverage limit for the collector, the Terraform checks and the comparison of the agent policy in OPA and Wasm. All checks run once a week.
- Tests that fail if a test folder doesn't run in CI, a tool has no fixed version, a documented test count is wrong or a link points to a missing heading.

### Fixed
- The ITGC push to KaitoSec stops with an error when the answer to a bulk update misses results.

## [1.6.2] - 2026-12-22

### Fixed
- **IAM audit:** the live run waits for the AWS credential report. Before, the first run always reported an error. The audit also checks inline policies of groups and `Action: *:*`, fails users who stopped using their account more than 90 days ago, and fails when AWS doesn't report the number of root access keys.
- **GRC automation:** a missing date, or one in the future, no longer counts as fresh, current or within the deadline. The tools read CSV files saved by Excel. The toolkit returns an error code when a tool fails. The access review pack writes its report next to the pack.
- **MCP gate:** the proxy waits up to one second for OPA instead of 150 ms. A busy computer no longer turns an allowed call into a denial.
- **Compliance reporter:** an IAM file without findings and a run without any input are errors. The newest CloudTrail event counts, in whatever order the events come.
- **GitLab gate:** a tool that crashes no longer passes with the reports of an earlier run.
- **Assurance dashboard:** `--host ::1` works, errors get a response, evidence from the future is stale, and values from a report can't add markup to the page.
- **ITGC workbook:** the push to KaitoSec stops when a list is incomplete, so it can't create records twice.
- **AWS pipeline:** the Terraform lock files work on Linux and macOS, and the teardown script uses its default region when none is configured.
- **OSCAL lookup:** SC-42(2) shows its parameter text, and a damaged data file gives an error message.

### Added
- Tests that compare every demo report of the GRC automation lab with the output of the tools, and that read every JSON and CSV file.

### Removed
- An empty data file and the checksum of a Wasm file that isn't in the repository.

## [1.6.1] - 2026-12-22

### Fixed
- The collector no longer passes a control in these cases:
  - The evidence is dated in the future.
  - A CI run could not start, or a second workflow failed on the same commit.
  - The list of CI runs, the list of files to scan or the answer of the vulnerability service is incomplete.
  - The configured backup service is unknown to systemd.
  - The process holds permitted capabilities that it can activate.
  - An `sshd_config` line uses `Keyword=value` or an older keyword, or a folder with SSH settings cannot be listed.
  - The line that turns on automatic updates is commented out, overridden later or in a file that apt ignores.
- A damaged line in `history.log` no longer stops a run, and details with a `|` no longer break the Markdown tables.

### Changed
- A.8.9 looks at every CI workflow of the newest checked commit instead of only the newest run.

## [1.6.0] - 2026-12-22

### Added
- `ISMS_CHANGE_OWNER_MERGE` lets a project with one maintainer record a compensating control for A.8.32: a pull request without an independent approval counts if that maintainer merged it after every check on its final commit had passed. The detail line counts these pull requests separately.

## [1.5.1] - 2026-12-22

### Fixed
- The labs, the collector and the offline site describe only what is in this repository. Notes that made sense only to their author, such as task numbers in code comments and folders that aren't here, are gone.
- The offline site shows the synthetic sample report and says so.

### Changed
- The default of `ISMS_BACKUP_GLOB` is `*.age`, which also matches the files of the former default.
- `site/` and `isms-templates/` are pinned by content instead of by commit ([check](tools/check_frozen.py)).

### Added
- [A check](tools/private_mentions.py) for mentions of things outside this repository. It covers files, commits and pull request texts.

## [1.5.0] - 2026-12-22

### Added
- [Configuration guide](evidence-collector/CONFIGURATION.md) with every collector setting, its default and what each check needs. A test compares it with the code.
- A [synthetic sample](evidence-collector/sample/) that the collector itself writes for an invented host. A test compares it with the current output. The case study and the reviewer guide use it instead of an older report.
- CI runs the collector tests on Python 3.10, the oldest supported version.
- Links to line numbers name the text they point at, and a test checks it.

### Changed
- A.8.32 and A.8.29 return `stale` instead of `fail` when nothing happened in their period.
- [traceability.json](traceability.json) marks every collector check as `partial`. No check covers a whole control.

### Fixed
- The collector starts on Python 3.10 and 3.11.
- `--check` no longer writes the package check cache.
- The GitLab pipeline works from the repository root, and the policy lab no longer says that CI runs its Terraform and Wasm checks.

## [1.4.3] - 2026-12-22

### Added
- `tools/check_commits.py` rejects commits with an address other than a GitHub noreply address, AI co-author lines, links to AI sessions or internal task IDs. CI runs it on every pull request, together with the branch name, title and description. The optional [pre-push hook](AGENTS.md#commits) runs it before anything leaves your computer.

## [1.4.2] - 2026-12-21

### Fixed
- Collector checks that could pass without evidence now fail:
  - A.8.2 looks at root, capabilities and administrator groups of the collector process. The former `sudo` probe always succeeded once no-new-privileges was set.
  - A.8.5 no longer treats settings from a file included inside a `Match` block as global.
  - A.8.8 fails when `npm` or `apt` returns no usable list. A host without `npm` is reported as such and can pass.
  - A.8.12 and A.8.29 require the named CI job to have run. A green run that skipped it does not count.
  - A.8.13 checks the header of `.age` archives.
  - A.8.15 also requires an active journald when it reads a log file, and A.8.13 and A.8.16 reject a systemd unit that does not exist.
- The [collector README](evidence-collector/README.md#what-counts-as-evidence) states what A.8.2, A.8.9 and A.8.13 leave unchecked.

### Added
- [A test](evidence-collector/test_fail_closed.py) that breaks each command and removes each evidence file on a synthetic host, and fails if a check still passes.

### Removed
- A.8.13 no longer accepts a mirrored Git repository as backup evidence.

## [1.4.1] - 2026-12-21

### Fixed
- A.8.7 no longer fails for every unprivileged run. Both the package check and the set-ID file search now count what they have no permission to open and report the number in the evidence. Missing files and all other errors still fail the check ([collector README](evidence-collector/README.md#what-counts-as-evidence)).
- The [collector README](evidence-collector/README.md#what-counts-as-evidence) explains why A.8.7 checks file integrity instead of running a malware scanner.
- The Markdown register no longer states a refresh interval, which depends on how you schedule the collector.

## [1.4.0] - 2026-12-21

### Added
- [IAM plan review](engineering/compliance-pipeline/CASE-STUDY.md#can-the-report-reader-read-more-than-one-file) for A.5.15 and A.8.3. Conftest compares a single-object grant with a wildcard grant. The offline runner records both decisions in OSCAL 1.2.2, and CI validates the results against the NIST schema ([#14](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/14)).
- `ISMS_SYNC_METRIC_PREFIX` lets the [collector](evidence-collector/README.md) read sync client metrics that an exporter writes under another prefix (default `sync_client_`). A missing metric under the configured prefix still fails A.8.15 and A.8.16 ([#13](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/13)).
- [AGENTS.md](AGENTS.md), the [pull request template](.github/pull_request_template.md) and a read-only [PR conventions workflow](.github/workflows/pr-conventions.yml) document and check branch prefixes, titles, changelog versions, verification notes and labels ([#13](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/13), [#15](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/15)).
- CI parity and documentation tests (`tools/test_ci_and_doc_parity.py`) check compliance-pipeline OPA/Conftest counts across READMEs, `--fail-on-empty` parity between CI and `scripts/verify-all.sh`, and single-unreleased changelog hygiene.

### Removed
- `tools/sync-portfolio.py`. Every folder except the frozen `site/` and `isms-templates/` is now edited directly in this repository ([#13](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/13)).

## [1.3.1] - 2026-12-20

### Changed
- The [portfolio overview](README.md) opens with a five-minute narrated walkthrough of the three case studies at v1.3.0, with chapters. It replaces the earlier 80-second AWS recording.

## [1.3.0] - 2026-12-19

### Added
- A [five-minute reviewer guide](REVIEWER-GUIDE.md) follows A.8.24 from the risk of overlooking a log bucket through a Terraform plan test, a separate TLS observation and the limits of each result ([#10](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/10)).
- The [collector case study](evidence-collector/CASE-STUDY.md) distinguishes certificate validity from evidence freshness and shows how to verify approval of a merged revision ([#10](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/10)).

### Changed
- The [portfolio overview](README.md), [engineering index](engineering/README.md), [governance overview](portfolio/index.md) and [plain-text index](llms.txt) show how to assess a control in seven stages across cloud infrastructure, evidence collection and AI agent authorization ([#10](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/10)).

## [1.2.1] - 2026-12-19

### Fixed
- A.8.32 matches GitHub merge SHAs, including squash merges, and verifies independent approval of the final PR head. Missing PR links and missing approvals are reported separately. The check now requires `ISMS_CHANGE_REPO` and GitHub API access ([#8](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/8)).
- Five host-control mappings now point to behavioral tests for network exposure, TLS, privileged access, time synchronization and package integrity. Failed or incomplete probes can no longer supply passing results in the tested cases ([#8](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/8)).
- The [local verification script](scripts/verify-all.sh) lists passed and skipped groups and reports `PARTIAL` when optional checks are unavailable ([#8](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/8)).
- The engineering index and documentation distinguish the local MCP demo, historical AWS evidence and offline crosswalks. A test checks both published collector test counts against discovery ([#8](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/8)).

## [1.2.0] - 2026-12-19

### Added
- [Mechanical traceability](traceability.json) connects ISMS artefacts, implementations, tests and evidence IDs. CI keeps `site/` and `isms-templates/` at the `e72855e` baseline ([#4](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/4)).
- The MCP Rego policy checks registered humans, intersects human and agent scopes, filters tool discovery and rejects self-approval ([#5](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/5)).
- The Python stdio proxy checks single-use signed approvals and records decisions before dispatch. OPA and audit failures block calls ([#6](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/6)).
- The [local MCP demo](engineering/mcp-policy-gate/README.md) compares audit and mock dispatch logs and emits OSCAL 1.2.2 Assessment Results. CI validates the output against the pinned NIST schema. The [case study](engineering/mcp-policy-gate/CASE-STUDY.md) explains partial coverage of ART-AF60662E ([#7](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/7)).

### Fixed
- Corrected the A.8.29 secure development and testing mapping and the workflow identity used to verify signed evidence. Conftest now rejects empty plans across all three historical AWS policy namespaces ([#4](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/4)).

## [1.1.0] - 2026-12-18

### Added
- `AGENTS.md` contributor and AI coding agent guide covering sync boundaries, verification commands, repository rules, and pull request conventions.
- `adapt-isms-template` agent skill (`.agents/skills/adapt-isms-template/`, symlinked from `.claude/skills/adapt-isms-template`) with the stdlib-only `check_adapted.py` verification script and unit tests.
- README: added an 80-second walkthrough video tracing ISO 27001 control A.8.24 from the SoA through Rego policy to auditor evidence.

## [1.0.1] - 2026-12-18

### Fixed
- Evidence collector: A.8.13 (Information backup) now fails closed when no backup evidence is configured. Before, an unconfigured run could pass by inspecting whatever git repository it ran from ([#2](https://github.com/michaelxhuber/grc-engineering-portfolio/issues/2)).

## [1.0.0] - 2026-12-18

First public release.
