# SOC 2 to ISO 27001 mapping

This page maps 38 SOC 2 Trust Services Criteria to ISO/IEC 27001:2022 clauses and Annex A controls. It covers Security (CC1 to CC9), Availability (A1) and Confidentiality (C1). Processing Integrity (PI1) and Privacy (P1 to P8) are not mapped. Machine-readable copy: [`soc2-mapping.json`](soc2-mapping.json).

## How to read it

- **A link means "related", not "satisfies".** The mapping is our own. It shows where to look in the ISMS for a criterion.
- **Our own wording.** The criteria are paraphrased. Read the AICPA document for the text.
- **Design only.** The mapping doesn't show that a control works. For a Type II report, an auditor also needs evidence that each control operated during the whole period. The [Statement of Applicability](soa.md) gives the design status of each control.

## From SOC 2 to ISO 27001

**CC1: Control environment**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls |
|---|---|---|---|
| CC1.1 | The entity shows a commitment to integrity and ethical values. | 5.1, 5.2 | A.5.4, A.6.2, A.6.4, A.6.6 |
| CC1.2 | Those charged with governance are independent of management and oversee internal control. | 5.1, 9.2, 9.3 | A.5.4, A.5.35 |
| CC1.3 | Management sets structures, reporting lines, authorities, and responsibilities, under oversight. | 5.3 | A.5.2, A.5.3 |
| CC1.4 | The entity attracts, develops, and keeps competent people. | 7.1, 7.2, 7.3 | A.6.1, A.6.2, A.6.3 |
| CC1.5 | The entity holds people accountable for their internal control duties. | 5.3, 7.3 | A.5.2, A.5.4, A.6.4 |

**CC2: Communication and information**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls |
|---|---|---|---|
| CC2.1 | The entity gets and uses relevant, good-quality information to support internal control. | 7.5, 9.1 | A.5.9, A.5.33, A.8.15, A.8.17 |
| CC2.2 | The entity communicates internal control objectives and responsibilities inside the entity. | 7.3, 7.4 | A.5.1, A.5.2, A.5.4, A.6.3, A.6.8 |
| CC2.3 | The entity communicates with external parties about matters that affect internal control. | 4.2, 7.4 | A.5.5, A.5.6, A.5.14, A.5.20, A.5.26, A.6.6, A.6.8 |

**CC3: Risk assessment**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls |
|---|---|---|---|
| CC3.1 | The entity specifies objectives clearly enough to identify and assess risks. | 4.1, 4.2, 4.3, 6.1.2, 6.2 | A.5.31 |
| CC3.2 | The entity identifies and analyzes risks to its objectives. | 6.1.2, 8.2 | A.5.7, A.5.9, A.5.19 |
| CC3.3 | The entity considers the potential for fraud when it assesses risks. | 6.1.2, 8.2 | A.5.3, A.5.14, A.5.33, A.5.35, A.8.2, A.8.15 |
| CC3.4 | The entity identifies and assesses changes that can affect internal control. | 4.1, 6.3, 8.2 | A.5.7, A.5.8 |

**CC4: Monitoring activities**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls |
|---|---|---|---|
| CC4.1 | The entity does ongoing and separate evaluations of its internal control. | 9.1, 9.2 | A.5.35, A.5.36, A.8.34 |
| CC4.2 | The entity communicates control deficiencies in time to the parties that correct them. | 9.3, 10.2 | A.5.36 |

**CC5: Control activities**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls |
|---|---|---|---|
| CC5.1 | The entity selects and develops control activities that reduce risks to acceptable levels. | 6.1.3, 8.3 | A.5.1 |
| CC5.2 | The entity selects and develops general control activities over technology. | 6.1.3 | A.5.15, A.8.9, A.8.25, A.8.32 |
| CC5.3 | The entity deploys control activities through policies and procedures. | 5.2, 7.5 | A.5.1, A.5.37 |

**CC6: Logical and physical access controls**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls |
|---|---|---|---|
| CC6.1 | The entity uses logical access security software, infrastructure, and architecture to protect information assets. | — | A.5.9, A.5.15, A.8.2, A.8.3, A.8.4, A.8.5, A.8.18, A.8.20, A.8.22, A.8.24 |
| CC6.2 | The entity registers and authorizes users before it issues credentials, and removes credentials when access is no longer authorized. | — | A.5.11, A.5.16, A.5.17, A.5.18 |
| CC6.3 | The entity grants, changes, and removes access by role, with least privilege and segregation of duties. | — | A.5.3, A.5.15, A.5.18, A.8.2 |
| CC6.4 | The entity restricts physical access to facilities and protected assets to authorized people. | — | A.7.1, A.7.2, A.7.3, A.7.4, A.7.6 |
| CC6.5 | The entity ends protections over physical assets only after their data and software can no longer be read or recovered. | — | A.7.10, A.7.14, A.8.10 |
| CC6.6 | The entity protects against threats from outside its system boundaries. | — | A.6.7, A.8.1, A.8.5, A.8.20, A.8.21, A.8.22, A.8.23 |
| CC6.7 | The entity restricts and protects the transmission, movement, and removal of information. | — | A.5.14, A.7.9, A.7.10, A.8.1, A.8.12, A.8.24 |
| CC6.8 | The entity prevents or detects unauthorized or malicious software, and acts on it. | — | A.8.7, A.8.19 |

