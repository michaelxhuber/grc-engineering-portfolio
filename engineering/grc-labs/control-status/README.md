# Annex A overview

A control has up to three sources of evidence: a check on a server, a rule for exported lists and a manual test. Each has its own report, and nobody reads three reports to find out what to do today. This tool joins them into one page for all 93 controls and puts the urgent ones first.

| Source | Comes from |
|---|---|
| `--register` | `evidence-register.json` of the [evidence collector](../../../evidence-collector/README.md) |
| `--exports` | The JSON report of [`check_exports.py`](../export-checks/README.md) |
| `--tests` | The log of the [manual tests](../manual-tests/README.md) |

You can leave out a source. The page then says that it is missing.

## Run the example

```bash
cd engineering/grc-labs/control-status
python3 ../export-checks/check_exports.py ../export-checks/fixtures/example --as-of 2026-12-01 --json > /tmp/export-checks.json
python3 control_status.py --register fixtures/evidence-register.json --invented-register --exports /tmp/export-checks.json --tests ../manual-tests/fixtures/example.json --as-of 2026-12-01
```

You get the [example page](reports/example.md). All data in it is invented. Add `--json` for JSON, with one entry for each control.

| Exit code | Meaning |
|---|---|
| `0` | No control needs attention |
| `1` | At least one control needs attention, and the page says why |
| `2` | An input is missing, damaged or of the wrong kind, so there is no page |

## What comes first

| Group | Reasons |
|---|---|
| Do first | A failed server check, a finding in an exported list, a finding that is overdue or has gaps, a failed manual test without a finding |
| Then | An old or missing result, an overdue manual test, a test record that doesn't count, an open finding |
| Plan | A manual test that is due within 30 days |
| Only the manual test is missing | Nobody did a complete manual test yet, and nothing else is wrong |

A result of a server check is old after one day, and a result of exported lists after 7 days.

## What the page doesn't say

- It never calls a control effective. A script checks only a part of a control, so a control with a passed script still needs its manual test. The conclusion belongs in the [control records](../../../portfolio/controls.md).
- It shows no overall percentage. 80 finished controls say nothing about the risk of the other 13.
- It refuses to mix invented data with real results. The register has no field for this, so use `--invented-register` for an example.
- It trusts its inputs. Whoever can change them can change the page.

The page can name people, devices and weaknesses. Keep a page with real data confidential, and outside this repository.

## Tests

```bash
python3 -B -m unittest discover -s tests -v
```
