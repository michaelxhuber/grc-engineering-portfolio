# Export checks

As of 2026-12-01. **Invented data.** The results show that the rules work, not that a real control does.

32 of 32 rules ran on 37 lists.

| Check | Result | Compared | Evidence IDs |
|---|---|---|---|
| Accounts of leavers are disabled within 1 day | Fail | 2 people | A.6.5.leaver-accounts, A.5.18.leaver-accounts |
| Devices of leavers are returned within 7 days | Fail | 2 people | A.5.11.leaver-devices |
| Badges of leavers are blocked within 3 days | Fail | 2 people | A.7.2.leaver-badges |
| No badge of a leaver is used after the last day | Fail | 3 people | A.7.2.badge-use-after-leaving |
| Nobody holds two roles that exclude each other | Fail | 3 people | A.5.3.role-conflicts |
| The inventory and the network scan name the same systems | Fail | 5 entries | A.5.9.unknown-assets |
| Every document has a valid label | Fail | 4 entries | A.5.13.labels |
| Transfer services need TLS 1.2 or newer and block anonymous sharing | Fail | 3 entries | A.5.14.transfer-settings |
| Security events are assessed in time | Fail | 4 entries | A.5.25.triage-time |
| Security incidents are contained in time | Fail | 3 entries | A.5.26.response-time |
| Closed incidents are reviewed within 14 days | Fail | 2 entries | A.5.27.incident-review |
| Actions from incident reviews aren't overdue | Fail | 2 entries | A.5.27.incident-actions |
| Everybody finished the security training in the last 365 days | Fail | 4 entries | A.6.3.training |
| Remote access needs MFA and a managed device | Fail | 3 entries | A.6.7.remote-access |
| Cameras and door sensors work and record | Fail | 3 entries | A.7.4.cameras-and-doors |
| Temperature, water and smoke sensors work and had an alarm test | Fail | 3 entries | A.7.5.environment-sensors |
| Managed devices lock the screen after 10 minutes or less | Fail | 5 entries | A.7.7.screen-lock |
| Laptops and phones are encrypted and reported in the last 14 days | Fail | 4 entries | A.7.9.portable-devices |
| Managed devices block or encrypt removable media | Fail | 5 entries | A.7.10.removable-media |
| Backup power supplies are charged and passed a test in the last 90 days | Fail | 2 entries | A.7.11.power-supplies |
| No maintenance is overdue | Fail | 3 entries | A.7.13.maintenance |
| Every disposed device has an erasure certificate | Fail | 3 entries | A.7.14.erasure-certificates |
| Every assigned device is managed and has a supported system | Fail | 5 entries | A.8.1.managed-devices |
| Every critical service has two healthy instances | Fail | 2 entries | A.8.14.second-instance |
| Only allowed connections between network zones work | Fail | 3 entries | A.8.22.network-paths |
| Every assigned device blocks the test domain | Fail | 5 entries | A.8.23.web-filter |
| Code from suppliers was reviewed and tested | Fail | 3 entries | A.8.30.supplier-changes |
| Active audit accounts can only read and end with the audit | Fail | 2 entries | A.8.34.audit-accounts |
| No record is older than the limit of its store | Fail | 3 entries | A.8.10.retention |
| The masked dataset has no real contact details | Fail | 3 entries | A.8.11.masked-values |
| Development, test and production share no accounts, networks or credentials | Fail | 6 entries | A.8.31.separate-environments |
| The test data has no real contact details | Fail | 2 entries | A.8.33.test-data |

## Lists

