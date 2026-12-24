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

## When a test record doesn't count

A record with a gap is listed with its problem, and the control counts as not tested. These are the rules:

- All steps of the manual test are done, and the extra step if there is one.
- The tester doesn't own the control.
- The sample follows the templates: every item if there are 25 or fewer, and at least 25 of more. One deviation in a sample needs a second sample of the same size. Two deviations mean that the test failed.
- There was something to test. A test of an empty list shows nothing.
- The record names its evidence, and its date isn't in the future.

A finding is closed only if a complete retest of the same control passed on or after the day of the fix. The owner of the fix can't do that retest.

## Limits

- The script reads the log and nothing else. It can't tell whether a test really happened, whether the evidence exists or whether the numbers are right.
- It compares names as text. Two spellings of one person look like two people.
- It covers all 93 controls. If a control doesn't apply to you, it stays on the list without a complete test.
- A report without open work means that the tests were done. It doesn't mean that the controls are effective.

## Tests

```bash
python3 -B -m unittest discover -s tests -v
```