**CC7: System operations**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls |
|---|---|---|---|
| CC7.1 | The entity detects configuration changes that introduce vulnerabilities, and its exposure to newly found vulnerabilities. | — | A.5.7, A.8.8, A.8.9 |
| CC7.2 | The entity monitors system components for anomalies that indicate malicious acts, natural disasters, or errors, and analyzes them to find security events. | — | A.7.4, A.8.15, A.8.16 |
| CC7.3 | The entity evaluates security events to decide whether they are incidents, and acts to prevent or address the resulting failures. | — | A.5.25, A.5.26, A.6.8 |
| CC7.4 | The entity responds to security incidents with a defined program to understand, contain, remediate, and communicate them. | — | A.5.5, A.5.24, A.5.26, A.5.28 |
| CC7.5 | The entity recovers from security incidents. | — | A.5.26, A.5.27, A.5.29, A.8.13 |

**CC8: Change management**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls |
|---|---|---|---|
| CC8.1 | The entity authorizes, designs, develops or acquires, configures, documents, tests, approves, and implements changes to infrastructure, data, software, and procedures. | 6.3 | A.5.8, A.8.9, A.8.25, A.8.26, A.8.27, A.8.28, A.8.29, A.8.31, A.8.32, A.8.33 |

**CC9: Risk mitigation**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls |
|---|---|---|---|
| CC9.1 | The entity reduces risks from potential business disruptions. | 6.1.3 | A.5.29, A.5.30, A.8.13, A.8.14 |
| CC9.2 | The entity assesses and manages risks from vendors and business partners. | — | A.5.19, A.5.20, A.5.21, A.5.22, A.5.23, A.8.30 |

**A1: Availability**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls |
|---|---|---|---|
| A1.1 | The entity monitors and evaluates capacity and use of system components, to manage demand and add capacity. | — | A.8.6 |
| A1.2 | The entity designs, operates, maintains, and monitors environmental protections, software, backup processes, and recovery infrastructure. | — | A.5.30, A.7.5, A.7.8, A.7.11, A.7.12, A.7.13, A.8.13, A.8.14 |
| A1.3 | The entity tests its recovery plan procedures. | — | A.5.30, A.8.13 |

**C1: Confidentiality**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls |
|---|---|---|---|
| C1.1 | The entity identifies and keeps confidential information to meet its confidentiality objectives. | — | A.5.10, A.5.12, A.5.13, A.5.33, A.6.5, A.6.6, A.7.7, A.8.11 |
| C1.2 | The entity disposes of confidential information to meet its confidentiality objectives. | — | A.5.33, A.7.14, A.8.10 |

## From Annex A to SOC 2

