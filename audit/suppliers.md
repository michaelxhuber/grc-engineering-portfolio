# Suppliers of this repository

This list answers finding F-09 in work paper [A.5.21](2026-12/work-papers/A.5.21.md). It names who could harm this repository and how much. Michael Huber, the owner, agreed to the ratings. AI prepared the list.

**Last look at every supplier: 27 December 2026. Next look: by 27 March 2027**, or earlier if a supplier is added or has a security incident.

## Ratings

- **High:** can change the code, the history or the settings, or decides whether a change looks safe.
- **Medium:** runs its code in the checks, and nothing would notice a swapped file.
- **Low:** fixed by a stored checksum, or delivers only data.

## List

| Supplier | What it could do to the repository | What limits it today | Rating |
|---|---|---|---|
| GitHub: hosting, checks, its actions and Dependabot | Change or lose the content, or show a failed check as passed | Actions are fixed to a commit hash. A full clone keeps the history | High |
| Anthropic: Claude | Write a faulty or harmful change | Required checks, review by another AI agent, the owner merges | High |
| OpenAI: Codex | Write a faulty or harmful change, or miss a mistake in a review | Required checks, the owner merges | High |
| Other AI agents that can push code | Push a faulty or harmful change to a branch | The branch rule asks for a pull request and passed checks | High |
| Authors of the Python packages, and PyPI | Run harmful code in the checks and make them pass | Fixed versions for direct packages, but no checksums yet (F-08). The workflow token can only read | Medium |
| Open Policy Agent (OPA, Conftest), Gitleaks, HashiCorp (Terraform and its providers) | Make a check pass although something is wrong | Stored checksums | Low |
| Authors of the npm packages, and npm | The same, in one example | Lock file with checksums, no install scripts | Low |
| NIST (OSCAL schema) and CycloneDX (schemas) | Let a wrong file format pass | Stored checksums | Low |
| Sources of vulnerability data: PyPI, npm and OSV | Miss a known weakness, or report a wrong one | None | Low |

## Limits

- The ratings are a judgement by the owner, not a measurement.
- No supplier was asked for a certificate or a questionnaire, and there was no recorded check before first use.
- A stored checksum notices a swapped file. It doesn't notice a version that was harmful from the start.
- The branch rule doesn't ask for an approval. An account or agent with write access could merge a change whose checks pass.
- AWS isn't on the list, because no workflow here connects to it. Whoever deploys an example should rate it.
