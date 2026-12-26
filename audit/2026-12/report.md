<!-- Written by audit/work_papers.py. Change the JSON files instead. -->
# Self-assessment of eight ISO/IEC 27001 Annex A controls of this repository

Signed by Michael Huber on 2026-12-25.

Six of the eight controls are partly effective. One is not effective (A.5.21, supply chain), and one could not be concluded (A.8.8, technical vulnerabilities). No control is fully effective.

All 55 pull requests passed their automated checks before the merge, and since 22 December a branch rule stops direct changes. The main gaps are: no second person approves a change, some tools and packages could be swapped without being noticed, and the tests can miss serious mistakes.

The audit led to 13 findings. Each has an owner, a due date and a retest date.

This is a self-assessment by the owner over six days, prepared with AI. It does not confirm conformity with ISO/IEC 27001.

## Results

| Control | Result | Reason |
|---|---|---|
| [A.5.3](work-papers/A.5.3.md) Segregation of duties | partly effective | No second person approved a change. Since 23 December, code reviews by another AI agent partly make up for this: it reviewed all 15 pull requests since then and reported 34 findings. The 40 pull requests before that had no such review in GitHub. An independent person is still missing (F-03). |
| [A.5.21](work-papers/A.5.21.md) Managing information security in the ICT supply chain | not effective | The gate decides about every change, and it runs three tools and all Python packages that could be swapped without being noticed. Fixed versions and the stored checksums of the other components don't make up for that. |
| [A.8.4](work-papers/A.8.4.md) Access to source code | partly effective | Only the owner changed the code, but the rule came four days after the first release. |
| [A.8.8](work-papers/A.8.8.md) Management of technical vulnerabilities | not concluded | The scan ran for only two of the six days, and no weakness came up in that time. That is too little evidence to judge this control. It will be tested again by 31 March 2027. |
| [A.8.25](work-papers/A.8.25.md) Secure development life cycle | partly effective | The steps are defined and enforced since 22 December, but not for the first four days. A security step for the design is missing. |
| [A.8.28](work-papers/A.8.28.md) Secure coding | partly effective | Reported mistakes are fixed before the merge. But the search for security mistakes is new, no person other than the author reviews the code, and one silenced warning is not sufficiently supported by evidence. |
| [A.8.29](work-papers/A.8.29.md) Security testing in development and acceptance | partly effective | Every pull request was tested before the merge. But the test plan has no list of threats, and three planted faults show that a real security problem could stay hidden. |
| [A.8.32](work-papers/A.8.32.md) Change management | partly effective | Two changes bypassed the pull request process, but both were harmless. The root cause has been fixed: since 22 December, a branch rule stops direct pushes, without exceptions. The missing security impact and way back in the change records remain open (F-02). |

## Findings

| ID | Control | Finding | Action | Due | Retest |
|---|---|---|---|---|---|
| F-01 | A.8.32 | Two changes reached main without a pull request on 18 December | Done on 22 December: a branch rule without exceptions. Check in the next round that no direct push exists | 2026-12-22 | 2027-03-31 |
| F-02 | A.8.32 | Change records don't name the security impact and a way back | Ask for both in the pull request template | 2027-01-31 | 2027-03-31 |
| F-03 | A.5.3 | No second person approves changes, and the risk has no written acceptance with an end date | Write down the acceptance with an end date, and have an outside person review a drawn sample of changes every quarter | 2027-01-31 | 2027-03-31 |
| F-04 | A.8.25 | The process has no security step for the design of a new tool | Add a short threat question to the pull request template: what could go wrong or be misused? | 2027-01-31 | 2027-03-31 |
| F-05 | A.8.28 | No second person reviews code with an eye on security. Code reviews by another AI agent partly make up for this, but only since 23 December | Keep the review by another AI agent for every pull request, and review again after fixes. The outside person in F-03 checks a sample. Until then, name this limit in the README | 2027-01-31 | 2027-03-31 |
| F-06 | A.8.8 | The four downloaded tools are in no scan for known vulnerabilities | Ask OSV about them in the gate, and let the gate fail on a hit | 2027-01-31 | 2027-03-31 |
| F-07 | A.5.21 | The checksums of three tools come from the same place as the tools | Store the checksums in the workflow, and let a test refuse downloaded ones | 2027-01-31 | 2027-03-31 |
| F-08 | A.5.21 | Python packages have no checksum, and the packages behind them aren't fixed | Use lock files with checksums for all Python packages | 2027-02-28 | 2027-03-31 |
| F-09 | A.5.21 | No list of suppliers with a rating by risk | Write a short list: supplier, what it could do to the repository, rating, date of the last look | 2027-01-31 | 2027-03-31 |
| F-10 | A.8.4 | The rights of accounts, keys and apps have no record that others can check | Record a review every three months: date, numbers and changes, without names | 2027-01-31 | 2027-03-31 |
| F-11 | A.8.29 | 14 of 60 planted faults went unnoticed, three of them serious | Add a test for each missed fault that can change a result, and for the same kind of place. Then plant 60 new faults with a new seed | 2027-01-31 | 2027-03-31 |
| F-12 | A.8.28 | One silenced security warning is not sufficiently supported: no test shows that a harmful table name is handled safely | Accept only simple table names (letters, digits and underscores), refuse everything else, and add a test with a harmful name | 2027-01-31 | 2027-03-31 |
| F-13 | A.8.29 | The test plan has no list of threats, so a threat without a test stays hidden | Add a table to the test plan: each threat, the test for it, and the gaps | 2027-01-31 | 2027-03-31 |

## Scope

The repository, its GitHub settings and its automated checks. The owner chose the eight controls. The other 85 Annex A controls, the servers and laptops used, and the quality of the templates were not assessed. Data leakage prevention (A.8.12) was not tested, including the content of older commits.

Period: 2026-12-18T08:12:21Z to 2026-12-24T17:33:12Z. Commit: `29c0c963dcb0d56694e061a17a12d9f646f18190`. The [audit plan](plan.md) describes the method and the limits.
