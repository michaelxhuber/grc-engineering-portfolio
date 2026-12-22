# Clear Desk and Screen Compliance Check

- Type: control
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-AB106716

Prevent unauthorised viewing, copying, or removal of information left exposed on desks, screens, printers, whiteboards, and shared work areas, in offices and remote workplaces alike.

## Framework mapping

- ISO 27002: 7.7
- NIS2: Article 21(2)(i)
- SOC 2: C1.1

## Template

### Control Objective

Prevent unauthorised viewing, copying, or removal of information left exposed on desks, screens, printers, whiteboards, and shared work areas, in offices and remote workplaces alike.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | ISMS Manager (clear desk and clear screen checks, as given in [IT Security Policy](it-security-policy.md)); Facilities Manager (office areas and secure storage); Line Managers (working practices of their teams); IT Operations Manager (technical screen-lock settings) |
| Nature | Preventive (technical screen lock, secure print) and detective (workplace checks); hybrid |
| Trigger / frequency | Technical controls continuous; workplace checks at a documented frequency with an unannounced component; after-hours checks for sensitive areas |
| Coverage | Offices, shared and public-facing work areas, meeting rooms, print and mail points, and remote workplaces in scope of the [IT Security Policy](it-security-policy.md) |
| Required mechanism | Enforced automatic screen lock, secure print release or printer authentication, lockable storage, documented workplace checks with recorded findings |
| Key dependencies | [IT Security Policy](it-security-policy.md) clear desk and screen requirements, endpoint configuration management, [Awareness Management Policy](awareness-management-policy.md) training, physical access controls |

### Control Operation

1. Enforce automatic screen lock after a defined inactivity period and require reauthentication on resume; users shall additionally lock screens when leaving a device unattended.
2. Enforce secure print release or printer authentication so output is not released without the owner present; clear unclaimed output at a defined interval.
3. Provide lockable storage for sensitive paper and removable media at each workplace that handles them.
4. Conduct documented workplace checks (including an unannounced sample and sensitive areas after hours) covering desks, printers, whiteboards, meeting rooms, and visible screens.
5. Record findings attributably: location, finding type, information classification involved, and responsible team.
6. Treat exposed sensitive information as a security event where classification warrants it, per the [Incident Management Policy](incident-management-policy.md).
7. Feed recurring findings into targeted awareness actions and, where systemic, into facility or technical changes.

### Evidence

- Endpoint configuration export showing screen-lock policy enforcement and timeout values.
- Printer / print-release configuration and unclaimed-output handling records.
- Workplace check schedule, completed checklists, photographs where used, and findings log.
- Security events raised from checks and their outcomes.
- Awareness or corrective actions traced to recurring findings.

### Test Procedure

1. Inspect the enforced screen-lock configuration for a sample of endpoint groups and verify users cannot weaken it.
2. Attempt (authorised) retrieval of print output without authentication on sampled printers.
3. Review the workplace check log for completeness, frequency, and the unannounced component; accompany or re-perform a check for a sample area.
4. Trace a sample of findings to recorded ownership, remediation, and (where applicable) security-event handling.
5. Verify remote-work spot checks or attestation exist for the remote population.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Offices, shared and public-facing work areas, meeting rooms, print and mail points, and remote workplaces in scope of the [IT Security Policy](it-security-policy.md) |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Technical controls continuous; workplace checks at a documented frequency with an unannounced component; after-hours checks for sensitive areas) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Screen-lock enforcement is active on all sampled endpoint groups with no unauthorised weakening.
- No sampled printer releases output without authentication; unclaimed output is cleared per schedule.
- Checks ran at the documented frequency, including unannounced and after-hours samples, with attributable findings.
- Sampled findings were remediated or escalated within service levels; exposed sensitive information was handled as a security event.
- Recurring findings show a downward trend or a documented systemic action.

### Exceptions and Remediation

Work areas with a justified open-information mode (e.g., dedicated project rooms) require a documented exception naming the area, permitted classification ceiling, compensating physical access controls, owner, approval, and expiry. Leaving information classified above the approved ceiling unattended is never an acceptable exception. Findings shall be remediated within the service level for their classification; repeated findings against the same team or area shall escalate to the responsible Line Manager and the ISMS Manager.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
