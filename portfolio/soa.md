# Statement of Applicability

ISO/IEC 27001:2022 clause 6.1.3. 93 Annex A controls, 93 applicable. Statuses describe the designed target of the template library, not a live operation. The [evidence collector](../evidence-collector/README.md) tests a smaller part of 15 controls on one Linux host, often with other means than this target design names. For example, it does not look for EDR, a SIEM, MFA or restore tests. [traceability.json](../traceability.json) lists what each check covers. Control titles only; the ISO text is not reproduced.

**Applies because** links each control to the risks it treats in the [example risk register](risk-register.md) or names a law, a contract or a requirement of the management system. The risks belong to an invented company and show the method.

## A.5 Organisational Controls (37 of 37 applicable)

| Control | Title | Applicable | Status | Justification | Applies because |
|---|---|---|---|---|---|
| A.5.1 | Policies for information security | Y | Implemented | Mandatory foundation of the ISMS; top-level policy required by Clause 5.2 | **ISMS:** ISO/IEC 27001 clause 5.2 requires an information security policy. |
| A.5.2 | Information security roles and responsibilities | Y | Implemented | Clear ownership required for all ISMS processes and assets | **ISMS:** ISO/IEC 27001 clause 5.3 requires assigned responsibilities and authorities. |
| A.5.3 | Segregation of duties | Y | In Progress | Prevents misuse in critical financial, administrative, and IT processes | Risk [EX-03](risk-register.md#ex-03-a-forged-request-diverts-a-payment) |
| A.5.4 | Management responsibilities | Y | Implemented | Leadership obligations mandated by ISO 27001:2022 Clause 5.1 | **ISMS:** ISO/IEC 27001 clause 5.1 requires managers to lead and support information security. |
| A.5.5 | Contact with authorities | Y | Implemented | Required for regulatory reporting and incident notification obligations | **Law:** GDPR Article 33 sets a deadline of 72 hours to report a personal data breach to the authority. The contact has to be known before that. |
| A.5.6 | Contact with special interest groups | Y | In Progress | CERT coordination and sector-specific threat intelligence sharing | Risk [EX-05](risk-register.md#ex-05-an-attacker-uses-a-known-vulnerability-before-it-is-fixed) |
| A.5.7 | Threat intelligence | Y | In Progress | Proactive threat analysis feeds into risk assessment updates | Risk [EX-05](risk-register.md#ex-05-an-attacker-uses-a-known-vulnerability-before-it-is-fixed) |
| A.5.8 | Information security in project management | Y | In Progress | Security-by-design must be embedded in all IT and business projects | Risk [EX-07](risk-register.md#ex-07-a-faulty-or-insecure-change-reaches-the-live-product) |
| A.5.9 | Inventory of information and other associated assets | Y | In Progress | Asset inventory is prerequisite for risk identification and treatment | Risk [EX-05](risk-register.md#ex-05-an-attacker-uses-a-known-vulnerability-before-it-is-fixed) |
| A.5.10 | Acceptable use of information and other associated assets | Y | Implemented | Acceptable Use Policy governs all staff and contractor behaviour | Risk [EX-02](risk-register.md#ex-02-a-current-or-former-employee-takes-customer-data) |
| A.5.11 | Return of assets | Y | Implemented | Off-boarding process requires return of all company assets | Risk [EX-02](risk-register.md#ex-02-a-current-or-former-employee-takes-customer-data) |
| A.5.12 | Classification of information | Y | In Progress | Data classification scheme defines protection requirements per asset | Risk [EX-06](risk-register.md#ex-06-cloud-storage-with-customer-files-is-open-to-the-public), [EX-13](risk-register.md#ex-13-confidential-information-goes-to-the-wrong-person-or-is-kept-too-long) |
| A.5.13 | Labelling of information | Y | In Progress | Physical and electronic labelling implements the classification scheme | Risk [EX-13](risk-register.md#ex-13-confidential-information-goes-to-the-wrong-person-or-is-kept-too-long) |
| A.5.14 | Information transfer | Y | In Progress | Covers internal and external transfers via email, cloud, and API | Risk [EX-13](risk-register.md#ex-13-confidential-information-goes-to-the-wrong-person-or-is-kept-too-long) |
| A.5.15 | Access control | Y | Implemented | IAM framework enforces need-to-know and least-privilege principles | Risk [EX-01](risk-register.md#ex-01-an-attacker-takes-over-an-administrator-account) |
| A.5.16 | Identity management | Y | Implemented | User account lifecycle management from provisioning to deprovisioning | Risk [EX-01](risk-register.md#ex-01-an-attacker-takes-over-an-administrator-account) |
| A.5.17 | Authentication information | Y | Implemented | Password policy and MFA requirements protect all accounts | Risk [EX-01](risk-register.md#ex-01-an-attacker-takes-over-an-administrator-account) |
| A.5.18 | Access rights | Y | In Progress | Role-based access control (RBAC) governs all system access | Risk [EX-02](risk-register.md#ex-02-a-current-or-former-employee-takes-customer-data) |
| A.5.19 | Information security in supplier relationships | Y | In Progress | Third-party risk management is required given reliance on external vendors | Risk [EX-08](risk-register.md#ex-08-a-supplier-or-software-library-brings-in-an-attacker) |
| A.5.20 | Addressing information security within supplier agreements | Y | In Progress | Contractual security clauses are mandatory for all suppliers. A DPA is required where a supplier processes personal data on behalf of the organization | Risk [EX-08](risk-register.md#ex-08-a-supplier-or-software-library-brings-in-an-attacker)<br>**Law:** GDPR Article 28 requires a contract with each supplier that processes personal data for the company. |
| A.5.21 | Managing information security in the ICT supply chain | Y | Planned | Software supply chain security controls required for development pipelines | Risk [EX-08](risk-register.md#ex-08-a-supplier-or-software-library-brings-in-an-attacker) |
| A.5.22 | Monitoring, review and change management of supplier services | Y | Planned | Supplier performance and security posture reviewed at least annually | Risk [EX-08](risk-register.md#ex-08-a-supplier-or-software-library-brings-in-an-attacker) |
| A.5.23 | Information security for use of cloud services | Y | In Progress | The organization uses cloud services (IaaS, PaaS, SaaS); cloud security policy required | Risk [EX-06](risk-register.md#ex-06-cloud-storage-with-customer-files-is-open-to-the-public) |
| A.5.24 | Information security incident management planning and preparation | Y | Implemented | Formal incident management plan required prior to any incident | Risk [EX-04](risk-register.md#ex-04-ransomware-encrypts-the-shared-files-and-systems) |
| A.5.25 | Assessment and decision on information security events | Y | Implemented | Triage process distinguishes events from incidents and drives response | Risk [EX-04](risk-register.md#ex-04-ransomware-encrypts-the-shared-files-and-systems) |
| A.5.26 | Response to information security incidents | Y | In Progress | Documented response procedure covers containment, eradication, recovery | Risk [EX-04](risk-register.md#ex-04-ransomware-encrypts-the-shared-files-and-systems) |
| A.5.27 | Learning from information security incidents | Y | In Progress | Post-incident reviews and lessons-learned feed continual improvement | Risk [EX-04](risk-register.md#ex-04-ransomware-encrypts-the-shared-files-and-systems) |
| A.5.28 | Collection of evidence | Y | Planned | Basic forensic capability required to support disciplinary or legal action | Risk [EX-02](risk-register.md#ex-02-a-current-or-former-employee-takes-customer-data) |
| A.5.29 | Information security during disruption | Y | In Progress | Business continuity integration ensures security controls persist in disruptions | Risk [EX-04](risk-register.md#ex-04-ransomware-encrypts-the-shared-files-and-systems) |
| A.5.30 | ICT readiness for business continuity | Y | In Progress | Disaster recovery planning for all critical systems | Risk [EX-09](risk-register.md#ex-09-a-fire-water-damage-or-power-failure-stops-the-server-room) |
| A.5.31 | Legal, statutory, regulatory and contractual requirements | Y | Implemented | Compliance with applicable data protection and sector regulations | **Law:** The company has to know which laws and contracts apply. For personal data, GDPR Article 5(2) requires it to prove compliance. |
| A.5.32 | Intellectual property rights | Y | Implemented | Software licence management prevents IP and compliance violations | **Contract:** The licence terms of purchased and open-source software limit how the company may use and pass on the software. |
| A.5.33 | Protection of records | Y | Implemented | Retention schedules and log protection meet regulatory requirements | Risk [EX-13](risk-register.md#ex-13-confidential-information-goes-to-the-wrong-person-or-is-kept-too-long)<br>**Law:** German commercial and tax law (HGB section 257, AO section 147) sets retention periods for business records. |
| A.5.34 | Privacy and protection of personal identifiable information (PII) | Y | Implemented | GDPR compliance obligations apply to all personal data processing | Risk [EX-12](risk-register.md#ex-12-real-customer-data-ends-up-in-a-test-system)<br>**Law:** The GDPR applies, because the company processes personal data of customers and staff. |
| A.5.35 | Independent review of information security | Y | Implemented | Internal and external audits required per [Audit Programme](../isms-templates/audit-programme.md) | **ISMS:** ISO/IEC 27001 clause 9.2 requires internal audits by people who are objective and impartial. |
| A.5.36 | Compliance with policies, rules and standards for information security | Y | In Progress | Compliance monitoring and policy exception tracking | **ISMS:** ISO/IEC 27001 clause 9.1 requires the company to evaluate how well its information security works. |
| A.5.37 | Documented operating procedures | Y | In Progress | SOPs and runbooks required for all critical operational processes | Risk [EX-07](risk-register.md#ex-07-a-faulty-or-insecure-change-reaches-the-live-product) |

## A.6 People Controls (8 of 8 applicable)

| Control | Title | Applicable | Status | Justification | Applies because |
|---|---|---|---|---|---|
| A.6.1 | Screening | Y | Implemented | Background checks performed prior to employment for roles with sensitive access | Risk [EX-02](risk-register.md#ex-02-a-current-or-former-employee-takes-customer-data) |
| A.6.2 | Terms and conditions of employment | Y | Implemented | Security obligations embedded in employment contracts and offer letters | Risk [EX-02](risk-register.md#ex-02-a-current-or-former-employee-takes-customer-data) |
| A.6.3 | Information security awareness, education and training | Y | Implemented | Mandatory annual security awareness training for all staff and contractors | Risk [EX-03](risk-register.md#ex-03-a-forged-request-diverts-a-payment) |
| A.6.4 | Disciplinary process | Y | Implemented | Formal disciplinary procedure addresses policy violations consistently | Risk [EX-02](risk-register.md#ex-02-a-current-or-former-employee-takes-customer-data) |
| A.6.5 | Responsibilities after termination or change of employment | Y | Implemented | Off-boarding checklist covers access revocation and asset return | Risk [EX-02](risk-register.md#ex-02-a-current-or-former-employee-takes-customer-data) |
| A.6.6 | Confidentiality or non-disclosure agreements | Y | Implemented | NDAs required for all employees and third parties with access to confidential information | Risk [EX-02](risk-register.md#ex-02-a-current-or-former-employee-takes-customer-data)<br>**Contract:** Customer contracts require that everyone with access to customer data has agreed to keep it confidential. |
| A.6.7 | Remote working | Y | Implemented | Remote working policy and secure remote access controls are in place | Risk [EX-11](risk-register.md#ex-11-a-laptop-or-storage-device-goes-missing-on-the-road) |
| A.6.8 | Information security event reporting | Y | Implemented | All staff required to report suspected incidents via defined channel | Risk [EX-03](risk-register.md#ex-03-a-forged-request-diverts-a-payment) |

## A.7 Physical Controls (14 of 14 applicable)

| Control | Title | Applicable | Status | Justification | Applies because |
|---|---|---|---|---|---|
| A.7.1 | Physical security perimeters | Y | Implemented | Server rooms and office entry points require defined security perimeters | Risk [EX-10](risk-register.md#ex-10-a-stranger-walks-into-the-office-and-takes-equipment-or-documents) |
| A.7.2 | Physical entry | Y | Implemented | Badge and PIN access control restricts entry to authorised personnel | Risk [EX-10](risk-register.md#ex-10-a-stranger-walks-into-the-office-and-takes-equipment-or-documents) |
| A.7.3 | Securing offices, rooms and facilities | Y | Implemented | Sensitive areas including server rooms and data processing areas are locked | Risk [EX-10](risk-register.md#ex-10-a-stranger-walks-into-the-office-and-takes-equipment-or-documents) |
| A.7.4 | Physical security monitoring | Y | In Progress | CCTV and access logs provide detective controls for physical security | Risk [EX-10](risk-register.md#ex-10-a-stranger-walks-into-the-office-and-takes-equipment-or-documents) |
| A.7.5 | Protecting against physical and environmental threats | Y | Implemented | Fire suppression, UPS, and environmental monitoring protect infrastructure | Risk [EX-09](risk-register.md#ex-09-a-fire-water-damage-or-power-failure-stops-the-server-room) |
| A.7.6 | Working in secure areas | Y | Implemented | Clean-desk policy and visitor supervision apply in all secure areas | Risk [EX-10](risk-register.md#ex-10-a-stranger-walks-into-the-office-and-takes-equipment-or-documents) |
| A.7.7 | Clear desk and clear screen | Y | Implemented | Policy communicated and compliance monitored through periodic checks | Risk [EX-10](risk-register.md#ex-10-a-stranger-walks-into-the-office-and-takes-equipment-or-documents) |
| A.7.8 | Equipment siting and protection | Y | Implemented | Server rack security, cable management, and screen positioning controls | Risk [EX-09](risk-register.md#ex-09-a-fire-water-damage-or-power-failure-stops-the-server-room) |
| A.7.9 | Security of assets off-premises | Y | In Progress | Mobile device management and remote-access policy cover off-site assets | Risk [EX-11](risk-register.md#ex-11-a-laptop-or-storage-device-goes-missing-on-the-road) |
| A.7.10 | Storage media | Y | In Progress | Media handling, classification, and secure disposal procedures in place | Risk [EX-11](risk-register.md#ex-11-a-laptop-or-storage-device-goes-missing-on-the-road) |
| A.7.11 | Supporting utilities | Y | Implemented | UPS and redundant power supply protect against utility failures | Risk [EX-09](risk-register.md#ex-09-a-fire-water-damage-or-power-failure-stops-the-server-room) |
| A.7.12 | Cabling security | Y | Implemented | Structured cabling, labelling, and physical protection of network cabling | Risk [EX-09](risk-register.md#ex-09-a-fire-water-damage-or-power-failure-stops-the-server-room) |
| A.7.13 | Equipment maintenance | Y | In Progress | Maintenance contracts and secure disposal requirements are documented | Risk [EX-09](risk-register.md#ex-09-a-fire-water-damage-or-power-failure-stops-the-server-room) |
| A.7.14 | Secure disposal or re-use of equipment | Y | Implemented | Applicable regardless of who performs the work. A certified ITAD provider delivers disposal, but the organization retains accountability. The organization specifies erasure and destruction standards in the contract (A.5.19–A.5.22) and verifies certificates of destruction | Risk [EX-11](risk-register.md#ex-11-a-laptop-or-storage-device-goes-missing-on-the-road) |

## A.8 Technological Controls (34 of 34 applicable)

| Control | Title | Applicable | Status | Justification | Applies because |
|---|---|---|---|---|---|
| A.8.1 | User end point devices | Y | Implemented | Laptop and mobile device management policy and tooling (MDM) in place | Risk [EX-11](risk-register.md#ex-11-a-laptop-or-storage-device-goes-missing-on-the-road) |
| A.8.2 | Privileged access rights | Y | In Progress | Privileged access management (PAM) controls administrative accounts | Risk [EX-01](risk-register.md#ex-01-an-attacker-takes-over-an-administrator-account) |
| A.8.3 | Information access restriction | Y | In Progress | RBAC and data access controls restrict access based on classification | Risk [EX-02](risk-register.md#ex-02-a-current-or-former-employee-takes-customer-data) |
| A.8.4 | Access to source code | Y | Implemented | Repository access controls (Git) limit source code access by role | Risk [EX-07](risk-register.md#ex-07-a-faulty-or-insecure-change-reaches-the-live-product) |
| A.8.5 | Secure authentication | Y | Implemented | MFA and SSO standards enforced across all critical systems | Risk [EX-01](risk-register.md#ex-01-an-attacker-takes-over-an-administrator-account) |
| A.8.6 | Capacity management | Y | In Progress | Capacity monitoring and planning prevent performance-related availability loss | Risk [EX-14](risk-register.md#ex-14-the-customer-portal-is-overloaded-or-fails-at-peak-times) |
| A.8.7 | Protection against malware | Y | Implemented | EDR and AV deployed on all endpoints and servers | Risk [EX-04](risk-register.md#ex-04-ransomware-encrypts-the-shared-files-and-systems) |
| A.8.8 | Management of technical vulnerabilities | Y | In Progress | Vulnerability management programme using Qualys/Nessus | Risk [EX-05](risk-register.md#ex-05-an-attacker-uses-a-known-vulnerability-before-it-is-fixed) |
| A.8.9 | Configuration management | Y | In Progress | Hardening baselines and Infrastructure-as-Code (Terraform) enforce configuration | Risk [EX-05](risk-register.md#ex-05-an-attacker-uses-a-known-vulnerability-before-it-is-fixed), [EX-06](risk-register.md#ex-06-cloud-storage-with-customer-files-is-open-to-the-public) |
| A.8.10 | Information deletion | Y | In Progress | Data deletion policy enforces retention schedules and secure erasure | Risk [EX-13](risk-register.md#ex-13-confidential-information-goes-to-the-wrong-person-or-is-kept-too-long)<br>**Law:** GDPR Article 5(1)(e) limits how long the company may keep personal data. |
| A.8.11 | Data masking | Y | In Progress | Pseudonymisation and anonymisation applied to test and development data | Risk [EX-12](risk-register.md#ex-12-real-customer-data-ends-up-in-a-test-system) |
| A.8.12 | Data leakage prevention | Y | Planned | DLP controls protect sensitive data in email and cloud storage channels | Risk [EX-06](risk-register.md#ex-06-cloud-storage-with-customer-files-is-open-to-the-public), [EX-13](risk-register.md#ex-13-confidential-information-goes-to-the-wrong-person-or-is-kept-too-long) |
| A.8.13 | Information backup | Y | Implemented | Backup strategy follows 3-2-1 rule; recovery tested at least annually | Risk [EX-04](risk-register.md#ex-04-ransomware-encrypts-the-shared-files-and-systems) |
| A.8.14 | Redundancy of information processing facilities | Y | In Progress | High-availability configuration for all business-critical systems | Risk [EX-14](risk-register.md#ex-14-the-customer-portal-is-overloaded-or-fails-at-peak-times) |
| A.8.15 | Logging | Y | In Progress | Centralised log aggregation via SIEM (Splunk) covers all critical systems | Risk [EX-04](risk-register.md#ex-04-ransomware-encrypts-the-shared-files-and-systems) |
| A.8.16 | Monitoring activities | Y | In Progress | SIEM-based alerting and anomaly detection with defined response playbooks | Risk [EX-04](risk-register.md#ex-04-ransomware-encrypts-the-shared-files-and-systems) |
| A.8.17 | Clock synchronization | Y | Implemented | NTP synchronisation enforced on all systems to ensure log integrity | Risk [EX-04](risk-register.md#ex-04-ransomware-encrypts-the-shared-files-and-systems) |
| A.8.18 | Use of privileged utility programs | Y | In Progress | Controls on privileged tools (sudo, admin consoles) limit misuse risk | Risk [EX-01](risk-register.md#ex-01-an-attacker-takes-over-an-administrator-account) |
| A.8.19 | Installation of software on operational systems | Y | In Progress | Software deployment policy and application whitelisting restrict unauthorised installs | Risk [EX-05](risk-register.md#ex-05-an-attacker-uses-a-known-vulnerability-before-it-is-fixed) |
| A.8.20 | Networks security | Y | Implemented | Firewall rules and network segmentation protect the internal environment | Risk [EX-05](risk-register.md#ex-05-an-attacker-uses-a-known-vulnerability-before-it-is-fixed) |
| A.8.21 | Security of network services | Y | Implemented | Secure configuration of DNS, DHCP, VPN, and other network services | Risk [EX-05](risk-register.md#ex-05-an-attacker-uses-a-known-vulnerability-before-it-is-fixed) |
| A.8.22 | Segregation of networks | Y | Implemented | VLAN segmentation and DMZ architecture isolate sensitive network zones | Risk [EX-05](risk-register.md#ex-05-an-attacker-uses-a-known-vulnerability-before-it-is-fixed) |
| A.8.23 | Web filtering | Y | Implemented | Proxy and URL filtering applied to all internet-bound traffic | Risk [EX-03](risk-register.md#ex-03-a-forged-request-diverts-a-payment) |
| A.8.24 | Use of cryptography | Y | Implemented | TLS enforced in transit; encryption at rest for classified data stores | Risk [EX-06](risk-register.md#ex-06-cloud-storage-with-customer-files-is-open-to-the-public), [EX-11](risk-register.md#ex-11-a-laptop-or-storage-device-goes-missing-on-the-road) |
| A.8.25 | Secure development life cycle | Y | In Progress | Secure SDLC and DevSecOps practices integrated into development pipelines | Risk [EX-07](risk-register.md#ex-07-a-faulty-or-insecure-change-reaches-the-live-product) |
| A.8.26 | Application security requirements | Y | In Progress | Security requirements documented and reviewed at the start of all projects | Risk [EX-07](risk-register.md#ex-07-a-faulty-or-insecure-change-reaches-the-live-product) |
| A.8.27 | Secure system architecture and engineering principles | Y | Planned | Security-by-design and zero-trust principles guide architecture decisions | Risk [EX-07](risk-register.md#ex-07-a-faulty-or-insecure-change-reaches-the-live-product) |
| A.8.28 | Secure coding | Y | In Progress | Code review standards and SAST/DAST tooling enforce secure coding | Risk [EX-07](risk-register.md#ex-07-a-faulty-or-insecure-change-reaches-the-live-product) |
| A.8.29 | Security testing in development and acceptance | Y | In Progress | Penetration testing and security acceptance criteria gate production releases | Risk [EX-07](risk-register.md#ex-07-a-faulty-or-insecure-change-reaches-the-live-product) |
| A.8.30 | Outsourced development | Y | In Progress | Security requirements contractually imposed on all external development partners | Risk [EX-08](risk-register.md#ex-08-a-supplier-or-software-library-brings-in-an-attacker) |
| A.8.31 | Separation of development, test and production environments | Y | Implemented | Separate environments enforced; production data is prohibited in test environments | Risk [EX-07](risk-register.md#ex-07-a-faulty-or-insecure-change-reaches-the-live-product), [EX-12](risk-register.md#ex-12-real-customer-data-ends-up-in-a-test-system) |
| A.8.32 | Change management | Y | Implemented | Formal change management process controls all changes to production systems | Risk [EX-07](risk-register.md#ex-07-a-faulty-or-insecure-change-reaches-the-live-product) |
| A.8.33 | Test information | Y | In Progress | Production data anonymised before use in test and development environments | Risk [EX-12](risk-register.md#ex-12-real-customer-data-ends-up-in-a-test-system) |
| A.8.34 | Protection of information systems during audit testing | Y | In Progress | Internal audits and vulnerability scans assess operational systems; test scope, timing, tooling and read-only access are agreed with system owners in advance to limit disruption | Risk [EX-07](risk-register.md#ex-07-a-faulty-or-insecure-change-reaches-the-live-product) |

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
