"""Generate the fictional populations used by the manual tests.

All data is invented for a fictional company. Run once; the CSVs are committed
so testers work from a fixed population.
"""

from __future__ import annotations

import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
rng = random.Random(20261213)  # noqa: S311 - repeatable invented data
START = date(2026, 7, 1)


def d(offset: int) -> str:
    return (START + timedelta(days=offset)).isoformat()


def write(name: str, rows: list[dict[str, object]]) -> None:
    with (HERE / name).open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    owners = ["owner-finance", "owner-crm", "owner-erp"]
    acc01 = []
    for i in range(1, 31):
        grant = rng.randint(0, 150)
        lag = rng.choice([0, 0, 1, 2])
        acc01.append({
            "account_id": f"U{i:04d}", "system": rng.choice(["ERP", "CRM", "Finance"]),
            "granted_on": d(grant), "ticket": f"REQ-{1000 + i}",
            "approved_by": rng.choice(owners), "approved_on": d(grant - lag),
        })
    acc01[17]["approved_on"] = d(int((date.fromisoformat(acc01[17]["granted_on"]) - START).days) + 3)
    # The approver is the owner of the system, and the requester is the user's line manager.
    # Set after the random draws so the other populations stay unchanged.
    system_owner = {"ERP": "owner-erp", "CRM": "owner-crm", "Finance": "owner-finance"}
    for row in acc01:
        row["requested_by"] = f"mgr-{row['system'].lower()}"
        row["approved_by"] = system_owner[row["system"]]
    write("acc-01-new-accounts.csv", acc01)

    write("acc-02-access-review.csv", [{
        "review_id": "UAR-2026-Q3", "system": "ERP", "review_date": "2026-10-06",
        "users_in_scope": 142, "users_reviewed": 142, "signed_by": "owner-erp",
        "signed_on": "2026-10-09", "removals_listed": 6, "removals_done_by": "2026-10-14",
    }])

    acc03 = []
    for i in range(1, 21):
        last = rng.randint(0, 150)
        acc03.append({"employee_id": f"E{i:04d}", "last_working_day": d(last),
                      "account_disabled_on": d(last)})
    acc03[11]["account_disabled_on"] = d(int((date.fromisoformat(acc03[11]["last_working_day"]) - START).days) + 2)
    write("acc-03-leavers.csv", acc03)

    chg = []
    for i in range(1, 41):
        author = rng.choice(["dev-a", "dev-b", "dev-c"])
        approver = rng.choice([x for x in ["dev-a", "dev-b", "dev-c", "lead-x"] if x != author])
        merged = rng.randint(0, 150)
        chg.append({"pr": 200 + i, "author": author, "approver": approver,
                    "approved_on": d(merged), "merged_on": d(merged), "ci_status": "success"})
    chg[26]["ci_status"] = "failure"
    write("chg-01-merged-prs.csv", chg)

    write("ops-01-backup-log.csv", [
        {"date": d(i), "job": "nightly-backup", "status": "failed" if i == 97 else "success",
         "restore_test": "success" if i % 30 == 25 else ""}
        for i in range(0, 160)
    ])

    ops02 = []
    for i in range(1, 26):
        released = datetime(2026, 7, 1, 6) + timedelta(days=rng.randint(0, 140), hours=rng.randint(0, 12))
        severity = rng.choice(["critical", "high"])
        sla_hours = 24 if severity == "critical" else 72
        installed = released + timedelta(hours=rng.randint(2, sla_hours - 2))
        ops02.append({"patch_id": f"USN-FICT-{i:03d}", "severity": severity,
                      "released_at": released.isoformat(timespec="minutes"),
                      "installed_at": installed.isoformat(timespec="minutes")})
    late = next(r for r in ops02 if r["severity"] == "high")
    late["installed_at"] = (datetime.fromisoformat(late["released_at"]) + timedelta(hours=96)).isoformat(timespec="minutes")
    write("ops-02-patches.csv", ops02)

    # Log store as of the test date: 12 months kept, the last 3 months searchable at once.
    test_day = date(2026, 12, 13)
    write("ops-05-log-retention.csv", [
        {"date": (test_day - timedelta(days=i)).isoformat(), "auth_log_present": "yes",
         "syslog_present": "yes", "storage_tier": "hot" if i < 92 else "archive"}
        for i in range(365, 0, -1)
    ])


if __name__ == "__main__":
    main()
