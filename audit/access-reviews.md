# Access reviews

This record answers finding F-10 in work paper [A.8.4](2026-12/work-papers/A.8.4.md). Every three months the owner looks at who and what can change this repository. The record holds dates, numbers and changes, without names.

**Next review: by 27 March 2027.** An earlier one follows after an incident, or when a person, app, key or token is added.

## 27 December 2026

Reviewer: Michael Huber, the owner. No other person confirmed the review.

| What | Number | Source | Decision |
|---|---|---|---|
| People with access | 1, the owner | Owner's answer | Keep |
| Open invitations | 0 | Owner's answer | None needed |
| Deploy keys | 0 | Owner's answer | None needed |
| Apps installed on the owner's account | 6 | Screenshot of the settings page | Keep all. The owner needs each one |
| Personal access tokens known to have write access | 2 | Owner's list of tokens from December | Keep both. The owner needs them |
| Accounts or apps that may bypass the branch rule | 0 | GitHub API | None needed |

**Branch rule for `main`:** active. It blocks deletion and force pushes, and asks for a pull request, two passed checks and an up-to-date branch.

**Changes made:** none.

**Not checked:**

- which of the six apps can reach this repository, and with which rights
- the current rights of the tokens on GitHub, and other sign-ins of the owner's devices
- webhooks and stored secrets

The next review should cover these points.
