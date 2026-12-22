"""Evidence that looks good but proves nothing: impossible times, hidden CI runs, ignored settings, cut-off answers."""
import io
import json
import os
import subprocess
import tempfile
import unittest
import urllib.request
from pathlib import Path
from unittest.mock import patch

import collect
from synthetic_host import NOW, SyntheticHost, ago


def done(code=0, out=""):
    return subprocess.CompletedProcess([], code, out if isinstance(out, str) else json.dumps(out), "")


def ci_run(conclusion, hours_ago=1.0, name="Example CI", sha="merge1", run_id=1):
    return {"status": "completed", "conclusion": conclusion, "createdAt": ago(hours_ago), "databaseId": run_id,
            "displayTitle": "Example", "name": name, "headSha": sha}


class FutureEvidenceTests(unittest.TestCase):
    """A wrong clock or file time must not keep a control green."""

    def test_every_time_that_a_check_reads_may_not_be_in_the_future(self):
        later = NOW.timestamp() + 48 * 3600
        stamp = {"schema": 1, "ok": True, "generated_at": ago(-48), "match_overrides": [], "settings": {
            "passwordauthentication": "no", "kbdinteractiveauthentication": "no", "pubkeyauthentication": "yes"}}
        metrics = ("sync_client_up 1\nsync_client_restarts 0\nsync_client_last_synced_timestamp_seconds {}\n"
                   "sync_client_metrics_last_run_timestamp_seconds {}\n")
        minute_ago = NOW.timestamp() - 60
        cases = {
            "backup stamp": ("A.8.13", lambda h: h.write("backup.json", json.dumps({"ok": True, "completed_at": ago(-48)}))),
            "SSH stamp": ("A.8.5", lambda h: h.write("sshd.json", json.dumps(stamp))),
            "update run": ("A.8.8", lambda h: os.utime(h.dir / "apt-stamp", (later, later))),
            "last sync": ("A.8.16", lambda h: h.write("sync.prom", metrics.format(later, minute_ago))),
            "metrics": ("A.8.16", lambda h: h.write("sync.prom", metrics.format(minute_ago, later))),
            "log heartbeat": ("A.8.15", lambda h: h.write("sync.prom", metrics.format(later, minute_ago))),
            "log metrics": ("A.8.15", lambda h: h.write("sync.prom", metrics.format(minute_ago, later))),
            "secret scan": ("A.8.12", lambda h: h.break_command(("gh", "run list"), done(0, [ci_run("success", -48)]))),
            "tests": ("A.8.29", lambda h: h.break_command(("gh", "run list"), done(0, [ci_run("success", -48)]))),
            "configuration": ("A.8.9", lambda h: h.break_command(("gh", "run list"), done(0, [ci_run("success", -48)]))),
        }
        for label, (control, change) in cases.items():
            with self.subTest(source=label), SyntheticHost() as host:
                change(host)
                self.assertEqual("fail", host.statuses()[control])

    def test_no_control_passes_with_a_future_evidence_time(self):
        for hours, expected in ((1, "pass"), (-0.1, "pass"), (-1, "fail")):  # a source may change during the run
            when = NOW - collect.dt.timedelta(hours=hours)
            control = ("A.1", "Example", lambda when=when: (True, "fine", when), 24, "")
            with self.subTest(hours=hours), patch.multiple(collect, NOW=NOW, CONTROLS=[control]):
                self.assertEqual(expected, collect.collect()["controls"][0]["status"])

    def test_a_backup_file_dated_in_the_future_fails(self):
        with SyntheticHost(), tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "example.age"
            archive.write_bytes(b"age-encryption.org/v1\n")
            os.utime(archive, (NOW.timestamp() + 1e6,) * 2)
            with patch.multiple(collect, BACKUP_DIR=tmp, BACKUP_MIN_BYTES=1):
                ok, detail, _ = collect.backup()
        self.assertFalse(ok)
        self.assertIn("TIME IN THE FUTURE", detail)


