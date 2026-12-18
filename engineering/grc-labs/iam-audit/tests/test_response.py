from copy import deepcopy
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from iam_audit.collect import load_fixture
from iam_audit.evaluate import evaluate
from iam_audit.report import render_json
from iam_audit.response import POLICY, main, transition
from iam_audit.response_demo import run as run_demo

START = datetime(2026, 9, 7, 9, tzinfo=timezone.utc)


def report(hours=0, mfa=0):
    inventory = load_fixture(ROOT / 'fixtures/demo-account.json')
    inventory.collected_at = START + timedelta(hours=hours)
    inventory.account_summary['AccountMFAEnabled'] = mfa
    return json.loads(render_json(inventory, evaluate(inventory)))


class ResponseTests(unittest.TestCase):
    def setUp(self):
        self.state = transition(None, START, report())

    def test_assignment_and_repeated_failure_keep_original_deadlines(self):
        updated = transition(self.state, START + timedelta(hours=0.5), report(0.5))
        before, after = self.state['cases'][0], updated['cases'][0]
        self.assertEqual(after['owner'], 'Michael Huber')
        for key in ('first_seen_at', 'acknowledge_by', 'remediate_by', 'id'):
            self.assertEqual(before[key], after[key])
        self.assertEqual(len(updated['cases']), 1)
        self.assertEqual(len(before['events']), 1)  # Input is not mutated.

    def test_exact_deadline_escalates_once_without_new_scan(self):
        state = transition(self.state, START + timedelta(hours=1))
        state = transition(state, START + timedelta(hours=2))
        self.assertEqual(state['cases'][0]['breaches'], ['acknowledgement_overdue'])
        self.assertEqual(len(state['cases'][0]['events']), 2)
        state = transition(state, START + timedelta(hours=24))
        self.assertEqual(state['cases'][0]['breaches'],
                         ['acknowledgement_overdue', 'remediation_overdue'])
        self.assertEqual(state['cases'][0]['events'][-1]['delivery'], 'simulated')

    def test_acknowledgement_does_not_extend_remediation(self):
        state = transition(self.state, START + timedelta(minutes=30), actor=POLICY['owner'])
        state = transition(state, START + timedelta(hours=24))
        self.assertEqual(state['cases'][0]['breaches'], ['remediation_overdue'])
        self.assertEqual(state['cases'][0]['remediate_by'], '2026-09-08T09:00:00+00:00')

    def test_late_ack_preserves_breach(self):
        state = transition(self.state, START + timedelta(hours=2), actor=POLICY['owner'])
        self.assertIn('acknowledgement_overdue', state['cases'][0]['breaches'])

    def test_fresh_pass_closes_and_new_failure_creates_new_case(self):
        closed = transition(self.state, START + timedelta(hours=0.5), report(0.5, 1))
        self.assertEqual(closed['cases'][0]['status'], 'closed')
        self.assertIn('sha256', closed['cases'][0]['closure_evidence'])
        reopened = transition(closed, START + timedelta(hours=1), report(1))
        self.assertEqual(len(reopened['cases']), 2)
        self.assertEqual(reopened['cases'][0], closed['cases'][0])
        self.assertEqual(reopened['cases'][1]['first_seen_at'], '2026-09-07T10:00:00+00:00')

    def test_closure_preserves_overdue_history(self):
        closed = transition(self.state, START + timedelta(hours=25), report(25, 1))
        self.assertEqual(closed['cases'][0]['status'], 'closed')
        self.assertEqual(len(closed['cases'][0]['breaches']), 2)

    def test_stale_future_conflicting_and_out_of_order_evidence_rejected(self):
        later = transition(self.state, START + timedelta(hours=0.5), report(0.5))
        for candidate, now in ((report(1, 1), START + timedelta(hours=3)),
                               (report(1, 1), START + timedelta(hours=0.5)),
                               (report(0.5, 1), START + timedelta(hours=0.5)),
                               (report(0.25, 1), START + timedelta(hours=0.5))):
            with self.subTest(candidate=candidate['collected_at'], now=now):
                with self.assertRaises(ValueError):
                    transition(later, now, candidate)

    def test_missing_failed_collection_mismatched_and_ambiguous_evidence_cannot_close(self):
        candidates = []
        missing = report(0.5, 1)
        missing['findings'] = [f for f in missing['findings'] if f['check_id'] != 'IAM-007']
        candidates.append(missing)
        errors = report(0.5, 1)
        errors['collector_errors'] = ['AccessDenied']
        candidates.append(errors)
        for key, value in [('account_id', '999999999999'), ('source', 'live')]:
            wrong = report(0.5, 1)
            wrong[key] = value
            candidates.append(wrong)
        bad = report(0.5, 1)
        finding = next(f for f in bad['findings'] if f['check_id'] == 'IAM-007')
        finding['evidence'] = 'AccountMFAEnabled=0'
        candidates.append(bad)
        duplicate = report(0.5, 1)
        duplicate['findings'].append(next(f for f in duplicate['findings'] if f['check_id'] == 'IAM-007'))
        candidates.append(duplicate)
        for candidate in candidates:
            with self.subTest(candidate=candidate):
                with self.assertRaises(ValueError):
                    transition(self.state, START + timedelta(hours=0.5), candidate)

    def test_duplicate_is_idempotent(self):
        self.assertEqual(transition(self.state, START, report()), self.state)

    def test_invalid_owner_clock_and_policy_rejected(self):
        with self.assertRaises(ValueError):
            transition(self.state, START, actor='Someone else')
        with self.assertRaises(ValueError):
            transition(self.state, START - timedelta(seconds=1))
        changed = deepcopy(self.state)
        changed['policy']['remediate_hours'] = 48
        with self.assertRaises(ValueError):
            transition(changed, START)

    def test_demo_reproduces_committed_decision_artifacts(self):
        with tempfile.TemporaryDirectory() as directory:
            run_demo(Path(directory))
            expected = ROOT / 'reports/response-demo'
            self.assertEqual({p.name for p in Path(directory).iterdir()},
                             {p.name for p in expected.iterdir()})
            for actual in Path(directory).iterdir():
                self.assertEqual(actual.read_bytes(), (expected / actual.name).read_bytes())

    def test_initial_pass_does_not_create_case(self):
        state = transition(None, START, report(mfa=1))
        self.assertEqual(state['cases'], [])

    def test_cli_persistence_exit_codes_and_rejected_input_keeps_state(self):
        with tempfile.TemporaryDirectory() as directory:
            state = Path(directory) / 'state.json'
            evidence = Path(directory) / 'report.json'
            args = ['--state', str(state), '--now', START.isoformat()]
            evidence.write_text(json.dumps(report()))
            self.assertEqual(main(['observe', *args, '--report', str(evidence)]), 1)
            self.assertEqual(main(['acknowledge', *args, '--actor', POLICY['owner']]), 1)
            before = state.read_bytes()
            evidence.write_text(json.dumps(report(mfa=1)))
            self.assertEqual(main(['observe', *args, '--report', str(evidence)]), 2)
            self.assertEqual(state.read_bytes(), before)
            evidence.write_text(json.dumps(report(0.5, 1)))
            self.assertEqual(main(['observe', '--state', str(state), '--report', str(evidence),
                                   '--now', (START + timedelta(hours=0.5)).isoformat()]), 0)
            self.assertEqual(json.loads(state.read_text())['cases'][0]['status'], 'closed')


if __name__ == '__main__':
    unittest.main()
