<!-- Written by audit/work_papers.py. Change the JSON file instead. -->
# A.8.32 Change management

**Result: partly effective.** Signed by Michael Huber on 2026-12-24. The signer owns this control, so this is a self-assessment.

Two changes bypassed the pull request process, but both were harmless. The root cause has been fixed: since 22 December, a branch rule stops direct pushes, without exceptions. The missing security impact and way back in the change records remain open (F-02).

**Question:** Did every change to main go through a pull request with a description and passed checks, and was it authorised?

**Proposed: partly effective.** Changes were recorded and tested, and since 22 December GitHub enforces this. But two changes went around the process, and the records lack the security impact and a way back.

## Evidence against the control

- Two changes on 18 December reached main without a pull request and without a check before: `e484ccc` (release text) and `f6495d3` (video in the README). By the template's own tolerance, two deviations are a failure.
- Until 22 December, 09:36 UTC, no rule stopped a direct push. 24 of the 55 merges are older than the rule.
- The pull request template doesn't ask for the security impact or a way back. None of the five drawn descriptions says how to undo the change.
- Nobody but the author authorised any change. Work paper A.5.3 covers this.

## Evidence for the control

- 55 of 57 changes came through a pull request.
- In all 55 merges, the last run of every check had passed and had finished before the merge. None was skipped.
- Since 22 December, the rule requires a pull request and two checks for everyone, with no exceptions. All 31 changes after it followed it.

## Items to open

| Item | Look at | Proposed | Decision |
|---|---|---|---|
| [PUSH-e484ccc](https://github.com/michaelxhuber/grc-engineering-portfolio/compare/59a1ec2...e484ccc) | Was this harmless? It changed the release date in the changelog | Exception: no pull request, no check before | agree: It was harmless because it only set the release date in the changelog on main. |
| [PUSH-f6495d3](https://github.com/michaelxhuber/grc-engineering-portfolio/compare/e484ccc...f6495d3) | Was this harmless? It added a video to the README | Exception: no pull request, no check before | agree: It was harmless because it only added the MP4 walkthrough video. |
| [PR-4](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/4) | Does it say what changed and how it was tested? | Yes. No way back named | agree |
| [PR-55](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/55) | Does it say what merging approves? | Yes. No way back named | agree |
| [PR-9](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/9) | Is this short record enough for a change to the changelog only? | Yes. No way back named | agree |
| [PR-24](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/24) | It says itself that a merge by the owner proves less. Is that honest enough? | Yes. No way back named | disagree: It is not enough. That is why a compensating control was implemented. |
| [PR-57](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/57) | Does it explain the effect on security? | Yes. No way back named | disagree: It only stated the reason but not how this affects security. “Until now, the collector wrote its register over the old one, so nobody could show later what it had found on a certain day.” |

## Findings

| ID | Finding | Action | Owner | Due | Retest |
|---|---|---|---|---|---|
| F-01 | Two changes reached main without a pull request on 18 December | Done on 22 December: a branch rule without exceptions. Check in the next round that no direct push exists | Michael Huber | 2026-12-22 | 2027-03-31 |
| F-02 | Change records don't name the security impact and a way back | Ask for both in the pull request template | Michael Huber | 2027-01-31 | 2027-03-31 |

## How it was tested

- Each change has a record with its security impact, authorisation, test and a way back ([Test procedure, step 1](../../../isms-templates/change-management-oversight.md#test-procedure))
- Tests finished before the change took effect ([Test procedure, step 3](../../../isms-templates/change-management-oversight.md#test-procedure))
- Two or more deviations are a failure of the control ([Test specification, tolerance](../../../isms-templates/change-management-oversight.md#test-specification))

1. Took every entry of GitHub's activity log for main in the period. Each entry starts at the commit where the one before ended, so none is missing.
2. Compared the log with the list of merged pull requests. Both name the same 55 merges.
3. Read the last run of every check on the final commit of each pull request, and compared its end with the time of the merge.
4. Read the branch rule and compared its start with the time of each change.
5. Looked in the descriptions of the five drawn pull requests for the change, the test, the security impact and a way back.

**Complete list:** 57 changes to main in the period: 55 merged pull requests and 2 direct pushes.

**Drawn for a person:** PR-4, PR-55, PR-9, PR-24, PR-57. Seed: `A.8.32 29c0c963dcb0d56694e061a17a12d9f646f18190`. First five entries that `draw_sample.py` draws from `changes.csv` with the key `change_id`.

| Evidence | SHA-256 | Source |
|---|---|---|
| [changes.csv](../evidence/changes.csv) | `0f0c0bb35b15d9d473f3542e8841940e9da8a760d89819ac8c881f4128a3e783` | `python3 audit/collect_changes.py michaelxhuber/grc-engineering-portfolio --from 2026-12-18T08:12:21Z --to 2026-12-24T17:33:12Z --out changes.csv` |
| [branch-rule.json](../evidence/branch-rule.json) | `1e29962a9e93395db9e6fa8b02a1a46cee54b5a2252bcbbd1907c789331180bd` | [Rule "Protect main"](https://github.com/michaelxhuber/grc-engineering-portfolio/rules/30204622), read through the GitHub API on 2026-12-24. The list of accounts that may bypass it is visible only to the owner |

Prepared by Claude Opus 5.6 on 2026-12-24 with [these instructions](../instructions.md).
