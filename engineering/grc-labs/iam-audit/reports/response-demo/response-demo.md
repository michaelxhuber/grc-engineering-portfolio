# IAM-007 response demonstration

Synthetic fixture evidence and simulated time. No live AWS account was assessed.

## Decision record

- Risk condition: the fixture reports root MFA disabled.
- Decision: assign remediation to Michael Huber. An open case returns exit code 1.
- Acknowledge by: 2026-09-07 10:00 UTC (one hour after first evidence).
- Remediate by: 2026-09-08 09:00 UTC (24 hours after first evidence).
- At the remediation deadline: record escalation to the simulated security risk owner.
- Close only after newer MFA-enabled evidence, collected within the previous hour.
- The missed deadline remains in the closed record. Closure does not erase the breach.

| Step | Processed at | Status | Recorded breaches |
|---|---|---|---|
| 01-open | 2026-09-07T09:00:00+00:00 | open | none |
| 02-acknowledge | 2026-09-07T09:30:00+00:00 | acknowledged | none |
| 03-repeat-fail | 2026-09-07T11:00:00+00:00 | acknowledged | none |
| 04-overdue | 2026-09-08T09:00:00+00:00 | acknowledged | remediation_overdue |
| 05-close | 2026-09-08T09:30:00+00:00 | closed | remediation_overdue |

The repeat failure does not change the owner, case ID, or deadlines.
The final JSON record retains the observation hashes and the event history.
This closes only IAM-007; other fixture findings remain outside this workflow.
