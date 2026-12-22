# ITGC testing workbook

A workbook of 10 IT general controls (ITGCs), each with a test procedure, a sample method and a pass/fail rule. Three controls are tested automatically against a Linux server I own. The other seven are tested by hand against fictional populations. Failed and excepted controls go into a findings log with written exceptions.

Built from a GRC Engineering Club ITGC project brief.

## The job and the requirement

- **Role:** IT Compliance Specialist I (Jabil, posted Nov 2026).
- **Requirement:** test the design and operating effectiveness of IT controls, define test logic and pass/fail criteria so that testing can be automated, and track CIS benchmark compliance.

## What is in it

| Path | What it is |
|---|---|
| `workbook/controls.csv` | The 10 ITGCs: statement, objective, ISO/IEC 27001:2022 Annex A control, the ISMS requirement it tests (the criteria), procedure, population, sample method and size, pass/fail rule, result, evidence, exception. It opens in Excel or Sheets. |
| `workbook/findings-log.csv` | Findings from the tests, with severity, status, owner and due date. |
| `workbook/exceptions/` | Exception templates: the facts table for each exception. The push copies it into the finding's KaitoSec task, where the write-up (condition, criteria, cause, effect, management response) is written. |
| `itgc/cis_check.py` | Automated test for ITGC-ACC-04 and ITGC-OPS-04. It compares saved `sshd -T` and `sysctl` output with a CIS-derived baseline. An approved and unexpired risk acceptance turns a FAIL into EXCEPTION, never into PASS. |
| `itgc/lynis_parser.py` | Automated test for ITGC-OPS-03. It turns a saved `lynis-report.dat` into PASS or FAIL. |
| `itgc/redact.py` | Removes hostnames, host IDs, IP and MAC addresses, account names and home paths from evidence before it is committed. `--lynis-extract` keeps only the Lynis keys the test needs and records the SHA-256 of the full report, which stays on the host. |
| `itgc/sampler.py` | Seeded sample selection, so anyone can re-perform the same selection. `--out` writes a test sheet with result columns. |
| `workbook/testing/` | One test sheet per manual control: the sampled items and the tester's result for each. |
| `collect/collect-evidence.sh` | Read-only evidence collection, run as root on the host. |
| `evidence/` | Redacted raw evidence and the automated results, by date. |
| `samples/` | Fictional populations for the manual tests, plus the script that made them. |

Each pass/fail rule takes its threshold from the ISMS document named in `isms_criteria`, so a failed test points at the requirement it breaks. The check wording is my own. The CIS column gives the CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0 recommendation number only, because the benchmark text is licensed.

## How each control is assessed

Every control is assessed in two steps.

1. **Design.** Does the control, as written, meet the ISMS requirement named in `isms_criteria`? This is checked once, by reading the procedure.
2. **Operating effectiveness.** Did the control work in practice?
   - **Manual controls:** take the whole population (for example, all leavers in the period). Draw a sample with `itgc/sampler.py` and the seed given in `controls.csv`, so anyone can draw the same items again. Check each item against the pass/fail rule.
   - **Automated controls:** check every setting on the host. The rule is in code, and the evidence is redacted and committed.

Each control gets one of three results:

- **PASS:** every item meets the rule.
- **FAIL:** at least one item breaks the rule. It goes into `workbook/findings-log.csv`.
- **EXCEPTION:** the item breaks the rule, but a formal risk acceptance is approved and has not expired. An exception is never a pass, and it needs a write-up in `workbook/exceptions/`.

### ITGC-OPS-03: the Lynis hardening audit

