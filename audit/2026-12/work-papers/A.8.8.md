<!-- Written by audit/work_papers.py. Change the JSON file instead. -->
# A.8.8 Management of technical vulnerabilities

**Result: not concluded.** Signed by Michael Huber on 2026-12-25. The signer owns this control, so this is a self-assessment.

The scan ran for only two of the six days, and no weakness came up in that time. That is too little evidence to judge this control. It will be tested again by 31 March 2027.

**Question:** Are known weaknesses in the used components found and fixed?

**Proposed: partly effective.** Packages are scanned and nothing known is open. But the control is only two days old, and the downloaded tools are not scanned.

## Evidence against the control

- Dependabot was added with the last change of the period. Its first run was after the period.
- The scan for known vulnerabilities in packages has been in the gate only since pull request 28 on 22 December.
- The weekly run without a change is set up since 22 December for Mondays. It hasn't happened yet, so a new weakness would show only at the next change.
- No scan covers the four downloaded tools (OPA, Conftest, gitleaks, Terraform). `QA.md` asks for a look every three months, but no record of one exists.
- The period had no weakness to fix, so nothing shows how fast a fix would come.

## Evidence for the control

- All 32 pull requests since number 28 passed the scan of Python and npm packages, including the packages behind them.
- OSV knows no vulnerability for the 16 components that it was asked about.
- Dependabot watches every folder with dependencies, and a test in the gate fails if one is missing.

## Items to open

| Item | Look at | Proposed | Decision |
|---|---|---|---|
| [action actions/checkout](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/.github/workflows/checks.yml#L302) | Which version is fixed in this line? | Version 7.0.1, as in the evidence | agree |
| [terraform registry.terraform.io/hashicorp/random](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/engineering/compliance-pipeline/monitoring/.terraform.lock.hcl#L30) | Which version is fixed in this line? | Version 3.9.0, as in the evidence | agree |
| [action actions/setup-node](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/.github/workflows/checks.yml#L307) | Which version is fixed in this line? | Version 7.2.0, as in the evidence | agree |
| [npm yaml](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/engineering/grc-labs/grc-policy-as-code/package-lock.json#L31) | Which version is fixed in this line? | Version 1.10.3, as in the evidence | agree |
| [schema oscal_assessment-results](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/.github/workflows/checks.yml#L120) | Which version is fixed in this line? | Version 1.2.2, as in the evidence | agree |
| [Dependabot alerts](https://github.com/michaelxhuber/grc-engineering-portfolio/security/dependabot) | Is the list of open alerts empty? Only you can see this page | Yes. There are 0 open alerts | agree |

## Findings

| ID | Finding | Action | Owner | Due | Retest |
|---|---|---|---|---|---|
| F-06 | The four downloaded tools are in no scan for known vulnerabilities | Ask OSV about them in the gate, and let the gate fail on a hit | Michael Huber | 2027-01-31 | 2027-03-31 |

## How it was tested

- Scans cover everything that is used, at a fixed interval ([Test procedure, step 1](../../../isms-templates/vulnerability-management-control.md#test-procedure))
- Weaknesses are fixed in time, and a second scan confirms it ([Test procedure, steps 3 and 5](../../../isms-templates/vulnerability-management-control.md#test-procedure))

1. Listed every outside component from the workflow, requirements and lock files at the audited commit.
2. Compared the list with the folders that Dependabot watches and with the packages that the QA gate scans.
3. Asked the OSV database about all 16 Python packages, npm packages and downloaded tools. This is a second source besides the repository's own scan.
4. Read the open and closed Dependabot alerts: the list was empty on 24 December.
5. Looked for runs of the weekly schedule.

**Complete list:** 40 entries for outside components, among them every action, package and downloaded tool.

**Drawn for a person:** action actions/checkout in .github/workflows/checks.yml:302, terraform registry.terraform.io/hashicorp/random in engineering/compliance-pipeline/monitoring/.terraform.lock.hcl, action actions/setup-node in .github/workflows/checks.yml:307, npm yaml in engineering/grc-labs/grc-policy-as-code/package-lock.json, schema oscal_assessment-results in .github/workflows/checks.yml. Seed: `A.8.8 29c0c963dcb0d56694e061a17a12d9f646f18190`. First five entries that `draw_sample.py` draws from `components.csv` with the key `component_id`.

| Evidence | SHA-256 | Source |
|---|---|---|
| [components.csv](../evidence/components.csv) | `f8f6beee8137b52ed634aec9aa7615425b52d8e10c39d7eac3d4e5ee3e08a0cf` | Workflow files, requirements files and lock files at the audited commit |
| [known-vulnerabilities.csv](../evidence/known-vulnerabilities.csv) | `af1af296bb77d743da78750ddacb4bc141330e956062fcbdb5bb450a99982ea2` | [OSV database](https://osv.dev), asked for each component and version on 2026-12-24 |

Prepared by Claude Opus 5.6 on 2026-12-24 with [these instructions](../instructions.md).
