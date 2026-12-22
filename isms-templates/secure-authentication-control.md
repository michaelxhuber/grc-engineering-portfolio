# Secure Authentication Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-F0C3ABEF

Ensure that authentication and account recovery provide assurance proportionate to access risk and resist credential theft, guessing, replay, phishing, and unauthorised reset.

## Framework mapping

- ISO 27002: 8.5
- NIS2: Article 21(2)(i), Article 21(2)(j)
- CIS Controls v8: 6
- PCI DSS: 8.3, 8.4, 8.5
- GDPR: Article 32
- SOC 2: CC6.1, CC6.6

## Template

### Control Objective

Ensure that authentication and account recovery provide assurance proportionate to access risk and resist credential theft, guessing, replay, phishing, and unauthorised reset.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (identity provider configuration, authenticator binding, and reset and recovery through the service desk); System Owners (application and service authentication) |
| Nature | Preventive and detective; automated or hybrid |
| Trigger / frequency | Authentication, enrolment, binding, reset, recovery, configuration change, and compromise; configuration review at a risk-based frequency |
| Coverage | Workforce, supplier, customer, privileged, remote, service, workload, and API authentication in the ISMS scope |
| Required mechanism | Risk-based assurance, approved authenticators, MFA where required, secure recovery, attack protection, session controls, logging, and revocation |
| Key dependencies | Identity proofing, IAM, secrets and key management, device security, logging, and incident response |

### Control Operation

1. Assign an authentication assurance requirement based on sensitivity, privilege, remote exposure, transaction impact, threat, and recovery risk.
2. Require MFA for privileged, remote administrative, sensitive, critical, and other risk-designated access.
3. Require phishing-resistant cryptographic authentication for privileged or high-risk access where technically feasible.
4. Enforce current approved password controls where passwords are used, including adequate length and compromised-password blocking without arbitrary composition or routine rotation.
5. Bind, replace, recover, and revoke authenticators only after proportionate identity verification and independent notification.
6. Protect credentials, keys, tokens, and authentication traffic using approved cryptographic and secrets-management controls.
7. Apply rate limiting or equivalent attack protection, secure error messages, session expiry, reauthentication, and step-up controls according to risk.
8. Log authentication, reset, binding, failure, lockout, bypass, and administrative events and monitor for abuse.

### Evidence

- [Authentication Information](authentication-information.md) inventory and approved assurance decisions.
- Identity-provider and application authentication configuration.
- MFA and phishing-resistant coverage reports.
- Password, recovery, session, rate-limit, and lockout configuration.
- Binding, reset, recovery, compromise, and revocation events.
- Authentication logs, alerts, incidents, exceptions, and remediation.

### Test Procedure

1. Select a risk-based sample of privileged, remote, sensitive, legacy, and ordinary systems.
2. Compare live authentication, recovery, and session configuration with the approved assurance requirement.
3. Verify MFA coverage and factor independence; test whether excluded paths, legacy protocols, or recovery flows bypass the requirement.
4. Inspect password controls, compromised-value blocking, throttling, error handling, session timeout, and reauthentication.
5. Sample enrolments, resets, authenticator replacements, compromise events, and revocations.
6. Review logs and alerts for brute-force, password-spraying, impossible or anomalous use, reset abuse, and authentication bypass.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Workforce, supplier, customer, privileged, remote, service, workload, and API authentication in the ISMS scope |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Authentication, enrolment, binding, reset, recovery, configuration change, and compromise; configuration review at a risk-based frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Each sampled system has a documented assurance requirement and matching configuration.
- Required populations cannot bypass MFA or stronger authentication through alternate protocols or recovery.
- Authentication information is not exposed in evidence, code, tickets, or unprotected storage.
- Reset and recovery are proportionate to account risk and generate attributable evidence and notification.
- Detected attacks and compromised authenticators are contained and remediated according to approved service levels.

### Exceptions and Remediation

Legacy systems require a documented exception, compensating controls, restricted exposure, enhanced monitoring, owner, approval, expiry, and migration target. Unsupported phishing-resistant authentication shall not be represented as implemented.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
