# Secure Coding Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-49EE9ABB

Ensure secure coding practices are consistently applied so that common, preventable vulnerability classes (injection, broken authentication/authorization, insecure deserialization, memory corruption, secrets in code, vulnerable dependencies) do not enter the organization software.

## Framework mapping

- ISO 27002: 8.28
- NIS2: Article 21(2)(e)
- SOC 2: CC8.1

## Template

### Control Objective

Ensure secure coding practices are consistently applied so that common, preventable vulnerability classes (injection, broken authentication/authorization, insecure deserialization, memory corruption, secrets in code, vulnerable dependencies) do not enter the organization software.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | System Owner of each application in development. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Developers; code reviewers; ISMS Manager (secure coding advice) |
| Nature | Preventive (standards, reviews, pipeline gates) and detective (SAST/SCA, secret scanning); automated where possible, hybrid |
| Trigger / frequency | Continuous in the development pipeline (per commit/PR/build); standards and tooling review at a defined frequency |
| Coverage | In-house source code, infrastructure-as-code, and the management of third-party/open-source components in in-scope repositories |
| Required mechanism | Documented secure coding standards, peer code review, automated SAST/SCA/secret scanning in CI, dependency management with known-vulnerability blocking, memory-safe languages for new components, developer training |
| Key dependencies | [Secure Development Policy](secure-development-policy.md), [Source Code Access Management](source-code-access-management.md), [Secure Development and Testing Control](secure-development-and-testing-control.md), [Application Security Control](application-security-control.md), CI/CD platform, [Cryptography Management and Key Control](cryptography-management-and-key-control.md) (no secrets in code) |

### Control Operation

1. Maintain secure coding standards covering the organization's languages/frameworks and common vulnerability classes; keep them current.
2. Require peer code review before merge to protected branches per [Source Code Access Management](source-code-access-management.md); reviewers check for security as well as correctness.
3. Run automated security testing in the pipeline: static analysis (SAST), software composition analysis (SCA) for dependencies, and secret scanning on commits.
4. Block or gate merges/builds on critical findings (high-severity SAST, known-vulnerable dependencies above threshold, detected secrets); require remediation or approved exception.
5. Manage third-party/open-source components: approved sources, inventory (SBOM where feasible), and timely updates for vulnerable components.
6. Train developers in secure coding on hire and periodically; tie recurring finding types back into training.
7. Track findings to remediation by severity-based service levels; analyze recurring patterns for systemic fixes.
8. Use a memory-safe language for each new component. A new component in a memory-unsafe language (for example C or C++) needs an approved exception under [Secure Development Policy](secure-development-policy.md). Each change to memory-unsafe code, in a new or an existing component, needs these compensating controls:
   - Compiler and linker hardening from a platform profile in the secure coding standard. For GCC or Clang on Linux, the profile includes a stack protector, `_FORTIFY_SOURCE`, position-independent executables and full RELRO. Where a platform or output type does not support a mechanism, the profile names the equivalent control, or the exception records the gap.
   - Verification of the hardening in the built binary, not only in the build configuration.
   - AddressSanitizer and UndefinedBehaviorSanitizer, or the platform equivalent, in CI test runs.
   - Continuous fuzzing of parsers and other code that handles untrusted input.
9. Keep a memory-safety roadmap for each owned component in a memory-unsafe language. Review its progress at each standards review. Treat a native binding or `unsafe` block in a memory-safe language as memory-unsafe code for code review and testing.

### Evidence

- Secure coding standards with review history.
- Code review records on protected branches.
- Pipeline SAST/SCA/secret-scan results and gate configuration.
- Dependency inventory/SBOM and vulnerable-component remediation.
- Developer secure-coding training records.
- Finding remediation tracking and trend analysis.
- Language inventory of new components, and the list of changes to memory-unsafe code in the period.
- Approved exceptions for new memory-unsafe components; hardening platform profiles; binary hardening-check results, sanitizer CI runs and fuzzing results for changed memory-unsafe code.
- Memory-safety roadmaps for owned memory-unsafe components, with review records.

### Test Procedure

1. Verify secure coding standards exist for the languages in use and are current.
2. Sample merges to protected branches and confirm peer review occurred with security consideration.
3. Inspect pipeline configuration: SAST/SCA/secret scanning present and gating on critical findings; attempt (authorised) to merge a test high-severity finding and verify the gate blocks it.
4. Review dependency management: vulnerable components identified and remediated within service levels.
5. Check developer training completion for the sample.
6. Trace open findings to remediation within service levels and review recurring patterns.
7. Sample new components from the period and confirm each uses a memory-safe language or has an approved exception. Sample changes to memory-unsafe code, in new and existing components. For each, check the built binary against the platform hardening profile, and confirm that sanitizer runs and fuzzing ran and their findings were tracked.
8. Confirm a current memory-safety roadmap exists for each owned memory-unsafe component, and that its progress was reviewed.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | In-house source code, infrastructure-as-code, and the management of third-party/open-source components in in-scope repositories |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous in the development pipeline (per commit/PR/build); standards and tooling review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Secure coding standards are current and cover the tech stack.
- Sampled merges had security-aware peer review; pipeline gates block critical findings.
- Detected secrets and known-vulnerable dependencies are remediated within service levels.
- Developers completed secure-coding training.
- Findings are remediated by severity-based service levels, with recurring patterns addressed systemically.
- New components use a memory-safe language, or have an approved exception.
- Each sampled change to memory-unsafe code has verified binary hardening, sanitizer runs and fuzzing, or a recorded gap under an exception.
- Owned memory-unsafe components have a reviewed roadmap.

### Exceptions and Remediation

Suppressing a SAST finding or accepting a vulnerable dependency requires a documented, time-limited exception with justification (false positive, compensating control), owner, and approval — committed secrets and unremediated critical injection flaws in production-bound code are never acceptable exceptions and trigger immediate remediation (and key rotation for exposed secrets per [Cryptography Management and Key Control](cryptography-management-and-key-control.md)). Recurring vulnerability classes shall drive targeted training and, where appropriate, framework-level or guardrail fixes rather than repeated point remediation.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
