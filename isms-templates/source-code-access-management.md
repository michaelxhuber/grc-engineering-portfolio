# Source Code Access Management

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-5215B959

Protect source code, build definitions, libraries, signing assets, and repository administration from unauthorised viewing, modification, deletion, release, or control bypass.

## Framework mapping

- ISO 27002: 8.4
- NIS2: Article 21(2)(i)
- SOC 2: CC6.1, CC8.1

## Template

### Control Objective

Protect source code, build definitions, libraries, signing assets, and repository administration from unauthorised viewing, modification, deletion, release, or control bypass.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | System Owner of the source code repository platform. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (repository platform administration and access provisioning); Line Managers of development teams (approval of need); Change Manager (release and production-deployment authority under change management) |
| Nature | Preventive and detective; automated or hybrid |
| Trigger / frequency | Repository onboarding, access request, role change, branch or rule change, release, and periodic review |
| Coverage | Source repositories, build and deployment definitions, package registries, development tools, code-signing workflows, and repository administration |
| Required mechanism | Role-based repository access, protected branches, peer review, attributable changes, environment separation, logging, and recertification |
| Key dependencies | IAM, repository platform, CI/CD, secrets management, change management, and logging |

### Control Operation

1. Define repository roles for read, contribute, review, merge, administer, release, and security functions.
2. Grant access by repository, organization, project, branch, environment, and role according to approved need.
3. Protect critical branches with peer review, status checks, controlled merges, and restriction of direct or force pushes.
4. Separate development, review, release, repository administration, and production-deployment authority according to risk.
5. Require attributable identities and approved authentication; prohibit shared developer or administrator credentials.
6. Restrict access to code-signing keys, CI/CD secrets, deployment credentials, and package publication separately from source read or write access.
7. Log repository access changes, administrative actions, branch-rule changes, code changes, releases, and security overrides.
8. Review access and repository protections after role change, project end, supplier exit, incident, or material platform change.

### Evidence

- Repository, organization, project, team, and role inventory.
- Access requests, approvals, assignments, and review decisions.
- Branch protection, merge, review, and status-check configuration.
- Repository audit logs and administrative change events.
- CI/CD, package, release, signing, and production-deployment permission records.
- Exceptions, emergency changes, incidents, and remediation evidence.

### Test Procedure

1. Select repositories based on business criticality, sensitivity, internet exposure, and release impact.
2. Reconcile users, teams, deploy keys, applications, tokens, and administrators to approved assignments.
3. Verify branch protection, peer review, status checks, force-push restrictions, and administrative bypass controls.
4. Sample access grants, removals, rule changes, emergency merges, releases, and supplier access.
5. Test whether ordinary contributors can bypass review, alter protection rules, access signing assets, or deploy directly to production.
6. Review audit logs for unexplained administration, bulk download, token use, bypass, and dormant access.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Source repositories, build and deployment definitions, package registries, development tools, code-signing workflows, and repository administration |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Repository onboarding, access request, role change, branch or rule change, release, and periodic review) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Repository access matches approved role, project, environment, and duration.
- Critical branches cannot be changed or bypassed outside the approved workflow without attributable emergency handling.
- Source-code contribution does not automatically grant signing, release, repository administration, or production-deployment authority.
- Supplier, dormant, orphaned, and expired access is removed within approved service levels.
- Administrative and security-relevant repository actions are logged and reviewable.

### Exceptions and Remediation

Emergency or legacy repository workflows require documented risk, independent approval, enhanced logging, retrospective review, owner, expiry, and migration plan. Unattributable or shared privileged repository access is not acceptable.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
