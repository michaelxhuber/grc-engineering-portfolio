# Export checks

Many Annex A controls depend on lists that don't agree with each other. HR knows who left, IT knows which accounts are active, and nobody compares the two. This tool reads such lists as CSV exports and compares them with the rules in [`rules.json`](rules.json).

The lists in [`fixtures/example/`](fixtures/example) are invented. A result on them shows that the rules work. It says nothing about a real control.

## Rules

| Evidence ID | What it finds |
|---|---|
| `A.6.5.leaver-accounts`, `A.5.18.leaver-accounts` | Accounts of leavers that are still active or were disabled more than 1 day after the last day |
| `A.5.11.leaver-devices` | Devices that are still assigned to a leaver or came back more than 7 days after the last day |
| `A.7.2.leaver-badges` | Badges of leavers that are still active or were blocked more than 3 days after the last day |
| `A.7.2.badge-use-after-leaving` | Badge log entries after the last day |
| `A.5.3.role-conflicts` | People who hold two roles that exclude each other |

An active account, device or badge without a known person is a finding too. The limits are calendar days, and you can change them in `rules.json`. The [example templates](../../../portfolio/library.md) state some of them in hours or working days, so set the value that your own rules require. A late closing stays in the report for 365 days.

## Run

```bash
cd engineering/grc-labs/export-checks
python3 check_exports.py fixtures/example --as-of 2026-12-01
```

You get the [example report](reports/example.md). It has at least one finding for each rule, so the exit code is `1`. Add `--json` for JSON.

| Exit code | Meaning |
|---|---|
| `0` | Every rule passed |
| `1` | At least one rule has a finding |
| `2` | At least one rule couldn't be tested. The report shows the findings of the others |

## Use your own lists

Put the CSV files and a `manifest.json` in one folder outside this repository. The [example manifest](fixtures/example/manifest.json) shows the format. Set `data` to `real`.

| List | Columns |
|---|---|
| `people` | `person_id`, `last_day` (empty for everybody who has no last day) |
| `accounts` | `account_id`, `person_id`, `status` (`active` or `disabled`), `disabled_on` |
| `devices` | `device_id`, `person_id`, `status` (`assigned` or `returned`), `returned_on` |
| `badges` | `badge_id`, `person_id`, `status` (`active` or `blocked`), `blocked_on` |
| `badge_log` | `used_on`, `badge_id`, `person_id` |
| `roles` | `role`, the full list of role names |
| `role_assignments` | `person_id`, `role` |
| `role_conflicts` | `role_a`, `role_b` |

Dates look like `2026-12-01`. The tool ignores other columns. For each list, the manifest needs the export date and the number of rows. Take that number from the system that made the export, not from the file. Otherwise the tool can't notice that rows are missing. A log also needs the first day that it covers, as `from`.

The report shows IDs of people, accounts, devices and badges. Keep a report on real data confidential.

## When a rule can't be tested

A rule ends with an error, and never with a pass, if one of its lists:

- is missing, empty, unreadable or has a different number of rows than the manifest says
- is older than 7 days, or has a date in the future
- has an unknown status, a wrong date, a duplicate ID, or an ID with a space at the beginning or end
- names a role that isn't in the list of roles, because a misspelled role would never match

The people list can't be older than the list it is compared with. If nobody left, the leaver rules say "not tested".

## Limits

- The tool trusts the exports. It can't see a leaver that HR didn't record, or a system without an export.
- If somebody left more than once, the people list needs one row with the latest last day. The tool can't check the earlier period.
- It compares days. An account that was disabled in the evening of the allowed day counts as in time.
- A person tests the rest of each control. The [process page](../../../portfolio/controls.md) links the manual tests.

## Test

```bash
python3 -m unittest discover -s tests -v
```
