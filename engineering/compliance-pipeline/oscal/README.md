# OSCAL component definition and profile

Run these commands from the compliance pipeline directory with Python 3.13.

```bash
cd oscal
python3.13 -m venv .venv
.venv/bin/python -m pip install --require-hashes -r requirements.txt
.venv/bin/python validate_models.py
```

The check downloads the component and profile JSON schemas from the [NIST OSCAL 1.2.2 release](https://github.com/usnistgov/OSCAL/releases/tag/v1.2.2), verifies their SHA-256 digests and prints `VALID` for each matching document. To work offline, pass `--schemas DIR` with `oscal_component_schema.json` and `oscal_profile_schema.json` in that directory.

The profile selects `sc-28`, `ac-3`, `cm-6` and `au-3`. Schema validation checks document structure. It does not retrieve the catalog or verify the linked evidence. To check the original bundle, follow the [evidence verification instructions](../README.md#historical-evidence).
