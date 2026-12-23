# Manual tests for four controls

These tests cover the Annex A controls for which no control template has a fitting test procedure. The [process records](controls.md) link to them. They have the same structure as the tests in the [control templates](library.md).

**The same rules apply to all four tests:**

- **Sample size:** test every item if there are 25 or fewer. Test 10%, and at least 25 items, if there are 26 to 250. Test 25 items if there are more than 250.
- **Selection:** sort the population by its unique identifier and draw at random. Use the control ID and the test period as the seed, and record it, so that another tester gets the same sample.
- **Cadence:** test at least once a year, and again after a material change.
- **Tolerance:** one deviation in the sample leads to a root-cause analysis and a second sample of the same size. Two or more deviations across both samples mean that the control failed.
- **Tester:** the tester doesn't own or operate the control.

## A.5.2 Information security roles and responsibilities

**Population:** all roles in [Roles and Responsibilities](../isms-templates/roles-and-responsibilities.md), and all people who hold one of them.

### Test Procedure

1. Compare the roles in the record with those named in the policies, procedures and control templates in use. List duties without a role and roles without a duty.
2. Compare the record with the [Organizational Chart](../isms-templates/organizational-chart.md). Check that a current employee or contractor holds each role, and that a deputy is named where an absence would stop an urgent decision.
3. Interview a sample of role holders without showing them the record first. Ask what they are responsible for, what they may decide and to whom they report. Compare the answers with the record.
4. For the same sample, trace one recent decision or task to evidence that the role holder performed it or supervised the person who did.
5. Sample people who changed roles or left during the test period. Check that their security duties were handed over without a gap.

### Evidence

Approved role record, organizational chart, interview notes, handover records, and the decision or task record for each sampled role.

### Success Criteria

- Every security duty has exactly one accountable role, and a current person holds each role.
- Sampled role holders describe their duties and authority as the record does.
- Sampled duties were performed or supervised by the role holder.
- No duty was without a holder after a change of personnel.

## A.5.17 Authentication information

**Population:** all passwords, passkeys, tokens, keys, certificates and recovery methods for people and services in the inventory [Authentication Information](../isms-templates/authentication-information.md). This test covers how they are issued, handled and withdrawn. The [Secure Authentication Control](../isms-templates/secure-authentication-control.md) tests how systems use them at login.

### Test Procedure

1. Compare the inventory with the accounts and secrets that the sampled systems and the secrets management tool report. Investigate each one without an owner.
2. Sample newly issued credentials. Check that the identity was verified first, that the credential travelled through a protected channel, and that a temporary secret was changed at first use or expired.
3. Sample resets and recoveries, including high-risk ones. Check the identity verification, the independent approval where it is required, and the notice to the user through another channel.
4. Try a reset (authorised) as a caller with public information only. Check that the service desk refuses it.
5. Check in sampled systems that vendor default passwords are gone and that common or compromised passwords are rejected.
6. Search sampled repositories, tickets and shared folders (authorised) for stored passwords and keys.
7. Sample lost, compromised and departed users' credentials. Check that they and their active sessions were revoked in time.
8. Interview a sample of users about sharing, storing and reporting credentials. Compare their answers with the rules they received.

### Evidence

Inventory extract, issue, reset and revocation records, result of the reset attempt, configuration extracts, search results without the secrets themselves, and interview notes.

### Success Criteria

- Every sampled credential has an owner, and none is shared without an approved exception.
- No credential was issued, reset or recovered without identity verification.
- The unauthorised reset attempt failed.
- No default passwords and no unprotected secrets were found.
- Lost, compromised and unneeded credentials were revoked within the required time.

## A.5.34 Privacy and protection of PII

**Population:** all processing activities with personal data, and the data subject requests, processors, transfers and personal data breaches of the test period. The [Protection of PII Procedure](../isms-templates/protection-of-pii-procedure.md) describes the duties. This test doesn't replace legal advice.

### Test Procedure

1. Compare the record of processing activities with the systems, forms and suppliers in use. Investigate processing that isn't recorded.
2. Sample processing activities. Check that purpose, legal basis, data categories, recipients and retention period are recorded, and that the data collected is needed for the purpose.
3. For the same sample, check that the information given to data subjects matches the processing that takes place.
4. Sample data subject requests of each type. Recalculate the deadline from the date of receipt and check the identity check, the answer and what was done in the systems.
5. Check the access rights, protection and deletion of personal data in the sampled systems. Look for data that is past its retention period.
6. Sample processors and transfers outside the EEA. Check the contract, the transfer basis and the oversight.
7. Sample personal data breaches and security incidents with personal data. Check the risk assessment, the decision to notify or not, and the time from awareness to notification.
8. Check that a data protection impact assessment exists where high risk is likely, and that the advice of the Data Protection Officer (DPO) was sought and recorded.

### Evidence

Record of processing activities, privacy notices, request log with answers, access and deletion records, processor contracts, breach register and impact assessments. Remove personal data that the test doesn't need.

### Success Criteria

- Sampled processing is recorded, has a legal basis and matches the information given to data subjects.
- Sampled requests were answered completely and on time.
- Sampled systems hold no personal data past its retention period without a recorded reason.
- Every sampled processor and transfer has a valid contract or transfer basis.
- Every sampled breach has a recorded assessment and decision, and required notifications met their deadline.

## A.7.13 Equipment maintenance

**Population:** all equipment in the [Equipment Maintenance Programme](../isms-templates/equipment-maintenance-programme.md), and all planned, reactive and remote maintenance in the test period.

### Test Procedure

1. Compare the programme with the asset inventory. Investigate equipment that needs maintenance but isn't in the programme.
2. Compare the planned intervals with the manufacturer's instructions. Check that overdue work has a reason, a new date and an owner.
3. Sample completed maintenance. Check the authorisation, the technician's identity and competence, the work done, the parts replaced and the test results.
4. For the same sample, check that a usable backup existed before work that could lose data.
5. Sample visits by external technicians and remote sessions. Check supervision, individual accounts, the time limit, the log and the end of access after the work.
6. Sample equipment that left the site for repair. Check that its data was removed or protected and that its custody is recorded.
7. Inspect sampled equipment after maintenance. Check that someone other than the technician confirmed the secure configuration before it returned to service.

### Evidence

Maintenance programme, asset inventory extract, work orders, visitor and session logs, backup check, custody records and the release after maintenance.

### Success Criteria

- All equipment that needs maintenance is in the programme, and no overdue work lacks an owner and a date.
- Sampled work was authorised, recorded and done by a competent person.
- External and remote access was supervised or logged, and it ended with the work.
- No equipment left the site with unprotected data.
- Sampled equipment was checked independently before it returned to service.

---
Licence: content CC BY 4.0 · Author: Michael Huber
