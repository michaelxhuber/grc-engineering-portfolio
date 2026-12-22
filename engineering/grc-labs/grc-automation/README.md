# Python for GRC Automation

This folder is a 12-week Python study track built around practical GRC automation tools.

## Contents

The folder contains executable tools, datasets, tests, and demonstration reports.

Every lesson produces a working script, sample data, and a Markdown report. The tools start with CSV exports because that is how most GRC, IAM, audit, supplier, and risk data can be obtained without waiting for API access.

## Folder Layout

```text
grc-automation/
  README.md
  datasets/       sample CSV/JSON inputs
  tools/          weekly lesson tools
  reports/        generated Markdown, CSV, and XLSX outputs
  tests/          validation tests for the toolkit
  capstone/       local command-line GRC workbench
```

## Quick Start

Run any weekly tool directly:

```bash
python3 grc-automation/tools/evidence_freshness_checker.py
python3 grc-automation/tools/access_review_exception_reporter.py
python3 grc-automation/tools/risk_register_scoring_tool.py
```

Run the capstone workbench:

```bash
python3 grc-automation/capstone/grc_workbench.py assurance-report
```

The tools compare dates with today. The committed demo reports use a fixed date. Add `--as-of 2026-06-05` to a tool that accepts it, and you get the same report. [A test](tests/test_grc_tools.py) runs every tool and compares the results. The control test tool reads this date from `datasets/control_test_config.json`.

Run tests:

```bash
python3 -m unittest discover grc-automation/tests
```

## Dependency Position

The tools use the Python standard library so they work on a clean Mac without installing packages.

The study path still covers the concepts behind pandas, Excel output, and pytest:

- Week 5 teaches table operations: filtering, grouping, and exception detection.
- Week 8 writes a valid `.xlsx` workbook using standard-library ZIP/XML mechanics.
- Week 11 includes tests that run with `unittest` and are compatible with pytest if you install it later.

## GRC Design Rules

- Automate evidence handling before automating judgment.
- Validate inputs before producing audit-facing output.
- Neutralize spreadsheet formulas and escape Markdown table data at report boundaries.
- Keep reports readable by auditors and control owners.
- Treat scripts as decision support, not a new system of record.
- Prefer tools that enhance existing IAM, audit, risk, and supplier workflows.
