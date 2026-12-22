# Compliance Reporter

17-week GRC Engineering weeks 6–7. The tool reads evidence from three sources and writes one control-status table.

It does not create CloudTrail, Security Hub, or IAM objects.

## Inputs

| Flag | Format |
|---|---|
| `--iam` | JSON from `iam-audit` |
| `--security-hub` | Security Hub `get-findings` JSON (ASFF) |
| `--cloudtrail` | Fixture: trail status plus a short `Events` list |

CloudTrail input is a fixture. Do not stand up a live trail for this project. Club week 5 already did that.

## Status rule

For each control ID, the worst evidence row wins: FAIL > WARN > PASS.

IAM findings contribute their NIST SP 800-53 IDs and the IAM check ID. Security Hub contributes `SecurityControlId` plus related NIST/ISO IDs.

## Run

```bash
cd compliance-reporter
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m compliance_reporter
```

Default path: fixtures → `reports/demo/`.

```bash
.venv/bin/python -m unittest discover -s tests -v
```

The reporter returns `1` for failing controls or no evidence and `2` for invalid input. Combine all Security Hub pages before reporting. CloudTrail flags must be JSON booleans. Each finding needs a control ID.

## Folder

```text
compliance-reporter/
  compliance_reporter/
  fixtures/
  reports/demo/   committed evidence
  reports/live/   local only
  tests/
```
