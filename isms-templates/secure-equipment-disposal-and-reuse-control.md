# Secure Equipment Disposal and Reuse Control

- Type: control
- Requirement: supporting
- PDCA phase: do
- Artefact ID: ART-9389E39C

Ensure no the organization information, licensed software, or identifying markings leave the organization on disposed or reused equipment — every storage-bearing device is verifiably sanitized or destroyed before it changes hands.

## Framework mapping

- ISO 27002: 7.14
- NIS2: Article 21(2)(i)
- PCI DSS: 9.4.7
- SOC 2: CC6.5, C1.2

## Template

### Control Objective

Ensure no the organization information, licensed software, or identifying markings leave the organization on disposed or reused equipment — every storage-bearing device is verifiably sanitized or destroyed before it changes hands.

### Control Specification

| Attribute | Requirement |
|---|---|
| Control owner | IT Operations Manager (Process Owner of the [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md)). The Chief Information Security Officer (CISO) is accountable for the ISMS and its processes |
| Operator | IT Operations Manager (sanitisation); IT Asset Manager (asset records); certified destruction vendor for physical destruction |
| Nature | Preventive; manual process with verification gates, vendor-supported |
| Trigger / frequency | Every disposal, return, repair shipment, lease return, or internal reuse of storage-bearing equipment |
| Coverage | Endpoints, servers, storage systems, network devices with storage, printers/copiers with disks, mobile devices, and embedded storage in the ISMS scope (removable media per [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md)) |
| Required mechanism | Sanitization standard by classification (cryptographic erase, overwrite, or physical destruction), verification step independent of the executor, destruction certificates, asset-register closure, label removal |
| Key dependencies | [Asset Inventory Management](asset-inventory-management.md) (device-to-data traceability), [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md), [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md), vendor agreements per [Supplier Management Policy](supplier-management-policy.md), encryption state from [Endpoint Device Security Control](endpoint-device-security-control.md) |

### Control Operation

1. Route every storage-bearing device leaving service through the [Decommissioning of Equipment Procedure](decommissioning-of-equipment-procedure.md); no disposal, donation, sale, lease return, or reuse outside it.
2. Select the sanitization method by the highest classification ever stored: approved cryptographic erase or overwrite for reuse; physical destruction for failed media or where required by classification.
3. Verify sanitization through a second person or automated verification report — independent of whoever executed it — before release.
4. Use only approved destruction vendors under contract; obtain itemized certificates of destruction with serial numbers; maintain chain of custody from handover to certificate.
5. Remove asset tags, the organization labels, and configuration identifiers before equipment leaves the organization.
6. Record each device's outcome in [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) (device, serial, method, executor, verifier, date, certificate reference) and close the asset-register entry.
7. For equipment under warranty/repair leaving site with storage that cannot be sanitized, remove and retain the storage or apply the vendor-exchange exception below.

### Evidence

- [Sanitization and Destruction Logs](sanitization-and-destruction-logs.md) entries with executor, verifier, method, and dates.
- Vendor destruction certificates with serial-number itemization and chain-of-custody records.
- Sanitization verification reports.
- Asset-register closures reconciled to disposal records.
- Vendor agreement with security obligations.

### Test Procedure

1. Reconcile asset-register disposals for the period against sanitization/destruction log entries; investigate unmatched assets.
2. Sample disposed and reused devices; verify method matched classification, verification was independent, and certificates exist with correct serials.
3. Trace chain of custody for a sample of vendor-destroyed lots from handover to certificate.
4. Forensically inspect (authorised) a sample of sanitized devices awaiting reuse for recoverable data.
5. Physically inspect a sample of equipment staged for disposal: labels removed, storage sanitized or pulled.
6. Verify the destruction vendor's contract and current certifications.

#### Test Specification

The sample is reproducible: an independent tester who repeats the selection with the recorded seed obtains the same items.

| Parameter | Specification |
|---|---|
| Population | Endpoints, servers, storage systems, network devices with storage, printers/copiers with disks, mobile devices, and embedded storage in the ISMS scope (removable media per [Secure Reuse or Disposal of Removable Storage Media](secure-reuse-or-disposal-of-removable-storage-media.md)) |
| Sampling frame | A complete extract of the population for the test period, reconciled to the control inventory and record count before any item is selected |
| Sample size | 100% for populations of 25 or fewer; 10% (minimum 25 items) for populations of 26-250; 25 items for populations above 250 |
| Selection method | Deterministic pseudo-random draw over the population sorted by its unique identifier, seeded with the control identifier and the test period. The seed is recorded with the results so an independent tester reproduces the identical sample |
| Tested in full | Privileged and emergency actions, manual overrides, approved exceptions, and every deviation carried forward from the previous test - these are never sampled |
| Test cadence | At least annually, and again after any material change to the control, its systems, or its population; operating evidence is reviewed at the control's own frequency (Every disposal, return, repair shipment, lease return, or internal reuse of storage-bearing equipment) |
| Tolerance | Zero unremediated deviations in the items tested in full. Any deviation in the random sample triggers root-cause analysis and a second sample of equal size; two or more deviations across both samples is a control failure and is raised as a nonconformity |

### Success Criteria

- Every disposed storage-bearing asset in the register has a matching, complete sanitization or destruction record.
- Sampled devices yield no recoverable the organization data.
- Methods match classification requirements; verification is independent in every sampled case.
- Vendor lots show unbroken chain of custody and itemized certificates.
- No staged equipment carries the organization labels or unsanitized storage.

### Exceptions and Remediation

Vendor-exchange programs that require returning failed storage (warranty swaps) are permissible only where the media was encrypted throughout its life or the vendor contractually guarantees certified destruction — otherwise the media shall be retained and destroyed internally. Disposal without a sanitization record is never acceptable. A device discovered to have left the organization with recoverable data shall be treated as a security incident: assess the data, attempt recovery of the device, notify per legal/regulatory obligations, and remediate the process gap that allowed it.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
