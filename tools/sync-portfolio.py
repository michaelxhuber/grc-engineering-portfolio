#!/usr/bin/env python3
"""Sync the CIS crosswalk from the maintainer's private ISMS repository.

This repository is the source of truth for evidence-collector/ and engineering/:
edit those here, through pull requests. site/ and isms-templates/ are frozen at
v1.1.0 (e72855e) and are no longer exported.

The only remaining export is the license-clean CIS Ubuntu 26.04 L1 x 6-framework
crosswalk (portfolio/cis-crosswalk.{md,json}). The ISMS repository path is supplied
via --isms-repo or PORTFOLIO_ISMS_REPO so this script stays generic.
"""

from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sync_cis_crosswalk(isms_repo: Path, out: Path) -> None:
    """Export the license-clean CIS Ubuntu 26.04 L1 x 6-framework crosswalk."""
    md_src = isms_repo / "isms" / "cis-crosswalk.md"
    json_src = isms_repo / "isms" / "cis-crosswalk.json"
    if not md_src.is_file() or not json_src.is_file():
        raise FileNotFoundError("cis-crosswalk.{md,json} missing in isms-portfolio/isms/")

    md_text = md_src.read_text(encoding="utf-8")
    md_text = md_text.replace(
        "Applies to: the server baseline in [`soa.md`](soa.md) A.8.9, the CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0, Level 1 Server (274 recommendations).",
        "Applies to: a hardened Linux server baseline mapped to [Statement of Applicability](soa.md) A.8.9, based on the CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0, Level 1 Server (274 recommendations).",
    )
    md_text = md_text.replace(
        "Look an ID up in the benchmark, or in the gap assessment, which holds the result per recommendation for the server.",
        "Look an ID up in the official CIS benchmark.",
    )
    md_text = md_text.replace("the gap assessment and the SoA use", "the ISMS Statement of Applicability uses")
    md_text = md_text.replace("by the owner's local crosswalk tool", "by an automated crosswalk generator")

    (out / "portfolio" / "cis-crosswalk.md").write_text(md_text, encoding="utf-8")
    shutil.copy2(json_src, out / "portfolio" / "cis-crosswalk.json")

    # Wire into portfolio/index.md and llms.txt if not already linked.
    idx_path = out / "portfolio" / "index.md"
    idx_text = idx_path.read_text(encoding="utf-8")
    if "cis-crosswalk.md" not in idx_text:
        idx_text = idx_text.replace(
            "- [ISMS processes](processes.md)",
            "- [ISMS processes](processes.md)\n- [CIS Ubuntu 26.04 L1 multi-framework crosswalk](cis-crosswalk.md) (274 recommendations mapped across ISO 27001, NIST CSF 2.0, NIS2, PCI DSS v4.0.1, BSI IT-Grundschutz 2023/++, and CIS Controls v8)",
        )
        idx_path.write_text(idx_text, encoding="utf-8")

    llms_path = out / "llms.txt"
    llms_text = llms_path.read_text(encoding="utf-8")
    if "cis-crosswalk.md" not in llms_text:
        llms_text = llms_text.replace(
            "- [ISMS processes](portfolio/processes.md): owners, inputs, steps and outputs",
            "- [ISMS processes](portfolio/processes.md): owners, inputs, steps and outputs\n"
            "- [CIS benchmark crosswalk](portfolio/cis-crosswalk.md): 274 CIS Ubuntu 26.04 L1 recommendations mapped to ISO 27001 Annex A, NIST CSF 2.0, NIS2 Art. 21(2), PCI DSS v4.0.1, BSI IT-Grundschutz, and CIS Controls v8\n"
            "- [Engineering projects](engineering/README.md): local MCP policy gate, historical AWS demonstration, 7 GRC labs and offline OSCAL/OLIR lookup CLI\n"
            "- [Evidence collector](evidence-collector/README.md): 14 Annex A checks + NIST OSCAL 1.2.2 Assessment Results generator",
        )
        llms_path.write_text(llms_text, encoding="utf-8")

    print("[ok] CIS Ubuntu 26.04 L1 x 6-framework crosswalk synced.")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--isms-repo", type=Path, default=os.environ.get("PORTFOLIO_ISMS_REPO") or None)
    ap.add_argument("--out", type=Path, default=ROOT)
    args = ap.parse_args(argv)
    if args.isms_repo is None:
        ap.error("--isms-repo (or PORTFOLIO_ISMS_REPO) is required")

    sync_cis_crosswalk(args.isms_repo.resolve(), args.out.resolve())
    print("Sync complete. Run ./scripts/verify-all.sh before committing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
