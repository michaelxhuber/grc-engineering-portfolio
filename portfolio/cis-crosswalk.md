# Framework crosswalk: CIS benchmark, ISO 27001 and SOC 2

Applies to: a hardened Linux server baseline mapped to [Statement of Applicability](soa.md) A.8.9, based on the CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0, Level 1 Server (274 recommendations). The CIS mappings were generated on 2026-12-06 by an automated crosswalk generator. The SOC 2 mapping was added on 2026-12-22. Machine-readable copy: [`cis-crosswalk.json`](cis-crosswalk.json).

It maps each CIS recommendation to ISO/IEC 27001:2022 Annex A, NIST CSF 2.0, NIS2 Article 21(2), the SOC 2 Trust Services Criteria, PCI DSS v4.0.1 and the BSI IT-Grundschutz-Kompendium (Edition 2023). Every requirement of each framework is listed, also those that no CIS recommendation reaches, so the gaps a server baseline cannot close stay visible. The [SOC 2 section](#soc-2-trust-services-criteria-38-criteria) also maps each criterion straight to ISO/IEC 27001:2022, so you can use it without the CIS benchmark.

## How to read it

- **A link means "related", not "satisfies".** A CIS recommendation contributes to the requirements it is linked to. None of them meets an organisational requirement (a policy, a review, training) on its own.
- **Recommendation IDs only.** CIS benchmark titles and text are licensed and are not reproduced here. Look an ID up in the official CIS benchmark.
- **Basis per column:**
  - CIS Controls v8: the safeguards each recommendation cites in the benchmark itself (primary source). 248 recommendations cite one; 26 are marked "explicitly not mapped" by CIS.
  - ISO/IEC 27001:2022 Annex A: our own mapping, the one the ISMS Statement of Applicability uses. Each recommendation has one primary control; every recommendation also belongs to A.8.9, because the benchmark is the configuration baseline.
  - NIST CSF 2.0: through the CIS Controls v8 safeguards, using the CIS Controls v8 informative references that NIST publishes for CSF 2.0 in its Cybersecurity and Privacy Reference Tool (https://csrc.nist.gov/extensions/nudp/services/json/csf/download?olirids=all). Our own mapping by benchmark section is added to every recommendation, so a safeguard-level link (for example 6.2 to GV.RR-04) never stands alone; the JSON marks each recommendation's basis as official+own or own.
  - NIS2: our own mapping, from the primary Annex A control to the Article 21(2) measure whose section of Implementing Regulation (EU) 2024/2690 holds it (section 3 monitoring and logging → (b), section 6 configuration, patching and network security → (e), section 9 → (h), section 11 → (i)).
  - SOC 2: our own mapping of each criterion to ISO/IEC 27001:2022 clauses and Annex A controls. A CIS recommendation reaches a criterion through its primary Annex A control only. Criteria are in our own short words; read the AICPA document for the text.
  - PCI DSS v4.0.1: our own mapping by benchmark section. Requirement statements are in our own short words; read the standard for the text.
  - BSI IT-Grundschutz: our own mapping by benchmark section, to requirements of the server modules. The Grundschutz++ column uses BSI's draft mapping from IT-Grundschutz 2023 modules to Grundschutz++.

## Coverage

| Framework | Requirements listed | Reached by at least one CIS recommendation |
|---|---|---|
| ISO/IEC 27001:2022 Annex A | 93 controls | 17 of 93 |
| NIST CSF 2.0 | 106 subcategories | 12 of 106 |
| NIS2 Article 21(2) | 10 measures | 4 of 10 |
| SOC 2 Trust Services Criteria | 38 criteria (Security, Availability, Confidentiality) | 13 of 38 |
| PCI DSS v4.0.1 | 312 numbered items (249 requirements under 63 section headings) | 36 of 249 requirements |
| BSI IT-Grundschutz 2023 | 111 modules; all 85 requirements of SYS.1.1, SYS.1.3, OPS.1.1.3, OPS.1.1.5 | 4 of 111 modules; 22 of 85 requirements |

## From the CIS benchmark: by section

Section names are our own short labels. The last column is the CIS Controls v8 safeguards that the benchmark cites for the section.

| Section | Our label | Recommendations | ISO 27001 Annex A | NIST CSF 2.0 | NIS2 21(2) | SOC 2 | PCI DSS v4.0.1 | BSI IT-Grundschutz 2023 | CIS Controls v8 |
|---|---|---|---|---|---|---|---|---|---|
| 1.1.1 | Kernel modules that are not needed cannot load | 1.1.1.1–1.1.1.11 (8) | A.7.10, A.8.9 | PR.PS-01 | (e), (i) | CC5.2, CC6.5, CC6.7, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A16, SYS.1.3.A17 | 4.8, 10.3 |
| 1.1.2 | Separate partitions and restrictive mount options | 1.1.2.1.1–1.1.2.1.4, 1.1.2.2.1–1.1.2.2.4, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.2–1.1.2.5.4, 1.1.2.6.2–1.1.2.6.4, 1.1.2.7.2–1.1.2.7.4 (21) | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 | 3.3 |
| 1.2.1 | Trusted package sources and signing keys | 1.2.1.1–1.2.1.15 (14) | A.8.9, A.8.19 | PR.AA-05, PR.DS-02, PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | OPS.1.1.3.A10, SYS.1.3.A5 | 3.3, 3.4, 3.10, 7.3, 7.4, 14.6 |
| 1.2.2 | Security updates installed | 1.2.2.1 (1) | A.8.8, A.8.9 | ID.RA-01, PR.PS-02 | (e) | CC7.1 | 6.3.3 | OPS.1.1.3.A3, OPS.1.1.3.A15 | 7.3, 7.4 |
| 1.3.1 | Mandatory access control (AppArmor) enforced | 1.3.1.1–1.3.1.4 (3) | A.8.3, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1 | 2.2.6 | SYS.1.3.A10 | 3.3, 10.5 |
| 1.4 | Bootloader protected | 1.4.1, 1.4.2 (2) | A.8.5, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1, CC6.6 | 2.2.6 | SYS.1.1.A36 | 3.3 |
| 1.5 | Kernel and process hardening | 1.5.1–1.5.12 (11) | A.8.9, A.8.12 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC6.7, CC7.1, CC8.1 | 2.2.6 | SYS.1.3.A4, SYS.1.3.A17 | 3.3, 3.14, 4.8, 8.3, 10.5 |
| 1.6 | Login warning banners | 1.6.1–1.6.12 (12) | A.8.5, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1, CC6.6 | — | — | 3.3, 4.8 |
| 1.7 | Desktop environment settings | 1.7.1–1.7.6 (6) | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A6 | 4.3, 4.8, 10.3 |
| 2.1 | Server services that are not needed are removed | 2.1.1–2.1.23 (22) | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 | 4.8, 10.3 |
| 2.2 | Client programs that are not needed are removed | 2.2.1–2.2.6 (6) | A.8.9, A.8.19 | PR.PS-01 | (e) | CC6.8 | 2.2.4 | SYS.1.1.A6 | 4.8 |
| 2.3 | Time synchronisation | 2.3.1.1, 2.3.2.1, 2.3.2.2, 2.3.3.1–2.3.3.3 (6) | A.8.9, A.8.17 | PR.PS-04 | (e) | CC2.1 | 10.6.1, 10.6.2, 10.6.3 | OPS.1.1.5.A4 | 8.4 |
| 2.4 | Job schedulers restricted | 2.4.1.1–2.4.1.9, 2.4.2.1 (10) | A.8.2, A.8.9 | PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.1 | SYS.1.1.A16 | 3.3 |
| 3.1 | Network devices that are not needed are disabled | 3.1.1–3.1.3 (3) | A.8.9, A.8.20 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 2.2.4 | SYS.1.1.A6 | 4.8 |
| 3.2 | Network protocol modules that are not needed cannot load | 3.2.1–3.2.7 (7) | A.8.9, A.8.20 | PR.PS-01 | (e) | CC6.1, CC6.6 | 2.2.4 | SYS.1.1.A6 | 4.8 |
| 3.3 | Network kernel parameters | 3.3.1.1–3.3.1.19, 3.3.2.1–3.3.2.8 (27) | A.8.9, A.8.20, A.8.22 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 | 4.8, 8.5 |
| 4.1 | Host firewall | 4.1.1–4.1.5 (4) | A.8.9, A.8.20 | PR.IR-01 | (e) | CC6.1, CC6.6 | 1.2.1, 1.3.1, 1.3.2, 1.4.2, 1.5.1 | SYS.1.1.A19 | 4.4, 4.5 |
| 5.1 | SSH server | 5.1.1–5.1.24 (24) | A.8.2, A.8.3, A.8.5, A.8.9, A.8.24 | PR.AA-03, PR.AA-05, PR.DS-02, PR.PS-04 | (h), (i) | CC3.3, CC6.1, CC6.3, CC6.6, CC6.7 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.1.A2, SYS.1.1.A5, SYS.1.3.A8 | 3.3, 3.10, 4.8, 5.2, 5.4, 8.2, 8.5 |
| 5.2 | Privilege elevation (sudo) | 5.2.1–5.2.7 (6) | A.8.2, A.8.9 | PR.AA-05, PR.PS-04 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.2, 10.2.1.2 | SYS.1.1.A1 | 3.3, 5.4, 8.5 |
| 5.3 | Password and lockout rules (PAM) | 5.3.1.1–5.3.1.4, 5.3.2.1–5.3.2.4, 5.3.3.1.1, 5.3.3.1.2, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4 (25) | A.5.17, A.8.5, A.8.9 | GV.RR-04, PR.AA-01, PR.AA-03, PR.AA-05, PR.DS-01 | (i) | CC6.1, CC6.2, CC6.6 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 | 3.3, 3.11, 5.2, 6.2 |
| 5.4.1 | Password ageing and account inactivity | 5.4.1.1–5.4.1.6 (5) | A.5.17, A.8.9 | PR.AA-01, PR.DS-01 | (i) | CC6.2 | 8.2.6, 8.3.9 | SYS.1.1.A2 | 3.11, 5.2 |
| 5.4.2 | Root and system accounts | 5.4.2.1–5.4.2.8 (8) | A.8.2, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 2.2.2, 7.2.2, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 | 3.3 |
| 5.4.3 | User environment (umask, shell timeout) | 5.4.3.2, 5.4.3.3 (2) | A.8.3, A.8.5, A.8.9 | PR.AA-05 | (i) | CC6.1, CC6.6 | 2.2.6, 8.2.8 | SYS.1.1.A16 | 3.3, 4.3 |
| 6.1 | System logging and log file access | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1 (15) | A.8.9, A.8.15, A.8.16 | DE.CM-09, PR.AA-05, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | OPS.1.1.5.A3, OPS.1.1.5.A10, SYS.1.1.A10 | 3.3, 4.8, 8.2, 8.3, 8.9 |
| 6.3 | File integrity checking (AIDE) | 6.3.1, 6.3.2 (2) | A.8.9, A.8.16 | DE.CM-09, PR.DS-01 | (b) | CC7.2 | 10.3.4, 11.5.2 | SYS.1.1.A27 | 3.14 |
| 7.1 | System file permissions | 7.1.1–7.1.13 (13) | A.8.3, A.8.9, A.8.18 | PR.AA-05, PR.DS-01 | (e), (i) | CC5.2, CC6.1, CC7.1, CC8.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 | 3.3 |
| 7.2 | Local users and groups | 7.2.1–7.2.11 (11) | A.5.16, A.8.3, A.8.9 | PR.AA-01, PR.AA-05, PR.DS-01 | (i) | CC6.1, CC6.2 | 7.2.1, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 | 3.3, 3.11, 5.1, 5.2 |

## ISO/IEC 27001:2022 Annex A (all 93 controls)

Status and applicability per control are in [`soa.md`](soa.md). This table only shows which SOC 2 criteria and CIS recommendations relate to each control.

| Control | Title | SOC 2 | CIS recommendations |
|---|---|---|---|
| A.5.1 | Policies for information security | CC2.2, CC5.1, CC5.3 | — |
| A.5.2 | Information security roles and responsibilities | CC1.3, CC1.5, CC2.2 | — |
| A.5.3 | Segregation of duties | CC1.3, CC3.3, CC6.3 | — |
| A.5.4 | Management responsibilities | CC1.1, CC1.2, CC1.5, CC2.2 | — |
| A.5.5 | Contact with authorities | CC2.3, CC7.4 | — |
| A.5.6 | Contact with special interest groups | CC2.3 | — |
| A.5.7 | Threat intelligence | CC3.2, CC3.4, CC7.1 | — |
| A.5.8 | Information security in project management | CC3.4, CC8.1 | — |
| A.5.9 | Inventory of information and other associated assets | CC2.1, CC3.2, CC6.1 | — |
| A.5.10 | Acceptable use of information and other associated assets | C1.1 | — |
| A.5.11 | Return of assets | CC6.2 | — |
| A.5.12 | Classification of information | C1.1 | — |
| A.5.13 | Labelling of information | C1.1 | — |
| A.5.14 | Information transfer | CC2.3, CC3.3, CC6.7 | — |
| A.5.15 | Access control | CC5.2, CC6.1, CC6.3 | — |
| A.5.16 | Identity management | CC6.2 | 7.2.1–7.2.8 (8) |
| A.5.17 | Authentication information | CC6.2 | 5.3.1.1–5.3.1.4, 5.3.2.1, 5.3.2.3, 5.3.2.4, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4, 5.4.1.1–5.4.1.6 (27) |
| A.5.18 | Access rights | CC6.2, CC6.3 | — |
| A.5.19 | Information security in supplier relationships | CC3.2, CC9.2 | — |
| A.5.20 | Addressing information security within supplier agreements | CC2.3, CC9.2 | — |
| A.5.21 | Managing information security in the ICT supply chain | CC9.2 | — |
| A.5.22 | Monitoring, review and change management of supplier services | CC9.2 | — |
| A.5.23 | Information security for use of cloud services | CC9.2 | — |
| A.5.24 | Information security incident management planning and preparation | CC7.4 | — |
| A.5.25 | Assessment and decision on information security events | CC7.3 | — |
| A.5.26 | Response to information security incidents | CC2.3, CC7.3, CC7.4, CC7.5 | — |
| A.5.27 | Learning from information security incidents | CC7.5 | — |
| A.5.28 | Collection of evidence | CC7.4 | — |
| A.5.29 | Information security during disruption | CC7.5, CC9.1 | — |
| A.5.30 | ICT readiness for business continuity | CC9.1, A1.2, A1.3 | — |
| A.5.31 | Legal, statutory, regulatory and contractual requirements | CC3.1 | — |
| A.5.32 | Intellectual property rights | — | — |
| A.5.33 | Protection of records | CC2.1, CC3.3, C1.1, C1.2 | — |
| A.5.34 | Privacy and protection of personal identifiable information (PII) | — | — |
| A.5.35 | Independent review of information security | CC1.2, CC3.3, CC4.1 | — |
| A.5.36 | Compliance with policies, rules and standards for information security | CC4.1, CC4.2 | — |
| A.5.37 | Documented operating procedures | CC5.3 | — |
| A.6.1 | Screening | CC1.4 | — |
| A.6.2 | Terms and conditions of employment | CC1.1, CC1.4 | — |
| A.6.3 | Information security awareness, education and training | CC1.4, CC2.2 | — |
| A.6.4 | Disciplinary process | CC1.1, CC1.5 | — |
| A.6.5 | Responsibilities after termination or change of employment | C1.1 | — |
| A.6.6 | Confidentiality or non-disclosure agreements | CC1.1, CC2.3, C1.1 | — |
| A.6.7 | Remote working | CC6.6 | — |
| A.6.8 | Information security event reporting | CC2.2, CC2.3, CC7.3 | — |
| A.7.1 | Physical security perimeters | CC6.4 | — |
| A.7.2 | Physical entry | CC6.4 | — |
| A.7.3 | Securing offices, rooms and facilities | CC6.4 | — |
| A.7.4 | Physical security monitoring | CC6.4, CC7.2 | — |
| A.7.5 | Protecting against physical and environmental threats | A1.2 | — |
| A.7.6 | Working in secure areas | CC6.4 | — |
| A.7.7 | Clear desk and clear screen | C1.1 | — |
| A.7.8 | Equipment siting and protection | A1.2 | — |
| A.7.9 | Security of assets off-premises | CC6.7 | — |
| A.7.10 | Storage media | CC6.5, CC6.7 | 1.1.1.10 (1) |
| A.7.11 | Supporting utilities | A1.2 | — |
| A.7.12 | Cabling security | A1.2 | — |
| A.7.13 | Equipment maintenance | A1.2 | — |
| A.7.14 | Secure disposal or re-use of equipment | CC6.5, C1.2 | — |
| A.8.1 | User end point devices | CC6.6, CC6.7 | — |
| A.8.2 | Privileged access rights | CC3.3, CC6.1, CC6.3 | 2.4.1.1–2.4.1.9, 2.4.2.1, 5.1.5, 5.1.22, 5.2.1–5.2.7, 5.4.2.1–5.4.2.8 (26) |
| A.8.3 | Information access restriction | CC6.1 | 1.3.1.1–1.3.1.4, 5.1.1–5.1.4, 5.4.3.3, 7.1.1–7.1.11, 7.2.9–7.2.11 (22) |
| A.8.4 | Access to source code | CC6.1 | — |
| A.8.5 | Secure authentication | CC6.1, CC6.6 | 1.4.1, 1.4.2, 1.6.1–1.6.12, 5.1.6, 5.1.8–5.1.12, 5.1.14–5.1.16, 5.1.18–5.1.21, 5.1.23, 5.1.24, 5.3.2.2, 5.3.3.1.1, 5.3.3.1.2, 5.4.3.2 (33) |
| A.8.6 | Capacity management | A1.1 | — |
| A.8.7 | Protection against malware | CC6.8 | — |
| A.8.8 | Management of technical vulnerabilities | CC7.1 | 1.2.2.1 (1) |
| A.8.9 | Configuration management | CC5.2, CC7.1, CC8.1 | All 274: the benchmark is the configuration baseline. Primary control for 1.1.1.1–1.1.1.9, 1.1.1.11, 1.1.2.1.1–1.1.2.1.4, 1.1.2.2.1–1.1.2.2.4, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.2–1.1.2.5.4, 1.1.2.6.2–1.1.2.6.4, 1.1.2.7.2–1.1.2.7.4, 1.5.1, 1.5.3, 1.5.5–1.5.9, 1.7.1–1.7.6, 2.1.1–2.1.23, 7.1.12 (64) |
| A.8.10 | Information deletion | CC6.5, C1.2 | — |
| A.8.11 | Data masking | C1.1 | — |
| A.8.12 | Data leakage prevention | CC6.7 | 1.5.4, 1.5.10–1.5.12 (4) |
| A.8.13 | Information backup | CC7.5, CC9.1, A1.2, A1.3 | — |
| A.8.14 | Redundancy of information processing facilities | CC9.1, A1.2 | — |
| A.8.15 | Logging | CC2.1, CC3.3, CC7.2 | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.4, 6.1.2.6, 6.1.2.7, 6.1.3.1 (14) |
| A.8.16 | Monitoring activities | CC7.2 | 6.1.2.5, 6.3.1, 6.3.2 (3) |
| A.8.17 | Clock synchronization | CC2.1 | 2.3.1.1, 2.3.2.1, 2.3.2.2, 2.3.3.1–2.3.3.3 (6) |
| A.8.18 | Use of privileged utility programs | CC6.1 | 7.1.13 (1) |
| A.8.19 | Installation of software on operational systems | CC6.8 | 1.2.1.1–1.2.1.15, 2.2.1–2.2.6 (20) |
| A.8.20 | Networks security | CC6.1, CC6.6 | 3.1.1–3.1.3, 3.2.1–3.2.7, 3.3.1.4–3.3.1.19, 3.3.2.3–3.3.2.8, 4.1.1–4.1.5 (36) |
| A.8.21 | Security of network services | CC6.6 | — |
| A.8.22 | Segregation of networks | CC6.1, CC6.6 | 3.3.1.1–3.3.1.3, 3.3.2.1, 3.3.2.2 (5) |
| A.8.23 | Web filtering | CC6.6 | — |
| A.8.24 | Use of cryptography | CC6.1, CC6.7 | 5.1.7, 5.1.13, 5.1.17 (3) |
| A.8.25 | Secure development life cycle | CC5.2, CC8.1 | — |
| A.8.26 | Application security requirements | CC8.1 | — |
| A.8.27 | Secure system architecture and engineering principles | CC8.1 | — |
| A.8.28 | Secure coding | CC8.1 | — |
| A.8.29 | Security testing in development and acceptance | CC8.1 | — |
| A.8.30 | Outsourced development | CC9.2 | — |
| A.8.31 | Separation of development, test and production environments | CC8.1 | — |
| A.8.32 | Change management | CC5.2, CC8.1 | — |
| A.8.33 | Test information | CC8.1 | — |
| A.8.34 | Protection of information systems during audit testing | CC4.1 | — |

## NIST CSF 2.0 (all 106 subcategories)

**GV.OC Organizational Context** (Govern (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| GV.OC-01 | The organizational mission is understood and informs cybersecurity risk management | — |
| GV.OC-02 | Internal and external stakeholders are understood, and their needs and expectations regarding cybersecurity risk management are understood and considered | — |
| GV.OC-03 | Legal, regulatory, and contractual requirements regarding cybersecurity — including privacy and civil liberties obligations — are understood and managed | — |
| GV.OC-04 | Critical objectives, capabilities, and services that external stakeholders depend on or expect from the organization are understood and communicated | — |
| GV.OC-05 | Outcomes, capabilities, and services that the organization depends on are understood and communicated | — |

**GV.OV Oversight** (Govern (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| GV.OV-01 | Cybersecurity risk management strategy outcomes are reviewed to inform and adjust strategy and direction | — |
| GV.OV-02 | The cybersecurity risk management strategy is reviewed and adjusted to ensure coverage of organizational requirements and risks | — |
| GV.OV-03 | Organizational cybersecurity risk management performance is evaluated and reviewed for adjustments needed | — |

**GV.PO Policy** (Govern (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| GV.PO-01 | Policy for managing cybersecurity risks is established based on organizational context, cybersecurity strategy, and priorities and is communicated and enforced | — |
| GV.PO-02 | Policy for managing cybersecurity risks is reviewed, updated, communicated, and enforced to reflect changes in requirements, threats, technology, and organizational mission | — |

**GV.RM Risk Management Strategy** (Govern (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| GV.RM-01 | Risk management objectives are established and agreed to by organizational stakeholders | — |
| GV.RM-02 | Risk appetite and risk tolerance statements are established, communicated, and maintained | — |
| GV.RM-03 | Cybersecurity risk management activities and outcomes are included in enterprise risk management processes | — |
| GV.RM-04 | Strategic direction that describes appropriate risk response options is established and communicated | — |
| GV.RM-05 | Lines of communication across the organization are established for cybersecurity risks, including risks from suppliers and other third parties | — |
| GV.RM-06 | A standardized method for calculating, documenting, categorizing, and prioritizing cybersecurity risks is established and communicated | — |
| GV.RM-07 | Strategic opportunities (i.e., positive risks) are characterized and are included in organizational cybersecurity risk discussions | — |

**GV.RR Roles, Responsibilities, and Authorities** (Govern (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| GV.RR-01 | Organizational leadership is responsible and accountable for cybersecurity risk and fosters a culture that is risk-aware, ethical, and continually improving | — |
| GV.RR-02 | Roles, responsibilities, and authorities related to cybersecurity risk management are established, communicated, understood, and enforced | — |
| GV.RR-03 | Adequate resources are allocated commensurate with the cybersecurity risk strategy, roles, responsibilities, and policies | — |
| GV.RR-04 | Cybersecurity is included in human resources practices | 5.3.2.2, 5.3.3.1.1, 5.3.3.1.2 (3) |

**GV.SC Cybersecurity Supply Chain Risk Management** (Govern (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| GV.SC-01 | A cybersecurity supply chain risk management program, strategy, objectives, policies, and processes are established and agreed to by organizational stakeholders | — |
| GV.SC-02 | Cybersecurity roles and responsibilities for suppliers, customers, and partners are established, communicated, and coordinated internally and externally | — |
| GV.SC-03 | Cybersecurity supply chain risk management is integrated into cybersecurity and enterprise risk management, risk assessment, and improvement processes | — |
| GV.SC-04 | Suppliers are known and prioritized by criticality | — |
| GV.SC-05 | Requirements to address cybersecurity risks in supply chains are established, prioritized, and integrated into contracts and other types of agreements with suppliers and other relevant third parties | — |
| GV.SC-06 | Planning and due diligence are performed to reduce risks before entering into formal supplier or other third-party relationships | — |
| GV.SC-07 | The risks posed by a supplier, their products and services, and other third parties are understood, recorded, prioritized, assessed, responded to, and monitored over the course of the relationship | — |
| GV.SC-08 | Relevant suppliers and other third parties are included in incident planning, response, and recovery activities | — |
| GV.SC-09 | Supply chain security practices are integrated into cybersecurity and enterprise risk management programs, and their performance is monitored throughout the technology product and service life cycle | — |
| GV.SC-10 | Cybersecurity supply chain risk management plans include provisions for activities that occur after the conclusion of a partnership or service agreement | — |

**ID.AM Asset Management** (Title)

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| ID.AM-01 | Inventories of hardware managed by the organization are maintained | — |
| ID.AM-02 | Inventories of software, services, and systems managed by the organization are maintained | — |
| ID.AM-03 | Representations of the organization’s authorized network communication and internal and external network data flows are maintained | — |
| ID.AM-04 | Inventories of services provided by suppliers are maintained | — |
| ID.AM-05 | Assets are prioritized based on classification, criticality, resources, and impact on the mission | — |
| ID.AM-07 | Inventories of data and corresponding metadata for designated data types are maintained | — |
| ID.AM-08 | Systems, hardware, software, services, and data are managed throughout their life cycles | — |

**ID.IM Improvement** (Title)

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| ID.IM-01 | Improvements are identified from evaluations | — |
| ID.IM-02 | Improvements are identified from security tests and exercises, including those done in coordination with suppliers and relevant third parties | — |
| ID.IM-03 | Improvements are identified from execution of operational processes, procedures, and activities | — |
| ID.IM-04 | Incident response plans and other cybersecurity plans that affect operations are established, communicated, maintained, and improved | — |

**ID.RA Risk Assessment** (Title)

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| ID.RA-01 | Vulnerabilities in assets are identified, validated, and recorded | 1.2.2.1 (1) |
| ID.RA-02 | Cyber threat intelligence is received from information sharing forums and sources | — |
| ID.RA-03 | Internal and external threats to the organization are identified and recorded | — |
| ID.RA-04 | Potential impacts and likelihoods of threats exploiting vulnerabilities are identified and recorded | — |
| ID.RA-05 | Threats, vulnerabilities, likelihoods, and impacts are used to understand inherent risk and inform risk response prioritization | — |
| ID.RA-06 | Risk responses are chosen, prioritized, planned, tracked, and communicated | — |
| ID.RA-07 | Changes and exceptions are managed, assessed for risk impact, recorded, and tracked | — |
| ID.RA-08 | Processes for receiving, analyzing, and responding to vulnerability disclosures are established | — |
| ID.RA-09 | The authenticity and integrity of hardware and software are assessed prior to acquisition and use | — |
| ID.RA-10 | Critical suppliers are assessed prior to acquisition | — |

**PR.AA Identity Management, Authentication, and Access Control** (Protect (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| PR.AA-01 | Identities and credentials for authorized users, services, and hardware are managed by the organization | 5.3.1.1–5.3.1.4, 5.3.2.1–5.3.2.4, 5.3.3.1.1, 5.3.3.1.2, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4, 5.4.1.1–5.4.1.6, 5.4.2.1–5.4.2.8, 7.2.1–7.2.11 (49) |
| PR.AA-02 | Identities are proofed and bound to credentials based on the context of interactions | — |
| PR.AA-03 | Users, services, and hardware are authenticated | 5.1.1–5.1.24, 5.3.1.1–5.3.1.4, 5.3.2.1–5.3.2.4, 5.3.3.1.1, 5.3.3.1.2, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4 (49) |
| PR.AA-04 | Identity assertions are protected, conveyed, and verified | — |
| PR.AA-05 | Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | 1.1.2.1.1–1.1.2.1.4, 1.1.2.2.1–1.1.2.2.4, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.2–1.1.2.5.4, 1.1.2.6.2–1.1.2.6.4, 1.1.2.7.2–1.1.2.7.4, 1.2.1.3–1.2.1.6, 1.2.1.8, 1.2.1.9, 1.3.1.1–1.3.1.4, 1.4.1, 1.4.2, 1.5.5, 1.6.6–1.6.10, 2.4.1.1–2.4.1.9, 2.4.2.1, 5.1.1–5.1.24, 5.2.1–5.2.7, 5.3.2.1, 5.4.2.1–5.4.2.8, 5.4.3.2, 5.4.3.3, 6.1.1.1.4, 6.1.2.3, 6.1.3.1, 7.1.1–7.1.13, 7.2.1–7.2.11 (116) |
| PR.AA-06 | Physical access to assets is managed, monitored, and enforced commensurate with risk | — |

**PR.AT Awareness and Training** (Protect (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| PR.AT-01 | Personnel are provided with awareness and training so that they possess the knowledge and skills to perform general tasks with cybersecurity risks in mind | — |
| PR.AT-02 | Individuals in specialized roles are provided with awareness and training so that they possess the knowledge and skills to perform relevant tasks with cybersecurity risks in mind | — |

**PR.DS Data Security** (Protect (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| PR.DS-01 | The confidentiality, integrity, and availability of data-at-rest are protected | 5.3.3.3.3, 5.3.3.4.3, 5.3.3.4.4, 5.4.1.4, 6.3.1, 6.3.2, 7.1.1–7.1.13, 7.2.1 (20) |
| PR.DS-02 | The confidentiality, integrity, and availability of data-in-transit are protected | 1.2.1.10, 1.2.1.11, 5.1.1–5.1.24 (26) |
| PR.DS-10 | The confidentiality, integrity, and availability of data-in-use are protected | — |
| PR.DS-11 | Backups of data are created, protected, maintained, and tested | — |

**PR.IR Technology Infrastructure Resilience** (Protect (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| PR.IR-01 | Networks and environments are protected from unauthorized logical access and usage | 3.1.1–3.1.3, 3.3.1.1–3.3.1.19, 3.3.2.1–3.3.2.8, 4.1.1–4.1.5 (34) |
| PR.IR-02 | The organization’s technology assets are protected from environmental threats | — |
| PR.IR-03 | Mechanisms are implemented to achieve resilience requirements in normal and adverse situations | — |
| PR.IR-04 | Adequate resource capacity to ensure availability is maintained | — |

**PR.PS Platform Security** (Protect (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| PR.PS-01 | Configuration management practices are established and applied | 1.1.1.1–1.1.1.11, 1.1.2.1.1–1.1.2.1.4, 1.1.2.2.1–1.1.2.2.4, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.2–1.1.2.5.4, 1.1.2.6.2–1.1.2.6.4, 1.1.2.7.2–1.1.2.7.4, 1.3.1.1–1.3.1.4, 1.4.1, 1.4.2, 1.5.1–1.5.12, 1.6.1–1.6.12, 1.7.1–1.7.6, 2.1.1–2.1.23, 2.2.1–2.2.6, 3.1.1–3.1.3, 3.2.1–3.2.7, 3.3.1.1–3.3.1.19, 3.3.2.1–3.3.2.8 (128) |
| PR.PS-02 | Software is maintained, replaced, and removed commensurate with risk | 1.2.1.1–1.2.1.15, 1.2.2.1 (15) |
| PR.PS-03 | Hardware is maintained, replaced, and removed commensurate with risk | — |
| PR.PS-04 | Log records are generated and made available for continuous monitoring | 2.3.1.1, 2.3.2.1, 2.3.2.2, 2.3.3.1–2.3.3.3, 5.1.16, 5.2.1–5.2.7, 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1 (28) |
| PR.PS-05 | Installation and execution of unauthorized software are prevented | — |
| PR.PS-06 | Secure software development practices are integrated, and their performance is monitored throughout the software development life cycle | — |

**DE.AE Adverse Event Analysis** (Detect (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| DE.AE-02 | Potentially adverse events are analyzed to better understand associated activities | — |
| DE.AE-03 | Information is correlated from multiple sources | — |
| DE.AE-04 | The estimated impact and scope of adverse events are understood | — |
| DE.AE-06 | Information on adverse events is provided to authorized staff and tools | — |
| DE.AE-07 | Cyber threat intelligence and other contextual information are integrated into the analysis | — |
| DE.AE-08 | Incidents are declared when adverse events meet the defined incident criteria | — |

**DE.CM Continuous Monitoring** (Detect (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| DE.CM-01 | Networks and network services are monitored to find potentially adverse events | — |
| DE.CM-02 | The physical environment is monitored to find potentially adverse events | — |
| DE.CM-03 | Personnel activity and technology usage are monitored to find potentially adverse events | — |
| DE.CM-06 | External service provider activities and services are monitored to find potentially adverse events | — |
| DE.CM-09 | Computing hardware and software, runtime environments, and their data are monitored to find potentially adverse events | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1, 6.3.1, 6.3.2 (17) |

**RS.AN Incident Analysis** (Respond (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| RS.AN-03 | Analysis is performed to establish what has taken place during an incident and the root cause of the incident | — |
| RS.AN-06 | Actions performed during an investigation are recorded, and the records’ integrity and provenance are preserved | — |
| RS.AN-07 | Incident data and metadata are collected, and their integrity and provenance are preserved | — |
| RS.AN-08 | An incident’s magnitude is estimated and validated | — |

**RS.CO Incident Response Reporting and Communication** (Respond (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| RS.CO-02 | Internal and external stakeholders are notified of incidents | — |
| RS.CO-03 | Information is shared with designated internal and external stakeholders | — |

**RS.MA Incident Management** (Respond (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| RS.MA-01 | The incident response plan is executed in coordination with relevant third parties once an incident is declared | — |
| RS.MA-02 | Incident reports are triaged and validated | — |
| RS.MA-03 | Incidents are categorized and prioritized | — |
| RS.MA-04 | Incidents are escalated or elevated as needed | — |
| RS.MA-05 | The criteria for initiating incident recovery are applied | — |

**RS.MI Incident Mitigation** (Respond (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| RS.MI-01 | Incidents are contained | — |
| RS.MI-02 | Incidents are eradicated | — |

**RC.CO Incident Recovery Communication** (Recover (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| RC.CO-03 | Recovery activities and progress in restoring operational capabilities are communicated to designated internal and external stakeholders | — |
| RC.CO-04 | Public updates on incident recovery are shared using approved methods and messaging | — |

**RC.RP Incident Recovery Plan Execution** (Recover (Function))

| Subcategory | Outcome | CIS recommendations |
|---|---|---|
| RC.RP-01 | The recovery portion of the incident response plan is executed once initiated from the incident response process | — |
| RC.RP-02 | Recovery actions are selected, scoped, prioritized, and performed | — |
| RC.RP-03 | The integrity of backups and other restoration assets is verified before using them for restoration | — |
| RC.RP-04 | Critical mission functions and cybersecurity risk management are considered to establish post-incident operational norms | — |
| RC.RP-05 | The integrity of restored assets is verified, systems and services are restored, and normal operating status is confirmed | — |
| RC.RP-06 | The end of incident recovery is declared based on criteria, and incident- related documentation is completed | — |

## NIS2 Directive (EU) 2022/2555, Article 21(2) (all 10 measures)

| Measure | Subject | CIS recommendations |
|---|---|---|
| 21(2)(a) | Policies on risk analysis and information system security | — |
| 21(2)(b) | Incident handling | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1, 6.3.1, 6.3.2 (17) |
| 21(2)(c) | Business continuity (backup management, disaster recovery, crisis management) | — |
| 21(2)(d) | Supply chain security (relationships with direct suppliers and service providers) | — |
| 21(2)(e) | Security in network and information systems acquisition, development and maintenance, including vulnerability handling and disclosure | 1.1.1.1–1.1.1.9, 1.1.1.11, 1.1.2.1.1–1.1.2.1.4, 1.1.2.2.1–1.1.2.2.4, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.2–1.1.2.5.4, 1.1.2.6.2–1.1.2.6.4, 1.1.2.7.2–1.1.2.7.4, 1.2.1.1–1.2.1.15, 1.2.2.1, 1.5.1–1.5.12, 1.7.1–1.7.6, 2.1.1–2.1.23, 2.2.1–2.2.6, 2.3.1.1, 2.3.2.1, 2.3.2.2, 2.3.3.1–2.3.3.3, 3.1.1–3.1.3, 3.2.1–3.2.7, 3.3.1.1–3.3.1.19, 3.3.2.1–3.3.2.8, 4.1.1–4.1.5, 7.1.12 (136) |
| 21(2)(f) | Policies and procedures to assess the effectiveness of cybersecurity risk-management measures | — |
| 21(2)(g) | Basic cyber hygiene practices and cybersecurity training | — |
| 21(2)(h) | Policies and procedures regarding the use of cryptography and, where appropriate, encryption | 5.1.7, 5.1.13, 5.1.17 (3) |
| 21(2)(i) | Human resources security, access control policies and asset management | 1.1.1.10, 1.3.1.1–1.3.1.4, 1.4.1, 1.4.2, 1.6.1–1.6.12, 2.4.1.1–2.4.1.9, 2.4.2.1, 5.1.1–5.1.6, 5.1.8–5.1.12, 5.1.14–5.1.16, 5.1.18–5.1.24, 5.2.1–5.2.7, 5.3.1.1–5.3.1.4, 5.3.2.1–5.3.2.4, 5.3.3.1.1, 5.3.3.1.2, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4, 5.4.1.1–5.4.1.6, 5.4.2.1–5.4.2.8, 5.4.3.2, 5.4.3.3, 7.1.1–7.1.11, 7.1.13, 7.2.1–7.2.11 (118) |
| 21(2)(j) | Use of multi-factor or continuous authentication, secured voice/video/text communications, and secured emergency communication systems | — |

## SOC 2 Trust Services Criteria (38 criteria)

This table covers Security (CC1 to CC9), Availability (A1) and Confidentiality (C1). Processing Integrity (PI1) and Privacy (P1 to P8) are not mapped. The clauses and controls are ISO/IEC 27001:2022. Their design status is in [`soa.md`](soa.md).

A mapping doesn't show that a control works. For a Type II report, an auditor also needs evidence that each control operated during the whole period.

**CC1: Control environment**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls | CIS recommendations |
|---|---|---|---|---|
| CC1.1 | The entity shows a commitment to integrity and ethical values. | 5.1, 5.2 | A.5.4, A.6.2, A.6.4, A.6.6 | — |
| CC1.2 | Those charged with governance are independent of management and oversee internal control. | 5.1, 9.2, 9.3 | A.5.4, A.5.35 | — |
| CC1.3 | Management sets structures, reporting lines, authorities, and responsibilities, under oversight. | 5.3 | A.5.2, A.5.3 | — |
| CC1.4 | The entity attracts, develops, and keeps competent people. | 7.1, 7.2, 7.3 | A.6.1, A.6.2, A.6.3 | — |
| CC1.5 | The entity holds people accountable for their internal control duties. | 5.3, 7.3 | A.5.2, A.5.4, A.6.4 | — |

**CC2: Communication and information**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls | CIS recommendations |
|---|---|---|---|---|
| CC2.1 | The entity gets and uses relevant, good-quality information to support internal control. | 7.5, 9.1 | A.5.9, A.5.33, A.8.15, A.8.17 | 2.3.1.1, 2.3.2.1, 2.3.2.2, 2.3.3.1–2.3.3.3, 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.4, 6.1.2.6, 6.1.2.7, 6.1.3.1 (20) |
| CC2.2 | The entity communicates internal control objectives and responsibilities inside the entity. | 7.3, 7.4 | A.5.1, A.5.2, A.5.4, A.6.3, A.6.8 | — |
| CC2.3 | The entity communicates with external parties about matters that affect internal control. | 4.2, 7.4 | A.5.5, A.5.6, A.5.14, A.5.20, A.5.26, A.6.6, A.6.8 | — |

**CC3: Risk assessment**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls | CIS recommendations |
|---|---|---|---|---|
| CC3.1 | The entity specifies objectives clearly enough to identify and assess risks. | 4.1, 4.2, 4.3, 6.1.2, 6.2 | A.5.31 | — |
| CC3.2 | The entity identifies and analyzes risks to its objectives. | 6.1.2, 8.2 | A.5.7, A.5.9, A.5.19 | — |
| CC3.3 | The entity considers the potential for fraud when it assesses risks. | 6.1.2, 8.2 | A.5.3, A.5.14, A.5.33, A.5.35, A.8.2, A.8.15 | 2.4.1.1–2.4.1.9, 2.4.2.1, 5.1.5, 5.1.22, 5.2.1–5.2.7, 5.4.2.1–5.4.2.8, 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.4, 6.1.2.6, 6.1.2.7, 6.1.3.1 (40) |
| CC3.4 | The entity identifies and assesses changes that can affect internal control. | 4.1, 6.3, 8.2 | A.5.7, A.5.8 | — |

**CC4: Monitoring activities**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls | CIS recommendations |
|---|---|---|---|---|
| CC4.1 | The entity does ongoing and separate evaluations of its internal control. | 9.1, 9.2 | A.5.35, A.5.36, A.8.34 | — |
| CC4.2 | The entity communicates control deficiencies in time to the parties that correct them. | 9.3, 10.2 | A.5.36 | — |

**CC5: Control activities**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls | CIS recommendations |
|---|---|---|---|---|
| CC5.1 | The entity selects and develops control activities that reduce risks to acceptable levels. | 6.1.3, 8.3 | A.5.1 | — |
| CC5.2 | The entity selects and develops general control activities over technology. | 6.1.3 | A.5.15, A.8.9, A.8.25, A.8.32 | 1.1.1.1–1.1.1.9, 1.1.1.11, 1.1.2.1.1–1.1.2.1.4, 1.1.2.2.1–1.1.2.2.4, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.2–1.1.2.5.4, 1.1.2.6.2–1.1.2.6.4, 1.1.2.7.2–1.1.2.7.4, 1.5.1, 1.5.3, 1.5.5–1.5.9, 1.7.1–1.7.6, 2.1.1–2.1.23, 7.1.12 (64) |
| CC5.3 | The entity deploys control activities through policies and procedures. | 5.2, 7.5 | A.5.1, A.5.37 | — |

**CC6: Logical and physical access controls**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls | CIS recommendations |
|---|---|---|---|---|
| CC6.1 | The entity uses logical access security software, infrastructure, and architecture to protect information assets. | — | A.5.9, A.5.15, A.8.2, A.8.3, A.8.4, A.8.5, A.8.18, A.8.20, A.8.22, A.8.24 | 1.3.1.1–1.3.1.4, 1.4.1, 1.4.2, 1.6.1–1.6.12, 2.4.1.1–2.4.1.9, 2.4.2.1, 3.1.1–3.1.3, 3.2.1–3.2.7, 3.3.1.1–3.3.1.19, 3.3.2.1–3.3.2.8, 4.1.1–4.1.5, 5.1.1–5.1.24, 5.2.1–5.2.7, 5.3.2.2, 5.3.3.1.1, 5.3.3.1.2, 5.4.2.1–5.4.2.8, 5.4.3.2, 5.4.3.3, 7.1.1–7.1.11, 7.1.13, 7.2.9–7.2.11 (126) |
| CC6.2 | The entity registers and authorizes users before it issues credentials, and removes credentials when access is no longer authorized. | — | A.5.11, A.5.16, A.5.17, A.5.18 | 5.3.1.1–5.3.1.4, 5.3.2.1, 5.3.2.3, 5.3.2.4, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4, 5.4.1.1–5.4.1.6, 7.2.1–7.2.8 (35) |
| CC6.3 | The entity grants, changes, and removes access by role, with least privilege and segregation of duties. | — | A.5.3, A.5.15, A.5.18, A.8.2 | 2.4.1.1–2.4.1.9, 2.4.2.1, 5.1.5, 5.1.22, 5.2.1–5.2.7, 5.4.2.1–5.4.2.8 (26) |
| CC6.4 | The entity restricts physical access to facilities and protected assets to authorized people. | — | A.7.1, A.7.2, A.7.3, A.7.4, A.7.6 | — |
| CC6.5 | The entity ends protections over physical assets only after their data and software can no longer be read or recovered. | — | A.7.10, A.7.14, A.8.10 | 1.1.1.10 (1) |
| CC6.6 | The entity protects against threats from outside its system boundaries. | — | A.6.7, A.8.1, A.8.5, A.8.20, A.8.21, A.8.22, A.8.23 | 1.4.1, 1.4.2, 1.6.1–1.6.12, 3.1.1–3.1.3, 3.2.1–3.2.7, 3.3.1.1–3.3.1.19, 3.3.2.1–3.3.2.8, 4.1.1–4.1.5, 5.1.6, 5.1.8–5.1.12, 5.1.14–5.1.16, 5.1.18–5.1.21, 5.1.23, 5.1.24, 5.3.2.2, 5.3.3.1.1, 5.3.3.1.2, 5.4.3.2 (74) |
| CC6.7 | The entity restricts and protects the transmission, movement, and removal of information. | — | A.5.14, A.7.9, A.7.10, A.8.1, A.8.12, A.8.24 | 1.1.1.10, 1.5.4, 1.5.10–1.5.12, 5.1.7, 5.1.13, 5.1.17 (8) |
| CC6.8 | The entity prevents or detects unauthorized or malicious software, and acts on it. | — | A.8.7, A.8.19 | 1.2.1.1–1.2.1.15, 2.2.1–2.2.6 (20) |

**CC7: System operations**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls | CIS recommendations |
|---|---|---|---|---|
| CC7.1 | The entity detects configuration changes that introduce vulnerabilities, and its exposure to newly found vulnerabilities. | — | A.5.7, A.8.8, A.8.9 | 1.1.1.1–1.1.1.9, 1.1.1.11, 1.1.2.1.1–1.1.2.1.4, 1.1.2.2.1–1.1.2.2.4, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.2–1.1.2.5.4, 1.1.2.6.2–1.1.2.6.4, 1.1.2.7.2–1.1.2.7.4, 1.2.2.1, 1.5.1, 1.5.3, 1.5.5–1.5.9, 1.7.1–1.7.6, 2.1.1–2.1.23, 7.1.12 (65) |
| CC7.2 | The entity monitors system components for anomalies that indicate malicious acts, natural disasters, or errors, and analyzes them to find security events. | — | A.7.4, A.8.15, A.8.16 | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1, 6.3.1, 6.3.2 (17) |
| CC7.3 | The entity evaluates security events to decide whether they are incidents, and acts to prevent or address the resulting failures. | — | A.5.25, A.5.26, A.6.8 | — |
| CC7.4 | The entity responds to security incidents with a defined program to understand, contain, remediate, and communicate them. | — | A.5.5, A.5.24, A.5.26, A.5.28 | — |
| CC7.5 | The entity recovers from security incidents. | — | A.5.26, A.5.27, A.5.29, A.8.13 | — |

**CC8: Change management**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls | CIS recommendations |
|---|---|---|---|---|
| CC8.1 | The entity authorizes, designs, develops or acquires, configures, documents, tests, approves, and implements changes to infrastructure, data, software, and procedures. | 6.3 | A.5.8, A.8.9, A.8.25, A.8.26, A.8.27, A.8.28, A.8.29, A.8.31, A.8.32, A.8.33 | 1.1.1.1–1.1.1.9, 1.1.1.11, 1.1.2.1.1–1.1.2.1.4, 1.1.2.2.1–1.1.2.2.4, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.2–1.1.2.5.4, 1.1.2.6.2–1.1.2.6.4, 1.1.2.7.2–1.1.2.7.4, 1.5.1, 1.5.3, 1.5.5–1.5.9, 1.7.1–1.7.6, 2.1.1–2.1.23, 7.1.12 (64) |

**CC9: Risk mitigation**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls | CIS recommendations |
|---|---|---|---|---|
| CC9.1 | The entity reduces risks from potential business disruptions. | 6.1.3 | A.5.29, A.5.30, A.8.13, A.8.14 | — |
| CC9.2 | The entity assesses and manages risks from vendors and business partners. | — | A.5.19, A.5.20, A.5.21, A.5.22, A.5.23, A.8.30 | — |

**A1: Availability**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls | CIS recommendations |
|---|---|---|---|---|
| A1.1 | The entity monitors and evaluates capacity and use of system components, to manage demand and add capacity. | — | A.8.6 | — |
| A1.2 | The entity designs, operates, maintains, and monitors environmental protections, software, backup processes, and recovery infrastructure. | — | A.5.30, A.7.5, A.7.8, A.7.11, A.7.12, A.7.13, A.8.13, A.8.14 | — |
| A1.3 | The entity tests its recovery plan procedures. | — | A.5.30, A.8.13 | — |

**C1: Confidentiality**

| Criterion | Our short wording | ISO 27001 clauses | Annex A controls | CIS recommendations |
|---|---|---|---|---|
| C1.1 | The entity identifies and keeps confidential information to meet its confidentiality objectives. | — | A.5.10, A.5.12, A.5.13, A.5.33, A.6.5, A.6.6, A.7.7, A.8.11 | — |
| C1.2 | The entity disposes of confidential information to meet its confidentiality objectives. | — | A.5.33, A.7.14, A.8.10 | — |

**What the mapping leaves open**

- CC1.2 is only partly met. It asks for oversight that is independent of management, and the templates describe a GmbH without an independent oversight body. An advisory board with independent members would close this.
- A.5.32 (intellectual property rights) and A.5.34 (privacy and protection of PII) relate to none of the 38 criteria. A.5.34 belongs to the Privacy category.

## PCI DSS v4.0.1 (all 312 numbered items)

Section headings and mapped requirements carry our own short wording. Other requirements show their number only; the text is in the standard.

**Requirement 1: Network security controls**

| Item | Our short wording | CIS recommendations |
|---|---|---|
| 1.1 | *Section:* Processes and roles for network security controls | — |
| 1.1.1 |  | — |
| 1.1.2 |  | — |
| 1.2 | *Section:* Network security controls set up and kept current | — |
| 1.2.1 | Rule set configuration standards | 4.1.1–4.1.5 (4) |
| 1.2.2 |  | — |
| 1.2.3 |  | — |
| 1.2.4 |  | — |
| 1.2.5 |  | — |
| 1.2.6 |  | — |
| 1.2.7 |  | — |
| 1.2.8 |  | — |
| 1.3 | *Section:* Access to and from the cardholder data environment restricted | — |
| 1.3.1 | Inbound traffic restricted | 4.1.1–4.1.5 (4) |
| 1.3.2 | Outbound traffic restricted | 4.1.1–4.1.5 (4) |
| 1.3.3 |  | — |
| 1.4 | *Section:* Connections between trusted and untrusted networks controlled | — |
| 1.4.1 |  | — |
| 1.4.2 | Untrusted inbound traffic limited | 4.1.1–4.1.5 (4) |
| 1.4.3 | Anti-spoofing | 3.3.1.1–3.3.1.19, 3.3.2.1–3.3.2.8 (27) |
| 1.4.4 |  | — |
| 1.4.5 |  | — |
| 1.5 | *Section:* Risks from devices that connect to both untrusted networks and the CDE | — |
| 1.5.1 | Security controls on devices that connect to untrusted networks | 4.1.1–4.1.5 (4) |

**Requirement 2: Secure configurations**

| Item | Our short wording | CIS recommendations |
|---|---|---|
| 2.1 | *Section:* Processes and roles for secure configuration | — |
| 2.1.1 |  | — |
| 2.1.2 |  | — |
| 2.2 | *Section:* System components configured and managed securely | — |
| 2.2.1 | Configuration standards | 1.2.1.1–1.2.1.15 (14) |
| 2.2.2 | Vendor default accounts | 5.4.2.1–5.4.2.8 (8) |
| 2.2.3 |  | — |
| 2.2.4 | Only necessary services and functions enabled | 1.1.1.1–1.1.1.11, 1.7.1–1.7.6, 2.1.1–2.1.23, 2.2.1–2.2.6, 3.1.1–3.1.3, 3.2.1–3.2.7 (52) |
| 2.2.5 | Insecure services justified and secured | 2.1.1–2.1.23 (22) |
| 2.2.6 | Security parameters set to prevent misuse | 1.1.2.1.1–1.1.2.1.4, 1.1.2.2.1–1.1.2.2.4, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.2–1.1.2.5.4, 1.1.2.6.2–1.1.2.6.4, 1.1.2.7.2–1.1.2.7.4, 1.3.1.1–1.3.1.4, 1.4.1, 1.4.2, 1.5.1–1.5.12, 3.3.1.1–3.3.1.19, 3.3.2.1–3.3.2.8, 5.4.3.2, 5.4.3.3, 7.1.1–7.1.13 (79) |
| 2.2.7 | Non-console admin access encrypted | 5.1.1–5.1.24 (24) |
| 2.3 | *Section:* Wireless environments secured | — |
| 2.3.1 |  | — |
| 2.3.2 |  | — |

**Requirement 3: Stored account data**

| Item | Our short wording | CIS recommendations |
|---|---|---|
| 3.1 | *Section:* Processes and roles for stored account data | — |
| 3.1.1 |  | — |
| 3.1.2 |  | — |
| 3.2 | *Section:* Minimal storage of account data | — |
| 3.2.1 |  | — |
| 3.3 | *Section:* No sensitive authentication data after authorisation | — |
| 3.3.1 |  | — |
| 3.3.1.1 |  | — |
| 3.3.1.2 |  | — |
| 3.3.1.3 |  | — |
| 3.3.2 |  | — |
| 3.3.3 |  | — |
| 3.4 | *Section:* Restricted display and copying of PAN | — |
| 3.4.1 |  | — |
| 3.4.2 |  | — |
| 3.5 | *Section:* PAN secured where stored | — |
| 3.5.1 |  | — |
| 3.5.1.1 |  | — |
| 3.5.1.2 |  | — |
| 3.5.1.3 |  | — |
| 3.6 | *Section:* Keys that protect stored data secured | — |
| 3.6.1 |  | — |
| 3.6.1.1 |  | — |
| 3.6.1.2 |  | — |
| 3.6.1.3 |  | — |
| 3.6.1.4 |  | — |
| 3.7 | *Section:* Key management processes | — |
| 3.7.1 |  | — |
| 3.7.2 |  | — |
| 3.7.3 |  | — |
| 3.7.4 |  | — |
| 3.7.5 |  | — |
| 3.7.6 |  | — |
| 3.7.7 |  | — |
| 3.7.8 |  | — |
| 3.7.9 |  | — |

**Requirement 4: Cryptography for cardholder data in transit**

| Item | Our short wording | CIS recommendations |
|---|---|---|
| 4.1 | *Section:* Processes and roles for cryptography in transit | — |
| 4.1.1 |  | — |
| 4.1.2 |  | — |
| 4.2 | *Section:* PAN protected in transit | — |
| 4.2.1 |  | — |
| 4.2.1.1 |  | — |
| 4.2.1.2 |  | — |
| 4.2.2 |  | — |

**Requirement 5: Protection from malware**

| Item | Our short wording | CIS recommendations |
|---|---|---|
| 5.1 | *Section:* Processes and roles for anti-malware | — |
| 5.1.1 |  | — |
| 5.1.2 |  | — |
| 5.2 | *Section:* Malware prevented or detected | — |
| 5.2.1 |  | — |
| 5.2.2 |  | — |
| 5.2.3 |  | — |
| 5.2.3.1 |  | — |
| 5.3 | *Section:* Anti-malware active and monitored | — |
| 5.3.1 |  | — |
| 5.3.2 |  | — |
| 5.3.2.1 |  | — |
| 5.3.3 |  | — |
| 5.3.4 |  | — |
| 5.3.5 |  | — |
| 5.4 | *Section:* Anti-phishing | — |
| 5.4.1 |  | — |

**Requirement 6: Secure systems and software**

| Item | Our short wording | CIS recommendations |
|---|---|---|
| 6.1 | *Section:* Processes and roles for secure systems and software | — |
| 6.1.1 |  | — |
| 6.1.2 |  | — |
| 6.2 | *Section:* Secure development of bespoke software | — |
| 6.2.1 |  | — |
| 6.2.2 |  | — |
| 6.2.3 |  | — |
| 6.2.3.1 |  | — |
| 6.2.4 |  | — |
| 6.3 | *Section:* Vulnerabilities identified and addressed | — |
| 6.3.1 |  | — |
| 6.3.2 |  | — |
| 6.3.3 | Security patches installed | 1.2.1.1–1.2.1.15, 1.2.2.1 (15) |
| 6.4 | *Section:* Internet-facing web apps defended | — |
| 6.4.1 |  | — |
| 6.4.2 |  | — |
| 6.4.3 |  | — |
| 6.5 | *Section:* Changes managed securely | — |
| 6.5.1 |  | — |
| 6.5.2 |  | — |
| 6.5.3 |  | — |
| 6.5.4 |  | — |
| 6.5.5 |  | — |
| 6.5.6 |  | — |

**Requirement 7: Access limited by business need to know**

| Item | Our short wording | CIS recommendations |
|---|---|---|
| 7.1 | *Section:* Processes and roles for access control | — |
| 7.1.1 |  | — |
| 7.1.2 |  | — |
| 7.2 | *Section:* Access defined and assigned appropriately | — |
| 7.2.1 | Access control model | 2.4.1.1–2.4.1.9, 2.4.2.1, 5.1.1–5.1.24, 7.1.1–7.1.13, 7.2.1–7.2.11 (58) |
| 7.2.2 | Least privilege for users and privileged users | 5.2.1–5.2.7, 5.4.2.1–5.4.2.8 (14) |
| 7.2.3 |  | — |
| 7.2.4 |  | — |
| 7.2.5 |  | — |
| 7.2.5.1 |  | — |
| 7.2.6 |  | — |
| 7.3 | *Section:* Access managed through access control systems | — |
| 7.3.1 |  | — |
| 7.3.2 |  | — |
| 7.3.3 |  | — |

**Requirement 8: User identification and authentication**

| Item | Our short wording | CIS recommendations |
|---|---|---|
| 8.1 | *Section:* Processes and roles for identification and authentication | — |
| 8.1.1 |  | — |
| 8.1.2 |  | — |
| 8.2 | *Section:* User IDs and accounts managed over their lifecycle | — |
| 8.2.1 | Unique user IDs | 5.4.2.1–5.4.2.8, 7.2.1–7.2.11 (19) |
| 8.2.2 |  | — |
| 8.2.3 |  | — |
| 8.2.4 |  | — |
| 8.2.5 |  | — |
| 8.2.6 | Inactive accounts removed or disabled | 5.4.1.1–5.4.1.6 (5) |
| 8.2.7 |  | — |
| 8.2.8 | Idle session timeout | 5.1.1–5.1.24, 5.4.3.2, 5.4.3.3 (26) |
| 8.3 | *Section:* Strong authentication | — |
| 8.3.1 | Authentication factor for every user | 5.3.1.1–5.3.1.4, 5.3.2.1–5.3.2.4, 5.3.3.1.1, 5.3.3.1.2, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4 (25) |
| 8.3.2 | Authentication factors unreadable in storage and transit | 5.3.1.1–5.3.1.4, 5.3.2.1–5.3.2.4, 5.3.3.1.1, 5.3.3.1.2, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4 (25) |
| 8.3.3 |  | — |
| 8.3.4 | Lockout after failed attempts | 5.1.1–5.1.24, 5.3.1.1–5.3.1.4, 5.3.2.1–5.3.2.4, 5.3.3.1.1, 5.3.3.1.2, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4 (49) |
| 8.3.5 |  | — |
| 8.3.6 | Password length and complexity | 5.3.1.1–5.3.1.4, 5.3.2.1–5.3.2.4, 5.3.3.1.1, 5.3.3.1.2, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4 (25) |
| 8.3.7 | Password reuse | 5.3.1.1–5.3.1.4, 5.3.2.1–5.3.2.4, 5.3.3.1.1, 5.3.3.1.2, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4 (25) |
| 8.3.8 |  | — |
| 8.3.9 | Password change or dynamic analysis | 5.4.1.1–5.4.1.6 (5) |
| 8.3.10 |  | — |
| 8.3.10.1 |  | — |
| 8.3.11 |  | — |
| 8.4 | *Section:* MFA for access into the CDE | — |
| 8.4.1 |  | — |
| 8.4.2 |  | — |
| 8.4.3 |  | — |
| 8.5 | *Section:* MFA systems configured against misuse | — |
| 8.5.1 |  | — |
| 8.6 | *Section:* Application and system accounts managed | — |
| 8.6.1 |  | — |
| 8.6.2 |  | — |
| 8.6.3 |  | — |

**Requirement 9: Physical access**

| Item | Our short wording | CIS recommendations |
|---|---|---|
| 9.1 | *Section:* Processes and roles for physical access | — |
| 9.1.1 |  | — |
| 9.1.2 |  | — |
| 9.2 | *Section:* Physical entry controls | — |
| 9.2.1 |  | — |
| 9.2.1.1 |  | — |
| 9.2.2 |  | — |
| 9.2.3 |  | — |
| 9.2.4 |  | — |
| 9.3 | *Section:* Personnel and visitor access | — |
| 9.3.1 |  | — |
| 9.3.1.1 |  | — |
| 9.3.2 |  | — |
| 9.3.3 |  | — |
| 9.3.4 |  | — |
| 9.4 | *Section:* Handling of media with card data | — |
| 9.4.1 |  | — |
| 9.4.1.1 |  | — |
| 9.4.1.2 |  | — |
| 9.4.2 |  | — |
| 9.4.3 |  | — |
| 9.4.4 |  | — |
| 9.4.5 |  | — |
| 9.4.5.1 |  | — |
| 9.4.6 |  | — |
| 9.4.7 |  | — |
| 9.5 | *Section:* Point-of-interaction devices protected | — |
| 9.5.1 |  | — |
| 9.5.1.1 |  | — |
| 9.5.1.2 |  | — |
| 9.5.1.3 |  | — |

**Requirement 10: Logging and monitoring**

| Item | Our short wording | CIS recommendations |
|---|---|---|
| 10.1 | *Section:* Processes and roles for logging and monitoring | — |
| 10.1.1 |  | — |
| 10.1.2 |  | — |
| 10.2 | *Section:* Audit logs implemented | — |
| 10.2.1 | Audit logs enabled | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1 (15) |
| 10.2.1.1 |  | — |
| 10.2.1.2 | Administrative actions logged | 5.2.1–5.2.7 (6) |
| 10.2.1.3 |  | — |
| 10.2.1.4 |  | — |
| 10.2.1.5 |  | — |
| 10.2.1.6 |  | — |
| 10.2.1.7 |  | — |
| 10.2.2 | Audit log details | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1 (15) |
| 10.3 | *Section:* Audit logs protected | — |
| 10.3.1 | Read access to logs limited | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1 (15) |
| 10.3.2 | Log files protected from modification | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1 (15) |
| 10.3.3 | Logs backed up to a central server | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1 (15) |
| 10.3.4 | Integrity monitoring on logs | 6.3.1, 6.3.2 (2) |
| 10.4 | *Section:* Audit logs reviewed | — |
| 10.4.1 |  | — |
| 10.4.1.1 |  | — |
| 10.4.2 |  | — |
| 10.4.2.1 |  | — |
| 10.4.3 |  | — |
| 10.5 | *Section:* Audit log history retained | — |
| 10.5.1 | Log retention | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1 (15) |
| 10.6 | *Section:* Time synchronisation | — |
| 10.6.1 | Clocks synchronised | 2.3.1.1, 2.3.2.1, 2.3.2.2, 2.3.3.1–2.3.3.3 (6) |
| 10.6.2 | Correct time settings | 2.3.1.1, 2.3.2.1, 2.3.2.2, 2.3.3.1–2.3.3.3 (6) |
| 10.6.3 | Time settings protected | 2.3.1.1, 2.3.2.1, 2.3.2.2, 2.3.3.1–2.3.3.3 (6) |
| 10.7 | *Section:* Critical control failures handled | — |
| 10.7.1 |  | — |
| 10.7.2 |  | — |
| 10.7.3 |  | — |

**Requirement 11: Regular security testing**

| Item | Our short wording | CIS recommendations |
|---|---|---|
| 11.1 | *Section:* Processes and roles for security testing | — |
| 11.1.1 |  | — |
| 11.1.2 |  | — |
| 11.2 | *Section:* Wireless access points monitored | — |
| 11.2.1 |  | — |
| 11.2.2 |  | — |
| 11.3 | *Section:* Vulnerability scans | — |
| 11.3.1 |  | — |
| 11.3.1.1 |  | — |
| 11.3.1.2 |  | — |
| 11.3.1.3 |  | — |
| 11.3.2 |  | — |
| 11.3.2.1 |  | — |
| 11.4 | *Section:* Penetration testing | — |
| 11.4.1 |  | — |
| 11.4.2 |  | — |
| 11.4.3 |  | — |
| 11.4.4 |  | — |
| 11.4.5 |  | — |
| 11.4.6 |  | — |
| 11.4.7 |  | — |
| 11.5 | *Section:* Intrusion and file-change detection | — |
| 11.5.1 |  | — |
| 11.5.1.1 |  | — |
| 11.5.2 | Change-detection mechanism | 6.3.1, 6.3.2 (2) |
| 11.6 | *Section:* Payment page change detection | — |
| 11.6.1 |  | — |

**Requirement 12: Policies and programmes**

| Item | Our short wording | CIS recommendations |
|---|---|---|
| 12.1 | *Section:* Information security policy | — |
| 12.1.1 |  | — |
| 12.1.2 |  | — |
| 12.1.3 |  | — |
| 12.1.4 |  | — |
| 12.2 | *Section:* Acceptable use policies | — |
| 12.2.1 |  | — |
| 12.3 | *Section:* Risk management for the CDE | — |
| 12.3.1 |  | — |
| 12.3.2 |  | — |
| 12.3.3 |  | — |
| 12.3.4 |  | — |
| 12.4 | *Section:* PCI DSS compliance management | — |
| 12.4.1 |  | — |
| 12.4.2 |  | — |
| 12.4.2.1 |  | — |
| 12.5 | *Section:* PCI DSS scope | — |
| 12.5.1 |  | — |
| 12.5.2 |  | — |
| 12.5.2.1 |  | — |
| 12.5.3 |  | — |
| 12.6 | *Section:* Security awareness | — |
| 12.6.1 |  | — |
| 12.6.2 |  | — |
| 12.6.3 |  | — |
| 12.6.3.1 |  | — |
| 12.6.3.2 |  | — |
| 12.7 | *Section:* Personnel screening | — |
| 12.7.1 |  | — |
| 12.8 | *Section:* Third-party service provider risk | — |
| 12.8.1 |  | — |
| 12.8.2 |  | — |
| 12.8.3 |  | — |
| 12.8.4 |  | — |
| 12.8.5 |  | — |
| 12.9 | *Section:* Providers support their customers' compliance | — |
| 12.9.1 |  | — |
| 12.9.2 |  | — |
| 12.10 | *Section:* Incident response | — |
| 12.10.1 |  | — |
| 12.10.2 |  | — |
| 12.10.3 |  | — |
| 12.10.4 |  | — |
| 12.10.4.1 |  | — |
| 12.10.5 |  | — |
| 12.10.6 |  | — |
| 12.10.7 |  | — |

## BSI IT-Grundschutz-Kompendium, Edition 2023

Source: https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Grundschutz/IT-GS-Kompendium/XML_Kompendium_2023.xml?__blob=publicationFile (BSI). All 111 modules are listed. The server modules SYS.1.1, SYS.1.3, OPS.1.1.3, OPS.1.1.5 are also listed requirement by requirement further down. Grundschutz++ shows the target controls of BSI's draft mapping (status draft, 2026-07-21).

| Module | Title | CIS recommendations | Grundschutz++ (BSI draft mapping) |
|---|---|---|---|
| APP.1.1 | Office-Produkte | — | 17 controls |
| APP.1.2 | Webbrowser | — | 18 controls |
| APP.1.4 | Mobile Anwendungen (Apps) | — | 9 controls |
| APP.2.1 | Allgemeiner Verzeichnisdienst | — | 2 controls |
| APP.2.2 | Active Directory Domain Services | — | 4 controls |
| APP.2.3 | OpenLDAP | — | — |
| APP.3.1 | Webanwendungen und Webservices | — | 15 controls |
| APP.3.2 | Webserver | — | 26 controls |
| APP.3.3 | Fileserver | — | 5 controls |
| APP.3.4 | Samba | — | 3 controls |
| APP.3.6 | DNS-Server | — | 12 controls |
| APP.4.2 | SAP-ERP-System | — | 11 controls |
| APP.4.3 | Relationale Datenbanken | — | 11 controls |
| APP.4.4 | Kubernetes | — | 8 controls |
| APP.4.6 | SAP ABAP-Programmierung | — | 3 controls |
| APP.5.2 | Microsoft Exchange und Outlook | — | 2 controls |
| APP.5.3 | Allgemeiner E-Mail-Client und -Server | — | 6 controls |
| APP.5.4 | Unified Communications und Collaboration (UCC) | — | 4 controls |
| APP.6 | Allgemeine Software | — | 11 controls |
| APP.7 | Entwicklung von Individualsoftware | — | 2 controls |
| CON.1 | Kryptokonzept | — | 5 controls |
| CON.2 | Datenschutz | — | — |
| CON.3 | Datensicherungskonzept | — | — |
| CON.6 | Löschen und Vernichten | — | — |
| CON.7 | Informationssicherheit auf Auslandsreisen | — | 3 controls |
| CON.8 | Software-Entwicklung | — | 20 controls |
| CON.9 | Informationsaustausch | — | 1 controls |
| CON.10 | Entwicklung von Webanwendungen | — | 10 controls |
| CON.11.1 | Geheimschutz VS-NUR FÜR DEN DIENSTGEBRAUCH (VS-NfD) | — | 7 controls |
| DER.1 | Detektion von sicherheitsrelevanten Ereignissen | — | 20 controls |
| DER.2.1 | Behandlung von Sicherheitsvorfällen | — | 15 controls |
| DER.2.2 | Vorsorge für die IT-Forensik | — | 3 controls |
| DER.2.3 | Bereinigung weitreichender Sicherheitsvorfälle | — | 2 controls |
| DER.3.1 | Audits und Revisionen | — | 14 controls |
| DER.3.2 | Revisionen auf Basis des Leitfadens IS-Revision | — | 11 controls |
| DER.4 | Notfallmanagement | — | 6 controls |
| IND.1 | Prozessleit- und Automatisierungstechnik | — | 35 controls |
| IND.2.1 | Allgemeine ICS-Komponente | — | 8 controls |
| IND.2.2 | Speicherprogrammierbare Steuerung (SPS) | — | — |
| IND.2.3 | Sensoren und Aktoren | — | — |
| IND.2.4 | Maschine | — | 3 controls |
| IND.2.7 | Safety Instrumented Systems | — | 5 controls |
| IND.3.2 | Fernwartung im industriellen Umfeld | — | 4 controls |
| INF.1 | Allgemeines Gebäude | — | 1 controls |
| INF.2 | Rechenzentrum sowie Serverraum | — | 3 controls |
| INF.5 | Raum sowie Schrank für technische Infrastruktur | — | — |
| INF.6 | Datenträgerarchiv | — | — |
| INF.7 | Büroarbeitsplatz | — | — |
| INF.8 | Häuslicher Arbeitsplatz | — | 2 controls |
| INF.9 | Mobiler Arbeitsplatz | — | — |
| INF.10 | Besprechungs-, Veranstaltungs- und Schulungsräume | — | 14 controls |
| INF.11 | Allgemeines Fahrzeug | — | 1 controls |
| INF.12 | Verkabelung | — | 4 controls |
| INF.13 | Technisches Gebäudemanagement | — | 25 controls |
| INF.14 | Gebäudeautomation | — | 8 controls |
| ISMS.1 | Sicherheitsmanagement | — | 26 controls |
| NET.1.1 | Netzarchitektur und -design | — | 33 controls |
| NET.1.2 | Netzmanagement | — | 21 controls |
| NET.2.1 | WLAN-Betrieb | — | 9 controls |
| NET.2.2 | WLAN-Nutzung | — | 4 controls |
| NET.3.1 | Router und Switches | — | 19 controls |
| NET.3.2 | Firewall | — | 36 controls |
| NET.3.3 | VPN | — | 4 controls |
| NET.3.4 | Network Access Control | — | 20 controls |
| NET.4.1 | TK-Anlagen | — | 2 controls |
| NET.4.2 | VoIP | — | 3 controls |
| NET.4.3 | Faxgeräte und Faxserver | — | — |
| OPS.1.1.1 | Allgemeiner IT-Betrieb | — | 22 controls |
| OPS.1.1.2 | Ordnungsgemäße IT-Administration | — | 11 controls |
| OPS.1.1.3 | Patch- und Änderungsmanagement | 1.2.1.1–1.2.1.15, 1.2.2.1 (15) | 21 controls |
| OPS.1.1.4 | Schutz vor Schadprogrammen | — | 4 controls |
| OPS.1.1.5 | Protokollierung | 2.3.1.1, 2.3.2.1, 2.3.2.2, 2.3.3.1–2.3.3.3, 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1 (21) | 15 controls |
| OPS.1.1.6 | Software-Tests und -Freigaben | — | 13 controls |
| OPS.1.1.7 | Systemmanagement | — | 19 controls |
| OPS.1.2.2 | Archivierung | — | 4 controls |
| OPS.1.2.4 | Telearbeit | — | — |
| OPS.1.2.5 | Fernwartung | — | 8 controls |
| OPS.1.2.6 | NTP-Zeitsynchronisation | — | 1 controls |
| OPS.2.2 | Cloud-Nutzung | — | 1 controls |
| OPS.2.3 | Nutzung von Outsourcing | — | 3 controls |
| OPS.3.2 | Anbieten von Outsourcing | — | 1 controls |
| ORP.1 | Organisation | — | 6 controls |
| ORP.2 | Personal | — | 13 controls |
| ORP.3 | Sensibilisierung und Schulung zur Informationssicherheit | — | 5 controls |
| ORP.4 | Identitäts- und Berechtigungsmanagement | — | — |
| ORP.5 | Compliance Management (Anforderungsmanagement) | — | 10 controls |
| SYS.1.1 | Allgemeiner Server | 1.1.1.1–1.1.1.11, 1.1.2.1.1–1.1.2.1.4, 1.1.2.2.1–1.1.2.2.4, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.2–1.1.2.5.4, 1.1.2.6.2–1.1.2.6.4, 1.1.2.7.2–1.1.2.7.4, 1.4.1, 1.4.2, 1.7.1–1.7.6, 2.1.1–2.1.23, 2.2.1–2.2.6, 2.4.1.1–2.4.1.9, 2.4.2.1, 3.1.1–3.1.3, 3.2.1–3.2.7, 3.3.1.1–3.3.1.19, 3.3.2.1–3.3.2.8, 4.1.1–4.1.5, 5.1.1–5.1.24, 5.2.1–5.2.7, 5.3.1.1–5.3.1.4, 5.3.2.1–5.3.2.4, 5.3.3.1.1, 5.3.3.1.2, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4, 5.4.1.1–5.4.1.6, 5.4.3.2, 5.4.3.3, 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1, 6.3.1, 6.3.2, 7.1.1–7.1.13 (208) | 25 controls |
| SYS.1.2.2 | Windows Server 2012 | — | — |
| SYS.1.2.3 | Windows Server | — | 2 controls |
| SYS.1.3 | Server unter Linux und Unix | 1.1.1.1–1.1.1.11, 1.2.1.1–1.2.1.15, 1.3.1.1–1.3.1.4, 1.5.1–1.5.12, 5.1.1–5.1.24, 5.4.2.1–5.4.2.8, 7.2.1–7.2.11 (79) | — |
| SYS.1.5 | Virtualisierung | — | 13 controls |
| SYS.1.6 | Containerisierung | — | 5 controls |
| SYS.1.7 | IBM Z | — | 4 controls |
| SYS.1.8 | Speicherlösungen | — | 2 controls |
| SYS.1.9 | Terminalserver | — | 10 controls |
| SYS.2.1 | Allgemeiner Client | — | 17 controls |
| SYS.2.2.3 | Clients unter Windows | — | 2 controls |
| SYS.2.3 | Clients unter Linux und Unix | — | 2 controls |
| SYS.2.4 | Clients unter macOS | — | — |
| SYS.2.5 | Client-Virtualisierung | — | 10 controls |
| SYS.2.6 | Virtual Desktop Infrastructure | — | 4 controls |
| SYS.3.1 | Laptops | — | 1 controls |
| SYS.3.2.1 | Allgemeine Smartphones und Tablets | — | 4 controls |
| SYS.3.2.2 | Mobile Device Management (MDM) | — | 2 controls |
| SYS.3.2.3 | iOS (for Enterprise) | — | — |
| SYS.3.2.4 | Android | — | 1 controls |
| SYS.3.3 | Mobiltelefon | — | 1 controls |
| SYS.4.1 | Drucker, Kopierer und Multifunktionsgeräte | — | 3 controls |
| SYS.4.3 | Eingebettete Systeme | — | 4 controls |
| SYS.4.4 | Allgemeines IoT-Gerät | — | 6 controls |
| SYS.4.5 | Wechseldatenträger | — | 3 controls |

### SYS.1.1 Allgemeiner Server

| Requirement | Title | Level | CIS recommendations |
|---|---|---|---|
| SYS.1.1.A1 | Zugriffsschutz und Nutzung | B | 5.2.1–5.2.7, 7.1.1–7.1.13 (19) |
| SYS.1.1.A2 | Authentisierung an Servern | B | 5.1.1–5.1.24, 5.3.1.1–5.3.1.4, 5.3.2.1–5.3.2.4, 5.3.3.1.1, 5.3.3.1.2, 5.3.3.2.1–5.3.3.2.8, 5.3.3.3.1–5.3.3.3.3, 5.3.3.4.1–5.3.3.4.4, 5.4.1.1–5.4.1.6 (54) |
| SYS.1.1.A3 | *withdrawn* | B | — |
| SYS.1.1.A4 | *withdrawn* | B | — |
| SYS.1.1.A5 | Schutz von Schnittstellen | B | 5.1.1–5.1.24 (24) |
| SYS.1.1.A6 | Deaktivierung nicht benötigter Dienste | B | 1.7.1–1.7.6, 2.1.1–2.1.23, 2.2.1–2.2.6, 3.1.1–3.1.3, 3.2.1–3.2.7 (44) |
| SYS.1.1.A7 | *withdrawn* | B | — |
| SYS.1.1.A8 | *withdrawn* | B | — |
| SYS.1.1.A9 | Einsatz von Virenschutz-Programmen auf Servern | B | — |
| SYS.1.1.A10 | Protokollierung | B | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1 (15) |
| SYS.1.1.A11 | Festlegung einer Sicherheitsrichtlinie für Server | S | — |
| SYS.1.1.A12 | Planung des Server-Einsatzes | S | — |
| SYS.1.1.A13 | Beschaffung von Servern | S | — |
| SYS.1.1.A14 | *withdrawn* | S | — |
| SYS.1.1.A15 | Unterbrechungsfreie und stabile Stromversorgung | S | — |
| SYS.1.1.A16 | Sichere Installation und Grundkonfiguration von Servern | S | 1.1.1.1–1.1.1.11, 1.1.2.1.1–1.1.2.1.4, 1.1.2.2.1–1.1.2.2.4, 1.1.2.3.2, 1.1.2.3.3, 1.1.2.4.2, 1.1.2.4.3, 1.1.2.5.2–1.1.2.5.4, 1.1.2.6.2–1.1.2.6.4, 1.1.2.7.2–1.1.2.7.4, 2.4.1.1–2.4.1.9, 2.4.2.1, 3.3.1.1–3.3.1.19, 3.3.2.1–3.3.2.8, 5.4.3.2, 5.4.3.3, 7.1.1–7.1.13 (81) |
| SYS.1.1.A17 | *withdrawn* | S | — |
| SYS.1.1.A18 | *withdrawn* | S | — |
| SYS.1.1.A19 | Einrichtung lokaler Paketfilter | S | 4.1.1–4.1.5 (4) |
| SYS.1.1.A20 | *withdrawn* | S | — |
| SYS.1.1.A21 | Betriebsdokumentation für Server | S | — |
| SYS.1.1.A22 | Einbindung in die Notfallplanung | S | — |
| SYS.1.1.A23 | Systemüberwachung und Monitoring von Servern | S | — |
| SYS.1.1.A24 | Sicherheitsprüfungen für Server | S | — |
| SYS.1.1.A25 | Geregelte Außerbetriebnahme eines Servers | S | — |
| SYS.1.1.A26 | *withdrawn* | H | — |
| SYS.1.1.A27 | Hostbasierte Angriffserkennung | H | 6.3.1, 6.3.2 (2) |
| SYS.1.1.A28 | Steigerung der Verfügbarkeit durch Redundanz | H | — |
| SYS.1.1.A29 | *withdrawn* | H | — |
| SYS.1.1.A30 | Ein Dienst pro Server | H | — |
| SYS.1.1.A31 | Einsatz von Ausführungskontrolle | H | — |
| SYS.1.1.A32 | *withdrawn* | H | — |
| SYS.1.1.A33 | Aktive Verwaltung der Wurzelzertifikate | H | — |
| SYS.1.1.A34 | Festplattenverschlüsselung | H | — |
| SYS.1.1.A35 | Erstellung und Pflege eines Betriebshandbuchs | S | — |
| SYS.1.1.A36 | Absicherung des Bootvorgangs | H | 1.4.1, 1.4.2 (2) |
| SYS.1.1.A37 | Kapselung von sicherheitskritischen Anwendungen und Betriebssystemkomponenten | S | — |
| SYS.1.1.A38 | Härtung des Host-Systems mittels Read-Only-Dateisystem | H | — |
| SYS.1.1.A39 | Zentrale Verwaltung der Sicherheitsrichtlinien von Servern | S | — |

### SYS.1.3 Server unter Linux und Unix

| Requirement | Title | Level | CIS recommendations |
|---|---|---|---|
| SYS.1.3.A1 | *withdrawn* | B | — |
| SYS.1.3.A2 | Sorgfältige Vergabe von IDs | B | 5.4.2.1–5.4.2.8, 7.2.1–7.2.11 (19) |
| SYS.1.3.A3 | Kein automatisches Einbinden von Wechsellaufwerken | B | — |
| SYS.1.3.A4 | Schutz vor Ausnutzung von Schwachstellen in Anwendungen | B | 1.5.1–1.5.12 (11) |
| SYS.1.3.A5 | Sichere Installation von Software-Paketen | B | 1.2.1.1–1.2.1.15 (14) |
| SYS.1.3.A6 | Verwaltung von Benutzenden und Gruppen | S | 5.4.2.1–5.4.2.8, 7.2.1–7.2.11 (19) |
| SYS.1.3.A7 | *withdrawn* | S | — |
| SYS.1.3.A8 | Verschlüsselter Zugriff über Secure Shell | S | 5.1.1–5.1.24 (24) |
| SYS.1.3.A9 | *withdrawn* | S | — |
| SYS.1.3.A10 | Verhinderung der Ausbreitung bei der Ausnutzung von Schwachstellen | S | 1.3.1.1–1.3.1.4 (3) |
| SYS.1.3.A11 | *withdrawn* | S | — |
| SYS.1.3.A12 | *withdrawn* | S | — |
| SYS.1.3.A13 | *withdrawn* | H | — |
| SYS.1.3.A14 | Verhinderung des Ausspähens von Informationen über das System und über Benutzende | H | — |
| SYS.1.3.A15 | *withdrawn* | H | — |
| SYS.1.3.A16 | Zusätzliche Verhinderung der Ausbreitung bei der Ausnutzung von Schwachstellen | H | — |
| SYS.1.3.A17 | Zusätzlicher Schutz des Kernels | H | 1.1.1.1–1.1.1.11, 1.5.1–1.5.12 (19) |

### OPS.1.1.3 Patch- und Änderungsmanagement

| Requirement | Title | Level | CIS recommendations |
|---|---|---|---|
| OPS.1.1.3.A1 | Konzept für das Patch- und Änderungsmanagement | B | — |
| OPS.1.1.3.A2 | Festlegung der Zuständigkeiten | B | — |
| OPS.1.1.3.A3 | Konfiguration von Autoupdate-Mechanismen | B | 1.2.2.1 (1) |
| OPS.1.1.3.A4 | *withdrawn* | S | — |
| OPS.1.1.3.A5 | Umgang mit Änderungsanforderungen | S | — |
| OPS.1.1.3.A6 | Abstimmung von Änderungsanforderungen | S | — |
| OPS.1.1.3.A7 | Integration des Änderungsmanagements in die Geschäftsprozesse | S | — |
| OPS.1.1.3.A8 | Sicherer Einsatz von Werkzeugen für das Patch- und Änderungsmanagement | S | — |
| OPS.1.1.3.A9 | Test- und Abnahmeverfahren für neue Hardware | S | — |
| OPS.1.1.3.A10 | Sicherstellung der Integrität und Authentizität von Softwarepaketen | S | 1.2.1.1–1.2.1.15 (14) |
| OPS.1.1.3.A11 | Kontinuierliche Dokumentation der Informationsverarbeitung | S | — |
| OPS.1.1.3.A12 | Einsatz von Werkzeugen beim Änderungsmanagement | H | — |
| OPS.1.1.3.A13 | Erfolgsmessung von Änderungsanforderungen | H | — |
| OPS.1.1.3.A14 | Synchronisierung innerhalb des Änderungsmanagements | H | — |
| OPS.1.1.3.A15 | Regelmäßige Aktualisierung von IT-Systemen und Software | B | 1.2.2.1 (1) |
| OPS.1.1.3.A16 | *withdrawn* | B | — |

### OPS.1.1.5 Protokollierung

| Requirement | Title | Level | CIS recommendations |
|---|---|---|---|
| OPS.1.1.5.A1 | Erstellung einer Sicherheitsrichtlinie für die Protokollierung | B | — |
| OPS.1.1.5.A2 | *withdrawn* | B | — |
| OPS.1.1.5.A3 | Konfiguration der Protokollierung auf System- und Netzebene | B | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1 (15) |
| OPS.1.1.5.A4 | Zeitsynchronisation der IT-Systeme | B | 2.3.1.1, 2.3.2.1, 2.3.2.2, 2.3.3.1–2.3.3.3 (6) |
| OPS.1.1.5.A5 | Einhaltung rechtlicher Rahmenbedingungen | B | — |
| OPS.1.1.5.A6 | Aufbau einer zentralen Protokollierungsinfrastruktur | S | — |
| OPS.1.1.5.A7 | *withdrawn* | S | — |
| OPS.1.1.5.A8 | Archivierung von Protokollierungsdaten | S | — |
| OPS.1.1.5.A9 | Bereitstellung von Protokollierungsdaten für die Auswertung | S | — |
| OPS.1.1.5.A10 | Zugriffsschutz für Protokollierungsdaten | S | 6.1.1.1.1–6.1.1.1.7, 6.1.2.1–6.1.2.7, 6.1.3.1 (15) |
| OPS.1.1.5.A11 | Steigerung des Protokollierungsumfangs | H | — |
| OPS.1.1.5.A12 | Verschlüsselung der Protokollierungsdaten | H | — |
| OPS.1.1.5.A13 | Hochverfügbare Protokollierungsinfrastruktur | H | — |

## All 274 recommendations

| CIS | Section | CIS Controls v8 | ISO 27001 (primary first) | NIST CSF 2.0 | NIS2 | SOC 2 | PCI DSS | BSI 2023 |
|---|---|---|---|---|---|---|---|---|
| 1.1.1.1 | 1.1.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A16, SYS.1.3.A17 |
| 1.1.1.2 | 1.1.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A16, SYS.1.3.A17 |
| 1.1.1.3 | 1.1.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A16, SYS.1.3.A17 |
| 1.1.1.4 | 1.1.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A16, SYS.1.3.A17 |
| 1.1.1.5 | 1.1.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A16, SYS.1.3.A17 |
| 1.1.1.9 | 1.1.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A16, SYS.1.3.A17 |
| 1.1.1.10 | 1.1.1 | 10.3 | A.7.10, A.8.9 | PR.PS-01 | (i) | CC6.5, CC6.7 | 2.2.4 | SYS.1.1.A16, SYS.1.3.A17 |
| 1.1.1.11 | 1.1.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A16, SYS.1.3.A17 |
| 1.1.2.1.1 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.1.2 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.1.3 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.1.4 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.2.1 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.2.2 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.2.3 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.2.4 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.3.2 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.3.3 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.4.2 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.4.3 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.5.2 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.5.3 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.5.4 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.6.2 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.6.3 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.6.4 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.7.2 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.7.3 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.1.2.7.4 | 1.1.2 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.1.A16 |
| 1.2.1.1 | 1.2.1 | 7.3, 7.4 | A.8.19, A.8.9 | PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.3 | 1.2.1 | 3.3 | A.8.19, A.8.9 | PR.AA-05, PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.4 | 1.2.1 | 3.3 | A.8.19, A.8.9 | PR.AA-05, PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.5 | 1.2.1 | 3.3 | A.8.19, A.8.9 | PR.AA-05, PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.6 | 1.2.1 | 3.3 | A.8.19, A.8.9 | PR.AA-05, PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.7 | 1.2.1 | 14.6 | A.8.19, A.8.9 | PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.8 | 1.2.1 | 3.3 | A.8.19, A.8.9 | PR.AA-05, PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.9 | 1.2.1 | 3.3 | A.8.19, A.8.9 | PR.AA-05, PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.10 | 1.2.1 | 3.10 | A.8.19, A.8.9 | PR.DS-02, PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.11 | 1.2.1 | 3.10 | A.8.19, A.8.9 | PR.DS-02, PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.12 | 1.2.1 | 7.3 | A.8.19, A.8.9 | PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.13 | 1.2.1 | 7.3 | A.8.19, A.8.9 | PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.14 | 1.2.1 | 7.3 | A.8.19, A.8.9 | PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.1.15 | 1.2.1 | 3.4 | A.8.19, A.8.9 | PR.PS-02 | (e) | CC6.8 | 2.2.1, 6.3.3 | SYS.1.3.A5, OPS.1.1.3.A10 |
| 1.2.2.1 | 1.2.2 | 7.3, 7.4 | A.8.8, A.8.9 | ID.RA-01, PR.PS-02 | (e) | CC7.1 | 6.3.3 | OPS.1.1.3.A3, OPS.1.1.3.A15 |
| 1.3.1.1 | 1.3.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1 | 2.2.6 | SYS.1.3.A10 |
| 1.3.1.2 | 1.3.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1 | 2.2.6 | SYS.1.3.A10 |
| 1.3.1.4 | 1.3.1 | 10.5 | A.8.3, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1 | 2.2.6 | SYS.1.3.A10 |
| 1.4.1 | 1.4 | 3.3 | A.8.5, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1, CC6.6 | 2.2.6 | SYS.1.1.A36 |
| 1.4.2 | 1.4 | 3.3 | A.8.5, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1, CC6.6 | 2.2.6 | SYS.1.1.A36 |
| 1.5.1 | 1.5 | not mapped by CIS | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.3.A4, SYS.1.3.A17 |
| 1.5.3 | 1.5 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.3.A4, SYS.1.3.A17 |
| 1.5.4 | 1.5 | not mapped by CIS | A.8.12, A.8.9 | PR.PS-01 | (e) | CC6.7 | 2.2.6 | SYS.1.3.A4, SYS.1.3.A17 |
| 1.5.5 | 1.5 | 3.3 | A.8.9 | PR.AA-05, PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.3.A4, SYS.1.3.A17 |
| 1.5.6 | 1.5 | 3.14 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.3.A4, SYS.1.3.A17 |
| 1.5.7 | 1.5 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.3.A4, SYS.1.3.A17 |
| 1.5.8 | 1.5 | 8.3 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.3.A4, SYS.1.3.A17 |
| 1.5.9 | 1.5 | 10.5 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6 | SYS.1.3.A4, SYS.1.3.A17 |
| 1.5.10 | 1.5 | not mapped by CIS | A.8.12, A.8.9 | PR.PS-01 | (e) | CC6.7 | 2.2.6 | SYS.1.3.A4, SYS.1.3.A17 |
| 1.5.11 | 1.5 | not mapped by CIS | A.8.12, A.8.9 | PR.PS-01 | (e) | CC6.7 | 2.2.6 | SYS.1.3.A4, SYS.1.3.A17 |
| 1.5.12 | 1.5 | not mapped by CIS | A.8.12, A.8.9 | PR.PS-01 | (e) | CC6.7 | 2.2.6 | SYS.1.3.A4, SYS.1.3.A17 |
| 1.6.1 | 1.6 | not mapped by CIS | A.8.5, A.8.9 | PR.PS-01 | (i) | CC6.1, CC6.6 | — | — |
| 1.6.2 | 1.6 | not mapped by CIS | A.8.5, A.8.9 | PR.PS-01 | (i) | CC6.1, CC6.6 | — | — |
| 1.6.3 | 1.6 | not mapped by CIS | A.8.5, A.8.9 | PR.PS-01 | (i) | CC6.1, CC6.6 | — | — |
| 1.6.4 | 1.6 | not mapped by CIS | A.8.5, A.8.9 | PR.PS-01 | (i) | CC6.1, CC6.6 | — | — |
| 1.6.5 | 1.6 | not mapped by CIS | A.8.5, A.8.9 | PR.PS-01 | (i) | CC6.1, CC6.6 | — | — |
| 1.6.6 | 1.6 | 3.3 | A.8.5, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1, CC6.6 | — | — |
| 1.6.7 | 1.6 | 3.3 | A.8.5, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1, CC6.6 | — | — |
| 1.6.8 | 1.6 | 3.3 | A.8.5, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1, CC6.6 | — | — |
| 1.6.9 | 1.6 | 3.3 | A.8.5, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1, CC6.6 | — | — |
| 1.6.10 | 1.6 | 3.3 | A.8.5, A.8.9 | PR.AA-05, PR.PS-01 | (i) | CC6.1, CC6.6 | — | — |
| 1.6.11 | 1.6 | 4.8 | A.8.5, A.8.9 | PR.PS-01 | (i) | CC6.1, CC6.6 | — | — |
| 1.6.12 | 1.6 | 4.8 | A.8.5, A.8.9 | PR.PS-01 | (i) | CC6.1, CC6.6 | — | — |
| 1.7.1 | 1.7 | not mapped by CIS | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A6 |
| 1.7.2 | 1.7 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A6 |
| 1.7.3 | 1.7 | 4.3 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A6 |
| 1.7.4 | 1.7 | 10.3 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A6 |
| 1.7.5 | 1.7 | 10.3 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A6 |
| 1.7.6 | 1.7 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4 | SYS.1.1.A6 |
| 2.1.1 | 2.1 | 10.3 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.2 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.3 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.4 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.5 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.6 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.7 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.8 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.9 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.10 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.11 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.12 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.13 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.14 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.15 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.16 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.17 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.18 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.19 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.20 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.22 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.1.23 | 2.1 | 4.8 | A.8.9 | PR.PS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.4, 2.2.5 | SYS.1.1.A6 |
| 2.2.1 | 2.2 | 4.8 | A.8.19, A.8.9 | PR.PS-01 | (e) | CC6.8 | 2.2.4 | SYS.1.1.A6 |
| 2.2.2 | 2.2 | 4.8 | A.8.19, A.8.9 | PR.PS-01 | (e) | CC6.8 | 2.2.4 | SYS.1.1.A6 |
| 2.2.3 | 2.2 | 4.8 | A.8.19, A.8.9 | PR.PS-01 | (e) | CC6.8 | 2.2.4 | SYS.1.1.A6 |
| 2.2.4 | 2.2 | 4.8 | A.8.19, A.8.9 | PR.PS-01 | (e) | CC6.8 | 2.2.4 | SYS.1.1.A6 |
| 2.2.5 | 2.2 | 4.8 | A.8.19, A.8.9 | PR.PS-01 | (e) | CC6.8 | 2.2.4 | SYS.1.1.A6 |
| 2.2.6 | 2.2 | 4.8 | A.8.19, A.8.9 | PR.PS-01 | (e) | CC6.8 | 2.2.4 | SYS.1.1.A6 |
| 2.3.1.1 | 2.3 | 8.4 | A.8.17, A.8.9 | PR.PS-04 | (e) | CC2.1 | 10.6.1, 10.6.2, 10.6.3 | OPS.1.1.5.A4 |
| 2.3.2.1 | 2.3 | 8.4 | A.8.17, A.8.9 | PR.PS-04 | (e) | CC2.1 | 10.6.1, 10.6.2, 10.6.3 | OPS.1.1.5.A4 |
| 2.3.2.2 | 2.3 | 8.4 | A.8.17, A.8.9 | PR.PS-04 | (e) | CC2.1 | 10.6.1, 10.6.2, 10.6.3 | OPS.1.1.5.A4 |
| 2.3.3.1 | 2.3 | 8.4 | A.8.17, A.8.9 | PR.PS-04 | (e) | CC2.1 | 10.6.1, 10.6.2, 10.6.3 | OPS.1.1.5.A4 |
| 2.3.3.2 | 2.3 | not mapped by CIS | A.8.17, A.8.9 | PR.PS-04 | (e) | CC2.1 | 10.6.1, 10.6.2, 10.6.3 | OPS.1.1.5.A4 |
| 2.3.3.3 | 2.3 | 8.4 | A.8.17, A.8.9 | PR.PS-04 | (e) | CC2.1 | 10.6.1, 10.6.2, 10.6.3 | OPS.1.1.5.A4 |
| 2.4.1.1 | 2.4 | not mapped by CIS | A.8.2, A.8.9 | PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.1 | SYS.1.1.A16 |
| 2.4.1.2 | 2.4 | 3.3 | A.8.2, A.8.9 | PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.1 | SYS.1.1.A16 |
| 2.4.1.3 | 2.4 | 3.3 | A.8.2, A.8.9 | PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.1 | SYS.1.1.A16 |
| 2.4.1.4 | 2.4 | 3.3 | A.8.2, A.8.9 | PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.1 | SYS.1.1.A16 |
| 2.4.1.5 | 2.4 | 3.3 | A.8.2, A.8.9 | PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.1 | SYS.1.1.A16 |
| 2.4.1.6 | 2.4 | 3.3 | A.8.2, A.8.9 | PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.1 | SYS.1.1.A16 |
| 2.4.1.7 | 2.4 | 3.3 | A.8.2, A.8.9 | PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.1 | SYS.1.1.A16 |
| 2.4.1.8 | 2.4 | 3.3 | A.8.2, A.8.9 | PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.1 | SYS.1.1.A16 |
| 2.4.1.9 | 2.4 | 3.3 | A.8.2, A.8.9 | PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.1 | SYS.1.1.A16 |
| 2.4.2.1 | 2.4 | 3.3 | A.8.2, A.8.9 | PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.1 | SYS.1.1.A16 |
| 3.1.1 | 3.1 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 2.2.4 | SYS.1.1.A6 |
| 3.1.2 | 3.1 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 2.2.4 | SYS.1.1.A6 |
| 3.1.3 | 3.1 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 2.2.4 | SYS.1.1.A6 |
| 3.2.1 | 3.2 | 4.8 | A.8.20, A.8.9 | PR.PS-01 | (e) | CC6.1, CC6.6 | 2.2.4 | SYS.1.1.A6 |
| 3.2.2 | 3.2 | 4.8 | A.8.20, A.8.9 | PR.PS-01 | (e) | CC6.1, CC6.6 | 2.2.4 | SYS.1.1.A6 |
| 3.2.3 | 3.2 | 4.8 | A.8.20, A.8.9 | PR.PS-01 | (e) | CC6.1, CC6.6 | 2.2.4 | SYS.1.1.A6 |
| 3.2.4 | 3.2 | 4.8 | A.8.20, A.8.9 | PR.PS-01 | (e) | CC6.1, CC6.6 | 2.2.4 | SYS.1.1.A6 |
| 3.2.5 | 3.2 | 4.8 | A.8.20, A.8.9 | PR.PS-01 | (e) | CC6.1, CC6.6 | 2.2.4 | SYS.1.1.A6 |
| 3.2.6 | 3.2 | 4.8 | A.8.20, A.8.9 | PR.PS-01 | (e) | CC6.1, CC6.6 | 2.2.4 | SYS.1.1.A6 |
| 3.2.7 | 3.2 | 4.8 | A.8.20, A.8.9 | PR.PS-01 | (e) | CC6.1, CC6.6 | 2.2.4 | SYS.1.1.A6 |
| 3.3.1.1 | 3.3 | 4.8 | A.8.22, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.2 | 3.3 | 4.8 | A.8.22, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.3 | 3.3 | 4.8 | A.8.22, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.4 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.5 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.6 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.7 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.8 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.9 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.10 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.11 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.12 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.13 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.14 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.15 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.16 | 3.3 | 8.5 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.17 | 3.3 | 8.5 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.18 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.1.19 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.2.1 | 3.3 | 4.8 | A.8.22, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.2.2 | 3.3 | 4.8 | A.8.22, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.2.3 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.2.4 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.2.5 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.2.6 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.2.7 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 3.3.2.8 | 3.3 | 4.8 | A.8.20, A.8.9 | PR.IR-01, PR.PS-01 | (e) | CC6.1, CC6.6 | 1.4.3, 2.2.6 | SYS.1.1.A16 |
| 4.1.1 | 4.1 | 4.4, 4.5 | A.8.20, A.8.9 | PR.IR-01 | (e) | CC6.1, CC6.6 | 1.2.1, 1.3.1, 1.3.2, 1.4.2, 1.5.1 | SYS.1.1.A19 |
| 4.1.2 | 4.1 | 4.4, 4.5 | A.8.20, A.8.9 | PR.IR-01 | (e) | CC6.1, CC6.6 | 1.2.1, 1.3.1, 1.3.2, 1.4.2, 1.5.1 | SYS.1.1.A19 |
| 4.1.3 | 4.1 | 4.4, 4.5 | A.8.20, A.8.9 | PR.IR-01 | (e) | CC6.1, CC6.6 | 1.2.1, 1.3.1, 1.3.2, 1.4.2, 1.5.1 | SYS.1.1.A19 |
| 4.1.5 | 4.1 | 4.4, 4.5 | A.8.20, A.8.9 | PR.IR-01 | (e) | CC6.1, CC6.6 | 1.2.1, 1.3.1, 1.3.2, 1.4.2, 1.5.1 | SYS.1.1.A19 |
| 5.1.1 | 5.1 | 3.3 | A.8.3, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.2 | 5.1 | 3.3 | A.8.3, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.3 | 5.1 | 3.3 | A.8.3, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.4 | 5.1 | 3.3 | A.8.3, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.5 | 5.1 | 3.3 | A.8.2, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC3.3, CC6.1, CC6.3 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.6 | 5.1 | not mapped by CIS | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.7 | 5.1 | 3.10 | A.8.24, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (h) | CC6.1, CC6.7 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.8 | 5.1 | not mapped by CIS | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.9 | 5.1 | 4.8 | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.10 | 5.1 | 5.2 | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.11 | 5.1 | 5.2 | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.12 | 5.1 | 5.2 | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.13 | 5.1 | 3.10 | A.8.24, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (h) | CC6.1, CC6.7 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.14 | 5.1 | 3.10 | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.15 | 5.1 | not mapped by CIS | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.16 | 5.1 | 8.2 | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02, PR.PS-04 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.17 | 5.1 | 3.10 | A.8.24, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (h) | CC6.1, CC6.7 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.18 | 5.1 | 8.5 | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.19 | 5.1 | not mapped by CIS | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.20 | 5.1 | not mapped by CIS | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.21 | 5.1 | 5.2 | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.22 | 5.1 | 5.4 | A.8.2, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC3.3, CC6.1, CC6.3 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.23 | 5.1 | not mapped by CIS | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.1.24 | 5.1 | 5.2 | A.8.5, A.8.9 | PR.AA-03, PR.AA-05, PR.DS-02 | (i) | CC6.1, CC6.6 | 2.2.7, 7.2.1, 8.2.8, 8.3.4 | SYS.1.3.A8, SYS.1.1.A2, SYS.1.1.A5 |
| 5.2.1 | 5.2 | 5.4 | A.8.2, A.8.9 | PR.AA-05, PR.PS-04 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.2, 10.2.1.2 | SYS.1.1.A1 |
| 5.2.2 | 5.2 | 5.4 | A.8.2, A.8.9 | PR.AA-05, PR.PS-04 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.2, 10.2.1.2 | SYS.1.1.A1 |
| 5.2.3 | 5.2 | 8.5 | A.8.2, A.8.9 | PR.AA-05, PR.PS-04 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.2, 10.2.1.2 | SYS.1.1.A1 |
| 5.2.5 | 5.2 | 5.4 | A.8.2, A.8.9 | PR.AA-05, PR.PS-04 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.2, 10.2.1.2 | SYS.1.1.A1 |
| 5.2.6 | 5.2 | 5.4 | A.8.2, A.8.9 | PR.AA-05, PR.PS-04 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.2, 10.2.1.2 | SYS.1.1.A1 |
| 5.2.7 | 5.2 | 3.3 | A.8.2, A.8.9 | PR.AA-05, PR.PS-04 | (i) | CC3.3, CC6.1, CC6.3 | 7.2.2, 10.2.1.2 | SYS.1.1.A1 |
| 5.3.1.1 | 5.3 | not mapped by CIS | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.1.2 | 5.3 | not mapped by CIS | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.1.3 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.1.4 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.2.1 | 5.3 | 3.3 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03, PR.AA-05 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.2.2 | 5.3 | 6.2 | A.8.5, A.8.9 | GV.RR-04, PR.AA-01, PR.AA-03 | (i) | CC6.1, CC6.6 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.2.3 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.2.4 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.1.1 | 5.3 | 6.2 | A.8.5, A.8.9 | GV.RR-04, PR.AA-01, PR.AA-03 | (i) | CC6.1, CC6.6 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.1.2 | 5.3 | 6.2 | A.8.5, A.8.9 | GV.RR-04, PR.AA-01, PR.AA-03 | (i) | CC6.1, CC6.6 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.2.1 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.2.2 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.2.3 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.2.4 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.2.5 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.2.6 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.2.7 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.2.8 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.3.1 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.3.2 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.3.3 | 5.3 | 3.11 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03, PR.DS-01 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.4.1 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.4.2 | 5.3 | 5.2 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.4.3 | 5.3 | 3.11 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03, PR.DS-01 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.3.3.4.4 | 5.3 | 3.11 | A.5.17, A.8.9 | PR.AA-01, PR.AA-03, PR.DS-01 | (i) | CC6.2 | 8.3.1, 8.3.2, 8.3.4, 8.3.6, 8.3.7 | SYS.1.1.A2 |
| 5.4.1.1 | 5.4.1 | 5.2 | A.5.17, A.8.9 | PR.AA-01 | (i) | CC6.2 | 8.2.6, 8.3.9 | SYS.1.1.A2 |
| 5.4.1.3 | 5.4.1 | 5.2 | A.5.17, A.8.9 | PR.AA-01 | (i) | CC6.2 | 8.2.6, 8.3.9 | SYS.1.1.A2 |
| 5.4.1.4 | 5.4.1 | 3.11 | A.5.17, A.8.9 | PR.AA-01, PR.DS-01 | (i) | CC6.2 | 8.2.6, 8.3.9 | SYS.1.1.A2 |
| 5.4.1.5 | 5.4.1 | 5.2 | A.5.17, A.8.9 | PR.AA-01 | (i) | CC6.2 | 8.2.6, 8.3.9 | SYS.1.1.A2 |
| 5.4.1.6 | 5.4.1 | 5.2 | A.5.17, A.8.9 | PR.AA-01 | (i) | CC6.2 | 8.2.6, 8.3.9 | SYS.1.1.A2 |
| 5.4.2.1 | 5.4.2 | 3.3 | A.8.2, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 2.2.2, 7.2.2, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 5.4.2.2 | 5.4.2 | 3.3 | A.8.2, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 2.2.2, 7.2.2, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 5.4.2.3 | 5.4.2 | 3.3 | A.8.2, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 2.2.2, 7.2.2, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 5.4.2.4 | 5.4.2 | 3.3 | A.8.2, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 2.2.2, 7.2.2, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 5.4.2.5 | 5.4.2 | not mapped by CIS | A.8.2, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 2.2.2, 7.2.2, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 5.4.2.6 | 5.4.2 | 3.3 | A.8.2, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 2.2.2, 7.2.2, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 5.4.2.7 | 5.4.2 | 3.3 | A.8.2, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 2.2.2, 7.2.2, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 5.4.2.8 | 5.4.2 | 3.3 | A.8.2, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC3.3, CC6.1, CC6.3 | 2.2.2, 7.2.2, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 5.4.3.2 | 5.4.3 | 4.3 | A.8.5, A.8.9 | PR.AA-05 | (i) | CC6.1, CC6.6 | 8.2.8, 2.2.6 | SYS.1.1.A16 |
| 5.4.3.3 | 5.4.3 | 3.3 | A.8.3, A.8.9 | PR.AA-05 | (i) | CC6.1 | 8.2.8, 2.2.6 | SYS.1.1.A16 |
| 6.1.1.1.1 | 6.1 | 8.2 | A.8.15, A.8.9 | DE.CM-09, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.1.1.2 | 6.1 | 4.8 | A.8.15, A.8.9 | DE.CM-09, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.1.1.3 | 6.1 | 8.2, 8.9 | A.8.15, A.8.9 | DE.CM-09, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.1.1.4 | 6.1 | 3.3 | A.8.15, A.8.9 | DE.CM-09, PR.AA-05, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.1.1.5 | 6.1 | 8.2 | A.8.15, A.8.9 | DE.CM-09, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.1.1.6 | 6.1 | 8.2 | A.8.15, A.8.9 | DE.CM-09, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.1.1.7 | 6.1 | 8.2, 8.3 | A.8.15, A.8.9 | DE.CM-09, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.2.1 | 6.1 | 8.2 | A.8.15, A.8.9 | DE.CM-09, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.2.2 | 6.1 | 8.2 | A.8.15, A.8.9 | DE.CM-09, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.2.3 | 6.1 | 3.3, 8.2 | A.8.15, A.8.9 | DE.CM-09, PR.AA-05, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.2.4 | 6.1 | 8.2 | A.8.15, A.8.9 | DE.CM-09, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.2.5 | 6.1 | 8.2 | A.8.16, A.8.9 | DE.CM-09, PR.PS-04 | (b) | CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.2.6 | 6.1 | 4.8 | A.8.15, A.8.9 | DE.CM-09, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.2.7 | 6.1 | 8.3 | A.8.15, A.8.9 | DE.CM-09, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.1.3.1 | 6.1 | 3.3 | A.8.15, A.8.9 | DE.CM-09, PR.AA-05, PR.PS-04 | (b) | CC2.1, CC3.3, CC7.2 | 10.2.1, 10.2.2, 10.3.1, 10.3.2, 10.3.3, 10.5.1 | SYS.1.1.A10, OPS.1.1.5.A3, OPS.1.1.5.A10 |
| 6.3.1 | 6.3 | 3.14 | A.8.16, A.8.9 | DE.CM-09, PR.DS-01 | (b) | CC7.2 | 10.3.4, 11.5.2 | SYS.1.1.A27 |
| 6.3.2 | 6.3 | 3.14 | A.8.16, A.8.9 | DE.CM-09, PR.DS-01 | (b) | CC7.2 | 10.3.4, 11.5.2 | SYS.1.1.A27 |
| 7.1.1 | 7.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.DS-01 | (i) | CC6.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.1.2 | 7.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.DS-01 | (i) | CC6.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.1.3 | 7.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.DS-01 | (i) | CC6.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.1.4 | 7.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.DS-01 | (i) | CC6.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.1.5 | 7.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.DS-01 | (i) | CC6.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.1.6 | 7.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.DS-01 | (i) | CC6.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.1.7 | 7.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.DS-01 | (i) | CC6.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.1.8 | 7.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.DS-01 | (i) | CC6.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.1.9 | 7.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.DS-01 | (i) | CC6.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.1.10 | 7.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.DS-01 | (i) | CC6.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.1.11 | 7.1 | 3.3 | A.8.3, A.8.9 | PR.AA-05, PR.DS-01 | (i) | CC6.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.1.12 | 7.1 | 3.3 | A.8.9 | PR.AA-05, PR.DS-01 | (e) | CC5.2, CC7.1, CC8.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.1.13 | 7.1 | 3.3 | A.8.18, A.8.9 | PR.AA-05, PR.DS-01 | (i) | CC6.1 | 2.2.6, 7.2.1 | SYS.1.1.A1, SYS.1.1.A16 |
| 7.2.1 | 7.2 | 3.11 | A.5.16, A.8.9 | PR.AA-01, PR.AA-05, PR.DS-01 | (i) | CC6.2 | 7.2.1, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 7.2.2 | 7.2 | 5.2 | A.5.16, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC6.2 | 7.2.1, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 7.2.3 | 7.2 | 5.1 | A.5.16, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC6.2 | 7.2.1, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 7.2.4 | 7.2 | 3.3 | A.5.16, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC6.2 | 7.2.1, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 7.2.5 | 7.2 | not mapped by CIS | A.5.16, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC6.2 | 7.2.1, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 7.2.6 | 7.2 | not mapped by CIS | A.5.16, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC6.2 | 7.2.1, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 7.2.7 | 7.2 | not mapped by CIS | A.5.16, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC6.2 | 7.2.1, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 7.2.8 | 7.2 | not mapped by CIS | A.5.16, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC6.2 | 7.2.1, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 7.2.9 | 7.2 | 3.3 | A.8.3, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC6.1 | 7.2.1, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 7.2.10 | 7.2 | 3.3 | A.8.3, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC6.1 | 7.2.1, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |
| 7.2.11 | 7.2 | 3.3 | A.8.3, A.8.9 | PR.AA-01, PR.AA-05 | (i) | CC6.1 | 7.2.1, 8.2.1 | SYS.1.3.A2, SYS.1.3.A6 |

## Sources

- CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0 (Center for Internet Security), recommendation IDs and the CIS Controls IDs it cites. CIS Controls and CIS mappings © Center for Internet Security, licensed CC BY-NC-ND 4.0: keep this crosswalk off public surfaces unless CIS permits it.
- ISO/IEC 27001:2022 Annex A control titles (public list).
- NIST CSF 2.0 (NIST CSWP 29, 2024), public domain.
- CIS Controls v8 to CSF 2.0: CIS's informative reference as published by NIST in the Cybersecurity and Privacy Reference Tool, https://csrc.nist.gov/extensions/nudp/services/json/csf/download?olirids=all, retrieved 2026-12-06.
- Directive (EU) 2022/2555, Article 21(2), and Implementing Regulation (EU) 2024/2690.
- SOC 2: AICPA TSP Section 100, 2017 Trust Services Criteria, in the public edition with the March 2020 updates. The current edition with the [2022 points of focus](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) was not used, so compare the rows with it before you rely on them.
- PCI DSS v4.0.1 (PCI Security Standards Council, 2024), requirement numbers only.
- BSI IT-Grundschutz-Kompendium Edition 2023, module and requirement titles: https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Grundschutz/IT-GS-Kompendium/XML_Kompendium_2023.xml?__blob=publicationFile. Grundschutz++ mapping: BSI Stand-der-Technik-Bibliothek, commit c3f37859fdf3.