| Control | Title | SOC 2 criteria |
|---|---|---|
| A.5.1 | Policies for information security | CC2.2, CC5.1, CC5.3 |
| A.5.2 | Information security roles and responsibilities | CC1.3, CC1.5, CC2.2 |
| A.5.3 | Segregation of duties | CC1.3, CC3.3, CC6.3 |
| A.5.4 | Management responsibilities | CC1.1, CC1.2, CC1.5, CC2.2 |
| A.5.5 | Contact with authorities | CC2.3, CC7.4 |
| A.5.6 | Contact with special interest groups | CC2.3 |
| A.5.7 | Threat intelligence | CC3.2, CC3.4, CC7.1 |
| A.5.8 | Information security in project management | CC3.4, CC8.1 |
| A.5.9 | Inventory of information and other associated assets | CC2.1, CC3.2, CC6.1 |
| A.5.10 | Acceptable use of information and other associated assets | C1.1 |
| A.5.11 | Return of assets | CC6.2 |
| A.5.12 | Classification of information | C1.1 |
| A.5.13 | Labelling of information | C1.1 |
| A.5.14 | Information transfer | CC2.3, CC3.3, CC6.7 |
| A.5.15 | Access control | CC5.2, CC6.1, CC6.3 |
| A.5.16 | Identity management | CC6.2 |
| A.5.17 | Authentication information | CC6.2 |
| A.5.18 | Access rights | CC6.2, CC6.3 |
| A.5.19 | Information security in supplier relationships | CC3.2, CC9.2 |
| A.5.20 | Addressing information security within supplier agreements | CC2.3, CC9.2 |
| A.5.21 | Managing information security in the ICT supply chain | CC9.2 |
| A.5.22 | Monitoring, review and change management of supplier services | CC9.2 |
| A.5.23 | Information security for use of cloud services | CC9.2 |
| A.5.24 | Information security incident management planning and preparation | CC7.4 |
| A.5.25 | Assessment and decision on information security events | CC7.3 |
| A.5.26 | Response to information security incidents | CC2.3, CC7.3, CC7.4, CC7.5 |
| A.5.27 | Learning from information security incidents | CC7.5 |
| A.5.28 | Collection of evidence | CC7.4 |
| A.5.29 | Information security during disruption | CC7.5, CC9.1 |
| A.5.30 | ICT readiness for business continuity | CC9.1, A1.2, A1.3 |
| A.5.31 | Legal, statutory, regulatory and contractual requirements | CC3.1 |
| A.5.32 | Intellectual property rights | — |
| A.5.33 | Protection of records | CC2.1, CC3.3, C1.1, C1.2 |
| A.5.34 | Privacy and protection of personal identifiable information (PII) | — |
| A.5.35 | Independent review of information security | CC1.2, CC3.3, CC4.1 |
| A.5.36 | Compliance with policies, rules and standards for information security | CC4.1, CC4.2 |
| A.5.37 | Documented operating procedures | CC5.3 |
| A.6.1 | Screening | CC1.4 |
| A.6.2 | Terms and conditions of employment | CC1.1, CC1.4 |
| A.6.3 | Information security awareness, education and training | CC1.4, CC2.2 |
| A.6.4 | Disciplinary process | CC1.1, CC1.5 |
| A.6.5 | Responsibilities after termination or change of employment | C1.1 |
| A.6.6 | Confidentiality or non-disclosure agreements | CC1.1, CC2.3, C1.1 |
| A.6.7 | Remote working | CC6.6 |
| A.6.8 | Information security event reporting | CC2.2, CC2.3, CC7.3 |
| A.7.1 | Physical security perimeters | CC6.4 |
| A.7.2 | Physical entry | CC6.4 |
| A.7.3 | Securing offices, rooms and facilities | CC6.4 |
| A.7.4 | Physical security monitoring | CC6.4, CC7.2 |
| A.7.5 | Protecting against physical and environmental threats | A1.2 |
| A.7.6 | Working in secure areas | CC6.4 |
| A.7.7 | Clear desk and clear screen | C1.1 |
| A.7.8 | Equipment siting and protection | A1.2 |
| A.7.9 | Security of assets off-premises | CC6.7 |
| A.7.10 | Storage media | CC6.5, CC6.7 |
| A.7.11 | Supporting utilities | A1.2 |
| A.7.12 | Cabling security | A1.2 |
| A.7.13 | Equipment maintenance | A1.2 |
| A.7.14 | Secure disposal or re-use of equipment | CC6.5, C1.2 |
| A.8.1 | User end point devices | CC6.6, CC6.7 |
| A.8.2 | Privileged access rights | CC3.3, CC6.1, CC6.3 |
| A.8.3 | Information access restriction | CC6.1 |
| A.8.4 | Access to source code | CC6.1 |
| A.8.5 | Secure authentication | CC6.1, CC6.6 |
| A.8.6 | Capacity management | A1.1 |
| A.8.7 | Protection against malware | CC6.8 |
| A.8.8 | Management of technical vulnerabilities | CC7.1 |
| A.8.9 | Configuration management | CC5.2, CC7.1, CC8.1 |
| A.8.10 | Information deletion | CC6.5, C1.2 |
| A.8.11 | Data masking | C1.1 |
| A.8.12 | Data leakage prevention | CC6.7 |
| A.8.13 | Information backup | CC7.5, CC9.1, A1.2, A1.3 |
| A.8.14 | Redundancy of information processing facilities | CC9.1, A1.2 |
| A.8.15 | Logging | CC2.1, CC3.3, CC7.2 |
| A.8.16 | Monitoring activities | CC7.2 |
| A.8.17 | Clock synchronization | CC2.1 |
| A.8.18 | Use of privileged utility programs | CC6.1 |
| A.8.19 | Installation of software on operational systems | CC6.8 |
| A.8.20 | Networks security | CC6.1, CC6.6 |
| A.8.21 | Security of network services | CC6.6 |
| A.8.22 | Segregation of networks | CC6.1, CC6.6 |
| A.8.23 | Web filtering | CC6.6 |
| A.8.24 | Use of cryptography | CC6.1, CC6.7 |
| A.8.25 | Secure development life cycle | CC5.2, CC8.1 |
| A.8.26 | Application security requirements | CC8.1 |
| A.8.27 | Secure system architecture and engineering principles | CC8.1 |
| A.8.28 | Secure coding | CC8.1 |
| A.8.29 | Security testing in development and acceptance | CC8.1 |
| A.8.30 | Outsourced development | CC9.2 |
| A.8.31 | Separation of development, test and production environments | CC8.1 |
| A.8.32 | Change management | CC5.2, CC8.1 |
| A.8.33 | Test information | CC8.1 |
| A.8.34 | Protection of information systems during audit testing | CC4.1 |

## What the mapping leaves open

- CC1.2 is only partly met. It asks for oversight that is independent of management, and the templates describe a GmbH without an independent oversight body. An advisory board with independent members would close this.
- A.5.32 (intellectual property rights) and A.5.34 (privacy and protection of PII) relate to none of the 38 criteria. A.5.34 belongs to the Privacy category.

## Sources

- AICPA TSP Section 100, 2017 Trust Services Criteria, in the public edition with the March 2020 updates. The current edition with the [2022 points of focus](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) was not used, so compare the rows with it before you rely on them.
- ISO/IEC 27001:2022, clause and Annex A control numbers and titles.