class CiRunTests(unittest.TestCase):
    def status(self, control, runs, jobs=None):
        with SyntheticHost() as host:
            host.break_command(("gh", "run list"), done(0, runs))
            if jobs is not None:
                host.break_command(("gh", "run view"), done(0, {"jobs": jobs}))
            return host.statuses()[control]

    def test_a_run_that_could_not_start_counts_as_failed(self):
        for conclusion in ("startup_failure", "action_required"):
            with self.subTest(conclusion=conclusion):
                self.assertEqual("fail", self.status("A.8.29", [ci_run(conclusion)], jobs=[]))

    def test_a_green_workflow_does_not_hide_a_red_one_on_the_same_commit(self):
        green, red = ci_run("success", 1), ci_run("failure", 2, "Other CI")
        self.assertEqual("fail", self.status("A.8.9", [green, red]))
        self.assertEqual("pass", self.status("A.8.9", [green, dict(red, headSha="older")]))
        self.assertEqual("pass", self.status("A.8.9", [green, red, ci_run("success", 1.5, "Other CI")]))
        self.assertEqual("fail", self.status("A.8.9", [ci_run("skipped", 1)]))

    def test_the_run_list_may_not_be_cut_off_inside_the_period(self):
        with SyntheticHost() as host, patch.object(collect, "RUN_LIMIT", 2):
            host.break_command(("gh", "run list"), done(0, [ci_run("success", 1), ci_run("success", 2)]))
            with self.assertRaisesRegex(RuntimeError, "older ones are unknown"):
                collect.main_runs(7)
            host.break_command(("gh", "run list"), done(0, [ci_run("success", 1), ci_run("success", 24 * 8)]))
            self.assertEqual(1, len(collect.main_runs(7)))


class LocalLeakScanTests(unittest.TestCase):
    def test_a_scan_without_files_does_not_pass(self):
        for label, unpacked, output, expected in (("files", 0, "scanned=5 real=0", True), ("empty", 0, "scanned=0 real=0", False),
                                                  ("finding", 0, "scanned=5 real=1", False), ("damaged", 2, "scanned=5 real=0", False)):
            def fake_run(cmd, unpacked=unpacked, output=output, **_):
                return done(unpacked) if cmd[0] == "tar" else done(0, output)
            with self.subTest(case=label), patch.multiple(collect, DLP_REPOS="", LEAK_GATE="scan", run=fake_run), \
                    patch.object(collect.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, b"", b"")):
                self.assertEqual(expected, collect.data_leakage()[0])


