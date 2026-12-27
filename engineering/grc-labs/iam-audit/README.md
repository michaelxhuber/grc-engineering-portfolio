# CLI IAM Audit Tool

17-week GRC Engineering project after the club pipeline. The tool reads an IAM inventory and writes evidence: markdown, JSON, and CSV.

It maps each check to NIST SP 800-53, ISO/IEC 27001:2022, and CIS AWS Foundations where a CIS ID applies.

## Safety

- Fixture mode does not call AWS.
- Live mode is read-only, plus `GenerateCredentialReport`. That call refreshes the credential report. It does not change users, keys, or policies.
- The tool never creates, attaches, updates, or deletes IAM objects.
- Live reports go to `reports/live/` and stay out of git.
- The committed demo report uses account `123456789012` and AWS example access-key IDs.

## Checks

| ID | What it flags | Severity |
|---|---|---|
| AUDIT-001 | Collector denied or incomplete | high |
| IAM-001 | Console user without MFA | high |
| IAM-002 | Active access key older than 90 days | high |
| IAM-003 | Active access key unused for 90 days | medium |
| IAM-004 | IAM user has `AdministratorAccess` (direct or via group) | critical |
| IAM-005 | Allow `Action=*` on `Resource=*` or with `NotResource` | critical |
| IAM-006 | Root access keys exist | critical |
| IAM-007 | Root MFA is off | critical |
| IAM-008 | Password policy missing or length under 14. Expiry is not required (NIST SP 800-63B) | high |
| IAM-009 | Role trust allows `Principal=*` or uses `NotPrincipal` | critical |
| IAM-010 | IAM user unused for 90 days. A new access key doesn't count as use | medium |
| IAM-012 | Customer policy allows `service:*` on `Resource=*` or with `NotResource` | medium |

## Run

```bash
cd iam-audit
python3 -m iam_audit
```

Default path: fixture `fixtures/demo-account.json` → `reports/demo/`.

Live collection (needs IAM read on the caller):

```bash
python3 -m pip install --require-hashes -r requirements.txt
python3 -m iam_audit --live --out reports/live
```

The current `grcclub` user can call STS and cannot call IAM read APIs. Live mode then writes `AUDIT-001` instead of a silent empty report.

Exit code `1` means a finding reached `--fail-on` (default `high`) or worse. Invalid fixture input returns `2`. Supply JSON booleans for user flags, integers for account counters and complete policy statements.

## Test

```bash
cd iam-audit
python3 -m unittest discover -s tests -v
```

## Folder

```text
iam-audit/
  iam_audit/     collector, checks, report, CLI
  fixtures/      synthetic account used in CI
  reports/demo/  committed evidence from the fixture
  reports/live/  local live output (gitignored)
  tests/
```

## IAM-007 response decisions

The [lab response workflow](RESPONSE-WORKFLOW.md) adds a named owner, fixed deadlines, simulated escalation, and closure with fresh passing evidence. Review the [worked decision record](reports/response-demo/response-demo.md). The response CLI preserves state across scans and returns a nonzero result while a case remains open.
