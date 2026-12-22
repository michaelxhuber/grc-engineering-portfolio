# Engagement with Special Interest Groups

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-04197EE7

Ensure the organization maintains membership in and benefit from relevant security special-interest groups, professional forums, and threat-sharing communities — so the organization receives early warning, good practice, and specialist input it could not generate alone.

## Framework mapping

- ISO 27002: 5.6
- SOC 2: CC2.3, CC3.2

## Template

### Control Objective

Ensure the organization maintains membership in and benefit from relevant security special-interest groups, professional forums, and threat-sharing communities — so the organization receives early warning, good practice, and specialist input it could not generate alone.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | ISMS Manager. The Chief Information Security Officer (CISO) approves new memberships and each disclosure that the organization makes |
| Operator | The representative assigned to each group in the membership list; SOC Lead and ISMS Manager for routing of threat and vulnerability intake |
| Nature | Preventive (early warning, good practice intake) and detective (effectiveness review); manual |
| Trigger / frequency | Ongoing participation; intake disseminated as received; membership/value review at a defined frequency |
| Coverage | Relevant security interest groups, ISACs/threat-sharing communities, professional associations, and vendor/sector forums pertinent to the organization |
| Required mechanism | Curated membership list with assigned representatives, intake of advisories and good practice, internal dissemination and action, value review |
| Key dependencies | [Threat Intelligence Management](threat-intelligence-management.md) (advisory intake feeds threat handling), [Information Security Policy](information-security-policy.md), [Awareness Management Policy](awareness-management-policy.md) (dissemination), [Hardening Policy](hardening-policy.md) (vulnerability advisories) |

### Control Operation

1. Maintain a list of relevant special-interest groups, forums, and threat-sharing communities with an assigned the organization representative for each.
2. Participate actively: attend, contribute where appropriate, and receive advisories, bulletins, and good practice.
3. Route security-relevant intake (vulnerability advisories, threat information, emerging practice) into the appropriate internal process — [Threat Intelligence Management](threat-intelligence-management.md), vulnerability handling, or awareness.
4. Disseminate relevant information internally to the teams that can act on it; record significant actions taken as a result.
5. Protect the confidentiality of information shared under group rules (e.g., TLP markings). The CISO approves each disclosure that the organization makes before it is shared, per [Incident Management Policy](incident-management-policy.md).
6. Review membership value and coverage at a defined frequency; join, maintain, or leave groups based on relevance and benefit. The CISO approves each new membership before the organization joins.

### Evidence

- Membership list with assigned representatives and group purpose.
- Records of participation (attendance, contributions) and intake received.
- Internal dissemination records and actions taken from group intake.
- Handling of confidentiality markings on shared information.
- Membership value review records.

### Test Procedure

1. Verify the membership list is current and relevant to the organization's risk profile, with assigned representatives.
2. Sample intake (advisories, bulletins) and trace routing into threat/vulnerability/awareness processes.
3. Verify significant intake was disseminated internally and, where warranted, acted upon.
4. Confirm confidentiality markings on shared information were respected and each disclosure that the organization makes had CISO approval before release.
5. Review the latest membership value review and any join/leave decisions.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Relevant security interest groups, ISACs/threat-sharing communities, professional associations, and vendor/sector forums pertinent to the organization |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Ongoing participation; intake disseminated as received; membership/value review at a defined frequency) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Membership is relevant and current, with assigned representatives.
- Security-relevant intake is routed into the appropriate internal processes.
- Significant information is disseminated and acted upon, with records.
- Information-sharing confidentiality rules are observed.
- Membership value is reviewed on cycle.

### Exceptions and Remediation

A lapse in participation (representative departure, competing priorities) requires reassignment within a defined period so coverage is not silently lost. Acting on unverified group intelligence without validation, or breaching information-sharing confidentiality rules, are not acceptable. Where a group provides no demonstrable value over a review cycle, exit it and reallocate effort; where a coverage gap is identified (a relevant community the organization does not participate in), evaluate joining.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
