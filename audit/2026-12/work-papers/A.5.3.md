<!-- Written by audit/work_papers.py. Change the JSON file instead. -->
# A.5.3 Segregation of duties

**Result: partly effective.** Signed by Michael Huber on 2026-12-25. The signer owns this control, so this is a self-assessment.

No second person approved a change. Since 23 December, code reviews by another AI agent partly make up for this: it reviewed all 15 pull requests since then and reported 34 findings. The 40 pull requests before that had no such review in GitHub. An independent person is still missing (F-03).

**Question:** Did a second person approve what one person wrote, or does something else make up for it?

**Proposed: not effective.** One person did everything, and nobody independent approved a change or accepted this risk. Automated checks and public records lower the risk, but they don't replace a second person.

## Evidence against the control

- The same account wrote and merged all 57 changes. None has an approval by another person.
- The branch rule requires 0 approvals.
- The owner can change or remove the branch rule alone.
- The repository says that one person maintains it, but it holds no acceptance of this risk with an end date and an independent approval.
- The code review by another AI agent (Codex) started on 23 December. It read 15 of the 55 pull requests, and the final version of only 4. The other 40 have no code review in GitHub. Codex is not a person, and the author decides about its findings.

## Evidence for the control

- Automated checks ran on all 55 pull requests, and since 22 December nobody can merge without the two required ones.
- Since 23 December, Codex reviewed every pull request: 15 in a row, with 34 findings on 11 of them. A later commit followed each finding before the merge.
- Everything is public: each change, its checks and the activity log can be read by anyone, so hiding a change is hard.
- Pull request 24 says openly that a merge by the owner proves less than a second reviewer.
- `QA.md` states openly that there is no independent review of a change.

## Items to open

| Item | Look at | Proposed | Decision |
|---|---|---|---|
| [PR-22](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/22) | Did anyone but you approve it? | No. The same account wrote and merged it | agree |
| [PR-49](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/49) | Did anyone but you approve it? | No. The same account wrote and merged it | agree |
| [PR-15](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/15) | Did anyone but you approve it? | No. The same account wrote and merged it | agree |
| [PR-56](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/56) | Did anyone but you approve it? | No. The same account wrote and merged it | agree |
| [PR-7](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/7) | Did anyone but you approve it? | No. The same account wrote and merged it | agree |

## Findings

| ID | Finding | Action | Owner | Due | Retest |
|---|---|---|---|---|---|
| F-03 | No second person approves changes, and the risk has no written acceptance with an end date | Write down the acceptance with an end date, and have an outside person review a drawn sample of changes every quarter | Michael Huber | 2027-01-31 | 2027-03-31 |

## How it was tested

- Nobody can start, approve, carry out and hide an important change alone ([Success criteria](../../../isms-templates/segregation-of-duties-control.md#success-criteria))
- An accepted conflict has an independent approval, an end date and a control that makes up for it ([Test procedure, step 4](../../../isms-templates/segregation-of-duties-control.md#test-procedure))

1. Took the same complete list of changes as work paper A.8.32.
2. Compared the author, the person who merged, and every approval of each change.
3. Read how many approvals the branch rule requires, and who may bypass it.
4. Listed which commits Codex reviewed for each pull request, and compared them with the final commit.
5. Looked for a written acceptance of this conflict with an end date in the repository.

**Complete list:** 57 changes to main in the period: 55 merged pull requests and 2 direct pushes.

**Drawn for a person:** PR-22, PR-49, PR-15, PR-56, PR-7. Seed: `A.5.3 29c0c963dcb0d56694e061a17a12d9f646f18190`. First five entries that `draw_sample.py` draws from `changes.csv` with the key `change_id`.

| Evidence | SHA-256 | Source |
|---|---|---|
| [changes.csv](../evidence/changes.csv) | `0f0c0bb35b15d9d473f3542e8841940e9da8a760d89819ac8c881f4128a3e783` | `python3 audit/collect_changes.py michaelxhuber/grc-engineering-portfolio --from 2026-12-18T08:12:21Z --to 2026-12-24T17:33:12Z --out changes.csv` |
| [branch-rule.json](../evidence/branch-rule.json) | `1e29962a9e93395db9e6fa8b02a1a46cee54b5a2252bcbbd1907c789331180bd` | [Rule "Protect main"](https://github.com/michaelxhuber/grc-engineering-portfolio/rules/30204622), read through the GitHub API on 2026-12-24. The list of accounts that may bypass it is visible only to the owner |
| [code-reviews.csv](../evidence/code-reviews.csv) | `b18c4698a21c4b9ef2533eb4e227450d442d8ce87cb2623939de5d997c98b43e` | Comments and reviews by the account `chatgpt-codex-connector[bot]`, read through the GitHub API on 2026-12-25 and compared with the final commit of each pull request |

Prepared by Claude Opus 5.6 on 2026-12-24 with [these instructions](../instructions.md).
