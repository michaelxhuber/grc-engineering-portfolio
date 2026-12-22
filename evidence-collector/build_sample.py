#!/usr/bin/env python3
"""Write sample/ by running the real collector against the synthetic host. No real system is involved.

  python3 build_sample.py    # run after changing the collector; a test compares the result
"""
import hashlib
import json
from pathlib import Path

import collect
import oscal
from synthetic_host import SyntheticHost

SAMPLE = Path(__file__).resolve().parent / "sample"
SYSTEM_NAME = "Synthetic example host"


def build():
    with SyntheticHost() as host:
        stamp = json.loads((host.dir / "sshd.json").read_text(encoding="utf-8"))
        stamp["settings"]["passwordauthentication"] = "yes"  # one finding, so the sample shows both results
        host.write("sshd.json", json.dumps(stamp))
        register = collect.collect()
    text = json.dumps(register, indent=2) + "\n"
    document = oscal.build_assessment_results(
        register, register_sha256=hashlib.sha256(text.encode("utf-8")).hexdigest(), system_name=SYSTEM_NAME)
    return {"evidence-register.json": text, "oscal-assessment-results.json": json.dumps(document, indent=2) + "\n"}


if __name__ == "__main__":
    SAMPLE.mkdir(exist_ok=True)
    for name, content in build().items():
        (SAMPLE / name).write_text(content, encoding="utf-8")
        print(f"Wrote sample/{name}")
