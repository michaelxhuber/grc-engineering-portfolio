# Manual control tests

As of 2026-12-01. **Invented data.** The report shows how the routine works, and says nothing about a real control.

| What | Number |
|---|---|
| Controls with a test that is overdue | 1 |
| Controls with a test that is due within 30 days | 1 |
| Controls without a complete test | 86 |
| Controls with a complete test that is in date | 5 |
| Controls whose last complete test failed | 3 |
| Test records that don't count | 3 |
| Failed tests without a finding | 1 |
| Findings that aren't closed | 2 of 3 |

## Findings

| Finding | Control | What | Owner | State | Next |
|---|---|---|---|---|---|
| F-02 | A.8.13 | Two restores had no record of the result | platform lead | Overdue | fix due on 2026-10-31 |
| F-03 | A.5.24 | One contact number for emergencies was wrong | incident manager | Open | fixed on 2026-11-06, retest due on 2026-12-15 |

## Failed tests without a finding

Add a finding with an owner, a due date and a date for the retest.

- MT-10

## Test records that don't count

| Record | Control | Problem |
|---|---|---|
| MT-08 | A.8.9 | the tester owns the control |
| MT-09 | A.5.12 | the sample is too small: 10 of 400, needed 25 |
| MT-11 | A.5.35 | the extra step of this control isn't done |

Nobody compared the evidence files with their checksums for this report. `--evidence` does that.

## Next tests

| Control | Due | Last result | Manual test |
|---|---|---|---|
| A.5.16 Identity management | 2026-11-10, overdue | passed | `isms-templates/access-and-identity-security-management.md#test-procedure` |
| A.6.1 Screening | 2026-12-15 | passed | `isms-templates/personnel-screening-and-verification-control.md#test-procedure` |

## No complete test

A.5.1, A.5.2, A.5.3, A.5.4, A.5.5, A.5.6, A.5.7, A.5.8, A.5.9, A.5.10, A.5.11, A.5.12, A.5.13, A.5.14, A.5.15, A.5.17, A.5.18, A.5.20, A.5.21, A.5.22, A.5.23, A.5.25, A.5.26, A.5.27, A.5.28, A.5.29, A.5.30, A.5.31, A.5.32, A.5.33, A.5.34, A.5.35, A.5.36, A.5.37, A.6.2, A.6.4, A.6.5, A.6.6, A.6.7, A.6.8, A.7.1, A.7.3, A.7.4, A.7.5, A.7.6, A.7.7, A.7.8, A.7.9, A.7.10, A.7.11, A.7.12, A.7.13, A.7.14, A.8.1, A.8.2, A.8.3, A.8.4, A.8.5, A.8.6, A.8.7, A.8.8, A.8.9, A.8.10, A.8.11, A.8.12, A.8.14, A.8.15, A.8.16, A.8.17, A.8.18, A.8.19, A.8.20, A.8.21, A.8.22, A.8.23, A.8.24, A.8.25, A.8.26, A.8.27, A.8.28, A.8.29, A.8.30, A.8.31, A.8.32, A.8.33, A.8.34