| List | Exported on | Rows | Source | Exported by | SHA-256 |
|---|---|---|---|---|---|
| accounts | 2026-12-01 | 9 | Directory service | IT operations | `bd41b78b5231` |
| allowed\_paths | 2026-12-01 | 2 | not named | not named | `f1819affa4a7` |
| audit\_accounts | 2026-12-01 | 3 | not named | not named | `576960d9b160` |
| badge\_log | 2026-12-01 | 6 | not named | not named | `74d3a3c7b1fd` |
| badges | 2026-12-01 | 7 | not named | not named | `7b823274e628` |
| connection\_tests | 2026-12-01 | 4 | not named | not named | `500eb521c1df` |
| critical\_services | 2026-12-01 | 2 | not named | not named | `692fe880dfd3` |
| devices | 2026-12-01 | 7 | Device register | IT operations | `25b2e05c2c7c` |
| discovered | 2026-12-01 | 4 | not named | not named | `d8eb220dd4c6` |
| disposals | 2026-12-01 | 2 | not named | not named | `a4f253f1292c` |
| documents | 2026-12-01 | 4 | not named | not named | `ab00384f1e02` |
| environment\_resources | 2026-12-01 | 7 | not named | not named | `a94b8fc9ca08` |
| erasure\_certificates | 2026-12-01 | 2 | not named | not named | `c878cd393ed9` |
| events | 2026-12-01 | 4 | not named | not named | `a6f2897df613` |
| incident\_actions | 2026-12-01 | 3 | not named | not named | `99e535271ffe` |
| incidents | 2026-12-01 | 3 | not named | not named | `d25d031d465c` |
| inventory | 2026-12-01 | 5 | not named | not named | `ae31bcb40882` |
| maintenance | 2026-12-01 | 3 | not named | not named | `60a47f728fd3` |
| managed\_devices | 2026-12-01 | 4 | not named | not named | `ca610d8e09b6` |
| masked\_customers | 2026-12-01 | 3 | not named | not named | `97aec2d08b3e` |
| people | 2026-12-01 | 7 | HR system | HR | `43ad075a37e7` |
| power\_supplies | 2026-12-01 | 2 | not named | not named | `4a43143a6eff` |
| production\_customers | 2026-12-01 | 3 | not named | not named | `fba5496cc8b2` |
| remote\_access | 2026-12-01 | 3 | not named | not named | `f7a9af1dc6d1` |
| retention\_limits | 2026-12-01 | 2 | not named | not named | `6fafcb695bec` |
| role\_assignments | 2026-12-01 | 5 | not named | not named | `5d2db227fe8a` |
| role\_conflicts | 2026-12-01 | 2 | not named | not named | `7460afd27f00` |
| roles | 2026-12-01 | 4 | not named | not named | `03058ceeb125` |
| sensor\_plan | 2026-12-01 | 6 | not named | not named | `3908d21dfa37` |
| sensors | 2026-12-01 | 5 | not named | not named | `c53f95573255` |
| stored\_records | 2026-12-01 | 4 | not named | not named | `3664154a35fe` |
| supplier\_changes | 2026-12-01 | 3 | not named | not named | `f8486e55a963` |
| supported\_systems | 2026-12-01 | 2 | not named | not named | `f9ee0d321533` |
| test\_customers | 2026-12-01 | 2 | not named | not named | `2e326ec5af33` |
| training | 2026-12-01 | 3 | not named | not named | `5ca199f5446b` |
| transfer\_services | 2026-12-01 | 3 | not named | not named | `0ae7eb546853` |
| web\_filter\_tests | 2026-12-01 | 5 | not named | not named | `14d08c6c6763` |

Every row of these lists was read. Nobody can tell from a list whether the source has more entries.
3 people have no last day and count as employed. A leaver without a date stays unseen.

## Accounts of leavers are disabled within 1 day

- `acc-03`: still active 18 days after the last day of P-03
- `acc-04-admin`: disabled 10 days after the last day of P-04
- `acc-99`: active, but its person isn't in the people list

Limits: grace days 1, late within days 365.

Not proven: Leavers that HR did not record, shared credentials, and systems without an export.

## Devices of leavers are returned within 7 days

- `LT-103`: still assigned 18 days after the last day of P-03

Limits: grace days 7, late within days 365.

Not proven: That the device was physically returned, or that a device is missing from the register.

## Badges of leavers are blocked within 3 days

- `B-04`: still active 32 days after the last day of P-04

Limits: grace days 3, late within days 365.

Not proven: Doors without a reader, mechanical keys, and whether a person needs access to an area.

## No badge of a leaver is used after the last day

- `B-04`: used after the last day of P-04 (2 entries)

Not proven: Tailgating, lent badges, doors without a reader, and days that the log doesn't cover.

## Nobody holds two roles that exclude each other

- `P-02`: holds both approve payment and create payment

Not proven: Conflicts that the list doesn't name, other systems, and two accounts used by one person.

## The inventory and the network scan name the same systems

- `cam-unknown`: found by the scan, but not in the inventory
- `srv-old-1`: in the inventory, but not found by the scan

Not proven: Assets that the scan can't see, and whether owner and classification are right.

## Every document has a valid label

- `DOC-4`: has no label

Not proven: That the label fits the content, and paper documents.

## Transfer services need TLS 1.2 or newer and block anonymous sharing

- `file-share`: allows sharing without a login
- `partner-sftp-web`: accepts connections without TLS 1.2

Not proven: Transfers over other channels, agreements with recipients and verbal transfers.

## Security events are assessed in time

- `EV-3`: assessed_at came after 7 hours, and the limit is 4
- `EV-4`: assessed_at is still empty after the limit of 24 hours

Limits: limit hours high 4, limit hours normal 24.

Not proven: That the decision was right, or that every event was reported.

## Security incidents are contained in time

- `INC-2`: contained_at came after 102 hours, and the limit is 72

Limits: limit hours high 24, limit hours medium 72, limit hours low 168.

Not proven: That the response worked, or that all incidents were logged.

