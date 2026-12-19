# NIST SP 800-53 Rev 5 OSCAL and OLIR Control Lookup CLI

An offline, standard-library Python CLI for looking up NIST SP 800-53 Rev 5.2.0 controls (1,196 catalog IDs), control enhancements, parameter substitutions, supplemental guidance, and reference-only NIST OLIR ID-to-ID crosswalks across **6 reachable target frameworks**. The runtime test requires `AC-2 --crosswalk --json` to finish in under 1500 ms.

## Purpose

Reading or cross-mapping controls from raw PDFs or 4 MB text dumps slows down engineering reviews and policy-as-code authoring. This tool reads NIST's official public-domain OSCAL JSON catalog (stored deterministically as a 586 KB `.json.gz` file) and NIST OLIR ID-to-ID crosswalk pairs offline, with no API keys, network calls, or proprietary control text.

## Crosswalk frameworks reachable from NIST SP 800-53 Rev 5 (ID-to-ID reference only)

- Direct from NIST SP 800-53 Rev 5 (`3`): `nist-csf-v2`, `fedramp-20x-ksi`, `kubernetes-stig-v2r4`
- Bridged via NIST CSF 2.0 (`3`): `iso-27001-2022`, `pci-dss-v4`, `cis-controls-v8`

*(The bundled `nist-olir-crosswalks.json` pair index also stores additional frameworks such as `nist-800-171-r2`, `nist-ai-rmf`, `eu-ai-act`, and `cmmc-v2`, but `lookup_control.py` currently traverses direct 800-53 pairs and CSF 2.0 bridges only, reaching the 6 target frameworks listed above.)*

## Usage

```bash
# Control statement plus direct and CSF-bridged crosswalks
python3 lookup_control.py AC-2 --crosswalk

# Control enhancement with supplemental guidance
python3 lookup_control.py "AC-2(1)" --guidance

# List all control enhancements
python3 lookup_control.py SC-28 --enhancements

# JSON output for pipelines and agents
python3 lookup_control.py AC-2 --crosswalk --json
```

Accepts canonical or shorthand IDs (`AC-2`, `ac-02`, `AC-2(1)`, `ac-2.01`, `ac-2-1`) and fails closed (exit code `1`) on malformed, unknown, or corrupt inputs.

## Data provenance and licensing

| File | Source | Licence | SHA-256 (uncompressed JSON) |
|---|---|---|---|
| `data/nist-800-53-rev5-oscal.json.gz` | Official NIST OSCAL Rev 5.2.0 minified catalog (`usnistgov/oscal-content`, `NIST_SP-800-53_rev5_catalog-min.json`, 2026-10-22) | U.S. government public domain | `1cbaf5f25aa1c70610324e278323f1d3be380b9183a0e1f44074976d5da55291` |
| `data/nist-olir-crosswalks.json` | Public-domain NIST OLIR ID-to-ID mapping pairs (retrieved 2026-12-06 via `myctrl.tools/api/search/crosswalk-index.json`) | MIT / U.S. public domain (IDs only) | `953dead674bc1fab4c1802ae9dd02ed205413baf44d4d7240994f6921520d766` |

## Tests and mutation proofs

```bash
python3 -B -m unittest discover -s tests -p 'test_*.py' -v
```

Tests verify ID normalization, parameter placeholder resolution (no raw `{{ insert: param }}` tokens), enhancement lookup, offline multi-framework crosswalks, and three fail-closed mutation proofs (unknown control ID, malformed ID, corrupt catalog JSON).
