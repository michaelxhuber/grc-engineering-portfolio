<!-- Written by audit/work_papers.py. Change the JSON file instead. -->
# A.8.29 Security testing in development and acceptance

**Result: partly effective.** Signed by Michael Huber on 2026-12-25. The signer owns this control, so this is a self-assessment.

**Question:** Was every change tested before it reached main, and do the tests find mistakes?

**Proposed: partly effective.** Every pull request was tested before the merge. But the test plan has no list of threats, and three planted faults show that a real security problem could stay hidden.

## Evidence against the control

- The test plan has no list of threats, so nobody can see which threat has no test. The template asks for this.
- The test plan exists only since 22 December, 08:02 UTC. 20 of the 55 pull requests were merged before.
- Two direct changes reached main on 18 December without a test before. Work paper A.8.32 covers this as F-01.
- Extra test: 14 of 60 planted faults went unnoticed. The tests missed 16, and the check of the repository itself noticed 2 of those. For all possible faults, the share is probably between 14 and 35 percent. Three of the missed faults are serious.
- No independent person tested the security, for example with a penetration test.

## Evidence for the control

- In all 55 merges, every check had passed and had finished before the merge.
- Since 22 December, fixed rules decide between passed and failed: one failed, missing or skipped check stops the QA gate.
- All 34 problems that the reviews found have a later commit before the merge (work paper A.8.28).
- Extra test: 46 of 60 planted faults were noticed.
- The tests use invented hosts and accounts.

## Items to open

| Item | Look at | Proposed | Decision |
|---|---|---|---|
| [Test plan](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/QA.md) | Does the plan say which tests run, when, and against which threats? | Partly. It lists the tests, when they run and what each check protects against. But it has no list of threats, so nobody can see which threat has no test | agree |
| [PR-51](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/51/checks) | Did all tests pass before the merge? | Yes. All 10 checks passed. The last one ended on 24 December, 09:42 UTC, and the merge was on 24 December, 09:57 UTC | agree |
| [PR-6](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/6/checks) | Did all tests pass before the merge? | Yes. All 3 checks passed. The last one ended on 19 December, 13:14 UTC, and the merge was on 19 December, 13:30 UTC | agree |
| [PR-13](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/13/checks) | Did all tests pass before the merge? | Yes. All 3 checks passed. The last one ended on 20 December, 19:27 UTC, and the merge was on 20 December, 19:31 UTC | agree |
| [PR-42](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/42/checks) | Did all tests pass before the merge? | Yes. All 9 checks passed. The last one ended on 23 December, 16:10 UTC, and the merge was on 23 December, 16:20 UTC | agree |
| [PR-57](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/57/checks) | Did all tests pass before the merge? | Yes. All 10 checks passed. The last one ended on 24 December, 14:25 UTC, and the merge was on 24 December, 15:03 UTC | agree |
| [PUSH-e484ccc](https://github.com/michaelxhuber/grc-engineering-portfolio/compare/59a1ec2...e484ccc) | Were there tests before this change reached main? What did it change? | No tests before. It changed only one line in the change log, no code | agree |
| [PUSH-f6495d3](https://github.com/michaelxhuber/grc-engineering-portfolio/compare/e484ccc...f6495d3) | Were there tests before this change reached main? What did it change? | No tests before. It changed only a video in the README, no code | agree |
| [Planted fault, IAM audit](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/engineering/grc-labs/iam-audit/iam_audit/collect.py#L369) | The tests missed this fault. Would that be serious? | Yes. The tool would overlook some admin rights in AWS | agree |
| [Planted fault, risk register](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/tools/risk_register.py#L197) | The tests missed this fault. Would that be serious? | Yes. A risk with a score of 10 would slip through, although 10 must be treated | agree |
| [Planted fault, repository check](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/tools/check_repo.py#L75) | The tests missed this fault. Would that be serious? | Yes. The check would read no text and still say that everything passed | agree |

## Findings

| ID | Finding | Action | Owner | Due | Retest |
|---|---|---|---|---|---|
| F-11 | 14 of 60 planted faults went unnoticed, three of them serious | Add a test for each missed fault that can change a result, and for the same kind of place. Then plant 60 new faults with a new seed | Michael Huber | 2027-01-31 | 2027-03-31 |
| F-13 | The test plan has no list of threats, so a threat without a test stays hidden | Add a table to the test plan: each threat, the test for it, and the gaps | Michael Huber | 2027-01-31 | 2027-03-31 |

## How it was tested

- A security test plan exists, and tests ran during development ([Test procedure, steps 1 and 2](../../../isms-templates/secure-development-and-testing-control.md#test-procedure))
- Fixed criteria decide between passed and failed before a change is accepted ([Test procedure, step 3](../../../isms-templates/secure-development-and-testing-control.md#test-procedure))
- Tests use invented data ([Test procedure, step 5](../../../isms-templates/secure-development-and-testing-control.md#test-procedure))

1. Read the test plan and compared it with the template.
2. Read the last run of every check of all 55 merged pull requests before the merge, and looked for changes without a check.
3. Looked at what happened to the problems that reviews and scans found (work papers A.8.28 and A.8.8).
4. Extra test: listed all 1,604 places in the tested tools where one comparison, or one "and"/"or", can be turned around. Planted the first 60 of the draw, one at a time, in a copy of the audited commit, and ran the tests of that tool. Before that, all tests passed without a fault. For `tools/check_repo.py` and `tools/validate_templates.py`, also ran the script on the repository, as the QA gate does.
5. Rated what each missed fault could cause. Serious: a real security problem could stay hidden. Medium: someone could rely on a wrong result. Minor: a wrong text, a false alarm or a stop that people notice. Harmless: nothing changes today. The person who signs judged only the three serious ones. The other 11 ratings need knowledge of the code and come from AI alone.

**Complete list:** 57 changes to main in the period: 55 merged pull requests and 2 direct changes.

**Drawn for a person:** PR-51, PR-6, PR-13, PR-42, PR-57. Seed: `A.8.29 29c0c963dcb0d56694e061a17a12d9f646f18190`. First five entries that `draw_sample.py` draws from `changes.csv` with the key `change_id`. The planted faults use the same seed.

| Evidence | SHA-256 | Source |
|---|---|---|
| [planted-faults.csv](../evidence/planted-faults.csv) | `0dd7dda855517a07316d61cdec51962efbb98d979e233ea4b31a8a59af146b20` | `python3 audit/plant_faults.py CHECKOUT --seed "A.8.29 29c0c963dcb0d56694e061a17a12d9f646f18190" --first 60 --out planted-faults.csv` |
| [changes.csv](../evidence/changes.csv) | `0f0c0bb35b15d9d473f3542e8841940e9da8a760d89819ac8c881f4128a3e783` | `audit/collect_changes.py`, see work paper A.8.32 |
| [missed-faults.csv](../evidence/missed-faults.csv) | `13f1743b475009c5495a5045d414ab6f0c8e1bffbd32315d51e615422b97f9ab` | The 14 rows of `planted-faults.csv` that nobody noticed, rated by AI |

Prepared by Claude Opus 5.6 on 2026-12-24 with [these instructions](../instructions.md).
