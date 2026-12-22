# Statement of Applicability

ISO/IEC 27001:2022 clause 6.1.3. 93 Annex A controls, 93 applicable. Statuses describe the designed target of the template library, not a live operation. The [evidence collector](../evidence-collector/README.md) tests a smaller part of 14 controls on one Linux host, often with other means than this target design names. For example, it does not look for EDR, a SIEM, MFA or restore tests. [traceability.json](../traceability.json) lists what each check covers. Control titles only; the ISO text is not reproduced.

## A.5 Organisational Controls (37 of 37 applicable)

| Control | Title | Applicable | Status | Justification |
|---|---|---|---|---|
| A.5.1 | Policies for information security | Y | Implemented | Mandatory foundation of the ISMS; top-level policy required by Clause 5.2 |
| A.5.2 | Information security roles and responsibilities | Y | Implemented | Clear ownership required for all ISMS processes and assets |
| A.5.3 | Segregation of duties | Y | In Progress | Prevents misuse in critical financial, administrative, and IT processes |
| A.5.4 | Management responsibilities | Y | Implemented | Leadership obligations mandated by ISO 27001:2022 Clause 5.1 |
| A.5.5 | Contact with authorities | Y | Implemented | Required for regulatory reporting and incident notification obligations |
| A.5.6 | Contact with special interest groups | Y | In Progress | CERT coordination and sector-specific threat intelligence sharing |
| A.5.7 | Threat intelligence | Y | In Progress | Proactive threat analysis feeds into risk assessment updates |
| A.5.8 | Information security in project management | Y | In Progress | Security-by-design must be embedded in all IT and business projects |
| A.5.9 | Inventory of information and other associated assets | Y | In Progress | Asset inventory is prerequisite for risk identification and treatment |
| A.5.10 | Acceptable use of information and other associated assets | Y | Implemented | Acceptable Use Policy governs all staff and contractor behaviour |
| A.5.11 | Return of assets | Y | Implemented | Off-boarding process requires return of all company assets |
| A.5.12 | Classification of information | Y | In Progress | Data classification scheme defines protection requirements per asset |
| A.5.13 | Labelling of information | Y | In Progress | Physical and electronic labelling implements the classification scheme |
| A.5.14 | Information transfer | Y | In Progress | Covers internal and external transfers via email, cloud, and API |
| A.5.15 | Access control | Y | Implemented | IAM framework enforces need-to-know and least-privilege principles |
| A.5.16 | Identity management | Y | Implemented | User account lifecycle management from provisioning to deprovisioning |
| A.5.17 | Authentication information | Y | Implemented | Password policy and MFA requirements protect all accounts |
| A.5.18 | Access rights | Y | In Progress | Role-based access control (RBAC) governs all system access |
| A.5.19 | Information security in supplier relationships | Y | In Progress | Third-party risk management is required given reliance on external vendors |
| A.5.20 | Addressing information security within supplier agreements | Y | In Progress | Contractual security clauses are mandatory for all suppliers. A DPA is required where a supplier processes personal data on behalf of the organization |
| A.5.21 | Managing information security in the ICT supply chain | Y | Planned | Software supply chain security controls required for development pipelines |
| A.5.22 | Monitoring, review and change management of supplier services | Y | Planned | Supplier performance and security posture reviewed at least annually |
| A.5.23 | Information security for use of cloud services | Y | In Progress | The organization uses cloud services (IaaS, PaaS, SaaS); cloud security policy required |
| A.5.24 | Information security incident management planning and preparation | Y | Implemented | Formal incident management plan required prior to any incident |
| A.5.25 | Assessment and decision on information security events | Y | Implemented | Triage process distinguishes events from incidents and drives response |
| A.5.26 | Response to information security incidents | Y | In Progress | Documented response procedure covers containment, eradication, recovery |
| A.5.27 | Learning from information security incidents | Y | In Progress | Post-incident reviews and lessons-learned feed continual improvement |
| A.5.28 | Collection of evidence | Y | Planned | Basic forensic capability required to support disciplinary or legal action |
| A.5.29 | Information security during disruption | Y | In Progress | Business continuity integration ensures security controls persist in disruptions |
| A.5.30 | ICT readiness for business continuity | Y | In Progress | Disaster recovery planning for all critical systems |
| A.5.31 | Legal, statutory, regulatory and contractual requirements | Y | Implemented | Compliance with applicable data protection and sector regulations |
| A.5.32 | Intellectual property rights | Y | Implemented | Software licence management prevents IP and compliance violations |
| A.5.33 | Protection of records | Y | Implemented | Retention schedules and log protection meet regulatory requirements |
| A.5.34 | Privacy and protection of personal identifiable information (PII) | Y | Implemented | GDPR compliance obligations apply to all personal data processing |
| A.5.35 | Independent review of information security | Y | Implemented | Internal and external audits required per [Audit Programme](../isms-templates/audit-programme.md) |
| A.5.36 | Compliance with policies, rules and standards for information security | Y | In Progress | Compliance monitoring and policy exception tracking |
| A.5.37 | Documented operating procedures | Y | In Progress | SOPs and runbooks required for all critical operational processes |

