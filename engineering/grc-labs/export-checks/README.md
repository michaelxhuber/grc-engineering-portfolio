# Export checks

Many Annex A controls leave their evidence in lists. HR knows who left, IT knows which accounts are active, and nobody compares the two. This tool reads such lists as CSV exports and tests them with the rules in [`rules.json`](rules.json). The rules cover parts of 31 controls.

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

### Rules for single lists and pairs of lists

| Evidence ID | What must be true |
|---|---|
| `A.5.9.unknown-assets` | The inventory and the network scan name the same systems |
| `A.5.13.labels` | Every document has a valid label |
| `A.5.14.transfer-settings` | Transfer services need TLS 1.2 or newer and block anonymous sharing |
| `A.5.25.triage-time` | Security events are assessed in time |
| `A.5.26.response-time` | Security incidents are contained in time |
| `A.5.27.incident-review` | Closed incidents are reviewed within 14 days |
| `A.5.27.incident-actions` | Actions from incident reviews aren't overdue |
| `A.6.3.training` | Everybody finished the security training in the last 365 days |
| `A.6.7.remote-access` | Remote access needs MFA and a managed device |
| `A.7.4.cameras-and-doors` | Cameras and door sensors work and record |
| `A.7.5.environment-sensors` | Temperature, water and smoke sensors work and had an alarm test |
| `A.7.7.screen-lock` | Managed devices lock the screen after 10 minutes or less |
| `A.7.9.portable-devices` | Laptops and phones are encrypted and reported in the last 14 days |
| `A.7.10.removable-media` | Managed devices block or encrypt removable media |
| `A.7.11.power-supplies` | Backup power supplies are charged and passed a test in the last 90 days |
| `A.7.13.maintenance` | No maintenance is overdue |
| `A.7.14.erasure-certificates` | Every disposed device has an erasure certificate |
| `A.8.1.managed-devices` | Every assigned device is managed and has a supported system |
| `A.8.14.second-instance` | Every critical service has two healthy instances |
| `A.8.22.network-paths` | Only allowed connections between network zones work |
| `A.8.23.web-filter` | Every assigned device blocks the test domain |
| `A.8.30.supplier-changes` | Code from suppliers was reviewed and tested |
| `A.8.34.audit-accounts` | Active audit accounts can only read and end with the audit |
| `A.8.10.retention` | No record is older than the limit of its store |
| `A.8.11.masked-values` | The masked dataset has no real contact details |
| `A.8.31.separate-environments` | Development, test and production share no accounts, networks or credentials |
| `A.8.33.test-data` | The test data has no real contact details |

These rules use six types. You can add your own rule in `rules.json` without a change to the code.

| Type | What it does |
|---|---|
| `row_values` | Every entry must have acceptable values. With a `population`, the rule also finds entries that are missing |
| `same_entries` | Two lists must name the same entries. The rule reports what is only in one of them |
| `done_in_time` | The time between two steps must stay within a limit, for example 4 hours for an event with high priority |
| `within_retention` | No record may be older than the limit of its store. Records with a legal hold don't count |
| `no_shared_values` | No value from the named columns of the production data may appear in any of these columns of the list. The report names the record and the column, never the value |
| `one_group_only` | An account, network or credential may belong to one environment only |

A rule names every value that a status can have. An unknown value is an error, so a misspelled status can't drop out unnoticed.

## Does the list have every entry?

A clean list proves little if entries are missing. The device management can show 40 encrypted laptops and say nothing about the 41st, which nobody enrolled. Seven rules therefore take the expected entries from a second source:

| List | Second source |
|---|---|
| Training | People list, without those who left |
| Managed devices, web filter tests | Assigned devices in the device register |
| Sensors | Sensor plan |

In the example, laptop `LT-106` is in the device register but not in the device management, and three rules report it. This works only if somebody else keeps the second source. If an entry is missing in both, the tool can't see it.

## Run

```bash
cd engineering/grc-labs/export-checks
python3 check_exports.py fixtures/example --as-of 2026-12-01
```

You get the [example report](reports/example.md). It has at least one finding for each rule, so the exit code is `1`. Add `--json` for JSON.

| Exit code | Meaning |
|---|---|
| `0` | Every rule passed or has only accepted findings |
| `1` | At least one rule has a finding |
| `2` | At least one rule couldn't be tested. The report shows the findings of the others |

