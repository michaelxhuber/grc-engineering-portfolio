# Secure Area Access and Activity Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-295EAB27

Ensure that work within secure areas is controlled — access limited to those who need it, activity supervised, recording devices restricted, and the very existence of and work within secure areas known only on a need-to-know basis.

## Framework mapping

- ISO 27002: 7.6
- SOC 2: CC6.4

## Template

### Control Objective

Ensure that work within secure areas is controlled — access limited to those who need it, activity supervised, recording devices restricted, and the very existence of and work within secure areas known only on a need-to-know basis.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | Facilities Manager. The Facilities Manager approves secure-area access, with System Owners and the ISMS Manager consulted, as given in [Working in Secure Areas Procedure](working-in-secure-areas-procedure.md). The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | Facilities Manager (secure-area access approval, access control, and monitoring); System Owners (consulted on access to areas that hold their systems); personnel working in the areas |
| Nature | Preventive (access limitation, device restriction) and detective (supervision, log/footage review); hybrid |
| Trigger / frequency | Continuous while areas are in use; access-and-activity review on a defined cycle; per-entry supervision rules |
| Coverage | Designated secure areas (server rooms, data centers, sensitive labs, restricted offices) within in-scope facilities |
| Required mechanism | Need-based access lists, supervision rules for lone/visitor/third-party work, recording-device restriction with authorization, posted emergency procedures, need-to-know discretion about secure areas |
| Key dependencies | [Physical Entry Security Control](physical-entry-security-control.md) (entry mechanism), [Physical Security Monitoring Control](physical-security-monitoring-control.md) (surveillance), [Physical Security Policy](physical-security-policy.md), [Clear Desk and Screen Compliance Check](clear-desk-and-screen-compliance-check.md) |

### Control Operation

1. Restrict secure-area access to personnel with a defined need; keep access lists current and minimal.
2. Apply supervision rules: avoid unsupervised lone working where risk requires; escort visitors and third parties; record who worked in the area and when.
3. Restrict recording and personal endpoint devices (cameras, phones, removable media) in secure areas; permit only with explicit authorization recorded.
4. Post emergency procedures visibly and keep them current; ensure safety provisions do not defeat security (and vice versa).
5. Keep knowledge of the existence of and activities within secure areas on a need-to-know basis; avoid signage or directories that advertise sensitive areas.
6. Review access lists and activity (logs, footage) on a defined cycle for unauthorized or unsupervised activity and device-policy breaches.
7. Investigate anomalies; remove unnecessary access; escalate confirmed violations.

### Evidence

- Current secure-area access lists with need justification.
- Activity records: entries, escorted visits, third-party work logs.
- Recording-device authorizations.
- Posted emergency procedures (and review dates).
- Access/activity review records and anomaly investigations.

### Test Procedure

1. Obtain access lists for a sample of secure areas and verify each holder's need; confirm leavers/role-changers removed.
2. Compare entry/activity logs with surveillance for the period; look for unsupervised lone working or unauthorized presence.
3. Verify recording-device restrictions and that any exceptions were authorized and recorded.
4. Inspect that emergency procedures are posted and current in sampled areas.
5. Assess whether secure-area existence/activity is appropriately need-to-know (no advertising signage/directories).
6. Trace sampled anomalies to investigation and access removal.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Designated secure areas (server rooms, data centers, sensitive labs, restricted offices) within in-scope facilities |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Continuous while areas are in use; access-and-activity review on a defined cycle; per-entry supervision rules) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Sampled secure-area access is need-based and current; departed/changed personnel removed.
- No unauthorized or improperly unsupervised activity in the sampled period.
- Recording/endpoint device use complies with policy; exceptions authorized and recorded.
- Emergency procedures are posted and current.
- Secure-area information is confined to need-to-know.

### Exceptions and Remediation

Authorized recording in a secure area (maintenance documentation, incident evidence) requires recorded approval, defined scope, and handling of the resulting media per its classification. Unsupervised third-party work in a sensitive area, or unauthorized recording devices, are never acceptable standing states. A confirmed violation shall be handled as a security incident including assessment of what was observed or removed; recurring access-list bloat shall trigger tightening of the need-based review.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
