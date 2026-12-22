#!/usr/bin/env python3
"""Write sample/ by running the real collector against the synthetic host. No real system is involved.

  python3 build_sample.py    # run after changing the collector; a test compares the result
"""
import hashlib
import json
from pathlib import Path

import collect
import oscal
import sbom
from synthetic_host import SyntheticHost

SAMPLE = Path(__file__).resolve().parent / "sample"
SYSTEM_NAME = "Synthetic example host"


def build():
    with SyntheticHost() as host:
        stamp = json.loads((host.dir / "sshd.json").read_text(encoding="utf-8"))
        stamp["settings"]["passwordauthentication"] = "yes"  # one finding, so the sample shows both results
        host.write("sshd.json", json.dumps(stamp))
        register = collect.collect()
        deb_pkgs, npm_pkgs, incomplete, prefix_count = collect.collect_sbom_inventory(strict=True)
    text = json.dumps(register, indent=2) + "\n"
    reg_sha = hashlib.sha256(text.encode("utf-8")).hexdigest()
    document = oscal.build_assessment_results(
        register, register_sha256=reg_sha, system_name=SYSTEM_NAME)
    bom = sbom.build_sbom(
        register["collected_at"],
        deb_pkgs,
        npm_pkgs,
        distro="debian",
        system_name=SYSTEM_NAME,
        npm_prefixes_scanned=prefix_count,
        register_sha256=reg_sha,
        incomplete_sources=incomplete,
    )
    return {
        "evidence-register.json": text,
        "oscal-assessment-results.json": json.dumps(document, indent=2) + "\n",
        "sbom.cdx.json": json.dumps(bom, indent=2) + "\n",
    }


if __name__ == "__main__":
    SAMPLE.mkdir(exist_ok=True)
    for name, content in build().items():
        (SAMPLE / name).write_text(content, encoding="utf-8")
        print(f"Wrote sample/{name}")
