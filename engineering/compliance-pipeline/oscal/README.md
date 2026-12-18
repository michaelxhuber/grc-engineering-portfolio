# Week 6 — OSCAL

Compliance Trestle 5.0.0. OSCAL 1.2.2. Python 3.13.

```bash
cd oscal
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
trestle validate -f component-definitions/my-pipeline/component-definition.json
trestle validate -f profiles/grc-pipeline-profile/profile.json
```

Expected result: `VALID` on both.

The profile selects only `sc-28`, `ac-3`, `cm-6`, and `au-3`.

Evidence links use `../../../evidence.tar.gz`. From the repo root:

```bash
./verify-evidence.sh evidence.tar.gz
```
