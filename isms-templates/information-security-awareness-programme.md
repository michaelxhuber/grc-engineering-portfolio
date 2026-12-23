# Information Security Awareness Programme

- Type: record
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-0907B498

This record holds the annual information security awareness programme of the organization.

## Framework mapping

- ISO 27002: 6.3
- CIS Controls v8: 14.1, 14.2
- NIST CSF: PR.AT-01
- SOC 2: CC1.4, CC2.2

## Template

### Purpose

This record holds the annual information security awareness programme of the organization. It plans the modules, audiences, delivery, and measures that make each person aware of the topics in the [Awareness Management Policy](awareness-management-policy.md). [Information Security Training Control](information-security-training-control.md) sets the deadlines and thresholds. This record supports ISO/IEC 27001:2022 clause 7.3 and ISO/IEC 27002:2022 6.3.

### Scope

All persons who do work under the control of the organization: full-time and part-time employees, temporary staff, and contractors. It also covers supplier personnel with access to the systems or information of the organization, as their agreements require.

New personnel complete the mandatory modules by the deadline in [Information Security Training Control](information-security-training-control.md), and before they get privileged access.

### Ownership and Responsibilities

The Chief Information Security Officer (CISO) and the Data Protection Officer (DPO) are the canonical role abbreviations in this record. ISMS Roles and Terminology defines the roles.

| Role | Responsibility |
|---|---|
| ISMS Manager | Record Owner. Plans, runs, and maintains the programme and the campaigns. Reviews the content at least every 12 months. |
| Content contributors | Supply the content of their modules: DPO, IT Manager, Incident Manager, and Business Continuity Manager. |
| HR Manager | Supplies the joiner, mover, and leaver events that assign the modules. |
| Line Manager | Makes sure that their personnel complete the modules on time. |
| CISO | Approves this programme and makes sure that it has the necessary resources. |

### Annual Module Plan

Every mandatory module uses the same completion threshold: at least 95% complete within 30 days of assignment, and 100% before privileged access, as given in [Information Security Training Control](information-security-training-control.md). The phishing measure has one threshold: a click rate of at most 5%.

| Module | Target Audience | Delivery Method | Frequency | Content Contributor | Measure and Threshold |
|---|---|---|---|---|---|
| Information Security Fundamentals and ISMS Overview: the [Information Security Policy](information-security-policy.md), the topic-specific policies of the role, the contribution of each person to the ISMS, and the consequences of not conforming | All personnel | E-learning (LMS), mandatory | On hire and every 12 months | ISMS Manager | Completion threshold above; average assessment score at least 80% |
| Phishing Recognition and Email Security | All personnel | E-learning and monthly phishing simulation | Every 12 months (theory); monthly (simulation) | ISMS Manager | Completion threshold above; click rate at most 5% |
| Passwords and MFA | All personnel | Interactive e-learning | Every 12 months | IT Manager | Completion threshold above |
| Data Handling and Privacy Basics | All personnel with access to personal data | E-learning and workshop | Every 12 months | DPO | Completion threshold above |
| Social Engineering and Physical Security | All personnel | Interactive e-learning and poster campaign | Every 12 months | ISMS Manager | Completion threshold above |
| Secure Use of Devices and Remote Working, including personal devices | All personnel | E-learning and quick-reference card | Every 12 months | IT Manager | Completion threshold above |
| Incident Reporting: what to do | All personnel | E-learning and short webinar | Every 12 months | Incident Manager | Completion threshold above; event reports per quarter (trend) |
| Business Continuity: your role before, during, and after a disruption | All personnel | E-learning; content from [BCMS Awareness Training](bcms-awareness-training.md) | Every 12 months | Business Continuity Manager | Completion threshold above |
| Privileged User: Advanced Obligations | Privileged users (function group: system, network, cloud, and OT administrators) | Workshop with case studies | Before privileged access and every 12 months | ISMS Manager | 100% before privileged access |
| Cyber Threat Briefing | Top Management and Line Managers | Briefing (60 minutes) | Every 12 months | CISO | 100% attendance by Top Management |

### Campaigns and Effectiveness

- Run monthly phishing simulations. Analyse the results in aggregate. Use individual results only for targeted retraining, with DPO advice on the personal data used.
- Send monthly security tips by email or intranet.
- Measure security culture every 12 months through a staff survey. Use the findings to improve the programme.
- Retrain a person or a group with results below the thresholds, as given in [Information Security Training Control](information-security-training-control.md).
- Report the measures through [Results of Monitoring and Measurement](results-of-monitoring-and-measurement.md).
- Record each completion and acknowledgement in [Information Security Awareness, Training and Education Participation Records](information-security-awareness-training-and-education-participation-records.md).

### Review

Review the module content at least every 12 months, and after a material change to threats, obligations, or the environment of the organization. The CISO approves each new version.

### Retention and Protection

Retain each approved version of this programme and its revision history as audit evidence, according to the approved retention schedule under [Documents and Records Policy](documents-and-records-policy.md). This programme is a separate record class from person evidence. Person evidence follows [Information Security Awareness, Training and Education Participation Records](information-security-awareness-training-and-education-participation-records.md). Keep simulation results in aggregate form unless a retraining action needs the individual result.

### Exceptions

Record each missed module date, unavailable content, or other deviation with an owner and a target date. Escalate material deviations to the CISO. No exception permits privileged access before the awareness training is complete.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