If you have only some of the lists, name the rules that you can test, for example `--rule leaver-devices --rule leaver-badges`. The report then says which rules it left out.

The page shows the first 50 findings of a rule. The JSON report has all of them.

## What the report says about itself

- **Lists:** each list with its export date, its number of rows and the start of its SHA-256. In the manifest, you can add `source` and `exported_by`. Without them, the page says `not named`.
- **Rules:** how many rules of the file ran, and the limits of each rule. If somebody loosens a limit, two reports differ there.
- **Origin:** a report on real data has the time, the computer and the SHA-256 of the program and the rules.

People are compared by `person_id` and never by name, so two people with the same name stay two people. Upper and lower case don't matter when two lists name the same person or device. Somebody without a last day counts as employed. The report says how many people that are, because a leaver without a date looks the same. The last day itself still counts as a working day, and a closing is late when more days have passed than the limit. "Today" is the day in UTC. Shortly after midnight in Europe, that is still the day before, so a new finding can appear one run later.

The owner of a control also owns its rules, their limits and the lists. The [control records](../../../portfolio/controls.md) show which rule belongs to which control.

## Accept a finding for a limited time

Not every finding needs a fix now. A laptop in repair can't report to the device management. To accept such a finding, add an `exceptions.json` to the folder with the lists:

```json
[
  {
    "evidence_id": "A.7.9.portable-devices",
    "entry": "LT-103",
    "problem": "hasn't reported",
    "reason": "The device is with the repair service and comes back on 11 December",
    "approved_by": "CISO",
    "until": "2026-12-18"
  }
]
```

- The report still shows the finding, with the reason, the approver and the end date.
- After `until`, the finding is open again. The date can be at most 365 days away, so somebody has to decide again.
- An exception covers one problem of one entry in one rule. `problem` is a part of the text of the finding: whole words with at least 5 letters together. If the same laptop loses its encryption later, that is a new finding. Leave out numbers that change every day, such as the days since the last report.
- The report names exceptions that have expired or that no finding matches any more.
- An exception without a reason, approver or date stops the whole run. Two exceptions for the same finding end that rule with an error.

The tool can't tell whether the approver really agreed. Keep the decision where your risk process records it.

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

For the other lists, use the columns that the rule names in `rules.json`. The [example folder](fixtures/example) has a file for each.

Save the files as UTF-8 with commas or semicolons. In Excel, that is "CSV UTF-8". Excel can change dates and remove leading zeros of IDs, so export without opening the file there if you can.

Dates look like `2026-12-01`, and times like `2026-12-01T08:30Z` in UTC. The tool ignores other columns. For each list, the manifest needs the export date and the number of rows. Take that number from the system that made the export, not from the file. Otherwise the tool can't notice that rows are missing. A log also needs the first day that it covers, as `from`.

The report shows IDs of people, accounts, devices and badges. Keep a report on real data confidential.

## When a rule can't be tested

A rule ends with an error, and never with a pass, if one of its lists:

- is missing, empty, unreadable or has a different number of rows than the manifest says
- is older than 7 days, or has a date in the future
- has an unknown status, a date in another format such as `14.11.2026`, a duplicate ID, or an ID with a space at the beginning or end
- names a role that isn't in the list of roles, because a misspelled role would never match

The message names the list, the entry and the value, so you can correct the export.

The people list, the production data and other lists of expected entries can't be older than the list they are compared with. A masked or test dataset without any value in the compared columns can't be tested either. If nobody left, the leaver rules say "not tested".

## Limits

- The tool trusts the exports. It can't see a leaver that HR didn't record, or a system without an export.
- If somebody left more than once, the people list needs one row with the latest last day. The tool can't check the earlier period.
- An open event or incident counts as late from the day after its limit passed, because an export only has a date.
- It compares days. An account that was disabled in the evening of the allowed day counts as in time.
- The comparison with production data ignores spaces, case and punctuation. It doesn't recognise a phone number with another country prefix, such as `0049` instead of `+49`.
- A person tests the rest of each control. The [process page](../../../portfolio/controls.md) links the manual tests.

## Test

```bash
python3 -m unittest discover -s tests -v
```