class SettingsFileTests(unittest.TestCase):
    OFF = "PasswordAuthentication no\nKbdInteractiveAuthentication no\n"

    def ssh(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            config = Path(tmp) / "sshd_config"
            config.write_text(text)
            with patch.multiple(collect, SSHD_STAMP="", SSHD_CONFIG=config):
                return collect.secure_authentication()

    def test_ssh_settings_are_read_the_way_sshd_reads_them(self):
        for text, expected in (
            (self.OFF, True),
            ('PasswordAuthentication="no"\nKbdInteractiveAuthentication = no # comment\n', True),
            ("PasswordAuthentication no\nChallengeResponseAuthentication no\n", True),
            ("PasswordAuthentication=yes\n" + self.OFF, False),
            ("ChallengeResponseAuthentication yes\n" + self.OFF, False),
            (self.OFF + "Match User example\nPasswordAuthentication=yes\n", False),
            (self.OFF + 'PubkeyAuthentication "no\n', False),
        ):
            with self.subTest(config=text):
                ok, detail, _ = self.ssh(text)
                self.assertEqual(expected, ok, detail)

    def test_an_include_folder_that_cannot_be_listed_leaves_the_settings_unknown(self):
        for text, error, expected in (("Include extra.d/*.conf\n", PermissionError(), False),
                                      ("Include extra.d/*.conf\n", FileNotFoundError(), True),
                                      ("Include */extra.conf\n", None, False)):
            with self.subTest(config=text, error=error), patch.object(collect.os, "listdir", side_effect=error):
                ok, detail, _ = self.ssh(text + self.OFF)
                self.assertEqual(expected, ok, detail)

    def test_match_exceptions_in_the_ssh_stamp(self):
        stamp = {"schema": 1, "ok": True, "generated_at": ago(1), "settings": {
            "passwordauthentication": "no", "kbdinteractiveauthentication": "no", "pubkeyauthentication": "yes"}}
        for overrides, expected in (([], "pass"), (["passwordauthentication no"], "pass"), (["PasswordAuthentication yes"], "fail"),
                                    (["passwordauthentication=yes"], "fail"), ([{"passwordauthentication": "yes"}], "fail")):
            with self.subTest(overrides=overrides), SyntheticHost() as host:
                host.write("sshd.json", json.dumps(dict(stamp, match_overrides=overrides)))
                self.assertEqual(expected, host.statuses()["A.8.5"])

    def test_automatic_updates_are_read_the_way_apt_reads_them(self):
        on, off = 'APT::Periodic::Unattended-Upgrade "1";\n', 'APT::Periodic::Unattended-Upgrade "0";\n'
        for label, files, expected in (
            ("on", {"20auto": on}, True),
            ("commented out", {"20auto": "// " + on + "# " + on + "/*\n" + on + "*/\n"}, False),
            ("ignored backup copy", {"20auto": off, "20auto.bak": on, "20auto.dpkg-old": on}, False),
            ("later file", {"20auto": on, "99local.conf": off}, False),
            ("later line", {"20auto": on + off}, False),
            ("nested", {"20auto": on, "99local": 'APT { Periodic { Unattended-Upgrade "0"; }; };\n'}, False),
            ("interval", {"20auto": 'APT::Periodic::Unattended-Upgrade "12h";\n'}, True),
            ("comment sign in a value", {"20auto": 'Example "https://example.org";\n' + on}, True),
            ("other setting", {"20auto": 'Example::Unattended-Upgrade "1";\n'}, False),
        ):
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp, \
                    patch.object(collect, "APT_CONF_DIR", Path(tmp)):
                for name, text in files.items():
                    (Path(tmp) / name).write_text(text)
                self.assertEqual(expected, collect.apt_auto_upgrades())

    def test_an_unreadable_update_setting_fails(self):
        read = Path.read_text

        def closed(path, *args, **kw):
            if path.name == "20auto-upgrades":
                raise PermissionError
            return read(path, *args, **kw)
        with SyntheticHost() as host, patch.object(Path, "read_text", closed):
            self.assertEqual("fail", host.statuses()["A.8.8"])


class OtherSourceTests(unittest.TestCase):
    def test_a_backup_unit_that_systemd_does_not_know_fails(self):
        with SyntheticHost() as host:
            answer = host.answer
            host.answer = lambda cmd: "LoadState=not-found\n" if cmd[-1] == "LoadState" else answer(cmd)
            ok, detail, _ = collect.backup()
        self.assertFalse(ok)
        self.assertIn("unit unknown", detail)

    def test_an_incomplete_vulnerability_answer_is_an_error(self):
        packages = {("example-a", "1.0.0"), ("example-b", "1.0.0")}
        for results in ([{}], [{}, {"next_page_token": "more"}], []):
            with self.subTest(results=results), self.assertRaises(ValueError), \
                    patch.object(urllib.request, "urlopen", return_value=io.BytesIO(json.dumps({"results": results}).encode())):
                collect.osv_vulnerable(packages)


class OutputTests(unittest.TestCase):
    def test_a_damaged_history_line_does_not_stop_the_run(self):
        with tempfile.TemporaryDirectory() as tmp, patch.multiple(collect, STATE=Path(tmp), NOW=NOW):
            (Path(tmp) / "history.log").write_bytes(b"\n\xff\x00 damaged\nA.8.1=pass\n2026-01-15 A.8.1=pass\n"
                                                    b"2026-01-15T10:00:00+00:00 A.8.1=fail\n")
            self.assertEqual([{"A.8.1": "fail"}], [status for _, status in collect.read_history()])

    def test_details_cannot_break_the_table(self):
        row = {"control": "A.8.1", "name": "Example", "status": "fail", "detail": "one | two\nthree",
               "evidence_time": None, "freshness_window_hours": 24, "template": "Example"}
        with tempfile.TemporaryDirectory() as tmp, patch.multiple(collect, STATE=Path(tmp), NOW=NOW):
            page = collect.markdown({"collected_at": ago(0), "controls": [row]})
        self.assertEqual(2, page.count("one \\| two three |"))


if __name__ == "__main__":
    unittest.main()
