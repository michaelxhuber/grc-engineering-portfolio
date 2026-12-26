<!-- Written by audit/work_papers.py. Change the JSON file instead. -->
# A.8.4 Access to source code

**Result: partly effective.** Signed by Michael Huber on 2026-12-25. The signer owns this control, so this is a self-assessment.

Only the owner changed the code, but the rule came four days after the first release.

**Question:** Can only approved accounts change the code, and can nobody get around the rules?

**Proposed: partly effective.** Only the owner changed the code, but the rule came four days after the first release. This holds only if the pages below show no surprise.

## Evidence against the control

- Main was without a rule until 22 December, 09:36 UTC. Before that, a force push was possible.
- The owner can switch the rule off alone. GitHub logs this, but only the owner can read that log.
- AI couldn't see who has access. This part rests only on what the owner sees and states.

## Evidence for the control

- One account, the owner's, made all 57 changes.
- No force push to main happened in the period.
- Since 22 December, the rule refuses direct pushes, force pushes and deletion for everyone.

## Items to open

| Item | Look at | Proposed | Decision |
|---|---|---|---|
| [People](https://github.com/michaelxhuber/grc-engineering-portfolio/settings/access) | Who is listed, and is anyone invited? | Only you are listed, and nobody is invited. AI can't see this page | agree |
| [Deploy keys](https://github.com/michaelxhuber/grc-engineering-portfolio/settings/keys) | Is there a key? | There is no key. AI can't see this page | agree |
| [Apps](https://github.com/settings/installations) | Which apps have access to this repository? | You know every app with access and still need it. AI can't see this page | agree |
| [Branch rule](https://github.com/michaelxhuber/grc-engineering-portfolio/rules/30204622) | Is the list of exceptions empty? | The list is empty | agree |

## Findings

| ID | Finding | Action | Owner | Due | Retest |
|---|---|---|---|---|---|
| F-10 | The rights of accounts, keys and apps have no record that others can check | Record a review every three months: date, numbers and changes, without names | Michael Huber | 2027-01-31 | 2027-03-31 |

## How it was tested

- Users, keys, apps and admins match an approved list ([Test procedure, step 2](../../../isms-templates/source-code-access-management.md#test-procedure))
- The branch rule can't be bypassed without a trace ([Test procedure, steps 3 and 5](../../../isms-templates/source-code-access-management.md#test-procedure))

1. Read who made each of the 57 changes in GitHub's activity log.
2. Read the branch rule, its exceptions and its start.
3. Tried to read the lists of accounts, keys, invitations and apps. They are visible only to the owner, so the owner opens them.

**Complete list:** 57 changes to main in the period, and all accounts, keys, invitations and apps with access.

**Drawn for a person:** PR-1. Seed: `A.8.4 29c0c963dcb0d56694e061a17a12d9f646f18190`. Not drawn. Every page with access rights is opened, because there are only a few.

| Evidence | SHA-256 | Source |
|---|---|---|
| [changes.csv](../evidence/changes.csv) | `0f0c0bb35b15d9d473f3542e8841940e9da8a760d89819ac8c881f4128a3e783` | `audit/collect_changes.py`, see work paper A.8.32 |
| [branch-rule.json](../evidence/branch-rule.json) | `1e29962a9e93395db9e6fa8b02a1a46cee54b5a2252bcbbd1907c789331180bd` | [Rule "Protect main"](https://github.com/michaelxhuber/grc-engineering-portfolio/rules/30204622), read through the GitHub API on 2026-12-24 |

Prepared by Claude Opus 5.6 on 2026-12-24 with [these instructions](../instructions.md).
