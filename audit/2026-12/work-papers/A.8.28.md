<!-- Written by audit/work_papers.py. Change the JSON file instead. -->
# A.8.28 Secure coding

**Result: partly effective.** Signed by Michael Huber on 2026-12-25. The signer owns this control, so this is a self-assessment.

Reported mistakes are fixed before the merge. But the search for security mistakes is new, no person other than the author reviews the code, and one silenced warning is not sufficiently supported by evidence.

**Question:** Are typical security mistakes found before a merge, and are findings fixed?

**Proposed: partly effective.** Findings are fixed quickly and the search works. But the search covers only the last hours of the period. No second person reviewed the code, and the reviews by another AI agent make up for this only since 23 December.

## Evidence against the control

- No person other than the author reviewed any change. The template asks for a peer review. Code reviews by another AI agent (Codex) partly make up for this, as in work paper A.5.3.
- The search for security mistakes in Python has been part of the gate only since pull request 54 on 24 December, 10:44 UTC, less than seven hours before the end of the period.
- These reviews started on 23 December. Codex read 15 of the 55 pull requests, and the final version of only 4.
- The planted mistakes were tested in a copy, not with a real pull request on GitHub.
- The search for security mistakes covers Python only. Shell scripts get a general check.

## Evidence for the control

- Each of the 34 findings has at least one later commit before the merge. The five drawn ones are fixed, and four have a test for exactly this mistake.
- The search found all five planted mistakes and stopped with an error.
- All 15 silenced warnings name one rule and a reason.

## Items to open

| Item | Look at | Proposed | Decision |
|---|---|---|---|
| [C-5048081752](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/59#discussion_r5048081752) | Codex: a missing folder could pass, because the check removed the dot from its name. Does the fix keep the dot? | Yes. [The fix](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/59/commits/922b0af3fec1bb31f13665e4372dd09050c4c6cb) has a test for `/.github/actions/x` | agree |
| [C-5045020558](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/53#discussion_r5045020558) | Codex: records with a future date were deleted silently. Does this now count as an error? | Yes. [The fix](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/53/commits/1477716038573e9bbbeb81aff1a2ac0dfd181a88) has a test for values from the future | agree |
| [C-5045787123](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/57#discussion_r5045787123) | Codex: a list of evidence with a damaged last character still passed. Does it now fail? | Yes. [The fix](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/57/commits/e116d31195bc0f7ba2e7e27cd955c045be79683f) has a test for another last character | agree |
| [C-5045404500](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/56#discussion_r5045404500) | Codex: a long text could block the search for email addresses. Is it fast now? | Yes. [The fix](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/56/commits/6edd01989081eb75fab637e8e43fe9fa9d083b84) cut 16,000 letters from 3.08 to 0.0014 seconds | agree |
| [C-5048111524](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/59#discussion_r5048111524) | Codex: the check for dependency files didn't know `setup.cfg`. Does it know it now? | Yes. [The fix](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/59/commits/9c2f90bf439fd3aa59ea465b246e8182f1b14e40) has a test for `other/setup.cfg` | agree |
| [Silenced warnings](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/evidence-collector/restore_drill.py#L152) | The code counts the rows of a table in a restored backup. It puts the table's name into the query as text, and the search warns that a manipulated name could smuggle in a command. The warning is switched off here. Is that safe? | Yes. The line above puts the name in quotes, so the database reads all of it as a name and never as a command. The name also comes from the owner's own plan, and the database is opened read-only | disagree: Not accepted. The comment says that the name is quoted, but no test shows that a harmful name is handled safely. The exception is not sufficiently supported by evidence. |

## Findings

| ID | Finding | Action | Owner | Due | Retest |
|---|---|---|---|---|---|
| F-05 | No second person reviews code with an eye on security. Code reviews by another AI agent partly make up for this, but only since 23 December | Keep the review by another AI agent for every pull request, and review again after fixes. The outside person in F-03 checks a sample. Until then, name this limit in the README | Michael Huber | 2027-01-31 | 2027-03-31 |
| F-12 | One silenced security warning is not sufficiently supported: no test shows that a harmful table name is handled safely | Accept only simple table names (letters, digits and underscores), refuse everything else, and add a test with a harmful name | Michael Huber | 2027-01-31 | 2027-03-31 |

## How it was tested

- Secure coding rules exist and are current ([Test procedure, step 1](../../../isms-templates/secure-coding-control.md#test-procedure))
- Merges had a review by another person with an eye on security, and the pipeline stops serious findings ([Test procedure, steps 2 and 3](../../../isms-templates/secure-coding-control.md#test-procedure))
- A silenced warning names the rule and a reason ([Review rules](../../../AGENTS.md#code-review-rules))

1. Collected every review comment of the 55 merged pull requests: 34 findings on 11 pull requests, all by an automatic reviewer (Codex).
2. Compared the time of each finding with the later commits of the same pull request before the merge.
3. Checked the five drawn findings against the code and the tests at the audited commit.
4. Read all 15 silenced security warnings and their reasons.
5. Planted five typical mistakes in a copy of the audited commit: a command through a shell, `eval`, a password in the code, `pickle` and MD5. Then ran the search that the QA gate uses.

**Complete list:** 34 review findings on pull requests, and all 15 silenced security warnings.

**Drawn for a person:** C-5048081752, C-5045020558, C-5045787123, C-5045404500, C-5048111524. Seed: `A.8.28 29c0c963dcb0d56694e061a17a12d9f646f18190`. First five entries that `draw_sample.py` draws from `review-findings.csv` with the key `finding_id`.

| Evidence | SHA-256 | Source |
|---|---|---|
| [review-findings.csv](../evidence/review-findings.csv) | `bfe14c77cefbfeba1c8943418c729aa7077dcb1d0a889c6046cef99f643b64d2` | Review comments of the pull requests, read through the GitHub API on 2026-12-24 |
| [silenced-warnings.csv](../evidence/silenced-warnings.csv) | `9a9c1a7220411d020abdbce2a7b9a607e469d880b5fdbed45b6a7cbab534ee0b` | `git grep -nE "noqa: .*S[0-9]" 29c0c96 -- "*.py"`, without one invented example inside a test |
| [changes.csv](../evidence/changes.csv) | `0f0c0bb35b15d9d473f3542e8841940e9da8a760d89819ac8c881f4128a3e783` | `audit/collect_changes.py`, see work paper A.8.32 |

Prepared by Claude Opus 5.6 on 2026-12-24 with [these instructions](../instructions.md).
