# Annex A overview

As of 2026-12-01. **Invented data.** The page shows how the overview works, and says nothing about a real control.

The page sets no conclusion. A passed script doesn't replace the manual test, and a person decides whether a control works.

| What | Controls |
|---|---|
| Do first | 35 |
| Then | 5 |
| Plan | 1 |
| Only the manual test is missing | 52 |
| Nothing to do now | 0 |
| Don't apply | 0 |

The word "stale" means that the evidence of a check is older than its limit, so nobody knows the state of today.

## Do first

| Control | Why | What passed |
|---|---|---|
| A.5.3 Segregation of duties | exported lists of 2026-12-01, role-conflicts, "Nobody holds two roles that exclude each other": P-02 holds both approve payment and create payment<br>no complete manual test |  |
| A.5.9 Inventory of information and other associated assets | exported lists of 2026-12-01, unknown-assets, "The inventory and the network scan name the same systems": cam-unknown found by the scan, but not in the inventory; srv-old-1 in the inventory, but not found by the scan<br>no complete manual test |  |
| A.5.11 Return of assets | exported lists of 2026-12-01, leaver-devices, "Devices of leavers are returned within 7 days": LT-103 still assigned 18 days after the last day of P-03<br>no complete manual test |  |
| A.5.13 Labelling of information | exported lists of 2026-12-01, labels, "Every document has a valid label": DOC-4 has no label<br>no complete manual test |  |
| A.5.14 Information transfer | exported lists of 2026-12-01, transfer-settings, "Transfer services need TLS 1.2 or newer and block anonymous sharing": file-share allows sharing without a login; partner-sftp-web accepts connections without TLS 1.2<br>no complete manual test |  |
| A.5.18 Access rights | exported lists of 2026-12-01, leaver-accounts, "Accounts of leavers are disabled within 1 day": acc-03 still active 18 days after the last day of P-03; acc-04-admin disabled 10 days after the last day of P-04; acc-99 active, but its person isn't in the people list<br>no complete manual test |  |
| A.5.19 Information security in supplier relationships | the manual test MT-10 failed, and nobody recorded a finding |  |
| A.5.25 Assessment and decision on information security events | exported lists of 2026-12-01, triage-time, "Security events are assessed in time": EV-3 assessed_at came after 7 hours, and the limit is 4; EV-4 assessed_at is still empty after the limit of 24 hours<br>no complete manual test |  |
| A.5.26 Response to information security incidents | exported lists of 2026-12-01, response-time, "Security incidents are contained in time": INC-2 contained_at came after 102 hours, and the limit is 72<br>no complete manual test |  |
| A.5.27 Learning from information security incidents | exported lists of 2026-12-01, incident-review, "Closed incidents are reviewed within 14 days": INC-2 reviewed_at is still empty after the limit of 336 hours<br>exported lists of 2026-12-01, incident-actions, "Actions from incident reviews aren't overdue": ACT-3 is overdue<br>no complete manual test |  |
| A.6.3 Information security awareness, education and training | exported lists of 2026-12-01, training, "Everybody finished the security training in the last 365 days": P-02 has no training from the last 365 days; P-06 is missing. The list people expects it; P-07 is missing. The list people expects it | last manual test MT-03 passed, next one due on 2027-03-03 |
| A.6.5 Responsibilities after termination or change of employment | exported lists of 2026-12-01, leaver-accounts, "Accounts of leavers are disabled within 1 day": acc-03 still active 18 days after the last day of P-03; acc-04-admin disabled 10 days after the last day of P-04; acc-99 active, but its person isn't in the people list<br>no complete manual test |  |
| A.6.7 Remote working | exported lists of 2026-12-01, remote-access, "Remote access needs MFA and a managed device": acc-02 can connect without MFA; acc-06 can connect from any device<br>no complete manual test |  |
| A.7.2 Physical entry | exported lists of 2026-12-01, leaver-badges, "Badges of leavers are blocked within 3 days": B-04 still active 32 days after the last day of P-04<br>exported lists of 2026-12-01, badge-use-after-leaving, "No badge of a leaver is used after the last day": B-04 used after the last day of P-04 (2 entries) | last manual test MT-05 passed, next one due on 2027-09-14 |
| A.7.4 Physical security monitoring | exported lists of 2026-12-01, cameras-and-doors, "Cameras and door sensors work and record": CAM-2 is missing. The list sensor_plan expects it; DOOR-1 is offline; DOOR-1 sent no data in the last day<br>no complete manual test |  |
| A.7.5 Protecting against physical and environmental threats | exported lists of 2026-12-01, environment-sensors, "Temperature, water and smoke sensors work and had an alarm test": WATER-1 had no alarm test in the last 365 days<br>no complete manual test |  |
| A.7.7 Clear desk and clear screen | exported lists of 2026-12-01, screen-lock, "Managed devices lock the screen after 10 minutes or less": LT-105 locks the screen after more than 10 minutes; LT-106 is missing. The list devices expects it<br>no complete manual test |  |
| A.7.9 Security of assets off-premises | exported lists of 2026-12-01, portable-devices, "Laptops and phones are encrypted and reported in the last 14 days": LT-105 isn't encrypted<br>no complete manual test |  |
| A.7.10 Storage media | exported lists of 2026-12-01, removable-media, "Managed devices block or encrypt removable media": LT-105 allows removable media without encryption; LT-106 is missing. The list devices expects it<br>no complete manual test |  |
| A.7.11 Supporting utilities | exported lists of 2026-12-01, power-supplies, "Backup power supplies are charged and passed a test in the last 90 days": UPS-2 failed its last test; UPS-2 had no test in the last 90 days; UPS-2 has less than 80% battery capacity<br>no complete manual test |  |
| A.7.13 Equipment maintenance | exported lists of 2026-12-01, maintenance, "No maintenance is overdue": GEN-1 has overdue maintenance or no date for it<br>no complete manual test |  |
| A.7.14 Secure disposal or re-use of equipment | exported lists of 2026-12-01, erasure-certificates, "Every disposed device has an erasure certificate": SN-1002 disposed, but has no erasure certificate; SN-1009 has an erasure certificate, but isn't in the list of disposed devices<br>no complete manual test |  |
| A.8.1 User end point devices | exported lists of 2026-12-01, managed-devices, "Every assigned device is managed and has a supported system": LT-102 runs a system that isn't on the list of supported ones; LT-103 hasn't reported in the last 14 days; LT-106 is missing. The list devices expects it<br>no complete manual test |  |
| A.8.5 Secure authentication | the server check of 2026-12-01 failed: SSH login: password yes, keyboard-interactive no, public key yes; root login no; source: sshd -T stamp 30 min old<br>no complete manual test |  |
| A.8.8 Management of technical vulnerabilities | the server check of 2026-12-01 failed: automatic security updates on; 2 security updates pending (2 new since the last run, 0 left pending by a run); reboot required<br>no complete manual test |  |
| A.8.10 Information deletion | exported lists of 2026-12-01, retention, "No record is older than the limit of its store": REC-2 is 1005 days old, and support tickets keeps records for 730 days; REC-3 is 320 days old, and applications keeps records for 180 days<br>no complete manual test |  |
| A.8.11 Data masking | exported lists of 2026-12-01, masked-values, "The masked dataset has no real contact details": M-2 has a real value in phone<br>no complete manual test |  |
| A.8.13 Information backup | finding F-02 is overdue: fix due on 2026-10-31<br>the last manual test MT-06 failed | server check of 2026-12-01 passed: off-site encrypted backup (restic): last success 8.0 h ago; unit result: success; timer: active; restore drill 30 days ago: 1840 files and 1 databases usable, data restored in 41 seconds |
| A.8.14 Redundancy of information processing facilities | exported lists of 2026-12-01, second-instance, "Every critical service has two healthy instances": login has fewer than two healthy instances<br>no complete manual test |  |
| A.8.22 Segregation of networks | exported lists of 2026-12-01, network-paths, "Only allowed connections between network zones work": guest/server:22 works, but isn't allowed; office/printer:631 allowed, but didn't work or wasn't tried<br>no complete manual test |  |
| A.8.23 Web filtering | exported lists of 2026-12-01, web-filter, "Every assigned device blocks the test domain": LT-102 opened the blocked test domain; LT-105 had no test in the last 31 days<br>no complete manual test |  |
| A.8.30 Outsourced development | exported lists of 2026-12-01, supplier-changes, "Code from suppliers was reviewed and tested": CHG-2 had no review by our own staff; CHG-3 was merged without passed tests<br>no complete manual test |  |
| A.8.31 Separation of development, test and production environments | exported lists of 2026-12-01, separate-environments, "Development, test and production share no accounts, networks or credentials": net-10 is used in production and test<br>no complete manual test |  |
| A.8.33 Test information | exported lists of 2026-12-01, test-data, "The test data has no real contact details": T-2 has a real value in email<br>no complete manual test |  |
| A.8.34 Protection of information systems during audit testing | exported lists of 2026-12-01, audit-accounts, "Active audit accounts can only read and end with the audit": audit-3 can change data; audit-3 is still active after the audit or has no end date<br>no complete manual test |  |

