from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "gitlab-ci-gate/reports/ci")
    iam = json.loads((root / "iam" / "iam-audit.json").read_text(encoding="utf-8"))
    reporter = json.loads((root / "compliance" / "compliance-report.json").read_text(encoding="utf-8"))
    iam_fail = int((iam.get("summary") or {}).get("fail") or 0)
    ctrl_fail = int((reporter.get("summary") or {}).get("fail") or 0)
    print(f"iam_fail={iam_fail} control_fail={ctrl_fail}")
    if "account_id" not in iam:
        raise SystemExit("iam-audit.json is missing account_id")
    if "controls" not in reporter:
        raise SystemExit("compliance-report.json is missing controls")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
