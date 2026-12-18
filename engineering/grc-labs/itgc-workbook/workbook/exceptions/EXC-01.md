# EXC-01: Root can log in over SSH with a key

> Facts sheet for the documented risk acceptance. When pushed via `integrations/kaitosec_push.py`, these facts seed the finding task with the five audit write-up headings (Condition, Criteria, Cause, Effect, Management response and remediation).

| Field | Value |
|---|---|
| Control | ITGC-ACC-04 (secure remote administration) |
| Check | SSH-01, CIS Ubuntu 26.04 v1.0.0 rec. 5.1.22 |
| Finding | F-01 in `workbook/findings-log.csv` |
| Evidence | `evidence/2026-12-13/sshd-T.txt` (`permitrootlogin prohibit-password`), `evidence/2026-12-13/cis-check-result.json` |
| Expected | `permitrootlogin no` |
| Actual | `permitrootlogin prohibit-password`: root can log in with a key only. Password login is off for every user (check SSH-02 passes). |
| Risk acceptance | Approved 2026-12-05, expires 2027-06-05 (`evidence/risk-acceptances.json`) |
| Test result | EXCEPTION (not PASS) |
