# Export checks

As of 2026-12-01. **Invented data.** The results show that the rules work, not that a real control does.

| Check | Result | Compared | Evidence IDs |
|---|---|---|---|
| Accounts of leavers are disabled within 1 day | Fail | 2 people | A.6.5.leaver-accounts, A.5.18.leaver-accounts |
| Devices of leavers are returned within 7 days | Fail | 2 people | A.5.11.leaver-devices |
| Badges of leavers are blocked within 3 days | Fail | 2 people | A.7.2.leaver-badges |
| No badge of a leaver is used after the last day | Fail | 3 people | A.7.2.badge-use-after-leaving |
| Nobody holds two roles that exclude each other | Fail | 3 people | A.5.3.role-conflicts |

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
