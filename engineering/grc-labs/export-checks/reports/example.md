# Export checks

As of 2026-12-01. **Invented data.** The results show that the rules work, not that a real control does.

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

## Accounts of leavers are disabled within 1 day

- `acc-03`: still active 18 days after the last day of P-03
- `acc-04-admin`: disabled 10 days after the last day of P-04
- `acc-99`: active, but its person isn't in the people list

Not proven: Leavers that HR did not record, shared credentials, and systems without an export.

## Devices of leavers are returned within 7 days

- `LT-103`: still assigned 18 days after the last day of P-03

Not proven: That the device was physically returned, or that a device is missing from the register.

## Badges of leavers are blocked within 3 days

- `B-04`: still active 32 days after the last day of P-04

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

Not proven: That the decision was right, or that every event was reported.

## Security incidents are contained in time

- `INC-2`: contained_at came after 102 hours, and the limit is 72

Not proven: That the response worked, or that all incidents were logged.

## Closed incidents are reviewed within 14 days

- `INC-2`: reviewed_at is still empty after the limit of 336 hours

Not proven: That the review found the root cause.

## Actions from incident reviews aren't overdue

- `ACT-3`: is overdue

Not proven: That a finished action solved the problem.

## Everybody finished the security training in the last 365 days

- `P-02`: has no training from the last 365 days
- `P-06`: is missing. The list people expects it
- `P-07`: is missing. The list people expects it

Not proven: That people learned something or act differently.

## Remote access needs MFA and a managed device

- `acc-02`: can connect without MFA
- `acc-06`: can connect from any device

Not proven: How people work at home, who can see the screen, and remote access that the list leaves out.

## Cameras and door sensors work and record

- `CAM-2`: is missing. The list sensor_plan expects it
- `DOOR-1`: is offline
- `DOOR-1`: sent no data in the last day

Not proven: That the coverage is right, or that anyone watches and responds.

## Temperature, water and smoke sensors work and had an alarm test

- `WATER-1`: had no alarm test in the last 365 days

Not proven: Protection against flood, fire and break-in, which needs an inspection.

## Managed devices lock the screen after 10 minutes or less

- `LT-105`: locks the screen after more than 10 minutes
- `LT-106`: is missing. The list devices expects it

Not proven: Paper on desks, and whether people lock the screen when they leave.

## Laptops and phones are encrypted and reported in the last 14 days

- `LT-105`: isn't encrypted

Accepted for now:

- `LT-103`: hasn't reported in the last 14 days. Accepted until 2026-12-18 by CISO: The device is with the repair service and comes back on 11 December

Not proven: Physical care of the device, and devices without management.

## Managed devices block or encrypt removable media

- `LT-105`: allows removable media without encryption
- `LT-106`: is missing. The list devices expects it

Not proven: Media outside managed devices, and their transport or destruction.

## Backup power supplies are charged and passed a test in the last 90 days

- `UPS-2`: failed its last test
- `UPS-2`: had no test in the last 90 days
- `UPS-2`: has less than 80% battery capacity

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

Not proven: Devices that are in neither list, and what people do with them.

## Every critical service has two healthy instances

- `login`: has fewer than two healthy instances

Not proven: That failover works, which only a failover test shows.

## Only allowed connections between network zones work

- `guest/server:22`: works, but isn't allowed
- `office/printer:631`: allowed, but didn't work or wasn't tried

Not proven: Paths that nobody tried.

## Every assigned device blocks the test domain

- `LT-102`: opened the blocked test domain
- `LT-105`: had no test in the last 31 days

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