[Lynis](https://cisofy.com/lynis/) is an open-source audit tool. It runs several hundred read-only checks on a Linux host and writes `lynis-report.dat`.

- **Hardening index (0 to 100):** the share of Lynis checks the host passes, weighted by Lynis. A higher number means a more hardened host. It is a summary score and not a compliance percentage against any standard.
- **Warnings:** findings that Lynis rates as needing action, for example known-vulnerable packages (PKGS-7392).
- **Suggestions:** optional hardening ideas. They do not affect the result.

The rule in `itgc/lynis_parser.py`: **PASS** if the hardening index is 70 or more **and** there are no warnings. A missing index means the audit did not finish, so the result is **FAIL**.

The threshold of 70 is a choice made for this workbook, because the ISMS Hardening Policy sets no target score. Treat it as a starting bar and raise it as the baseline improves. Compare scores only between runs of the same Lynis version, because the checks change between versions.

The result on 2026-12-14 was index 71, with 1 warning (three libva packages with known vulnerabilities). The control **fails** because of the warning, not because of the score.

## Results (2026-12-13 and 2026-12-14)

| Control | Type | Result |
|---|---|---|
| ITGC-ACC-04 Secure remote administration | Automated | EXCEPTION, see EXC-01 (risk accepted until 2027-06-05) |
| ITGC-OPS-04 Secure configuration baseline | Automated | EXCEPTION, see EXC-02 (risk accepted until 2027-06-05) |
| ITGC-OPS-03 Host hardening (Lynis) | Automated | FAIL on 2026-12-14: one warning (PKGS-7392, vulnerable packages); hardening index 71 |
| ITGC-ACC-01 New access approval | Manual, 5 of 30 | FAIL: U0018 approved 3 days after the grant (F-05) |
| ITGC-ACC-02 Quarterly access review | Manual, 1 review | PASS |
| ITGC-ACC-03 Leaver access removal | Manual, 5 leavers | PASS |
| ITGC-CHG-01 Change approval and testing | Manual, 5 PRs | FAIL: PR 227 merged with failing CI (F-04) |
| ITGC-OPS-01 Backups and restore tests | Manual, 5 days | PASS; latest restore test 2026-11-23 |
| ITGC-OPS-02 Patch timeliness | Manual, 5 patches | PASS |
| ITGC-OPS-05 Log retention | Manual, 5 dates | PASS |

Manual results are from 2026-12-14. The test sheets are in `workbook/testing/`, the findings in `workbook/findings-log.csv`. The results are also in KaitoSec as evidence linked to each control, with one task per finding.

## How to run it

From the repository root:

```bash
python3 -m unittest discover -s itgc-workbook/tests -v
```

Run the automated tests against the committed evidence:

```bash
cd itgc-workbook
python3 -m itgc.cis_check evidence/2026-12-13/sshd-T.txt evidence/2026-12-13/sysctl-baseline.txt \
  --acceptances evidence/risk-acceptances.json --as-of 2026-12-13
python3 -m itgc.lynis_parser evidence/2026-12-14/lynis-report.dat
```

Draw a manual test sample, using the seed from `controls.csv`:

```bash
python3 -m itgc.sampler samples/acc-03-leavers.csv --size 5 --seed 103
```

Collect fresh evidence from a host you own, then redact it:

```bash
./collect/collect-evidence.sh <raw-dir>          # on the host, as root
python3 -m itgc.redact <raw-dir>/sshd-T.txt evidence/<date>/sshd-T.txt --term <hostname>
python3 -m itgc.redact <raw-dir>/lynis-report.dat evidence/<date>/lynis-report.dat --lynis-extract --term <hostname>
```

Scan only machines you own. All sample data is fictional.

## How to run the manual tests

Work in your own copy of the repository, in a terminal or an editor.

**1. Create a branch.**

```bash
cd engineering/grc-labs/itgc-workbook
git switch -c test/itgc-manual-tests
```

**2. Draw the samples.** Run each command once. It writes a test sheet to `workbook/testing/` and refuses to overwrite an existing sheet, so your sample can't change after you start.

```bash
python3 -m itgc.sampler samples/acc-01-new-accounts.csv  --size 5 --seed 101 --out workbook/testing/ITGC-ACC-01.csv
python3 -m itgc.sampler samples/acc-02-access-review.csv --size 1 --seed 102 --out workbook/testing/ITGC-ACC-02.csv
python3 -m itgc.sampler samples/acc-03-leavers.csv       --size 5 --seed 103 --out workbook/testing/ITGC-ACC-03.csv
python3 -m itgc.sampler samples/chg-01-merged-prs.csv    --size 5 --seed 201 --out workbook/testing/ITGC-CHG-01.csv
python3 -m itgc.sampler samples/ops-01-backup-log.csv    --size 5 --seed 301 --out workbook/testing/ITGC-OPS-01.csv
python3 -m itgc.sampler samples/ops-02-patches.csv       --size 5 --seed 302 --out workbook/testing/ITGC-OPS-02.csv
python3 -m itgc.sampler samples/ops-05-log-retention.csv --size 5 --seed 305 --out workbook/testing/ITGC-OPS-05.csv
```

**3. Test each item.** Open a test sheet in Numbers, Excel or VS Code. Compare each row with the control's pass/fail rule in `workbook/controls.csv`.

| Control | Check on each sampled row |
|---|---|
| ITGC-ACC-01 | `approved_on` is on or before `granted_on`, and `approved_by` is a system owner. |
| ITGC-ACC-02 | `users_reviewed` equals `users_in_scope`. `signed_on` is within 10 business days of `review_date`. `removals_done_by` is within 5 business days of `signed_on`. |
| ITGC-ACC-03 | `account_disabled_on` is on or before `last_working_day`. |
| ITGC-CHG-01 | `approver` is not `author`, `approved_on` is on or before `merged_on`, and `ci_status` is `success`. |
| ITGC-OPS-01 | `status` is `success`. Also check that `ops-01-backup-log.csv` has a `restore_test` of `success` in the last 12 months. |
| ITGC-OPS-02 | The hours from `released_at` to `installed_at` are 24 or fewer for critical patches and 72 or fewer for high. |
| ITGC-OPS-05 | Both logs are present. Dates in the last 3 months (from 2026-09-13) have `storage_tier` = `hot`. |

Write `PASS` or `EXCEPTION` in `test_result`. Use `tester_note` to say why, with the numbers. For example: "disabled 2 days after the last working day".

**4. Record the result.** In `workbook/controls.csv`, set the control's `result`:
- `PASS` if every item passed.
- `FAIL` if at least one item is an exception.

Set `evidence_ref` to the test sheet, for example `workbook/testing/ITGC-ACC-03.csv`.

**5. Log each exception.** Add a row to `workbook/findings-log.csv` with the next ID (F-04 and up), the control, the condition, a severity and the status `Open`.

**6. Check and push.**

```bash
python3 -m unittest discover -s tests
git add -A && git commit -m "test(itgc-workbook): manual test results" && git push
```

The sample doesn't always contain the planted error. If your sample misses it, the control passes. That's real sampling risk, and it's worth a line under "What I learned".

## Push results to KaitoSec

`integrations/kaitosec_push.py` pushes the workbook into the KaitoSec GRC platform through its public REST API (standard library only).

What it pushes:

- The 10 controls, matched on the control ID so a rerun updates instead of duplicating.
- A link from each control to its ISO/IEC 27001:2022 Annex A requirements, and to the requirements of other frameworks listed in `workbook/framework-mappings.csv` (`control_id`, `framework`, `code`, `basis`). A mapping links only an exact code in the catalog whose title contains the framework name; any code not found is reported as unmatched. The run prints every catalog in the scope.
- **Evidence:** every test sheet and result file for a control (`evidence_ref`, `workbook/testing/<control_id>.csv`) is uploaded as an evidence document, linked to the control, and left in review. A rerun adds a new version of the same document.
- Each open finding as a task linked to its control. The task note holds the finding facts, the exception facts table where there is one, and the five write-up sections to fill in KaitoSec. A rerun never overwrites an existing task, so a write-up made in KaitoSec is safe. `--reset-task-notes` overwrites the tasks on purpose.

The client refuses HTTP redirects and stops on malformed lists or inconsistent bulk results. Check the records before retrying a failed write. With `--skip-unchanged`, the server must report a matching file name, size and SHA-256 digest. If it omits the digest, the client uploads a new version.

KaitoSec's public API cannot set a control's status or effectiveness. The tool writes the result and the effectiveness to set after review into each control's description. With `--custom-fields` it also sends `itgc_*` custom fields, which must first exist in the workspace.

```bash
python3 itgc-workbook/integrations/kaitosec_push.py             # dry run: prints the plan, no network
python3 itgc-workbook/integrations/kaitosec_push.py --check     # read-only: key works, how many Annex A requirements are visible
python3 itgc-workbook/integrations/kaitosec_push.py --apply     # performs the calls
```

Set the credentials from your own secret store. They are read only from the environment and never printed:

```bash
export KAITOSEC_API_KEY=<your API key>
export KAITOSEC_ORG_ID=<workspace id>   # required: shown on the API key's detail page
export KAITOSEC_BASE_URL=<optional, default is the demo instance>
export KAITOSEC_SCOPE_ID=<optional, found automatically from the controls>
```

The tool stops at the first HTTP error and prints the status and a short part of the response body.

## What I would do differently in production

- **Pull populations from the source systems.** Leavers from HR, grants from the identity provider, merges from the GitHub API, jobs from the backup tool. Then check each population is complete (row counts, date range) before sampling. Here the populations were generated files.
- **Test the full population where the data is electronic.** Every manual test here is a rule a script can check on every row. Three of the five planted errors were not in my samples of 5 (a late leaver disable, a failed backup night, a High patch installed after 96 hours). A full-population check would have found all of them.
- **Size samples by control frequency and risk,** not 5 for everything, and record the reasoning for each size.
- **Ask for the evidence behind each row.** The tickets, the CI run, the restore report. Not only a CSV extract. ACC-01 showed the gap: the first extract had no requester, so self-approval could not be tested at all.
- **Separate preparer and reviewer.** Every sheet would get a second person's sign-off before the result counts.
- **Close the MFA gap.** C5:2026 IAM-06-09B asks for MFA on admin interfaces. SSH keys are one factor, so ACC-04 would not meet it.

## What I learned

- **Sampling risk is real.** Five controls had planted errors. My samples of 5 found two of them (CHG-01 and ACC-01) and missed three, so those three controls passed. A PASS on a sample means "no deviation found in what I looked at", not "the control works".
- **An exception is not a failure, and not a pass.** I first called PR 227 an exception. In this workbook an EXCEPTION needs an approved, unexpired risk acceptance. Without one, a deviation is a FAIL.
- **Count deadlines the way the procedure counts them.** I first counted the ACC-02 sign-off as 6 business days; it was 3. A wrong count can flip a result.
- **Missing evidence is a finding in itself.** In ACC-01 I could not check who requested access. An auditor asks for the evidence, and if it never comes, the item cannot pass.
- **Write notes someone else can re-perform.** My first notes repeated one line for every item. A reviewer needs the dates and values I saw for each one.
- **Design and operating effectiveness are separate questions.** The OPS-05 sample shows logs exist, but it cannot prove they are sent to a central store. That needs the configuration and a traced event.
- **Tools shape the audit.** KaitoSec holds controls, evidence, findings and the audit rating, but not samples or per-item results, so the item-level testing stays in the workbook.