## Then

| Control | Why | What passed |
|---|---|---|
| A.5.12 Classification of information | the test record MT-09 doesn't count: the sample is too small: 10 of 400, needed 25<br>no complete manual test |  |
| A.5.16 Identity management | the manual test is overdue since 2026-11-10 | last manual test MT-01 passed, next one due on 2026-11-10 |
| A.5.24 Information security incident management planning and preparation | finding F-03 is open: fixed on 2026-11-06, retest due on 2026-12-15<br>the last manual test MT-07 failed |  |
| A.5.35 Independent review of information security | the test record MT-11 doesn't count: the extra step of this control isn't done<br>no complete manual test |  |
| A.8.9 Configuration management | the test record MT-08 doesn't count: the tester owns the control<br>no complete manual test | server check of 2026-12-01 passed: latest config-repo CI on main: success (configuration validation and tests); 1 locally added units, 0 in no reviewed repository |

## Plan

| Control | Why | What passed |
|---|---|---|
| A.6.1 Screening | the manual test is due on 2026-12-15 | last manual test MT-02 passed, next one due on 2026-12-15 |

## Only the manual test is missing

- A.5.1 Policies for information security
- A.5.2 Information security roles and responsibilities
- A.5.4 Management responsibilities
- A.5.5 Contact with authorities
- A.5.6 Contact with special interest groups
- A.5.7 Threat intelligence
- A.5.8 Information security in project management
- A.5.10 Acceptable use of information and other associated assets
- A.5.15 Access control
- A.5.17 Authentication information
- A.5.20 Addressing information security within supplier agreements
- A.5.21 Managing information security in the ICT supply chain
- A.5.22 Monitoring, review and change management of supplier services
- A.5.23 Information security for use of cloud services
- A.5.28 Collection of evidence
- A.5.29 Information security during disruption
- A.5.30 ICT readiness for business continuity
- A.5.31 Legal, statutory, regulatory and contractual requirements
- A.5.32 Intellectual property rights
- A.5.33 Protection of records
- A.5.34 Privacy and protection of personal identifiable information (PII)
- A.5.36 Compliance with policies, rules and standards for information security
- A.5.37 Documented operating procedures
- A.6.2 Terms and conditions of employment
- A.6.4 Disciplinary process
- A.6.6 Confidentiality or non-disclosure agreements
- A.6.8 Information security event reporting
- A.7.1 Physical security perimeters
- A.7.3 Securing offices, rooms and facilities
- A.7.6 Working in secure areas
- A.7.8 Equipment siting and protection
- A.7.12 Cabling security
- A.8.2 Privileged access rights
- A.8.3 Information access restriction
- A.8.4 Access to source code
- A.8.6 Capacity management
- A.8.7 Protection against malware
- A.8.12 Data leakage prevention
- A.8.15 Logging
- A.8.16 Monitoring activities
- A.8.17 Clock synchronization
- A.8.18 Use of privileged utility programs
- A.8.19 Installation of software on operational systems
- A.8.20 Networks security
- A.8.21 Security of network services
- A.8.24 Use of cryptography
- A.8.25 Secure development life cycle
- A.8.26 Application security requirements
- A.8.27 Secure system architecture and engineering principles
- A.8.28 Secure coding
- A.8.29 Security testing in development and acceptance
- A.8.32 Change management

## Accepted for now

| Control | Finding |
|---|---|
| A.7.9 Security of assets off-premises | LT-103 hasn't reported in the last 14 days, until 2026-12-18 by CISO: The device is with the repair service and comes back on 11 December |

## Files behind this page

| Source | File | Date | SHA-256 |
|---|---|---|---|
| register | evidence-register.json | 2026-12-01T03:35:00+00:00 | `d9b7a4ad94f0` |
| exports | export-checks.json | 2026-12-01, oldest list from 2026-12-01 | `503a67e59519` |
| tests | example.json | see each test | `b73059a7ea5d` |
