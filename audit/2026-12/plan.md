# Audit plan

Michael Huber approved this plan on 24 December 2026, before judging any work paper.

This audit tests eight ISO/IEC 27001 Annex A controls on this repository, from its first release on 18 December to 24 December 2026. AI collects the evidence and proposes a result. Michael judges and signs every conclusion. It is a self-assessment, because Michael also owns and runs the repository.

## Scope

| Item | Decision | Reason |
|---|---|---|
| Subject | The repository, its GitHub settings and its automated checks | Real system, and most evidence is public |
| Period | 18 December 2026, 08:12 UTC (v1.0.0) to 24 December 2026, 17:33 UTC | Everything since the first release, with no gap |
| Fixed version | Commit [29c0c96](https://github.com/michaelxhuber/grc-engineering-portfolio/commit/29c0c963dcb0d56694e061a17a12d9f646f18190) | Later fixes count only in a retest |
| Controls | A.5.3, A.5.21, A.8.4, A.8.8, A.8.25, A.8.28, A.8.29 and A.8.32, chosen by the owner | They cover how a change is made, checked and approved |
| Not covered | The other 85 Annex A controls, the servers and laptops used, and whether the templates are good | They were not assessed |

## Method

1. **Test the whole list, not a sample.** A script checks each fact for every item. Planted faults are the exception: the script draws 60 of the possible ones.
2. **Draw a sample for the human check.** Michael opens the first five drawn items and every exception.
3. **Fix the draw in advance.** It depends only on the control number and the fixed commit.
4. **Keep the evidence.** Each export has a checksum and names its source.
5. **Look for evidence against the control first.** The work paper lists it first.

## Results

| Result | Meaning |
|---|---|
| Effective | The control reached its goal for the whole list |
| Partly effective | It worked for part of the list or part of the period |
| Not effective | The goal was not reached, even if other checks reduce the risk |
| Not concluded | The evidence is missing or can't be reached |

Every exception becomes a finding with an owner, a due date and a retest date. A fix made after 24 December never changes the first result. A script never sets a result.

## Limits

- **No independence.** Michael owns, builds and assesses the repository. AI wrote much of the code and also prepared the evidence. An outside auditor repeats one work paper later.
- **Ratings that only AI made.** In A.8.29, 11 of the 14 missed planted faults need knowledge of the code. Michael didn't judge them, which differs from step 2 of the method. This note was added on 25 December.
- **Short period.** Six days show how the controls are designed and that they ran. They don't show that they work over a year.
- **Late branch rule.** The rule that protects main exists since 22 December, 09:36 UTC. It covers 31 of the 55 merged pull requests.
- **Evidence behind a login.** The list of people with access and the security alerts are visible only to the owner.
- **Data leakage prevention.** Data leakage prevention (A.8.12) was not tested, including the content of older commits.