## A.6 People Controls (8 of 8 applicable)

| Control | Title | Applicable | Status | Justification |
|---|---|---|---|---|
| A.6.1 | Screening | Y | Implemented | Background checks performed prior to employment for roles with sensitive access |
| A.6.2 | Terms and conditions of employment | Y | Implemented | Security obligations embedded in employment contracts and offer letters |
| A.6.3 | Information security awareness, education and training | Y | Implemented | Mandatory annual security awareness training for all staff and contractors |
| A.6.4 | Disciplinary process | Y | Implemented | Formal disciplinary procedure addresses policy violations consistently |
| A.6.5 | Responsibilities after termination or change of employment | Y | Implemented | Off-boarding checklist covers access revocation and asset return |
| A.6.6 | Confidentiality or non-disclosure agreements | Y | Implemented | NDAs required for all employees and third parties with access to confidential information |
| A.6.7 | Remote working | Y | Implemented | Remote working policy and secure remote access controls are in place |
| A.6.8 | Information security event reporting | Y | Implemented | All staff required to report suspected incidents via defined channel |

## A.7 Physical Controls (14 of 14 applicable)

| Control | Title | Applicable | Status | Justification |
|---|---|---|---|---|
| A.7.1 | Physical security perimeters | Y | Implemented | Server rooms and office entry points require defined security perimeters |
| A.7.2 | Physical entry | Y | Implemented | Badge and PIN access control restricts entry to authorised personnel |
| A.7.3 | Securing offices, rooms and facilities | Y | Implemented | Sensitive areas including server rooms and data processing areas are locked |
| A.7.4 | Physical security monitoring | Y | In Progress | CCTV and access logs provide detective controls for physical security |
| A.7.5 | Protecting against physical and environmental threats | Y | Implemented | Fire suppression, UPS, and environmental monitoring protect infrastructure |
| A.7.6 | Working in secure areas | Y | Implemented | Clean-desk policy and visitor supervision apply in all secure areas |
| A.7.7 | Clear desk and clear screen | Y | Implemented | Policy communicated and compliance monitored through periodic checks |
| A.7.8 | Equipment siting and protection | Y | Implemented | Server rack security, cable management, and screen positioning controls |
| A.7.9 | Security of assets off-premises | Y | In Progress | Mobile device management and remote-access policy cover off-site assets |
| A.7.10 | Storage media | Y | In Progress | Media handling, classification, and secure disposal procedures in place |
| A.7.11 | Supporting utilities | Y | Implemented | UPS and redundant power supply protect against utility failures |
| A.7.12 | Cabling security | Y | Implemented | Structured cabling, labelling, and physical protection of network cabling |
| A.7.13 | Equipment maintenance | Y | In Progress | Maintenance contracts and secure disposal requirements are documented |
| A.7.14 | Secure disposal or re-use of equipment | Y | Implemented | Applicable regardless of who performs the work. A certified ITAD provider delivers disposal, but the organization retains accountability. The organization specifies erasure and destruction standards in the contract (A.5.19–A.5.22) and verifies certificates of destruction |

## A.8 Technological Controls (34 of 34 applicable)

