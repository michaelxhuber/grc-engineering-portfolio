# Risk acceptance: no second person approves changes

| | |
|---|---|
| Finding | F-03 in work paper [A.5.3 Segregation of duties](2026-12/work-papers/A.5.3.md) |
| Risk owner | Michael Huber, owner of this repository |
| Accepted on | 27 December 2026 |
| Valid until | 31 March 2027 |

## Risk

One person writes, approves and merges every change. A mistake or a harmful change could reach the main branch without another person noticing it.

## Decision

I accept this risk until 31 March 2027. I maintain this repository alone. It holds templates, example data and tools, and none of its workflows deploys anything.

## Compensating controls

These controls lower the risk. They are not segregation of duties.

**Automatic checks.** The branch rule for `main` requires a pull request that is up to date with `main`, and these two checks. Nobody is on the rule's bypass list, not even the owner.

- `QA gate` passes only if all eight jobs of the [repository checks](../.github/workflows/checks.yml) succeed. A failed, skipped or cancelled job blocks the merge. The jobs find, for example, failed tests, broken links, typical code mistakes, policies that let a broken configuration pass, packages with known vulnerabilities, secrets and private data. [QA.md](../QA.md#automatic-checks) lists what each job protects against.
- `Check pull request conventions` checks the branch name, title, label and commits, so that each change can be traced.

The checks find only the mistakes they were written for. They can't judge whether a change makes sense.

**AI review.** A second AI agent reviews pull requests. It isn't an independent person, it only advises, and I decide about its findings. A pull request without a completed review waits, or its description says why it was merged without one.

**Public record.** Anyone can read every change, its checks and its review.

## Known gaps

- On 25 December, four merged pull requests had no completed AI review, because the review service had reached its usage limit.
- I can change the branch rule and the checks myself. The branch rule doesn't require the AI review.
- Nobody independent has approved this acceptance, although the [control](../isms-templates/segregation-of-duties-control.md#test-procedure) asks for that.

## What stays open

F-03 also asks for an outside person who reviews a drawn sample of changes every quarter. There is no such person, and none is planned. This part of F-03 stays open, and so does the same sample in F-05. The result of A.5.3 stays "partly effective", as signed. The retest judges F-03 again.

## End

The acceptance ends on 31 March 2027. It ends earlier if a second person starts to approve changes, or if a workflow here starts to deploy something. It doesn't renew by itself.
