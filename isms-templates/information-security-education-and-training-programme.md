# Information Security Education and Training Programme

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-872B116E

This record holds the role-based education and training programme of the organization.

## Framework mapping

- ISO 27002: 6.3
- ISO 27001: 7.2
- CIS Controls v8: 14.1, 14.9
- NIST CSF: PR.AT-01, PR.AT-02
- NIS2: Article 20(2)
- PCI DSS: 12.6
- SOC 2: CC1.4, CC2.2

## Template

### Purpose

This record holds the role-based education and training programme of the organization. It sets the training that gives each role the competence in its profile in [Evidence of Competence](evidence-of-competence.md). It adds role-based depth to the [Information Security Awareness Programme](information-security-awareness-programme.md). This record supports ISO/IEC 27001:2022 clause 7.2 and ISO/IEC 27002:2022 6.3.

### Scope

All roles and function groups of the organization with information security responsibilities. [Evidence of Competence](evidence-of-competence.md) defines the competence profile of each role in its table. This programme does not set a different profile for those roles. For a role or function group that the table does not list, the row in this programme is the supplementary competence profile, as [Evidence of Competence](evidence-of-competence.md) allows. Examples are the Data Protection Officer (DPO), cloud architects, and OT engineers. The competence profiles for business continuity roles come from [Competence Management](competence-management.md).

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) and the Data Protection Officer (DPO) are the canonical role abbreviations in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| ISMS Manager | Record Owner. Maintains the programme, plans the training from the gap analysis, and records completion in the participation records. |
| Line Manager | Assigns each person to a role or function group and releases time for training. |
| HR Manager | Supplies the joiner, mover, and leaver events that start role training. |
| CISO | Approves this programme and its budget request. |

### Role-Based Training Programme

Function groups are not role titles. Line Managers assign each person to a function group.

| Role or Function Group | Training that delivers the competence profile (source: [Evidence of Competence](evidence-of-competence.md), or this programme for a supplementary profile) | Frequency | Provider | Duration | Certification | Mandatory |
|---|---|---|---|---|---|---|
| CISO | ISO/IEC 27001 Lead Implementer or Lead Auditor; ISO/IEC 27005 risk management; GDPR and NIS2 obligations; threat landscape update | Every 12 months (updates); per certification cycle (renewal) | External accredited providers | 40 CPE hours each year | ISO/IEC 27001 Lead Implementer or Lead Auditor. CISSP or CISM is recommended, not required. | Y |
| ISMS Manager | ISO/IEC 27001 Foundation and Implementer; document control; audit support | Every 12 months | External and internal | 24 hours each year | ISO/IEC 27001 Implementer | Y |
| Internal ISMS Auditor | ISO/IEC 27001 audit knowledge; ISO 19011 audit method | Every 12 months | External | 16 hours each year | ISO/IEC 27001 auditor course | Y |
| Top Management | Cybersecurity risk management (NIS2 Article 20(2)); ISMS responsibilities; risk acceptance; escalation duties | Every 12 months | CISO and external | 8 hours each year | None | Y |
| Incident Manager, SOC Lead, and SOC analysts | Incident handling; evidence handling; notification deadlines; SIEM operation; vulnerability management | Every 12 months | External, for example SANS | 24 hours each year | Recommended, for example GCIH or CompTIA Security+ | Y |
| System, network, and cloud administrators (function group, with the IT Manager and IT Operations Manager) | Secure configuration; hardening; patch management; network segmentation; cloud security operations | Every 12 months | Vendor, cloud provider, and external training | 40 hours each year | Vendor or cloud security certification recommended | Y |
| Cloud architects (function group; supplementary profile) | Cloud security architecture; identity and access in the cloud; secure landing zones; cloud logging and monitoring | Every 12 months | Cloud provider training; external | 40 hours each year | Cloud security certification, for example AWS Security Specialty or Azure Security Engineer | Y |
| OT engineers (function group; supplementary profile) | ICS and SCADA security; IEC 62443; OT incident response | Every 12 months | OT manufacturer; external | 24 hours each year | IEC 62443 certificate recommended | Y |
| Developers (function group) | OWASP Top 10; secure coding; SAST and DAST tools; CI/CD security | Every 6 months | Internal and external | 20 hours each year | Optional | Y |
| DPO (supplementary profile) | Data protection law; data protection impact assessment; technical and organisational measures | Every 12 months | External | 24 hours each year | Recommended | Y |
| HR Manager and HR personnel | Security in onboarding, role change, and offboarding; lawful background checks; NDA processes | Every 12 months | DPO and internal | 8 hours each year | None | Y |
| Personnel who assess suppliers (function group) | Supplier security assessment; security and GDPR contract clauses; ICT supply chain security | Every 12 months | ISMS Manager and Legal Counsel | 8 hours each year | None | Y |
| Business continuity roles | Per the profiles of the Business Continuity Manager in [Competence Management](competence-management.md) | Every 12 months | Business Continuity Manager | Per profile | Per profile | Y |
| All personnel (baseline) | [Information Security Awareness Programme](information-security-awareness-programme.md) | Every 12 months | Internal (LMS) | 4 to 8 hours each year | LMS completion record | Y |

### Gap Analysis and Planning

- The ISMS Manager does the competence gap analysis as given in [Evidence of Competence](evidence-of-competence.md): each year, when a person starts or changes a role, and after an audit, incident, or exercise shows a gap.
- Plan a training action for each gap with an Action Owner and a target date. Evaluate the effectiveness of the action as given in [Evidence of Competence](evidence-of-competence.md).
- Present the gap analysis results as an input to the management review in the ISMS Steering Committee.
- New regulatory or standards requirements start a review of the training content.
- Request the budget for external training and certifications each year as part of the ISMS budget.
- Record each completion in [Information Security Awareness, Training and Education Participation Records](information-security-awareness-training-and-education-participation-records.md).

### Review

Review this programme at least every 12 months, and when roles or regulatory requirements change. The CISO approves each new version.

### Retention and Protection

Retain each approved version of this programme and its revision history as audit evidence, according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). This programme is a separate record class from person evidence. Person evidence follows [Evidence of Competence](evidence-of-competence.md) and [Information Security Awareness, Training and Education Participation Records](information-security-awareness-training-and-education-participation-records.md).

### Exceptions

A person who works in a role before meeting its profile needs an exception as given in [Evidence of Competence](evidence-of-competence.md). Record other deviations with an owner and a target date, and escalate material deviations to the CISO.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