| Control | Title | Applicable | Status | Justification |
|---|---|---|---|---|
| A.8.1 | User end point devices | Y | Implemented | Laptop and mobile device management policy and tooling (MDM) in place |
| A.8.2 | Privileged access rights | Y | In Progress | Privileged access management (PAM) controls administrative accounts |
| A.8.3 | Information access restriction | Y | In Progress | RBAC and data access controls restrict access based on classification |
| A.8.4 | Access to source code | Y | Implemented | Repository access controls (Git) limit source code access by role |
| A.8.5 | Secure authentication | Y | Implemented | MFA and SSO standards enforced across all critical systems |
| A.8.6 | Capacity management | Y | In Progress | Capacity monitoring and planning prevent performance-related availability loss |
| A.8.7 | Protection against malware | Y | Implemented | EDR and AV deployed on all endpoints and servers |
| A.8.8 | Management of technical vulnerabilities | Y | In Progress | Vulnerability management programme using Qualys/Nessus |
| A.8.9 | Configuration management | Y | In Progress | Hardening baselines and Infrastructure-as-Code (Terraform) enforce configuration |
| A.8.10 | Information deletion | Y | In Progress | Data deletion policy enforces retention schedules and secure erasure |
| A.8.11 | Data masking | Y | In Progress | Pseudonymisation and anonymisation applied to test and development data |
| A.8.12 | Data leakage prevention | Y | Planned | DLP controls protect sensitive data in email and cloud storage channels |
| A.8.13 | Information backup | Y | Implemented | Backup strategy follows 3-2-1 rule; recovery tested at least annually |
| A.8.14 | Redundancy of information processing facilities | Y | In Progress | High-availability configuration for all business-critical systems |
| A.8.15 | Logging | Y | In Progress | Centralised log aggregation via SIEM (Splunk) covers all critical systems |
| A.8.16 | Monitoring activities | Y | In Progress | SIEM-based alerting and anomaly detection with defined response playbooks |
| A.8.17 | Clock synchronization | Y | Implemented | NTP synchronisation enforced on all systems to ensure log integrity |
| A.8.18 | Use of privileged utility programs | Y | In Progress | Controls on privileged tools (sudo, admin consoles) limit misuse risk |
| A.8.19 | Installation of software on operational systems | Y | In Progress | Software deployment policy and application whitelisting restrict unauthorised installs |
| A.8.20 | Networks security | Y | Implemented | Firewall rules and network segmentation protect the internal environment |
| A.8.21 | Security of network services | Y | Implemented | Secure configuration of DNS, DHCP, VPN, and other network services |
| A.8.22 | Segregation of networks | Y | Implemented | VLAN segmentation and DMZ architecture isolate sensitive network zones |
| A.8.23 | Web filtering | Y | Implemented | Proxy and URL filtering applied to all internet-bound traffic |
| A.8.24 | Use of cryptography | Y | Implemented | TLS enforced in transit; encryption at rest for classified data stores |
| A.8.25 | Secure development life cycle | Y | In Progress | Secure SDLC and DevSecOps practices integrated into development pipelines |
| A.8.26 | Application security requirements | Y | In Progress | Security requirements documented and reviewed at the start of all projects |
| A.8.27 | Secure system architecture and engineering principles | Y | Planned | Security-by-design and zero-trust principles guide architecture decisions |
| A.8.28 | Secure coding | Y | In Progress | Code review standards and SAST/DAST tooling enforce secure coding |
| A.8.29 | Security testing in development and acceptance | Y | In Progress | Penetration testing and security acceptance criteria gate production releases |
| A.8.30 | Outsourced development | Y | In Progress | Security requirements contractually imposed on all external development partners |
| A.8.31 | Separation of development, test and production environments | Y | Implemented | Separate environments enforced; production data is prohibited in test environments |
| A.8.32 | Change management | Y | Implemented | Formal change management process controls all changes to production systems |
| A.8.33 | Test information | Y | In Progress | Production data anonymised before use in test and development environments |
| A.8.34 | Protection of information systems during audit testing | Y | In Progress | Internal audits and vulnerability scans assess operational systems; test scope, timing, tooling and read-only access are agreed with system owners in advance to limit disruption |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
