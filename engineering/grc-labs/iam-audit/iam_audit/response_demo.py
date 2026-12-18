"""Reproduce the IAM-007 response lifecycle using synthetic evidence and a fixed clock."""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path

from iam_audit.collect import load_fixture
from iam_audit.evaluate import evaluate
from iam_audit.report import render_json
from iam_audit.response import POLICY, transition


def run(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    inventory = load_fixture(Path(__file__).resolve().parents[1] / 'fixtures/demo-account.json')
    start = datetime(2026, 9, 7, 9, tzinfo=timezone.utc)
    state = None
    rows = []
    steps = [('01-open', 0, 0, None), ('02-acknowledge', 0.5, None, POLICY['owner']),
             ('03-repeat-fail', 2, 0, None), ('04-overdue', 24, None, None),
             ('05-close', 24.5, 1, None)]
    for name, hours, mfa, actor in steps:
        now = start + timedelta(hours=hours)
        report = None
        if mfa is not None:
            inventory.collected_at = now
            inventory.account_summary['AccountMFAEnabled'] = mfa
            report = json.loads(render_json(inventory, evaluate(inventory)))
            (output / f'{name}-audit.json').write_text(json.dumps(report, indent=2) + '\n')
        state = transition(state, now, report, actor)
        (output / f'{name}-state.json').write_text(json.dumps(state, indent=2) + '\n')
        case = state['cases'][-1]
        rows.append(f"| {name} | {now.isoformat()} | {case['status']} | {', '.join(case['breaches']) or 'none'} |")
    lines = [
        '# IAM-007 response demonstration', '',
        'Synthetic fixture evidence and simulated time. No live AWS account was assessed.', '',
        '## Decision record', '',
        '- Risk condition: the fixture reports root MFA disabled.',
        '- Decision: assign remediation to Michael Huber. An open case returns exit code 1.',
        '- Acknowledge by: 2026-09-07 10:00 UTC (one hour after first evidence).',
        '- Remediate by: 2026-09-08 09:00 UTC (24 hours after first evidence).',
        '- At the remediation deadline: record escalation to the simulated security risk owner.',
        '- Close only after newer MFA-enabled evidence, collected within the previous hour.',
        '- The missed deadline remains in the closed record. Closure does not erase the breach.', '',
        '| Step | Processed at | Status | Recorded breaches |', '|---|---|---|---|', *rows, '',
        'The repeat failure does not change the owner, case ID, or deadlines.',
        'The final JSON record retains the observation hashes and the event history.',
        'This closes only IAM-007; other fixture findings remain outside this workflow.', '',
    ]
    (output / 'response-demo.md').write_text('\n'.join(lines))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', required=True, type=Path)
    run(parser.parse_args().out)


if __name__ == '__main__':
    main()
