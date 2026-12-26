<!-- Written by audit/work_papers.py. Change the JSON file instead. -->
# A.8.25 Secure development life cycle

**Result: partly effective.** Signed by Michael Huber on 2026-12-25. The signer owns this control, so this is a self-assessment.

**Question:** Are there fixed security steps for a change, and can nobody skip them?

**Proposed: partly effective.** The steps are defined and enforced since 22 December, but not for the first four days. A security step for the design is missing.

## Evidence against the control

- The gate has been required only since 22 December, 09:36 UTC. 24 of the 55 merges are older. The QA gate itself first ran for pull request 28.
- No run for a pull request failed in the period. So nothing shows that the gate stopped a real problem on GitHub. Work papers A.8.28 and A.8.29 test this with planted mistakes.
- A pull request can change the workflow that checks it. A test compares the workflow with the expected steps, but the same pull request could change that test too.
- The written process covers building, testing and release. It names no security step for the design, such as a short threat analysis for new tools.
- Open review comments don't block a merge.

## Evidence for the control

- All 31 merges since the rule passed the QA gate, which requires eight jobs, among them tests, a search for security mistakes, a scan for known vulnerabilities and a scan for secrets.
- The rule has no exceptions, also not for the owner.
- `QA.md` defines how serious a mistake is, and what must be true before a release.

## Items to open

| Item | Look at | Proposed | Decision |
|---|---|---|---|
| [Branch rule](https://github.com/michaelxhuber/grc-engineering-portfolio/rules/30204622) | Does the rule require a pull request, 'QA gate' and 'Check pull request conventions'? | Yes. It is active since 22 December, without exceptions | agree |
| [PR-39](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/39/checks) | Is there a green check named 'QA gate'? | Yes. It passed before the merge | agree |
| [PR-22](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/22/checks) | Is there a green check named 'QA gate'? | No. The gate didn't exist yet. Other checks passed | agree |
| [PR-51](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/51/checks) | Is there a green check named 'QA gate'? | Yes. It passed before the merge | agree |
| [PR-54](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/54/checks) | Is there a green check named 'QA gate'? | Yes. It passed before the merge | agree |
| [PUSH-e484ccc](https://github.com/michaelxhuber/grc-engineering-portfolio/commit/e484ccc) | Is there a green check named 'QA gate'? | No. It was a direct push | agree |

## Findings

| ID | Finding | Action | Owner | Due | Retest |
|---|---|---|---|---|---|
| F-04 | The process has no security step for the design of a new tool | Add a short threat question to the pull request template: what could go wrong or be misused? | Michael Huber | 2027-01-31 | 2027-03-31 |

## How it was tested

- Security activities and gates are defined for every phase ([Success criteria](../../../isms-templates/secure-development-lifecycle-control.md#success-criteria))
- Each change went through the required activities and gates ([Test procedure, step 2](../../../isms-templates/secure-development-lifecycle-control.md#test-procedure))
- The QA gate requires every job to succeed ([Quality plan](../../../QA.md))

1. Read the written process: the quality plan (`QA.md`), the rules for contributors (`AGENTS.md`) and both workflow files.
2. Read the branch rule and compared its start with each change.
3. Counted for each pull request whether the QA gate existed and passed.
4. Read the result of all runs of the main workflow for pull requests in the period: 131 runs, 129 passed, 2 cancelled, 0 failed.
5. Looked for ways around the gate that don't need a change of the branch rule.

**Complete list:** 57 changes to main in the period: 55 merged pull requests and 2 direct pushes.

**Drawn for a person:** PR-39, PR-22, PR-51, PR-54, PUSH-e484ccc. Seed: `A.8.25 29c0c963dcb0d56694e061a17a12d9f646f18190`. First five entries that `draw_sample.py` draws from `changes.csv` with the key `change_id`.

| Evidence | SHA-256 | Source |
|---|---|---|
| [changes.csv](../evidence/changes.csv) | `0f0c0bb35b15d9d473f3542e8841940e9da8a760d89819ac8c881f4128a3e783` | `audit/collect_changes.py`, see work paper A.8.32 |
| [branch-rule.json](../evidence/branch-rule.json) | `1e29962a9e93395db9e6fa8b02a1a46cee54b5a2252bcbbd1907c789331180bd` | [Rule "Protect main"](https://github.com/michaelxhuber/grc-engineering-portfolio/rules/30204622), read through the GitHub API on 2026-12-24 |

Prepared by Claude Opus 5.6 on 2026-12-24 with [these instructions](../instructions.md).
