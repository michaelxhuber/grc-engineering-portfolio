# Manual test routine

No script can decide whether a control works. A person has to test it, at least once a year. With 93 controls, the work around these tests is easy to lose track of: which test is due, which record has gaps, and which finding nobody retested. This script does that part.

| The script | A person |
|---|---|
| lists the tests that are due or overdue | does the test |
| rejects a test record with gaps | writes the record |
| lists each failed test without a finding | describes the finding and names an owner |
| follows a finding until a retest passed | fixes the cause and does the retest |
| never sets a conclusion | decides whether the control is effective |

The tests, their steps and their time limits come from the [control records](../../../portfolio/controls.md).

## Run the example

```bash
cd engineering/grc-labs/manual-tests
python3 manual_tests.py fixtures/example.json --as-of 2026-12-01
```

You get the [example report](reports/example.md). The people, tests and findings in it are invented. Add `--json` for JSON.

| Exit code | Meaning |
|---|---|
| `0` | Nothing to do: every control has a complete test that is in date for more than 30 days, and every finding is closed |
| `1` | Something needs work, and the report says what |
| `2` | The log can't be read, so there is no report |

To get a reminder, run the script once a week with a scheduler and send the report if the exit code isn't `0`.

## Share the work

| Option | What you get |
|---|---|
| `--owner "platform lead"` | Only the work of one person: own findings, due tests of own controls, and own records with a gap |
| `--csv` | The open work as a table, for a ticket system or a spreadsheet |
| `--plan 8` | A plan with at most 8 tests a month: overdue tests first, tests with a due date before that date, and the missing ones in the free places |

A report on real data also says when, on which computer and from which log it was made. Each line of the CSV has the columns `kind`, `id`, `control`, `what`, `owner`, `state`, `next` and `data`, and says whether the data is real or invented.

For each due test (`kind` `test`), `owner` comes from the newest dated test record for that control with an owner (ignoring drafts without a past date or with a placeholder owner), or from an optional `owner` field on the control record if the log has no dated test for it yet. When neither names an owner, the CSV writes `unknown` instead of leaving the cell blank. `--owner` matches controls by the same rule.

A name that isn't in the log or the control records is an error, so a typing mistake doesn't look like a person without work.

## Use your own log

Keep the log outside this repository, because it names people and weaknesses. Copy the [example log](fixtures/example.json) and set `data` to `real`. It has two lists.

**`tests`:** one entry for each test that somebody did. Never overwrite an old one.

| Field | Content |
|---|---|
| `id`, `control` | Your own ID for the test, and the control ID, such as `A.8.13` |
| `control_owner`, `tester` | Two different people. Use the same spelling every time |
| `date` | Day on which the test was finished, such as `2026-12-01` |
| `steps` | Numbers of the steps that were done |
| `extra_step_done` | `true` if the control record has an extra step and it was done, otherwise `null` |
| `population`, `tested`, `deviations` | How many items exist, how many were tested and how many weren't as required |
| `evidence` | List of files or links |
| `result` | `passed` or `failed` |

**`findings`:** one entry for each failed test.

| Field | Content |
|---|---|
| `id`, `test` | Your own ID for the finding, and the ID of the failed test |
| `finding`, `owner` | What was wrong, and who fixes it |
| `due`, `retest_due` | Last day for the fix and for the retest |
| `fixed_on` | Day of the fix, or `null` |
| `retest` | ID of the test record of the retest, or `null` |

**`not_applicable`** (optional): one entry for each control that doesn't apply to you.

| Field | Content |
|---|---|
| `control`, `reason` | The control ID, and why it doesn't apply. The reason belongs in your Statement of Applicability too |
| `approved_by` | Who decided it |
| `since` | Only if the control applied before and has old tests: the first day without it |

The report still lists these controls with their reasons. An entry with a gap stops the whole report.

## When a test record doesn't count

A record with a gap is listed with its problem, and the control counts as not tested. These are the rules:

- All steps of the manual test are done, and the extra step if there is one.
- The tester doesn't own the control.
- The sample follows the templates: every item if there are 25 or fewer, and at least 25 of more. One deviation in a sample needs a second sample of the same size. Two deviations mean that the test failed.
- There was something to test. A test of an empty list shows nothing.
- The record names its evidence, and its date isn't in the future.
- `TBD`, `n/a`, `x` and similar words don't count as evidence, tester, owner or description.

A finding is closed only if a complete retest of the same control passed on or after the day of the fix. The owner of the fix can't do that retest.

## Draw a sample that others can repeat

If the tester picks the items, nobody can rule out that they picked the easy ones. [`draw_sample.py`](draw_sample.py) picks them from a complete list:

```bash
python3 draw_sample.py changes-2026.csv --key change_id --seed "A.8.32 2026"
```

The output has the size of the list, its SHA-256, the method and the sample: every item if there are 25 or fewer, otherwise 25. Everybody with the same list and seed gets the same sample, also if the rows are in another order. Use the control and the year as the seed, so that nobody can try seeds until the sample looks good. After one deviation, `--size 50` adds 25 more items to the first ones.

The script refuses a list with a missing or double ID. It can't tell whether the list has every item, so compare the size with the system that made it.

## Check the evidence files

Add the checksum of each file when you do the test. `sha256sum a813-restore.md` prints it:

```json
"evidence": ["2026/a813-restore.md#sha256=5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9"]
```

With `--evidence path/to/evidence`, the script reads the files in that folder. A record doesn't count if one of them is missing or was changed after the test. The report lists links and files without a checksum, because nobody can tell whether they changed.

## Notice changes to old entries

Keep a copy of the log after each report, for example in a Git repository, and compare the two:

```bash
python3 manual_tests.py test-log.json --previous last-week.json
```

The report lists every old entry that somebody changed or deleted, such as a failed test that is now passed or a due date that moved. New entries, a first fix and a first retest are normal work and don't appear. Somebody who can change both files can hide a change, so keep the copy where the authors of the log can't write. This comparison needs the whole report, so it doesn't work together with `--owner` or `--csv`.

The report also asks about tests of 3 or more controls with the same evidence, and about more than 10 tests by one person on one day. Both can be right, so they don't change the exit code.

## Limits

- The script reads the log and nothing else. It can't tell whether a test really happened, whether the evidence shows what the record says, or whether the numbers are right.
- It relies on the dates that somebody entered. Twelve tests written on one afternoon with old dates look like twelve months of work. Compare the dates with those of the evidence files, and keep a copy of the log after each report, which shows when an entry appeared.
- It compares names as text. Two spellings of one person look like two people.
- A report without open work means that the tests were done. It doesn't mean that the controls are effective.

## Tests

```bash
python3 -B -m unittest discover -s tests -v
```