## Closed incidents are reviewed within 14 days

- `INC-2`: reviewed_at is still empty after the limit of 336 hours

Limits: limit hours high 336, limit hours medium 336, limit hours low 336.

Not proven: That the review found the root cause.

## Actions from incident reviews aren't overdue

- `ACT-3`: is overdue

Not proven: That a finished action solved the problem.

## Everybody finished the security training in the last 365 days

- `P-02`: has no training from the last 365 days
- `P-06`: is missing. The list people expects it
- `P-07`: is missing. The list people expects it

Limits: completed on within days 365.

Not proven: That people learned something or act differently.

## Remote access needs MFA and a managed device

- `acc-02`: can connect without MFA
- `acc-06`: can connect from any device

Not proven: How people work at home, who can see the screen, and remote access that the list leaves out.

## Cameras and door sensors work and record

- `CAM-2`: is missing. The list sensor_plan expects it
- `DOOR-1`: is offline
- `DOOR-1`: sent no data in the last day

Limits: last data on within days 1.

Not proven: That the coverage is right, or that anyone watches and responds.

## Temperature, water and smoke sensors work and had an alarm test

- `WATER-1`: had no alarm test in the last 365 days

Limits: last data on within days 1, alarm tested on within days 365.

Not proven: Protection against flood, fire and break-in, which needs an inspection.

## Managed devices lock the screen after 10 minutes or less

- `LT-105`: locks the screen after more than 10 minutes
- `LT-106`: is missing. The list devices expects it

Limits: lock after minutes at least 1, lock after minutes at most 10.

Not proven: Paper on desks, and whether people lock the screen when they leave.

## Laptops and phones are encrypted and reported in the last 14 days

- `LT-105`: isn't encrypted

Accepted for now:

- `LT-103`: hasn't reported in the last 14 days. Accepted until 2026-12-18 by CISO: The device is with the repair service and comes back on 11 December

Limits: last check in within days 14.

Not proven: Physical care of the device, and devices without management.

## Managed devices block or encrypt removable media

- `LT-105`: allows removable media without encryption
- `LT-106`: is missing. The list devices expects it

Not proven: Media outside managed devices, and their transport or destruction.

## Backup power supplies are charged and passed a test in the last 90 days

- `UPS-2`: failed its last test
- `UPS-2`: had no test in the last 90 days
- `UPS-2`: has less than 80% battery capacity

Limits: battery percent at least 80, last test on within days 90.

Not proven: That the power lasts long enough under real load.

## No maintenance is overdue

- `GEN-1`: has overdue maintenance or no date for it

Not proven: The quality of the maintenance, and equipment that isn't in the plan.

## Every disposed device has an erasure certificate

- `SN-1002`: disposed, but has no erasure certificate
- `SN-1009`: has an erasure certificate, but isn't in the list of disposed devices

Not proven: That the data is gone, which needs a sample read of the media.

## Every assigned device is managed and has a supported system

- `LT-102`: runs a system that isn't on the list of supported ones
- `LT-103`: hasn't reported in the last 14 days
- `LT-106`: is missing. The list devices expects it

Limits: last check in within days 14.

Not proven: Devices that are in neither list, and what people do with them.

## Every critical service has two healthy instances

- `login`: has fewer than two healthy instances

Limits: healthy instances at least 2.

Not proven: That failover works, which only a failover test shows.

## Only allowed connections between network zones work

- `guest/server:22`: works, but isn't allowed
- `office/printer:631`: allowed, but didn't work or wasn't tried

Not proven: Paths that nobody tried.

## Every assigned device blocks the test domain

- `LT-102`: opened the blocked test domain
- `LT-105`: had no test in the last 31 days

Limits: tested on within days 31.

Not proven: That new malicious sites are blocked, or that nobody goes around the filter.

## Code from suppliers was reviewed and tested

- `CHG-2`: had no review by our own staff
- `CHG-3`: was merged without passed tests

Not proven: That the supplier develops securely.

## Active audit accounts can only read and end with the audit

- `audit-3`: can change data
- `audit-3`: is still active after the audit or has no end date

Not proven: That the audit was agreed, timed and supervised.

## No record is older than the limit of its store

- `REC-2`: is 1005 days old, and support tickets keeps records for 730 days
- `REC-3`: is 320 days old, and applications keeps records for 180 days

Not proven: Copies in backups, exports or other systems, and whether deleted data can be recovered.

## The masked dataset has no real contact details

- `M-2`: has a real value in phone

Not proven: That people can't be recognised from a combination of other columns.

## Development, test and production share no accounts, networks or credentials

- `net-10`: is used in production and test

Not proven: Shared admin accounts that the list leaves out, and manual connections.

## The test data has no real contact details

- `T-2`: has a real value in email

Not proven: Real data in other columns, in free text or from another source.
