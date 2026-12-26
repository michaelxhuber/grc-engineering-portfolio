<!-- Written by audit/work_papers.py. Change the JSON file instead. -->
# A.5.21 Managing information security in the ICT supply chain

**Result: not effective.** Signed by Michael Huber on 2026-12-25. The signer owns this control, so this is a self-assessment.

The gate decides about every change, and it runs three tools and all Python packages that could be swapped without being noticed. Fixed versions and the stored checksums of the other components don't make up for that.

**Question:** Is every outside component fixed to one version, and would a swapped file be noticed?

**Proposed: partly effective.** Every direct component has a fixed version, and most have a stored checksum. For three tools and all Python packages, a swapped file could go unnoticed.

## Evidence against the control

- OPA, Conftest and gitleaks were compared with a checksum from the same place as the file. Whoever can replace the file can replace the checksum too.
- The 12 Python entries name a version but no checksum. The packages behind them aren't fixed at all, so two runs can install different ones.
- There is no list of suppliers with a rating by risk, and no record of a check before first use.

## Evidence for the control

- All 12 uses of GitHub actions are fixed to a commit hash.
- Terraform, its providers, the npm packages and the four schemas have a checksum in the repository.
- The gate checks the licence of every package.
- No component without a fixed version was found.

## Items to open

| Item | Look at | Proposed | Decision |
|---|---|---|---|
| [conftest 0.69.0](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/.github/workflows/checks.yml#L101-L106) | Does the checksum come from the same address as the file? | Yes. So it protects only against a broken download | agree |
| [gitleaks 8.30.1](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/.github/workflows/checks.yml#L354-L359) | Does the checksum come from the same address as the file? | Yes. So it protects only against a broken download | agree |
| [opa 1.18.2](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/.github/workflows/checks.yml#L79-L84) | Does the checksum come from the same address as the file? | Yes. So it protects only against a broken download | agree |
| [action actions/checkout](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/.github/workflows/checks.yml#L339) | What fixes this component? | A commit hash | agree |
| [python ruff](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/tools/requirements-dev.txt#L6) | What fixes this component? | Only the version. There is no checksum | agree |
| [schema oscal_assessment-results](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/.github/workflows/checks.yml#L118-L122) | What fixes this component? | A checksum that is stored in the workflow | agree |
| [schema cyclonedx bom](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/.github/workflows/checks.yml#L132-L141) | What fixes this component? | A checksum that is stored in the workflow | agree |
| [action actions/setup-python](https://github.com/michaelxhuber/grc-engineering-portfolio/blob/29c0c963dcb0d56694e061a17a12d9f646f18190/.github/workflows/checks.yml#L184) | What fixes this component? | A commit hash | agree |

## Findings

| ID | Finding | Action | Owner | Due | Retest |
|---|---|---|---|---|---|
| F-07 | The checksums of three tools come from the same place as the tools | Store the checksums in the workflow, and let a test refuse downloaded ones | Michael Huber | 2027-01-31 | 2027-03-31 |
| F-08 | Python packages have no checksum, and the packages behind them aren't fixed | Use lock files with checksums for all Python packages | Michael Huber | 2027-02-28 | 2027-03-31 |
| F-09 | No list of suppliers with a rating by risk | Write a short list: supplier, what it could do to the repository, rating, date of the last look | Michael Huber | 2027-01-31 | 2027-03-31 |

## How it was tested

- Suppliers are known, rated by risk and checked before first use ([Success criteria](../../../isms-templates/supplier-security-control.md#success-criteria))
- Actions, tools and dependencies are fixed ([Repository layout](../../../AGENTS.md))

1. Listed every outside component from the workflow, requirements and lock files at the audited commit.
2. Sorted each one by what fixes it: a commit hash, a checksum stored in the repository, a checksum downloaded with the file, or only a version.
3. Asked for each kind: if somebody replaced the file at the source, would the build stop?
4. Looked for a list of suppliers with a rating.

**Complete list:** 40 entries for outside components, among them every action, package, provider, schema and downloaded tool.

**Drawn for a person:** action actions/checkout in .github/workflows/checks.yml:339, python ruff in tools/requirements-dev.txt:6, schema oscal_assessment-results in .github/workflows/checks.yml, schema cyclonedx bom in .github/workflows/checks.yml, action actions/setup-python in .github/workflows/checks.yml:184. Seed: `A.5.21 29c0c963dcb0d56694e061a17a12d9f646f18190`. First five entries that `draw_sample.py` draws from `components.csv` with the key `component_id`.

| Evidence | SHA-256 | Source |
|---|---|---|
| [components.csv](../evidence/components.csv) | `f8f6beee8137b52ed634aec9aa7615425b52d8e10c39d7eac3d4e5ee3e08a0cf` | Workflow files, requirements files and lock files at the audited commit |

Prepared by Claude Opus 5.6 on 2026-12-24 with [these instructions](../instructions.md).
