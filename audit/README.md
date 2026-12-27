# Self-assessment of this repository

This folder holds a self-assessment of this repository against eight controls of ISO/IEC 27001 Annex A. Start with the [report](2026-12/report.md): one page with the conclusion, the results and the findings. It uses real data: the changes, checks and settings of the repository itself.

**It isn't an independent audit.** The owner of the repository signs the conclusions, so nobody independent has confirmed them. AI collects the evidence and proposes a result for each item. A person decides on every item in a work paper, gives a reason for a different decision, and signs. Until then, a work paper says "Not signed yet".

| Work paper | Question |
|---|---|
| [A.5.3](2026-12/work-papers/A.5.3.md) | Did a second person approve what one person wrote, or does something else make up for it? |
| [A.5.21](2026-12/work-papers/A.5.21.md) | Is every outside component fixed to one version, and would a swapped file be noticed? |
| [A.8.4](2026-12/work-papers/A.8.4.md) | Can only approved accounts change the code, and can nobody get around the rules? |
| [A.8.8](2026-12/work-papers/A.8.8.md) | Are known weaknesses in the used components found and fixed? |
| [A.8.25](2026-12/work-papers/A.8.25.md) | Are there fixed security steps for a change, and can nobody skip them? |
| [A.8.28](2026-12/work-papers/A.8.28.md) | Are typical security mistakes found before a merge, and are findings fixed? |
| [A.8.29](2026-12/work-papers/A.8.29.md) | Was every change tested before it reached main, and do the tests find mistakes? |
| [A.8.32](2026-12/work-papers/A.8.32.md) | Did every change to main go through a pull request with a description and passed checks, and was it authorised? |

## What changed since

The results describe the repository at commit [`29c0c96`](https://github.com/michaelxhuber/grc-engineering-portfolio/commit/29c0c963dcb0d56694e061a17a12d9f646f18190) and stay as they were signed. Five small labs were removed on 25 December, so some files in the evidence exist only in that commit. A fixed finding counts as closed only after its retest.

**Risk acceptance, 27 December.** No second person approves changes here. The owner [accepts this risk](risk-acceptance-f-03.md) until 31 March 2027. The outside review that finding F-03 also asks for stays open.

**Suppliers and access, 27 December.** There is now a [list of suppliers with ratings](suppliers.md) for finding F-09, and a first [access review](access-reviews.md) for finding F-10. Both name what wasn't checked.

**Correction, 26 December.** Work paper A.8.29 says that the planted faults were drawn from all 1,604 places in the tested tools. There are 1,817. The script left out 213, for example the second `and` in `a and b and c`. So the estimated share of unnoticed faults holds only for the 1,604 places. The result doesn't depend on that estimate: it rests on three serious faults that went unnoticed and on the missing list of threats.

## Method

The [audit plan](2026-12/plan.md) names the scope, the method, the meaning of each result, and the limits.

## Repeat a test

Python is enough. The list of changes comes from the public GitHub API, so you need no access to the repository.

```bash
python3 audit/collect_changes.py michaelxhuber/grc-engineering-portfolio --from 2026-12-18T08:12:21Z --to 2026-12-24T17:33:12Z --out changes.csv
diff changes.csv audit/2026-12/evidence/changes.csv
python3 engineering/grc-labs/manual-tests/draw_sample.py changes.csv --key change_id --seed "A.8.32 29c0c963dcb0d56694e061a17a12d9f646f18190"
```

GitHub allows only 60 requests an hour without a token, and the list needs about 170. Set `GITHUB_TOKEN` to a token without any rights to raise this limit.

The planted faults of A.8.29 can be repeated with [`plant_faults.py`](plant_faults.py). It needs about 15 minutes.

`python3 audit/work_papers.py audit/2026-12` checks the work papers and writes the pages, the report and `results.json`. It never sets a result.
