# IAM-007 lab response workflow

This workflow turns root MFA evidence into a tracked remediation decision. It uses the audit report's actual `IAM-007` identifier.

The policy is `iam007-lab-v1`. These are portfolio lab targets, not an external standard or a production service commitment.

| Requirement | Lab policy |
|---|---|
| Scope | One AWS account and evidence source per state file; IAM-007 only |
| Trigger | An explicit FAIL with `AccountMFAEnabled=0` |
| Accountable owner | Michael Huber |
| Acknowledgement | Within one hour of the first failing evidence timestamp |
| Remediation | Within 24 hours of the first failing evidence timestamp |
| Escalation | Record each missed target once, at or after its deadline |
| Escalation target | Security risk owner, simulated by Michael Huber |
| Closure | Newer PASS with `AccountMFAEnabled=1`, collected at most one hour before processing |
| Recurrence | A later FAIL opens a new case; the closed case remains in history |

A deadline breach records the need for a risk decision. It does not grant risk acceptance or extend the deadline. The owner remains accountable after escalation.

## Review the example

Open [the response demonstration](reports/response-demo/response-demo.md). It shows a failure, acknowledgement, repeated failure, missed remediation deadline, and verified closure.

The adjacent JSON files retain each state and its supporting audit evidence. Closed records preserve missed targets. Hashes identify report content; they do not authenticate its origin.

## Run the workflow

From this project directory, generate an audit report with the existing audit command. The response command consumes that report without accessing AWS.

```sh
python3 -m iam_audit.response observe --report reports/live/iam-audit.json --state /tmp/iam007-state.json
python3 -m iam_audit.response acknowledge --state /tmp/iam007-state.json --actor 'Michael Huber'
python3 -m iam_audit.response tick --state /tmp/iam007-state.json
```

Use a durable state path for continued use. Keep one file per account and evidence source. Preserve the state file between runs. Deleting it loses the response history and deadlines.

`observe` processes evidence. `acknowledge` records the named owner's acknowledgement. `tick` checks deadlines without requiring a new scan. Run a tick when collection fails; missing evidence cannot close a case.

| Exit code | Meaning |
|---|---|
| 0 | No open IAM-007 case, or the case closed on accepted evidence |
| 1 | An IAM-007 case remains open, including acknowledged or overdue cases |
| 2 | Invalid input or state; processing failed |

Only code 0 permits an IAM-007 response gate to proceed. It does not establish account-wide compliance. Code 1 is not a program failure; it is the unresolved risk signal.

Timestamps must contain a timezone. Future evidence, evidence older than one hour, collection errors, absent or duplicate findings, and conflicting timestamps are rejected. Repeated evidence does not restart a deadline. Acknowledgement cannot close the finding.

For reproducible fixtures, pass `--now` with a timezone. The demonstration uses a fixed clock:

```sh
python3 -m iam_audit.response_demo --out /tmp/iam007-demo
python3 -m unittest discover -s tests -v
```

## Operating limits

This is a local lab workflow. It records escalation; it sends no notifications. No scheduler is installed. Deadlines are evaluated when a command runs, so unattended use needs a periodic tick and a delivery integration.

The CLI uses a sidecar file lock and atomically replaces the state file. This supports local processes on macOS and Linux. It is not a distributed ticket store. The actor name is a lab assertion, not authenticated identity. State and reports require trusted storage; the JSON history is not tamper-proof.

`python3 -m iam_audit.response_demo` demonstrates the lifecycle and writes its fixture records. Its success means the expected scenarios worked. The separate response CLI supplies the unresolved-case exit code for a future operational gate.
