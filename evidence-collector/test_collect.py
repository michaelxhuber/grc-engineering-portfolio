"""Behavioral tests for the Annex A evidence collector.

Run: python3 -m unittest discover -s evidence-collector -p 'test_*.py'
No host, network or repository access: commands are stubbed and units live in a temporary folder.
"""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import collect

CI_OK = [{"status": "completed", "conclusion": "success", "createdAt": "2026-11-25T03:00:00Z",
          "name": "Config CI", "headSha": "c1", "databaseId": 1, "workflowDatabaseId": 10}]


def done(code=0, out="", err=""):
    return subprocess.CompletedProcess([], code, out, err)


class UnitCoverageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.packaged = set()
        self.tree = {"tree": [{"path": "systemd/backup.service"}, {"path": "systemd/backup.timer"},
                              {"path": "opt-app/app.service.example"}, {"path": "README.md"}]}
        self.tracked_files = "host-scripts/systemd/check.service\nREADME.md\n"
        self.patches = [patch.object(collect, "UNIT_DIR", self.dir),
                        patch.object(collect, "CONFIG_REPO", "example-org/config-repo"),
                        patch.object(collect, "GIT_DIR", "/tmp/fake-git"),  # noqa: S108 - never opened
                        patch.object(collect, "run", self.fake_run),
                        patch.object(collect, "gh_json", self.fake_gh),
                        patch.object(collect, "repo_git", lambda *a: done(0, self.tracked_files))]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def fake_run(self, cmd, **kw):
        if cmd[:2] == ["dpkg", "-S"]:
            return done(0) if Path(cmd[2]).name in self.packaged else done(1)
        raise AssertionError(f"unexpected command {cmd}")

    def fake_gh(self, args):
        if args[0] == "run":
            self.assertEqual("c1", args[args.index("--commit") + 1])
            return CI_OK
        if args == ["api", "repos/example-org/config-repo/git/ref/heads/main"]:
            return {"object": {"sha": "c1"}}
        if args[0] == "api":
            self.assertEqual("repos/example-org/config-repo/git/trees/c1?recursive=1", args[1])
            if isinstance(self.tree, Exception):
                raise self.tree
            return self.tree
        raise AssertionError(f"unexpected gh call {args}")

    def unit(self, name):
        (self.dir / name).write_text("[Unit]\n")

    def test_all_units_tracked_pass(self):
        for name in ("backup.service", "backup.timer", "check.service"):
            self.unit(name)
        ok, detail, _ = collect.configuration_management()
        self.assertTrue(ok, detail)
        self.assertIn("3 locally added units, 0 in no reviewed repository", detail)

    def test_untracked_unit_fails_and_is_named(self):
        self.unit("backup.service")
        self.unit("rogue.service")
        ok, detail, _ = collect.configuration_management()
        self.assertFalse(ok)
        self.assertIn("rogue.service", detail)

    def test_redacted_example_template_counts(self):
        self.unit("app.service")
        ok, detail, _ = collect.configuration_management()
        self.assertTrue(ok, detail)

    def test_package_units_and_symlinks_are_ignored(self):
        self.unit("ssh.service")
        self.packaged.add("ssh.service")
        (self.dir / "linked.service").symlink_to(self.dir / "ssh.service")
        ok, detail, _ = collect.configuration_management()
        self.assertTrue(ok, detail)
        self.assertIn("0 locally added units", detail)

    def test_unreadable_repository_tree_fails(self):
        self.unit("backup.service")
        self.tree = RuntimeError("gh failed")
        with self.assertRaises(RuntimeError):
            collect.configuration_management()

    def test_unreadable_unit_folder_fails(self):
        with patch.object(collect, "UNIT_DIR", self.dir / "missing"):
            with self.assertRaises(RuntimeError):
                collect.configuration_management()

    def test_unreadable_package_database_fails(self):
        self.unit("backup.service")
        with patch.object(collect, "run", lambda cmd, **kw: done(2)):
            with self.assertRaises(RuntimeError):
                collect.configuration_management()

    def test_failed_ci_still_fails(self):
        self.unit("backup.service")
        with patch.object(collect, "gh_json",
                          lambda a: [dict(CI_OK[0], conclusion="failure")] if a[0] == "run" else self.fake_gh(a)):
            ok, _, _ = collect.configuration_management()
        self.assertFalse(ok)

    def test_no_git_dir_skips_the_checkout_and_uses_config_repo(self):
        self.unit("backup.service")
        def fail_repo_git(*a):
            raise AssertionError("repo_git should not be called when GIT_DIR is empty")
        with patch.object(collect, "GIT_DIR", ""), patch.object(collect, "repo_git", fail_repo_git):
            ok, detail, _ = collect.configuration_management()
            self.assertTrue(ok, detail)
            self.unit("rogue.service")
            ok2, detail2, _ = collect.configuration_management()
            self.assertFalse(ok2)
            self.assertIn("rogue.service", detail2)


if __name__ == "__main__":
    unittest.main()


SEC = "libfoo1/noble-security 1.2-1ubuntu0.1 amd64 [upgradable from: 1.2-1]"
OTHER = "bar/noble-updates 2.0-2 amd64 [upgradable from: 2.0-1]"


class SecurityUpdateTests(unittest.TestCase):
    """A.8.8: only a security update that survived a full update run fails."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.now = collect.dt.datetime(2026, 11, 26, 12, 0, tzinfo=collect.dt.timezone.utc)
        self.stamp = self.dir / "stamp"
        self.listing = ""
        self.patches = [patch.object(collect, "STATE", self.dir / "state"),
                        patch.object(collect, "APT_STAMP", self.stamp),
                        patch.object(collect, "REBOOT_FLAG", self.dir / "reboot-required"),
                        patch.object(collect, "NPM_GLOBAL", False),
                        patch.object(collect, "SAVE_STATE", True),
                        patch.object(collect, "NOW", self.now),
                        patch.object(collect, "apt_auto_upgrades", lambda: True),
                        patch.object(collect, "run", self.fake_run)]
        for p in self.patches:
            p.start()
        self.last_run(hours_ago=6)

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def fake_run(self, cmd, **kw):
        if cmd == ["apt", "list", "--upgradable"]:
            return done(0, "Listing...\n" + self.listing)
        raise AssertionError(f"unexpected command {cmd}")

    def last_run(self, hours_ago):
        self.stamp.write_text("")
        t = (self.now - collect.dt.timedelta(hours=hours_ago)).timestamp()
        os.utime(self.stamp, (t, t))

    def remember(self, **first_seen_hours_ago):
        state = self.dir / "state"
        state.mkdir(exist_ok=True)
        data = {k: (self.now - collect.dt.timedelta(hours=h)).isoformat() for k, h in first_seen_hours_ago.items()}
        (state / "apt-security-pending.json").write_text(collect.json.dumps(data))

    def test_nothing_pending_passes(self):
        ok, detail, _ = collect.vulnerabilities()
        self.assertTrue(ok, detail)

    def test_an_update_seen_in_the_same_moment_as_the_last_run_did_not_survive_it(self):
        self.listing = SEC + "\n"
        for hours, passes in ((6, True), (6.1, False)):
            with self.subTest(hours=hours):
                self.remember(**{SEC.split("/")[0]: hours})
                ok, detail, _ = collect.vulnerabilities()
                self.assertEqual(passes, ok, detail)

    def test_update_published_after_last_run_passes(self):
        self.listing = SEC + "\n" + OTHER + "\n"
        ok, detail, _ = collect.vulnerabilities()
        self.assertTrue(ok, detail)
        self.assertIn("1 new since the last run", detail)
        self.assertIn("1 other updates pending", detail)

    def test_update_seen_before_last_run_and_still_pending_fails(self):
        self.listing = SEC + "\n"
        self.remember(libfoo1=10)  # first seen 10 h ago, the run was 6 h ago
        ok, detail, _ = collect.vulnerabilities()
        self.assertFalse(ok)
        self.assertIn("left pending by a run: libfoo1", detail)

    def test_first_seen_time_is_kept_across_collector_runs(self):
        self.listing = SEC + "\n"
        self.remember(libfoo1=3)  # seen after the run 6 h ago
        self.assertTrue(collect.vulnerabilities()[0])
        self.last_run(hours_ago=1)  # the next daily run did not install it
        ok, detail, _ = collect.vulnerabilities()
        self.assertFalse(ok, detail)

    def test_installed_update_leaves_the_memory(self):
        self.remember(libfoo1=10)
        self.listing = OTHER + "\n"
        self.assertTrue(collect.vulnerabilities()[0])
        saved = collect.json.loads((self.dir / "state" / "apt-security-pending.json").read_text())
        self.assertEqual(saved, {})

    def test_stale_update_run_fails(self):
        self.last_run(hours_ago=30)
        ok, detail, _ = collect.vulnerabilities()
        self.assertFalse(ok)
        self.assertIn("TOO OLD", detail)

    def test_no_recorded_run_fails(self):
        self.stamp.unlink()
        self.listing = SEC + "\n"
        ok, detail, _ = collect.vulnerabilities()
        self.assertFalse(ok)
        self.assertIn("last run never", detail)

    def test_reboot_required_fails(self):
        (self.dir / "reboot-required").write_text("")
        self.assertFalse(collect.vulnerabilities()[0])

    def test_unreadable_memory_fails_closed(self):
        state = self.dir / "state"
        state.mkdir()
        (state / "apt-security-pending.json").write_text("{not json")
        self.listing = SEC + "\n"
        ok, detail, _ = collect.vulnerabilities()
        self.assertFalse(ok)
        self.assertIn("unreadable", detail)

    def test_check_mode_writes_no_state(self):
        self.listing = SEC + "\n"
        with patch.object(collect, "SAVE_STATE", False):
            self.assertTrue(collect.vulnerabilities()[0])
        self.assertFalse((self.dir / "state" / "apt-security-pending.json").exists())

    def test_apt_failure_raises(self):
        with patch.object(collect, "run", lambda cmd, **kw: done(100, "")):
            with self.assertRaises(RuntimeError):
                collect.vulnerabilities()


class SyncMonitoringAndLoggingTests(unittest.TestCase):
    """A.8.16 and A.8.15 in Sync-only mode (Prometheus textfile + systemd unit checks)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.now = collect.dt.datetime(2026, 12, 1, 22, 0, tzinfo=collect.dt.timezone.utc)
        self.prom = self.dir / "sync-client.prom"
        self.unit_states = {
            "sync-client.service": "active",
            "systemd-journald.service": "active",
        }
        self.write_metrics(up=1, restarts=0, synced_min_ago=2, run_min_ago=1)
        self.patches = [
            patch.object(collect, "NOW", self.now),
            patch.object(collect, "SYNC_METRICS", str(self.prom)),
            patch.object(collect, "SYNC_UNIT", "sync-client.service"),
            patch.object(collect, "JOURNAL_UNIT", "systemd-journald.service"),
            patch.object(collect, "SYNC_METRICS_MAX_MINUTES", 10.0),
            patch.object(collect, "SYNC_MAX_STALE_MINUTES", 15.0),
            patch.object(collect, "run", self.fake_run),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def fake_run(self, cmd, **kw):
        if cmd[:2] == ["systemctl", "show"]:
            unit = cmd[2]
            return done(0, f"ActiveState={self.unit_states.get(unit, 'inactive')}\n")
        raise AssertionError(f"unexpected command {cmd}")

    def write_metrics(self, up=1, restarts=0, synced_min_ago=2, run_min_ago=1):
        synced_ts = 0 if synced_min_ago is None else int((self.now - collect.dt.timedelta(minutes=synced_min_ago)).timestamp())
        run_ts = 0 if run_min_ago is None else int((self.now - collect.dt.timedelta(minutes=run_min_ago)).timestamp())
        self.prom.write_text(
            "# HELP sync_client_up 1 when active\n"
            "# TYPE sync_client_up gauge\n"
            f"sync_client_up {up}\n"
            f"sync_client_restarts {restarts}\n"
            f"sync_client_last_synced_timestamp_seconds {synced_ts}\n"
            f"sync_client_metrics_last_run_timestamp_seconds {run_ts}\n",
            encoding="utf-8",
        )

    def test_monitoring_passes_when_client_up_and_fresh(self):
        ok, detail, when = collect.monitoring()
        self.assertTrue(ok, detail)
        self.assertIn("sync client up (unit active)", detail)
        self.assertEqual(when, self.now - collect.dt.timedelta(minutes=2))

    def test_monitoring_fails_when_client_down(self):
        self.write_metrics(up=0)
        ok, detail, _ = collect.monitoring()
        self.assertFalse(ok)
        self.assertIn("CLIENT DOWN", detail)

    def test_monitoring_fails_when_unit_inactive(self):
        self.unit_states["sync-client.service"] = "failed"
        ok, detail, _ = collect.monitoring()
        self.assertFalse(ok)
        self.assertIn("CLIENT DOWN", detail)

    def test_monitoring_fails_when_sync_stale(self):
        self.write_metrics(synced_min_ago=20, run_min_ago=1)
        ok, detail, _ = collect.monitoring()
        self.assertFalse(ok)
        self.assertIn("SYNC STALE", detail)

    def test_monitoring_fails_when_heartbeat_zero(self):
        self.write_metrics(synced_min_ago=None, run_min_ago=1)
        ok, detail, _ = collect.monitoring()
        self.assertFalse(ok)
        self.assertIn("SYNC STALE", detail)

    def test_monitoring_fails_when_metrics_writer_stale(self):
        self.write_metrics(synced_min_ago=2, run_min_ago=14)
        ok, detail, _ = collect.monitoring()
        self.assertFalse(ok)
        self.assertIn("METRICS STALE", detail)

    def test_monitoring_fails_closed_when_missing_or_incomplete(self):
        self.prom.unlink()
        ok, detail, when = collect.monitoring()
        self.assertFalse(ok)
        self.assertIsNone(when)
        self.assertIn("not found", detail)
        self.prom.write_text("sync_client_up 1\n", encoding="utf-8")
        ok2, detail2, _ = collect.monitoring()
        self.assertFalse(ok2)
        self.assertIn("incomplete", detail2)

    def test_monitoring_reads_configured_metric_prefix(self):
        text = self.prom.read_text(encoding="utf-8").replace("sync_client_", "node_sync_client_")
        self.prom.write_text(text, encoding="utf-8")
        ok, detail, _ = collect.monitoring()
        self.assertFalse(ok)
        self.assertIn("missing sync_client_up", detail)
        with patch.object(collect, "SYNC_METRIC_PREFIX", "node_sync_client_"):
            ok, detail, when = collect.monitoring()
        self.assertTrue(ok, detail)
        self.assertEqual(when, self.now - collect.dt.timedelta(minutes=2))

    def test_configured_prefix_fails_closed_on_default_names(self):
        with patch.object(collect, "SYNC_METRIC_PREFIX", "node_sync_client_"):
            ok, detail, when = collect.monitoring()
        self.assertFalse(ok)
        self.assertIsNone(when)
        self.assertIn("missing node_sync_client_up", detail)

    def test_logging_passes_when_journald_active_and_heartbeat_fresh(self):
        ok, detail, when = collect.logging_control()
        self.assertTrue(ok, detail)
        self.assertIn("systemd-journald active", detail)
        self.assertEqual(when, self.now - collect.dt.timedelta(minutes=2))

    def test_logging_fails_when_journald_inactive(self):
        self.unit_states["systemd-journald.service"] = "inactive"
        ok, detail, _ = collect.logging_control()
        self.assertFalse(ok)
        self.assertIn("systemd-journald inactive", detail)

    def test_logging_without_metrics_still_names_the_state_of_the_journal(self):
        self.prom.unlink()
        ok, detail, _ = collect.logging_control()
        self.assertFalse(ok)
        self.assertIn("journald active; ", detail)

    def test_logging_fails_when_heartbeat_missing_or_metrics_stale(self):
        self.write_metrics(synced_min_ago=None, run_min_ago=1)
        self.assertFalse(collect.logging_control()[0])
        self.write_metrics(synced_min_ago=2, run_min_ago=15)
        self.assertFalse(collect.logging_control()[0])


class EncryptedBackupTests(unittest.TestCase):
    """A.8.13 in Sync-only mode: encrypted backup archives and optional backup unit result."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.now = collect.dt.datetime(2026, 12, 1, 22, 0, tzinfo=collect.dt.timezone.utc)
        self.unit_result = "success"
        self.patches = [
            patch.object(collect, "NOW", self.now),
            patch.object(collect, "BACKUP_DIR", str(self.dir)),
            patch.object(collect, "BACKUP_GLOB", "vault-*.tar.zst.age"),
            patch.object(collect, "BACKUP_MAX_HOURS", 36.0),
            patch.object(collect, "BACKUP_MIN_BYTES", 1024),
            patch.object(collect, "BACKUP_UNIT", "vault-backup.service"),
            patch.object(collect, "run", self.fake_run),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def fake_run(self, cmd, **kw):
        if cmd[:2] == ["systemctl", "show"]:
            return done(0, {"LoadState": "LoadState=loaded\n", "Result": f"Result={self.unit_result}\n"}[cmd[-1]])
        raise AssertionError(f"unexpected command {cmd}")

    def make_archive(self, name, hours_ago, size=2048):
        p = self.dir / name
        p.write_bytes(b"age-encryption.org/v1\n".ljust(size, b"x"))
        t = (self.now - collect.dt.timedelta(hours=hours_ago)).timestamp()
        os.utime(p, (t, t))
        return p

    def test_fresh_archive_passes_and_ignores_temp_files(self):
        self.make_archive("vault-2026-11-30.tar.zst.age", hours_ago=28)
        self.make_archive("vault-2026-12-01.tar.zst.age", hours_ago=4)
        (self.dir / ".vault-2026-12-01.tar.zst.age.tmp.1").write_bytes(b"z")
        (self.dir / ".lock").write_text("")
        ok, detail, when = collect.backup()
        self.assertTrue(ok, detail)
        self.assertIn("2 archive(s)", detail)
        self.assertIn("unit result: success", detail)
        self.assertEqual(when, self.now - collect.dt.timedelta(hours=4))

    def test_the_text_says_whether_the_archive_is_encrypted(self):
        self.make_archive("vault-2026-12-01.tar.zst.age", hours_ago=2)
        self.assertIn(", age format", collect.backup()[1])
        (self.dir / "vault-2026-12-01.tar.zst.age").write_bytes(b"x" * 2048)
        ok, detail, _ = collect.backup()
        self.assertFalse(ok)
        self.assertIn(", NOT AN AGE FILE", detail)
        self.make_archive("backup.tar.gz", hours_ago=2)
        with patch.object(collect, "BACKUP_GLOB", "*.gz"):
            detail = collect.backup()[1]
        self.assertIn(", encryption not checked", detail)
        self.assertNotIn("age format", detail)

    def test_stale_archive_fails(self):
        self.make_archive("vault-2026-11-29.tar.zst.age", hours_ago=40)
        ok, detail, _ = collect.backup()
        self.assertFalse(ok)
        self.assertIn("TOO OLD", detail)

    def test_too_small_archive_fails(self):
        self.make_archive("vault-2026-12-01.tar.zst.age", hours_ago=2, size=100)
        ok, detail, _ = collect.backup()
        self.assertFalse(ok)
        self.assertIn("TOO SMALL", detail)

    def test_failed_unit_fails_even_with_fresh_archive(self):
        self.make_archive("vault-2026-12-01.tar.zst.age", hours_ago=2)
        self.unit_result = "exit-code"
        ok, detail, _ = collect.backup()
        self.assertFalse(ok)
        self.assertIn("unit result: exit-code", detail)

    def test_missing_or_empty_dir_and_symlink_only_fail_closed(self):
        ok, detail, when = collect.backup()
        self.assertFalse(ok)
        self.assertIsNone(when)
        self.assertIn("no backup archives", detail)
        real = self.dir / "outside.bin"
        real.write_bytes(b"x" * 2048)
        (self.dir / "vault-2026-12-01.tar.zst.age").symlink_to(real)
        self.assertFalse(collect.backup()[0])
        with patch.object(collect, "BACKUP_DIR", str(self.dir / "missing")):
            self.assertFalse(collect.backup()[0])


class OffsiteBackupTests(unittest.TestCase):
    """A.8.13 in off-site restic mode: status stamp and systemd service/timer verification."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.now = collect.dt.datetime(2026, 12, 4, 8, 0, tzinfo=collect.dt.timezone.utc)
        self.stamp = self.dir / "status.json"
        self.props = {
            ("offsite-backup.service", "LoadState"): "loaded", ("offsite-backup.service", "Result"): "success",
            ("offsite-backup.service", "ExecMainStatus"): "0",
            ("offsite-backup.service", "ExecMainExitTimestamp"): "Fri 2026-12-04 03:15:12 UTC",
            ("offsite-backup.timer", "ActiveState"): "active",
        }
        self.patches = [
            patch.object(collect, "NOW", self.now),
            patch.object(collect, "BACKUP_DIR", ""),
            patch.object(collect, "BACKUP_UNIT", "offsite-backup.service"),
            patch.object(collect, "BACKUP_TIMER", "offsite-backup.timer"),
            patch.object(collect, "BACKUP_STAMP", str(self.stamp)),
            patch.object(collect, "BACKUP_MAX_HOURS", 36.0),
            patch.object(collect, "run", self.fake_run),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def fake_run(self, cmd, **kw):
        if cmd[:2] == ["systemctl", "show"]:
            unit = cmd[2]
            prop = cmd[cmd.index("-p") + 1]
            return done(0, f"{prop}={self.props.get((unit, prop), '')}\n")
        raise AssertionError(f"unexpected command {cmd}")

    def write_stamp(self, hours_ago=4.75, ok=True, backend="restic"):
        import json
        completed = (self.now - collect.dt.timedelta(hours=hours_ago)).isoformat().replace("+00:00", "Z")
        self.stamp.write_text(json.dumps({"completed_at": completed, "ok": ok, "backend": backend}), encoding="utf-8")

    def test_stamp_and_unit_pass_and_survive_reboot_idle_unit(self):
        self.write_stamp(hours_ago=5.0)
        ok, detail, when = collect.backup()
        self.assertTrue(ok, detail)
        self.assertIn("off-site encrypted backup (restic)", detail)
        self.assertIn("timer: active", detail)
        self.assertIsNotNone(when)
        # After reboot, systemd unit has empty Result/ExecMainStatus until next timer run.
        self.props[("offsite-backup.service", "Result")] = ""
        self.props[("offsite-backup.service", "ExecMainStatus")] = ""
        self.props[("offsite-backup.service", "ExecMainExitTimestamp")] = ""
        ok2, detail2, when2 = collect.backup()
        self.assertTrue(ok2, detail2)
        self.assertIn("unit result: idle", detail2)
        self.assertEqual(when2, self.now - collect.dt.timedelta(hours=5.0))

    def test_service_success_cannot_refresh_an_old_completion_stamp(self):
        for hours, expected in ((1, True), (6, True), (36, True), (36.01, False), (48, False), (-1, False)):
            with self.subTest(hours=hours):
                self.write_stamp(hours_ago=hours)
                ok, detail, when = collect.backup()
                self.assertEqual(expected, ok, detail)
                self.assertEqual(self.now - collect.dt.timedelta(hours=hours), when)
        self.write_stamp()
        self.props[("offsite-backup.service", "ExecMainExitTimestamp")] = "Fri 2026-12-04 10:00:00 UTC"
        self.assertFalse(collect.backup()[0])

    def test_live_unit_failure_fails_even_with_fresh_stamp(self):
        self.write_stamp(hours_ago=5.0)
        self.props[("offsite-backup.service", "Result")] = "exit-code"
        self.props[("offsite-backup.service", "ExecMainStatus")] = "1"
        ok, detail, _ = collect.backup()
        self.assertFalse(ok)
        self.assertIn("unit result: exit-code", detail)

    def test_inactive_timer_and_stale_or_bad_stamp_fail_closed(self):
        self.write_stamp(hours_ago=4.0)
        self.props[("offsite-backup.timer", "ActiveState")] = "inactive"
        self.assertFalse(collect.backup()[0])

        self.props[("offsite-backup.timer", "ActiveState")] = "active"
        self.write_stamp(hours_ago=40.0)
        self.props[("offsite-backup.service", "ExecMainExitTimestamp")] = ""
        ok_stale, detail_stale, _ = collect.backup()
        self.assertFalse(ok_stale)
        self.assertIn("TOO OLD", detail_stale)

        self.write_stamp(hours_ago=2.0, ok=False)
        self.assertFalse(collect.backup()[0])

        self.stamp.write_text("{not-json", encoding="utf-8")
        self.assertFalse(collect.backup()[0])

        real = self.dir / "real.json"
        real.write_text('{"completed_at":"2026-12-04T06:00:00Z","ok":true}', encoding="utf-8")
        self.stamp.unlink()
        self.stamp.symlink_to(real)
        self.assertFalse(collect.backup()[0])

    def test_unit_only_mode_without_stamp_verifies_result_exit_and_timestamp(self):
        with patch.object(collect, "BACKUP_STAMP", ""):
            ok, detail, when = collect.backup()
            self.assertTrue(ok, detail)
            self.assertEqual(when, collect.dt.datetime(2026, 12, 4, 3, 15, 12, tzinfo=collect.dt.timezone.utc))

            self.props[("offsite-backup.service", "ExecMainExitTimestamp")] = "Tue 2026-12-01 03:15:12 UTC"
            ok_old, detail_old, _ = collect.backup()
            self.assertFalse(ok_old)
            self.assertIn("TOO OLD", detail_old)

            self.props[("offsite-backup.service", "ExecMainExitTimestamp")] = ""
            ok_missing, _, when_missing = collect.backup()
            self.assertFalse(ok_missing)
            self.assertIsNone(when_missing)


class CiDataLeakageTests(unittest.TestCase):
    """A.8.12 in Sync-only mode: CI secret scans across configured repositories."""

    def setUp(self):
        self.now = collect.dt.datetime(2026, 12, 1, 22, 0, tzinfo=collect.dt.timezone.utc)
        self.runs_by_repo = {}
        self.jobs_by_id = {}
        self.patches = [
            patch.object(collect, "NOW", self.now),
            patch.object(collect, "DLP_REPOS", "example-org/config-repo:ci.yml,example-org/isms-repo:secret-scan.yml"),
            patch.object(collect, "DLP_MAX_HOURS", 36.0),
            patch.object(collect, "gh_json", self.fake_gh),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()

    def fake_gh(self, args):
        if args[:2] == ["run", "list"]:
            repo = args[args.index("-R") + 1]
            return self.runs_by_repo.get(repo, [])
        if args[:2] == ["run", "view"]:
            return {"jobs": self.jobs_by_id.get(int(args[2]), [])}
        raise AssertionError(f"unexpected gh args {args}")

    def mk_run(self, rid, hours_ago, conclusion="success", status="completed"):
        when = (self.now - collect.dt.timedelta(hours=hours_ago)).isoformat().replace("+00:00", "Z")
        return {"databaseId": rid, "status": status, "conclusion": conclusion, "createdAt": when, "displayTitle": "run"}

    def test_all_repos_passing_and_fresh_pass(self):
        self.runs_by_repo["example-org/config-repo"] = [
            self.mk_run(1, hours_ago=1, conclusion="cancelled"),
            self.mk_run(2, hours_ago=5, conclusion="success"),
        ]
        self.runs_by_repo["example-org/isms-repo"] = [self.mk_run(3, hours_ago=3, conclusion="success")]
        ok, detail, when = collect.data_leakage()
        self.assertTrue(ok, detail)
        self.assertIn("2 of 2 repos passed", detail)
        self.assertEqual(when, self.now - collect.dt.timedelta(hours=5))

    def test_failed_scan_fails_check(self):
        self.runs_by_repo["example-org/config-repo"] = [self.mk_run(1, hours_ago=2, conclusion="failure")]
        self.runs_by_repo["example-org/isms-repo"] = [self.mk_run(2, hours_ago=2, conclusion="success")]
        ok, detail, _ = collect.data_leakage()
        self.assertFalse(ok)
        self.assertIn("config-repo: fail", detail)

    def test_stale_scan_fails_check(self):
        self.runs_by_repo["example-org/config-repo"] = [self.mk_run(1, hours_ago=40, conclusion="success")]
        self.runs_by_repo["example-org/isms-repo"] = [self.mk_run(2, hours_ago=2, conclusion="success")]
        ok, detail, _ = collect.data_leakage()
        self.assertFalse(ok)
        self.assertIn("config-repo: stale", detail)

    def test_missing_runs_fails_closed(self):
        self.runs_by_repo["example-org/config-repo"] = []
        self.runs_by_repo["example-org/isms-repo"] = [self.mk_run(2, hours_ago=2, conclusion="success")]
        ok, detail, when = collect.data_leakage()
        self.assertFalse(ok)
        self.assertIsNone(when)
        self.assertIn("no completed run", detail)

    def test_named_job_judges_specific_job_result(self):
        self.runs_by_repo["example-org/config-repo"] = [self.mk_run(10, hours_ago=2, conclusion="failure")]
        self.jobs_by_id[10] = [{"name": "Gitleaks", "conclusion": "success"}, {"name": "Other", "conclusion": "failure"}]
        with patch.object(collect, "DLP_REPOS", "example-org/config-repo:ci.yml:Gitleaks"):
            ok, detail, _ = collect.data_leakage()
            self.assertTrue(ok, detail)
            self.jobs_by_id[10] = [{"name": "Gitleaks", "conclusion": "failure"}]
            self.assertFalse(collect.data_leakage()[0])

    def test_invalid_spec_raises(self):
        with patch.object(collect, "DLP_REPOS", "bad-entry-without-workflow"):
            with self.assertRaises(ValueError):
                collect.data_leakage()


class HostControlTests(unittest.TestCase):
    """Run each real control through the register, including collection errors."""

    def check(self, cid, expected, detail):
        control, = [c for c in collect.CONTROLS if c[0] == cid]
        with patch.object(collect, "CONTROLS", [control]):
            row, = collect.collect()["controls"]
        self.assertEqual(row["status"], expected, row["detail"])
        self.assertIn(detail, row["detail"])
        if expected == "pass":
            self.assertIsNotNone(row["evidence_time"])
        elif row["detail"].startswith("collection failed"):
            self.assertIsNone(row["evidence_time"])

    def test_network_security_firewall_and_listeners(self):
        served = done(out='{"Web":{"demo:443":{}}}')
        allowed = done(out="LISTEN 0 128 *:22 *:*\n")
        with tempfile.TemporaryDirectory() as tmp, patch.object(collect, "run") as run:
            config, policy = Path(tmp) / "ufw.conf", Path(tmp) / "defaults"
            config.write_text("ENABLED=yes\n")
            policy.write_text('DEFAULT_INPUT_POLICY="DROP"\n')
            with patch.multiple(collect, UFW_CONF=config, UFW_DEFAULT=policy, PUBLIC_PORTS={"22"}):
                run.side_effect = [served, allowed]
                self.check("A.8.20", "pass", "default inbound DROP")
                run.side_effect = [served, done(out="LISTEN 0 128 *:8080 *:*\n")]
                self.check("A.8.20", "fail", "NOT ALLOWED: 8080")
                for label, results in (
                    ("ss failure", [served, done(1)]),
                    ("malformed listener", [served, done(out=allowed.stdout + "truncated\n")]),
                    ("invalid port", [served, done(out="LISTEN 0 128 *:65536 *:*\n")]),
                    ("partial service list", [done(1, served.stdout), allowed]),
                ):
                    with self.subTest(case=label):
                        run.side_effect = results
                        self.check("A.8.20", "fail", "collection failed: RuntimeError")
                policy.write_text('DEFAULT_INPUT_POLICY="ACCEPT"\n')
                run.side_effect = [served, allowed]
                self.check("A.8.20", "fail", "default inbound ACCEPT")
                run.side_effect = [done(out='{"Web":{"missing-port":{}}}')]
                self.check("A.8.20", "fail", "collection failed: ValueError")

    def test_cryptography_tls_trust_and_expiry(self):
        now = collect.dt.datetime(2026, 1, 1, tzinfo=collect.dt.timezone.utc)
        served = done(out='{"Web":{"demo:443":{}}}')
        with patch.object(collect, "NOW", now), \
             patch.object(collect, "run", return_value=served) as run, \
             patch.object(collect.socket, "create_connection"), \
             patch.object(collect.ssl, "create_default_context") as context:
            tls = context.return_value.wrap_socket.return_value.__enter__.return_value
            tls.getpeercert.return_value = {"notAfter": "Jan 15 00:00:00 2026 GMT"}
            self.check("A.8.24", "pass", "days to expiry: 14")
            run.return_value = done(1, served.stdout)
            self.check("A.8.24", "fail", "collection failed: RuntimeError")
            run.return_value = served
            tls.getpeercert.return_value = {"notAfter": "Jan 14 23:59:59 2026 GMT"}
            self.check("A.8.24", "fail", "days to expiry: 13")
            context.return_value.wrap_socket.side_effect = collect.ssl.SSLCertVerificationError()
            self.check("A.8.24", "fail", "days to expiry: -1")
            run.return_value = done(out="{}")
            self.check("A.8.24", "fail", "0 TLS endpoints")
            run.return_value = done(out='{"Web":["demo:443"]}')
            self.check("A.8.24", "fail", "collection failed: ValueError")

    def test_clock_sync_requires_enabled_and_synchronised(self):
        with patch.object(collect, "run") as run:
            run.return_value = done(out="NTP=yes\nNTPSynchronized=yes\n")
            self.check("A.8.17", "pass", "clock synchronised")
            run.return_value = done(1, run.return_value.stdout)
            self.check("A.8.17", "fail", "clock status unavailable")
            run.return_value = done(out="NTP=yes\nNTPSynchronized=no\n")
            self.check("A.8.17", "fail", "NOT synchronised")
            run.return_value = done(out="NTP=no\nNTPSynchronized=yes\n")
            self.check("A.8.17", "fail", "DISABLED")
            run.return_value = done(out="NTP=yes\n")
            self.check("A.8.17", "fail", "clock status incomplete")
            run.return_value = done(out="NTP=no\nNTP=yes\nNTPSynchronized=yes\n")
            self.check("A.8.17", "fail", "clock status incomplete")

    def test_malware_protection_integrity_and_ownership(self):
        found = done(out="/usr/bin/demo\n")
        changed = done(1, "??5?????? /usr/bin/demo\n")
        for label, results, expected, detail in (
            ("clean", [done(), found, done()], "pass", "0 changed program files"),
            ("changed", [changed, found, done()], "fail", "1 changed program files"),
            ("missing", [done(out="missing /usr/bin/demo"), found, done()], "fail", "1 missing"),
            ("unreadable", [done(out="????????? /no-such-file"), found, done()], "fail", "1 unreadable"),
            ("invalid flags", [done(out="invalid output")], "fail", "collection failed: ValueError"),
            ("unowned", [done(), found, done(1)], "fail", "1 from no package"),
            ("no files", [done(), done()], "fail", "collection failed"),
            ("verify failed", [done(2)], "fail", "collection failed"),
            ("verify incomplete", [done(1), found, done()], "fail", "collection failed: RuntimeError"),
            ("partial search", [done(), done(1, found.stdout), done()], "fail", "collection failed: RuntimeError"),
        ):
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp, \
                 patch.object(collect, "STATE", Path(tmp)), patch.object(collect, "run", side_effect=results):
                self.check("A.8.7", expected, detail)
    def test_malware_protection_reports_denied_paths_and_fails_other_search_errors(self):
        out = "/usr/bin/demo\n"
        denied = "find: '/root': Permission denied\nfind: '/etc/app keys': Permission denied\n"
        for label, results, expected, detail in (
            ("denied paths", [done(), done(1, out, denied), done()], "pass",
             "0 from no package; 2 paths not searched (permission denied)"),
            ("denied paths and unowned file", [done(), done(1, out, denied), done(1)], "fail",
             "1 from no package (/usr/bin/demo); 2 paths not searched"),
            ("denied paths and no files", [done(), done(1, "", denied)], "fail", "collection failed: RuntimeError"),
            ("other error", [done(), done(1, out, "find: '/data': Input/output error\n")], "fail",
             "collection failed: RuntimeError"),
            ("denied path and other error", [done(), done(1, out, denied + "find: '/data': Input/output error\n")],
             "fail", "collection failed: RuntimeError"),
            ("file that disappeared", [done(), done(1, out, denied + "find: '/tmp/x': No such file or directory\n"), done()], "pass",
             "0 from no package; 2 paths not searched"),
            ("disappeared with exit 0", [done(), done(0, out, "find: '/tmp/x': No such file or directory\n")], "fail",
             "collection failed: RuntimeError, incomplete SUID/SGID search"),
            ("killed search", [done(), done(-9, out, denied)], "fail", "collection failed: RuntimeError"),
            ("error with exit 0", [done(), done(0, out, "find: warning\n")], "fail", "collection failed: RuntimeError"),
        ):
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp, \
                 patch.object(collect, "STATE", Path(tmp)), \
                 patch.object(collect, "run", side_effect=results) as run:
                self.check("A.8.7", expected, detail)
                self.assertEqual(run.call_args_list[1].kwargs["env"]["LC_ALL"], "C")

    def test_dpkg_verify_reports_denied_files_and_fails_missing_ones(self):
        found = done(out="/usr/bin/demo\n")
        denied = ("??5?????? c /etc/demo.conf\n????????? c /etc/sudoers\n"
                  "missing   c /etc/sudoers.d/README (Permission denied)\n")
        for label, lines, may_not_open, expected, detail in (
            ("denied", denied, True, "pass", "1 changed config files, 0 missing, 0 unreadable, 2 not checked"),
            ("unreadable for another reason", denied, False, "fail", "0 missing, 1 unreadable, 1 not checked"),
            ("denied and missing", denied + "missing     /etc/demo.d\n", True, "fail", "1 missing, 0 unreadable, 2 not"),
            ("denied and changed", denied + "??5??????   /usr/bin/demo\n", True, "fail", "1 changed program files"),
        ):
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp, \
                 patch.object(collect, "STATE", Path(tmp)), \
                 patch.object(collect, "permission_denied", return_value=may_not_open), \
                 patch.object(collect, "run", side_effect=[done(0, lines), found, done()]) as run:
                self.check("A.8.7", expected, detail)
                self.assertEqual(run.call_args_list[0].kwargs["env"]["LC_ALL"], "C")

    def test_permission_denied_excludes_other_open_errors(self):
        with patch.object(collect.os, "open", side_effect=PermissionError):
            self.assertTrue(collect.permission_denied("/etc/demo"))
        for error in (FileNotFoundError, OSError):
            with self.subTest(error=error.__name__), patch.object(collect.os, "open", side_effect=error):
                self.assertFalse(collect.permission_denied("/etc/demo"))
        self.assertFalse(collect.permission_denied(__file__))

    def test_dpkg_verify_repeats_when_the_cache_has_an_older_format(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(collect, "STATE", Path(tmp)), \
             patch.object(collect, "run", side_effect=[done(), done(out="/usr/bin/demo\n"), done()]):
            old = {"changed_programs": [], "changed_config": 0, "missing": 2, "unreadable": 6}
            (Path(tmp) / "integrity-cache.json").write_text(
                collect.json.dumps({"checked_at": collect.NOW.isoformat(), "result": old}))
            self.check("A.8.7", "pass", "0 missing, 0 unreadable")

    def test_malware_protection_ignores_a_future_dated_cache(self):
        found = done(out="/usr/bin/demo\n")
        changed = done(1, "??5?????? /usr/bin/demo\n")
        with tempfile.TemporaryDirectory() as tmp, patch.object(collect, "STATE", Path(tmp)), \
             patch.object(collect, "run", side_effect=[done(), found, done(), changed, found, done()]):
            with patch.object(collect, "NOW", collect.NOW + collect.dt.timedelta(hours=1)):
                self.check("A.8.7", "pass", "0 changed program files")
            # A future-dated clean cache must not mask a newly changed program.
            self.check("A.8.7", "fail", "1 changed program files")


class SyncEraChangeAndTestingTests(unittest.TestCase):
    """A.8.32 PR and approval evidence and A.8.29 with ISMS_TEST_REPO."""

    def setUp(self):
        self.now = collect.dt.datetime(2026, 12, 1, 22, 0, tzinfo=collect.dt.timezone.utc)
        self.commits = []
        self.base = self.mk_commit("base", [], 31 * 24, "Earlier change")
        self.pulls = {}
        self.reviews = {}
        self.pr_details = {}
        self.check_runs = {}
        self.check_runs_error = None
        self.check_runs_calls = 0
        self.workflow_runs = {}
        self.commit_statuses = {}
        self.runs = []
        self.patches = [
            patch.object(collect, "NOW", self.now),
            patch.object(collect, "GIT_DIR", ""),
            patch.object(collect, "CHANGE_REPO", "example-org/config-repo"),
            patch.object(collect, "MERGE_AUDIT_JOB", ""),
            patch.object(collect, "TEST_REPO", "example-org/config-repo"),
            patch.object(collect, "TEST_WORKFLOW", "config-ci.yml"),
            patch.object(collect, "TEST_JOB", ""),
            patch.object(collect, "gh_json", self.fake_gh),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()

    def fake_gh(self, args):
        if args == ["api", "repos/example-org/config-repo/commits/base"]:
            return self.base
        if args[0] == "api" and len(args) == 2 and "/pulls/" in args[1]:
            return self.pr_details[int(args[1].rsplit("/", 1)[1])]
        if [arg.lower() for arg in args] == ["api", "repos/example-org/config-repo/collaborators/reviewer/permission"]:
            self.permission_calls += 1
            return self.reviewer_permission
        if args[0] == "api" and len(args) == 2 and args[1].endswith("/check-runs?per_page=100"):
            self.check_runs_calls += 1
            if self.check_runs_error is not None:
                raise self.check_runs_error
            runs = self.check_runs[args[1].split("/")[4]]
            return {"total_count": len(runs), "check_runs": runs}
        if args[0] == "api" and len(args) == 2 and "/actions/runs?head_sha=" in args[1]:
            head = args[1].split("head_sha=", 1)[1].split("&", 1)[0]
            runs = self.workflow_runs.get(head, [])
            return {"total_count": len(runs), "workflow_runs": runs}
        if args[0] == "api":
            self.assertEqual(args[2:], ["--paginate", "--slurp"])
            self.assertTrue(args[1].startswith("repos/example-org/config-repo/"))
            resource = args[1].split("?")[0].split("/")[3:]
            if resource == ["commits"]:
                self.assertIn("sha=main&since=", args[1])
                rows = self.commits
            elif resource[-1] == "pulls":
                rows = self.pulls.get(resource[1], [])
            elif resource[-1] == "reviews":
                rows = self.reviews[int(resource[1])]
            elif resource[-1] == "statuses":
                rows = self.commit_statuses.get(resource[1], [])
            else:
                raise AssertionError(args)
            return [[row] for row in rows] or [[]]  # one result per page
        if args[:2] == ["run", "list"]:
            return self.runs
        raise AssertionError(f"unexpected gh args {args}")

    def mk_commit(self, sha, parents, hours_ago, subject):
        when = (self.now - collect.dt.timedelta(hours=hours_ago)).isoformat().replace("+00:00", "Z")
        return {
            "sha": sha,
            "parents": [{"sha": p} for p in parents],
            "commit": {"committer": {"date": when}, "author": {"name": "Owner"}, "message": subject},
        }

    def merged_pr(self, sha, number):
        pr = {"number": number, "merged_at": self.now.isoformat(), "merge_commit_sha": sha,
              "base": {"ref": "main", "repo": {"full_name": collect.CHANGE_REPO}},
              "head": {"sha": "head-" + sha}, "user": {"id": 1}}
        self.pulls[sha] = [pr]
        self.reviews[number] = [{"state": "APPROVED", "commit_id": pr["head"]["sha"],
                                 "submitted_at": (self.now - collect.dt.timedelta(hours=12)).isoformat(),
                                 "user": {"type": "User", "id": 2, "login": "reviewer"}}]
        self.reviewer_permission = {"permission": "write", "user": {"id": 2}}
        self.permission_calls = 0
        return pr

    def test_squash_merge_requires_independent_approval(self):
        self.commits = [self.mk_commit("s1", ["base"], 1, "Fix test (#101)")]
        self.merged_pr("s1", 101)
        approval = self.reviews[101][0]
        self.assertTrue(collect.change_management()[0])
        for label, reviews in (
            ("missing", []),
            ("author", [dict(approval, user={"id": 1, "type": "User"})]),
            ("invalid ID", [dict(approval, user={"id": "1", "type": "User"})]),
            ("bot", [dict(approval, user={"id": 3, "type": "Bot"})]),
            ("wrong commit", [dict(approval, commit_id="old")]),
            ("post-merge", [dict(approval, submitted_at=(self.now + collect.dt.timedelta(hours=1)).isoformat())]),
            ("dismissed", [dict(approval, state="DISMISSED")]),
            ("later change request", [approval, dict(approval, state="CHANGES_REQUESTED")]),
        ):
            with self.subTest(case=label):
                self.reviews[101] = reviews
                ok, detail, _ = collect.change_management()
                self.assertFalse(ok)
                self.assertIn("1 via merged PR, 0 without verified PR, PRs without verified approval: 1 (#101)", detail)

    def test_approval_counts_only_from_an_account_with_write_access(self):
        self.commits = [self.mk_commit("s1", ["base"], 1, "Fix test (#101)")]
        self.merged_pr("s1", 101)
        for permission, expected in (("admin", True), ("write", True), ("read", False), ("none", False)):
            with self.subTest(permission=permission):
                self.reviewer_permission = {"permission": permission, "user": {"id": 2}}
                ok, detail, _ = collect.change_management()
                self.assertEqual(ok, expected, detail)
        approval = self.reviews[101][0]
        for label, user, answer in (
            ("answer for another account", approval["user"], {"permission": "write", "user": {"id": 9}}),
            ("no permission in the answer", approval["user"], {"user": {"id": 2}}),
            ("invalid login", dict(approval["user"], login="../reviewer"), {"permission": "write", "user": {"id": 2}}),
        ):
            with self.subTest(case=label):
                self.reviews[101] = [dict(approval, user=user)]
                self.reviewer_permission = answer
                with self.assertRaises((KeyError, ValueError)):
                    collect.change_management()

    def test_reviewer_permission_is_read_once_per_run(self):
        self.commits = [self.mk_commit("s2", ["s1"], 1, "Second (#102)"), self.mk_commit("s1", ["base"], 2, "First (#101)")]
        self.merged_pr("s1", 101)
        self.merged_pr("s2", 102)
        self.reviews[102][0]["user"]["login"] = "Reviewer"  # GitHub logins ignore case
        self.permission_calls = 0
        self.assertTrue(collect.change_management()[0])
        self.assertEqual(1, self.permission_calls)
        self.reviewer_permission = {"permission": "read", "user": {"id": 2}}
        self.assertFalse(collect.change_management()[0], "the next run must ask GitHub again")
        self.reviewer_permission = {"permission": "write", "user": {"id": 2}}
        self.reviews[102][0]["user"]["id"] = 3
        with self.assertRaises(ValueError):
            collect.change_management()

    def owner_merged(self, sha, number, merger="owner", runs=None):
        pr = self.merged_pr(sha, number)
        self.reviews[number] = []
        self.pr_details[number] = dict(pr, merged_by={"login": merger, "type": "User"})
        before = (self.now - collect.dt.timedelta(minutes=5)).isoformat()
        self.check_runs[pr["head"]["sha"]] = runs if runs is not None else [
            {"name": "tests", "status": "completed", "conclusion": "success", "completed_at": before}]
        return pr

    def test_owner_merge_after_green_checks_is_the_compensating_control(self):
        self.commits = [self.mk_commit("s1", ["base"], 1, "Fix test (#101)")]
        self.owner_merged("s1", 101)
        ok, detail, _ = collect.change_management()
        self.assertFalse(ok, "without ISMS_CHANGE_OWNER_MERGE an owner merge is not a review")
        with patch.object(collect, "OWNER_MERGE", "Owner"):
            ok, detail, _ = collect.change_management()
            self.assertTrue(ok, detail)
            self.assertIn("merged by the owner after passing checks (compensating control): 1, "
                          "PRs without verified approval: 0", detail)

    def test_owner_merge_without_passing_checks_fails(self):
        self.commits = [self.mk_commit("s1", ["base"], 1, "Fix test (#101)")]
        before = (self.now - collect.dt.timedelta(minutes=5)).isoformat()
        earlier = (self.now - collect.dt.timedelta(minutes=9)).isoformat()
        after = (self.now + collect.dt.timedelta(minutes=5)).isoformat()
        ok_run = {"name": "tests", "status": "completed", "conclusion": "success", "completed_at": before}
        for label, merger, runs in (
            ("other merger", "someone-else", None),
            ("no checks", "owner", []),
            ("failed check", "owner", [ok_run, dict(ok_run, name="lint", conclusion="failure")]),
            ("still running", "owner", [dict(ok_run, status="in_progress", completed_at=None)]),
            ("green only after merge", "owner", [dict(ok_run, completed_at=after)]),
            ("last run before merge failed", "owner", [dict(ok_run, completed_at=earlier),
                                                       dict(ok_run, conclusion="failure")]),
            ("only skipped", "owner", [dict(ok_run, conclusion="skipped")]),
        ):
            with self.subTest(case=label), patch.object(collect, "OWNER_MERGE", "owner"):
                self.owner_merged("s1", 101, merger=merger, runs=runs)
                ok, detail, _ = collect.change_management()
                self.assertFalse(ok, label)
                self.assertIn("PRs without verified approval: 1 (#101)", detail)

    def test_owner_merge_accepts_a_cancelled_run_superseded_by_a_pass(self):
        self.commits = [self.mk_commit("s1", ["base"], 1, "Fix test (#101)")]
        earlier = (self.now - collect.dt.timedelta(minutes=9)).isoformat()
        before = (self.now - collect.dt.timedelta(minutes=5)).isoformat()
        for runs in (
            [
                {"name": "contract", "status": "completed", "conclusion": "cancelled", "completed_at": earlier},
                {"name": "contract", "status": "completed", "conclusion": "success", "completed_at": before},
            ],
            # GitHub Actions allocates a distinct check_suite.id for each workflow run on the same commit.
            [
                {"name": "contract", "status": "completed", "conclusion": "cancelled", "completed_at": earlier,
                 "app": {"id": 15368}, "check_suite": {"id": 1001}},
                {"name": "contract", "status": "completed", "conclusion": "success", "completed_at": before,
                 "app": {"id": 15368}, "check_suite": {"id": 1002}},
            ],
        ):
            with self.subTest(runs=runs), patch.object(collect, "OWNER_MERGE", "owner"):
                self.owner_merged("s1", 101, runs=runs)
                self.assertTrue(collect.change_management()[0])

    def test_owner_merge_rejects_an_unresolved_check_alongside_a_pass(self):
        self.commits = [self.mk_commit("s1", ["base"], 1, "Fix test (#101)")]
        earlier = (self.now - collect.dt.timedelta(minutes=9)).isoformat()
        before = (self.now - collect.dt.timedelta(minutes=5)).isoformat()
        after = (self.now + collect.dt.timedelta(minutes=5)).isoformat()
        green = {"name": "tests", "status": "completed", "conclusion": "success", "completed_at": before,
                 "app": {"id": 15368}, "check_suite": {"id": 1}}
        other = dict(green, name="lint", check_suite={"id": 2})
        for label, check, expected in (
            ("both passed", other, True),
            ("queued", dict(other, status="queued", completed_at=None), False),
            ("unfinished at merge", dict(other, started_at=before, completed_at=after), False),
            ("post-merge run", dict(other, started_at=after, completed_at=after), True),
            ("duplicate name in same suite", dict(green, conclusion="failure", completed_at=earlier), False),
            ("duplicate name from another app", dict(green, app={"id": 99999}, conclusion="failure", completed_at=earlier), False),
            ("conflicting results at same time", dict(other, name="tests", conclusion="failure"), False),
        ):
            with self.subTest(case=label), patch.object(collect, "OWNER_MERGE", "owner"):
                self.owner_merged("s1", 101, runs=[check, green])
                self.assertEqual(expected, collect.change_management()[0])

    def test_owner_merge_with_truncated_check_runs_fails_closed(self):
        self.commits = [self.mk_commit("s1", ["base"], 1, "Fix test (#101)")]
        self.owner_merged("s1", 101)
        real = self.fake_gh
        def truncated(args):
            out = real(args)
            if isinstance(out, dict) and "total_count" in out:
                out = dict(out, total_count=out["total_count"] + 100)
            return out
        with patch.object(collect, "OWNER_MERGE", "owner"), patch.object(collect, "gh_json", truncated):
            with self.assertRaisesRegex(ValueError, "incomplete check-run evidence"):
                collect.change_management()

    def test_owner_merge_fine_grained_pat_falls_back_to_actions_and_statuses(self):
        self.commits = [
            self.mk_commit("s2", ["s1"], 1, "Second fix (#102)"),
            self.mk_commit("s1", ["base"], 2, "First fix (#101)"),
        ]
        pr1 = self.owner_merged("s1", 101, runs=[])
        pr2 = self.owner_merged("s2", 102, runs=[])
        earlier = (self.now - collect.dt.timedelta(minutes=9)).isoformat()
        before = (self.now - collect.dt.timedelta(minutes=5)).isoformat()
        after = (self.now + collect.dt.timedelta(minutes=5)).isoformat()
        self.check_runs_error = RuntimeError("gh: Resource not accessible by personal access token (HTTP 403)")
        self.workflow_runs[pr1["head"]["sha"]] = [
            {"workflow_id": 10, "name": "CI", "event": "pull_request", "head_sha": pr1["head"]["sha"],
             "status": "completed", "conclusion": "success",
             "created_at": earlier, "run_started_at": earlier, "updated_at": before},
        ]
        self.commit_statuses[pr1["head"]["sha"]] = [
            {"context": "external/check", "state": "success", "created_at": before},
        ]
        self.workflow_runs[pr2["head"]["sha"]] = [
            {"workflow_id": 10, "name": "CI", "event": "push", "head_sha": pr2["head"]["sha"],
             "status": "in_progress", "conclusion": None,
             "created_at": after, "run_started_at": after, "updated_at": after},
        ]
        self.commit_statuses[pr2["head"]["sha"]] = [
            {"context": "external/check", "state": "success", "created_at": before},
        ]
        with patch.object(collect, "OWNER_MERGE", "owner"):
            ok, detail, _ = collect.change_management()
        self.assertTrue(ok, detail)
        self.assertEqual(1, self.check_runs_calls, "subsequent PRs in the same run skip redundant 403 calls")
        self.assertIn(
            "merged by the owner after passing checks (compensating control): 2, "
            "PRs without verified approval: 0; checks via Actions and commit statuses (token lacks Checks API)",
            detail,
        )

    def test_owner_merge_fallback_accepts_superseded_workflow_and_status(self):
        self.commits = [self.mk_commit("s1", ["base"], 1, "Fix test (#101)")]
        pr = self.owner_merged("s1", 101, runs=[])
        head = pr["head"]["sha"]
        oldest = (self.now - collect.dt.timedelta(minutes=12)).isoformat()
        earlier = (self.now - collect.dt.timedelta(minutes=9)).isoformat()
        before = (self.now - collect.dt.timedelta(minutes=5)).isoformat()
        self.check_runs_error = RuntimeError("gh: Resource not accessible by personal access token (HTTP 403)")
        self.workflow_runs[head] = [
            # Earlier same-timestamp conflict superseded by a strictly newer pre-merge pass (order-independent).
            {"workflow_id": 10, "name": "CI", "event": "pull_request", "head_sha": head,
             "status": "completed", "conclusion": "failure", "created_at": oldest, "updated_at": earlier},
            {"workflow_id": 10, "name": "CI", "event": "pull_request", "head_sha": head,
             "status": "completed", "conclusion": "cancelled", "created_at": oldest, "updated_at": earlier},
            {"workflow_id": 10, "name": "CI", "event": "pull_request", "head_sha": head,
             "status": "completed", "conclusion": "success", "created_at": earlier, "updated_at": before},
            {"workflow_id": 11, "name": "Docs", "event": "pull_request", "head_sha": head,
             "status": "completed", "conclusion": "skipped", "created_at": earlier, "updated_at": before},
        ]
        self.commit_statuses[head] = [
            {"context": "ci/gate", "state": "success", "created_at": before},
            {"context": "ci/gate", "state": "pending", "created_at": earlier},
        ]
        with patch.object(collect, "OWNER_MERGE", "owner"):
            ok, detail, _ = collect.change_management()
        self.assertTrue(ok, detail)

    def test_owner_merge_fallback_rejects_failing_pending_post_merge_and_conflicting_evidence(self):
        self.commits = [self.mk_commit("s1", ["base"], 1, "Fix test (#101)")]
        pr = self.owner_merged("s1", 101, runs=[])
        head = pr["head"]["sha"]
        earlier = (self.now - collect.dt.timedelta(minutes=9)).isoformat()
        before = (self.now - collect.dt.timedelta(minutes=5)).isoformat()
        after = (self.now + collect.dt.timedelta(minutes=5)).isoformat()
        self.check_runs_error = RuntimeError("gh: Resource not accessible by personal access token (HTTP 403)")
        ok_wf = {"workflow_id": 10, "name": "CI", "event": "pull_request", "head_sha": head,
                 "status": "completed", "conclusion": "success",
                 "created_at": earlier, "run_started_at": earlier, "updated_at": before}
        ok_st = {"context": "ci/gate", "state": "success", "created_at": before}
        cases = (
            ("no workflows or statuses", [], []),
            ("only skipped workflow", [dict(ok_wf, conclusion="skipped")], []),
            ("failed workflow", [dict(ok_wf, conclusion="failure")], []),
            ("in-progress workflow", [ok_wf, dict(ok_wf, workflow_id=11, name="Lint", status="in_progress", conclusion=None)], []),
            ("workflow missing updated_at", [dict(ok_wf, updated_at=None)], []),
            ("workflow completed after merge", [dict(ok_wf, updated_at=after)], []),
            ("workflow started after merge", [dict(ok_wf, run_started_at=after)], []),
            ("workflow head_sha mismatch", [dict(ok_wf, head_sha="other-sha")], []),
            ("workflow missing created_at", [dict(ok_wf, created_at="")], []),
            ("workflow missing id and name", [dict(ok_wf, workflow_id=None, name="")], []),
            ("different event cannot hide pull_request failure",
             [dict(ok_wf, conclusion="failure", updated_at=earlier),
              dict(ok_wf, event="push", conclusion="success", updated_at=before)], []),
            ("conflicting workflows at same timestamp",
             [ok_wf, dict(ok_wf, conclusion="failure")], []),
            ("pending status with only post-merge success",
             [ok_wf],
             [{"context": "ci/gate", "state": "pending", "created_at": earlier},
              {"context": "ci/gate", "state": "success", "created_at": after}]),
            ("failed status alongside passing workflow",
             [ok_wf], [dict(ok_st, state="failure")]),
            ("errored status alongside passing workflow",
             [ok_wf], [dict(ok_st, state="error")]),
            ("conflicting statuses at same timestamp",
             [ok_wf], [ok_st, dict(ok_st, state="failure")]),
            ("malformed status missing context",
             [ok_wf], [{"context": "", "state": "success", "created_at": before}]),
            ("status-only pass after merge",
             [], [dict(ok_st, created_at=after)]),
        )
        for label, wf_runs, statuses in cases:
            with self.subTest(case=label), patch.object(collect, "OWNER_MERGE", "owner"):
                self.workflow_runs[head] = wf_runs
                self.commit_statuses[head] = statuses
                ok, detail, _ = collect.change_management()
                self.assertFalse(ok, label)
                self.assertIn("PRs without verified approval: 1 (#101)", detail)
                self.assertIn("checks via Actions and commit statuses (token lacks Checks API)", detail)

    def test_owner_merge_fallback_fails_closed_on_truncated_workflows_and_non_pat_errors(self):
        self.commits = [self.mk_commit("s1", ["base"], 1, "Fix test (#101)")]
        pr = self.owner_merged("s1", 101, runs=[])
        head = pr["head"]["sha"]
        earlier = (self.now - collect.dt.timedelta(minutes=9)).isoformat()
        before = (self.now - collect.dt.timedelta(minutes=5)).isoformat()
        self.workflow_runs[head] = [
            {"workflow_id": 10, "name": "CI", "event": "pull_request", "head_sha": head,
             "status": "completed", "conclusion": "success", "created_at": earlier, "updated_at": before},
        ]
        # Non-PAT errors on /check-runs must never silently fall back.
        for label, err in (
            ("github app 403", RuntimeError("gh: Resource not accessible by integration (HTTP 403)")),
            ("rate limit 403", RuntimeError("gh: API rate limit exceeded for user ID 1 (HTTP 403)")),
            ("saml 403", RuntimeError("gh: Resource protected by organization SAML enforcement (HTTP 403)")),
            ("server 500", RuntimeError("gh: HTTP 500")),
            ("generic gh failure", RuntimeError("gh failed")),
        ):
            with self.subTest(case=label), patch.object(collect, "OWNER_MERGE", "owner"):
                self.check_runs_error = err
                with self.assertRaises(RuntimeError):
                    collect.change_management()
        # Truncated or malformed /actions/runs payload must fail closed.
        self.check_runs_error = RuntimeError("gh: Resource not accessible by personal access token (HTTP 403)")
        real = self.fake_gh
        for label, bad_payload in (
            ("truncated total_count", {"total_count": 2, "workflow_runs": self.workflow_runs[head]}),
            ("bool total_count", {"total_count": True, "workflow_runs": self.workflow_runs[head]}),
        ):
            def broken(args, payload=bad_payload):
                if len(args) == 2 and "/actions/runs?head_sha=" in args[1]:
                    return payload
                return real(args)
            with self.subTest(case=label), patch.object(collect, "OWNER_MERGE", "owner"), patch.object(collect, "gh_json", broken):
                with self.assertRaisesRegex(ValueError, "incomplete workflow-run evidence"):
                    collect.change_management()
        # Missing Actions or Commit statuses permission on fallback must also fail closed.
        for label, needle in (
            ("missing actions permission", "/actions/runs?head_sha="),
            ("missing statuses permission", "/statuses?per_page=100"),
        ):
            def forbidden(args, target=needle):
                if len(args) >= 2 and target in args[1]:
                    raise RuntimeError("gh: Resource not accessible by personal access token (HTTP 403)")
                return real(args)
            with self.subTest(case=label), patch.object(collect, "OWNER_MERGE", "owner"), patch.object(collect, "gh_json", forbidden):
                with self.assertRaises(RuntimeError):
                    collect.change_management()

    def test_first_parent_merges_pass_ignoring_branch_commits(self):
        self.commits = [
            self.mk_commit("m2", ["m1", "b2"], hours_ago=2, subject="Merge pull request #102 from org/feat"),
            self.mk_commit("b2", ["m1"], hours_ago=3, subject="Feature commit on branch"),
            self.mk_commit("m1", ["base", "b1"], hours_ago=10, subject="Merge pull request #101 from org/fix"),
        ]
        self.merged_pr("m2", 102)
        self.merged_pr("m1", 101)
        ok, detail, when = collect.change_management()
        self.assertTrue(ok, detail)
        self.assertIn("2 via merged PR, 0 without verified PR", detail)
        self.assertEqual(when, self.now - collect.dt.timedelta(hours=2))
        self.base = self.mk_commit("base", [], 12, "Unaccounted change inside the window")
        with self.assertRaisesRegex(ValueError, "incomplete first-parent history"):
            collect.change_management()

    def test_direct_push_on_first_parent_fails_even_with_merge_subject(self):
        self.commits = [
            self.mk_commit("d1", ["m1"], hours_ago=1, subject="Merge pull request #999 spoofed"),
            self.mk_commit("m1", ["base", "b1"], hours_ago=5, subject="Merge pull request #101 from org/fix"),
        ]
        self.merged_pr("m1", 101)
        pr = self.merged_pr("d1", 999)
        for candidates in ([], [dict(pr, merged_at=None)], [dict(pr, merge_commit_sha="other")],
                           [dict(pr, base={"ref": "dev"})], [pr, pr],
                           [dict(pr, base={"ref": "main", "repo": {"full_name": "example-org/other"}})]):
            with self.subTest(candidates=candidates):
                self.pulls["d1"] = candidates
                ok, detail, _ = collect.change_management()
                self.assertFalse(ok)
                self.assertIn("1 without verified PR", detail)

    def test_missing_or_unavailable_review_evidence_fails_closed(self):
        with patch.multiple(collect, GIT_DIR="checkout", CHANGE_REPO=""):
            self.assertFalse(collect.change_management()[0])
        self.commits = [self.mk_commit("s1", [], 1, "Fix test (#101)")]
        self.merged_pr("s1", 101)
        control = next(c for c in collect.CONTROLS if c[0] == "A.8.32")
        for failure in (RuntimeError("API unavailable"), [{}], None):
            with self.subTest(failure=failure), patch.object(collect, "CONTROLS", [control]), \
                 patch.object(collect, "gh_json", side_effect=[[self.commits], [self.pulls["s1"]], failure]):
                row = collect.collect()["controls"][0]
                self.assertEqual(row["status"], "fail")
                self.assertIsNone(row["evidence_time"])

    def test_merge_audit_failure_vetoes_approved_pr(self):
        self.commits = [self.mk_commit("s1", ["base"], 1, "Fix test (#101)")]
        self.merged_pr("s1", 101)
        self.runs = [{"status": "completed", "conclusion": "failure", "databaseId": 10,
                      "createdAt": self.now.isoformat()}]
        with patch.object(collect, "MERGE_AUDIT_JOB", "audit"), \
             patch.object(collect, "failed_jobs", return_value={"audit": "failure"}):
            self.assertFalse(collect.change_management()[0])

    def test_empty_commit_history_has_no_evidence_time(self):
        self.commits = []
        ok, detail, when = collect.change_management()
        self.assertTrue(ok)  # collect() turns a result without an evidence time into "stale"
        self.assertIn("nothing to assess", detail)
        self.assertIsNone(when)

    def test_security_testing_uses_test_repo_and_judges_runs(self):
        t1 = (self.now - collect.dt.timedelta(hours=4)).isoformat().replace("+00:00", "Z")
        t2 = (self.now - collect.dt.timedelta(hours=1)).isoformat().replace("+00:00", "Z")
        self.runs = [
            {"databaseId": 1, "status": "completed", "conclusion": "success", "createdAt": t1, "displayTitle": "ok"},
            {"databaseId": 2, "status": "completed", "conclusion": "cancelled", "createdAt": t2, "displayTitle": "sup"},
        ]
        ok, detail, when = collect.security_testing()
        self.assertTrue(ok, detail)
        self.assertIn("CI test job on main (config-repo)", detail)
        self.assertEqual(when, self.now - collect.dt.timedelta(hours=4))
        self.runs.append({"databaseId": 3, "status": "completed", "conclusion": "failure", "createdAt": t2, "displayTitle": "bad"})
        self.assertFalse(collect.security_testing()[0])


class SshdStampTests(unittest.TestCase):
    """A.8.5 from the root-written `sshd -T` stamp (CIS 5.1.1 makes the sshd files root-only)."""

    def setUp(self):
        import json
        self.json = json
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.now = collect.dt.datetime(2026, 12, 6, 12, 0, tzinfo=collect.dt.timezone.utc)
        self.stamp = self.dir / "status.json"
        self.patches = [
            patch.object(collect, "NOW", self.now),
            patch.object(collect, "SSHD_STAMP", str(self.stamp)),
            patch.object(collect, "SSHD_STAMP_MAX_HOURS", 2.0),
            # A root-only file the collector cannot read: the stamp must make it irrelevant.
            patch.object(collect, "SSHD_CONFIG", self.dir / "no-such-sshd_config"),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def write(self, minutes_ago=7, **over):
        data = {
            "schema": 1, "ok": True, "source": "sshd -T",
            "generated_at": (self.now - collect.dt.timedelta(minutes=minutes_ago)).isoformat(),
            "settings": {"passwordauthentication": "no", "kbdinteractiveauthentication": "no",
                         "pubkeyauthentication": "yes", "permitrootlogin": "prohibit-password"},
            "match_overrides": [], "config_files": 5,
        }
        data.update(over)
        self.stamp.write_text(self.json.dumps(data), encoding="utf-8")

    def test_fresh_key_only_stamp_passes_without_reading_the_files(self):
        self.write()
        ok, detail, when = collect.secure_authentication()
        self.assertTrue(ok, detail)
        self.assertIn("password no, keyboard-interactive no, public key yes", detail)
        self.assertIn("root login prohibit-password", detail)
        self.assertIn("source: sshd -T stamp 7 min old", detail)
        self.assertEqual(when, self.now - collect.dt.timedelta(minutes=7))

    def test_password_login_on_fails(self):
        self.write(settings={"passwordauthentication": "yes", "kbdinteractiveauthentication": "no",
                             "pubkeyauthentication": "yes", "permitrootlogin": "no"})
        ok, detail, _ = collect.secure_authentication()
        self.assertFalse(ok)
        self.assertIn("password yes", detail)

    def test_match_exception_that_reenables_a_login_method_fails(self):
        self.write(match_overrides=["passwordauthentication yes", "pubkeyauthentication yes"])
        ok, detail, _ = collect.secure_authentication()
        self.assertFalse(ok)
        self.assertIn("Match exception re-enables: password", detail)
        self.assertNotIn("public key", detail.split("re-enables:")[1])

    def test_stale_stamp_fails(self):
        self.write(minutes_ago=180)
        ok, detail, _ = collect.secure_authentication()
        self.assertFalse(ok)
        self.assertIn("TOO OLD", detail)

    def test_failed_sshd_run_fails_with_its_reason(self):
        self.write(ok=False, error="sshd -T exit 255: line 9: Bad option")
        ok, detail, when = collect.secure_authentication()
        self.assertFalse(ok)
        self.assertIn("Bad option", detail)
        self.assertIsNotNone(when)

    def test_missing_malformed_unknown_and_incomplete_stamps_fail_closed(self):
        ok, detail, _ = collect.secure_authentication()
        self.assertFalse(ok)
        self.assertIn("missing", detail)
        self.stamp.write_text("{not json", encoding="utf-8")
        self.assertFalse(collect.secure_authentication()[0])
        self.write(schema=2)
        self.assertIn("unknown format", collect.secure_authentication()[1])
        self.write(settings={"passwordauthentication": "no"})
        self.assertIn("lacks a login setting", collect.secure_authentication()[1])
        self.write(generated_at="yesterday")
        self.assertIn("generated_at", collect.secure_authentication()[1])

    def test_symlinked_stamp_is_refused(self):
        real = self.dir / "real.json"
        self.write()
        self.stamp.rename(real)
        self.stamp.symlink_to(real)
        ok, detail, _ = collect.secure_authentication()
        self.assertFalse(ok)
        self.assertIn("not a regular file", detail)

    def test_without_the_variable_the_file_reader_still_decides(self):
        cfg = self.dir / "sshd_config"
        cfg.write_text("PasswordAuthentication no\nKbdInteractiveAuthentication no\n", encoding="utf-8")
        with patch.object(collect, "SSHD_STAMP", ""), patch.object(collect, "SSHD_CONFIG", cfg):
            ok, detail, _ = collect.secure_authentication()
        self.assertTrue(ok, detail)
        self.assertIn("0 unreadable config file(s)", detail)


class VulnIgnoreTests(unittest.TestCase):
    """A.8.8 expiring ISMS_VULN_IGNORE handling (bare IDs and ID@YYYY-MM-DD)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.now = collect.dt.datetime(2026, 11, 26, 12, 0, tzinfo=collect.dt.timezone.utc)
        self.stamp = self.dir / "stamp"
        self.stamp.write_text("", encoding="utf-8")
        t = (self.now - collect.dt.timedelta(hours=4)).timestamp()
        os.utime(self.stamp, (t, t))
        self.npm_tree = {"name": "lib", "dependencies": {"example-pkg": {"version": "1.0.0"}}}
        self.osv_vulns = [{"id": "GHSA-0001-0001-0001"}, {"id": "GHSA-0002-0002-0002"}, {"id": "GHSA-0003-0003-0003"}]
        self.patches = [
            patch.object(collect, "STATE", self.dir / "state"),
            patch.object(collect, "APT_STAMP", self.stamp),
            patch.object(collect, "REBOOT_FLAG", self.dir / "reboot-required"),
            patch.object(collect, "NPM_GLOBAL", True),
            patch.object(collect, "SAVE_STATE", False),
            patch.object(collect, "NOW", self.now),
            patch.object(collect, "apt_auto_upgrades", lambda: True),
            patch.object(collect, "run", self.fake_run),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def fake_run(self, cmd, **kw):
        if cmd == ["apt", "list", "--upgradable"]:
            return done(0, "Listing...\n")
        if cmd == ["npm", "ls", "-g", "--all", "--json"]:
            return done(0, collect.json.dumps(self.npm_tree))
        raise AssertionError(f"unexpected command {cmd}")

    def _osv_response(self):
        import io
        payload = {"results": [{"vulns": list(self.osv_vulns)} if self.osv_vulns else {}]}
        return io.BytesIO(collect.json.dumps(payload).encode("utf-8"))

    def test_bare_and_active_expiring_ignores_suppress_known_advisories(self):
        import urllib.request
        ignores = (
            "GHSA-0001-0001-0001",
            "GHSA-0002-0002-0002@2026-11-26",  # inclusive on exact review date
            "GHSA-0003-0003-0003@2027-03-16",
        )
        with patch.object(collect, "VULN_IGNORE", ignores), \
                patch.object(urllib.request, "urlopen", return_value=self._osv_response()):
            ok, detail, _ = collect.vulnerabilities()
        self.assertTrue(ok, detail)
        self.assertIn("0 with known vulnerabilities", detail)
        self.assertIn("3 accepted ID(s) ignored", detail)
        self.assertNotIn("expired acceptance", detail)

    def test_expired_acceptance_stops_suppressing_and_fails_check(self):
        import urllib.request
        ignores = (
            "GHSA-0001-0001-0001@2026-11-25",  # expired yesterday
            "GHSA-0002-0002-0002@2027-03-16",
            "GHSA-0003-0003-0003@2027-03-16",
        )
        with patch.object(collect, "VULN_IGNORE", ignores), \
                patch.object(urllib.request, "urlopen", return_value=self._osv_response()):
            ok, detail, _ = collect.vulnerabilities()
        self.assertFalse(ok, detail)
        self.assertIn("1 with known vulnerabilities: example-pkg@1.0.0 (GHSA-0001-0001-0001)", detail)
        self.assertIn("2 accepted ID(s) ignored", detail)
        self.assertIn("1 expired acceptance(s): GHSA-0001-0001-0001 (2026-11-25)", detail)

    def test_expired_acceptance_still_fails_even_when_package_is_clean(self):
        import urllib.request
        self.osv_vulns = []
        with patch.object(collect, "VULN_IGNORE", ("GHSA-0001-0001-0001@2026-11-25",)), \
                patch.object(urllib.request, "urlopen", return_value=self._osv_response()):
            ok, detail, _ = collect.vulnerabilities()
        self.assertFalse(ok, detail)
        self.assertIn("0 with known vulnerabilities", detail)
        self.assertIn("1 expired acceptance(s): GHSA-0001-0001-0001 (2026-11-25)", detail)

    def test_expired_acceptance_fails_even_when_npm_is_absent(self):
        def no_npm(cmd, **kw):
            if cmd == ["apt", "list", "--upgradable"]:
                return done(0, "Listing...\n")
            raise FileNotFoundError("npm")
        with patch.object(collect, "run", no_npm), \
                patch.object(collect, "VULN_IGNORE", ("GHSA-0001-0001-0001@2026-11-25",)):
            ok, detail, _ = collect.vulnerabilities()
        self.assertFalse(ok, detail)
        self.assertIn("npm not installed", detail)
        self.assertIn("1 expired acceptance(s): GHSA-0001-0001-0001 (2026-11-25)", detail)

    def test_malformed_and_duplicate_ignore_entries_fail_closed(self):
        bad_cases = (
            ("@2027-03-16",),
            ("GHSA-0001-0001-0001@",),
            ("GHSA-0001-0001-0001@2027-03-16@extra",),
            ("GHSA-0001-0001-0001@2027-3-16",),
            ("GHSA-0001-0001-0001@2027-02-29",),
            ("GHSA-0001-0001-0001@2027-13-01",),
            ("GHSA-0001-0001-0001@2027-03-16T00:00:00Z",),
            ("GHSA-0001-0001-0001@\u0662\u0660\u0662\u0667-\u0660\u0663-\u0661\u0666",),
            ("GHSA-0001-0001-0001 GHSA-0002-0002-0002",),
            ("GHSA-0001-0001-0001 @2027-03-16",),
            ("GHSA-0001-0001-0001@2026-01-01", "GHSA-0001-0001-0001@2028-01-01"),
            ("GHSA-0001-0001-0001@2026-01-01", "GHSA-0001-0001-0001"),
        )
        for entries in bad_cases:
            with self.subTest(entries=entries), patch.object(collect, "VULN_IGNORE", entries):
                ok, detail, _ = collect.vulnerabilities()
                self.assertFalse(ok, detail)
                self.assertIn("invalid ISMS_VULN_IGNORE", detail)

    def test_osv_vulnerable_respects_expiry_when_called_directly(self):
        import urllib.request
        self.osv_vulns = [{"id": "GHSA-0001-0001-0001"}, {"id": "GHSA-0002-0002-0002"}]
        ignores = ("GHSA-0001-0001-0001@2026-11-25", "GHSA-0002-0002-0002@2026-11-26")
        with patch.object(collect, "VULN_IGNORE", ignores), \
                patch.object(urllib.request, "urlopen", return_value=self._osv_response()):
            hits = collect.osv_vulnerable({("example-pkg", "1.0.0")})
        self.assertEqual(hits, {("example-pkg", "1.0.0"): ["GHSA-0001-0001-0001"]})

    def test_parse_vuln_ignore_rejects_non_string_and_accepts_leap_day(self):
        active, expired = collect.parse_vuln_ignore(
            [" GHSA-leap@2028-02-29 ", "GHSA-b@2026-01-02", "GHSA-a@2026-01-01", ""],
            today=collect.dt.date(2026, 11, 26),
        )
        self.assertEqual(active, {"GHSA-leap"})
        self.assertEqual(
            expired,
            [("GHSA-a", collect.dt.date(2026, 1, 1)), ("GHSA-b", collect.dt.date(2026, 1, 2))],
        )
        with self.assertRaises(ValueError):
            collect.parse_vuln_ignore([123], today=collect.dt.date(2026, 11, 26))


class NpmPrefixesTests(unittest.TestCase):
    """A.8.8 multi-prefix npm global package scanning via ISMS_NPM_PREFIXES."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.prefix_a = self.dir / "prefix-a"
        self.prefix_a.mkdir()
        self.now = collect.dt.datetime(2026, 11, 26, 12, 0, tzinfo=collect.dt.timezone.utc)
        self.stamp = self.dir / "stamp"
        self.stamp.write_text("", encoding="utf-8")
        t = (self.now - collect.dt.timedelta(hours=4)).timestamp()
        os.utime(self.stamp, (t, t))
        self.default_tree = {"name": "lib", "dependencies": {"npm": {"version": "11.0.0"}}}
        self.extra_tree = {"name": "lib", "dependencies": {"@example/cli": {"version": "0.1.0", "dependencies": {"semver": {"version": "7.8.5"}}}}}
        self.patches = [
            patch.object(collect, "STATE", self.dir / "state"),
            patch.object(collect, "APT_STAMP", self.stamp),
            patch.object(collect, "REBOOT_FLAG", self.dir / "reboot-required"),
            patch.object(collect, "NPM_GLOBAL", True),
            patch.object(collect, "NPM_PREFIXES", (str(self.prefix_a),)),
            patch.object(collect, "VULN_IGNORE", ()),
            patch.object(collect, "SAVE_STATE", False),
            patch.object(collect, "NOW", self.now),
            patch.object(collect, "apt_auto_upgrades", lambda: True),
            patch.object(collect, "run", self.fake_run),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def fake_run(self, cmd, **kw):
        if cmd == ["apt", "list", "--upgradable"]:
            return done(0, "Listing...\n")
        if cmd == ["npm", "ls", "-g", "--all", "--json"]:
            return done(0, collect.json.dumps(self.default_tree))
        if cmd == ["npm", "ls", "-g", "--prefix", str(self.prefix_a), "--all", "--json"]:
            return done(0, collect.json.dumps(self.extra_tree))
        raise AssertionError(f"unexpected command {cmd}")

    def test_extra_prefixes_merge_packages_and_report_prefix_count(self):
        import io
        import urllib.request

        def fake_osv(req, timeout=60):
            queries = collect.json.loads(req.data)["queries"]
            return io.BytesIO(collect.json.dumps({"results": [{} for _ in queries]}).encode("utf-8"))

        with patch.object(urllib.request, "urlopen", side_effect=fake_osv):
            ok, detail, _ = collect.vulnerabilities()
        self.assertTrue(ok, detail)
        self.assertIn("3 packages across 2 prefix(es), 0 with known vulnerabilities", detail)
        self.assertNotIn(str(self.prefix_a), detail)

    def test_vulnerability_in_extra_prefix_fails_check(self):
        import io
        import urllib.request

        def fake_osv(req, timeout=60):
            queries = collect.json.loads(req.data)["queries"]
            results = [{"vulns": [{"id": "GHSA-9999-9999-9999"}]} if q["package"]["name"] == "semver" else {} for q in queries]
            return io.BytesIO(collect.json.dumps({"results": results}).encode("utf-8"))

        with patch.object(urllib.request, "urlopen", side_effect=fake_osv):
            ok, detail, _ = collect.vulnerabilities()
        self.assertFalse(ok, detail)
        self.assertIn("semver@7.8.5 (GHSA-9999-9999-9999)", detail)

    def test_invalid_relative_traversal_whitespace_and_missing_prefixes_fail_closed(self):
        bad_cases = (
            ("relative/path",),
            ("/",),
            (str(self.prefix_a) + "/../other",),
            ("/usr/local bad",),
            (str(self.dir / "missing-prefix"),),
        )
        for bad in bad_cases:
            with self.subTest(bad=bad), patch.object(collect, "NPM_PREFIXES", bad):
                ok, detail, _ = collect.vulnerabilities()
                self.assertFalse(ok, detail)
                self.assertIn("package list failed (ValueError)", detail)

    def test_missing_npm_fails_closed_when_extra_prefixes_configured(self):
        def no_npm(cmd, **kw):
            if cmd == ["apt", "list", "--upgradable"]:
                return done(0, "Listing...\n")
            raise FileNotFoundError("npm")

        with patch.object(collect, "run", no_npm):
            ok, detail, _ = collect.vulnerabilities()
        self.assertFalse(ok, detail)
        self.assertIn("cannot scan configured ISMS_NPM_PREFIXES", detail)

    def test_broken_second_prefix_fails_closed(self):
        def broken_extra(cmd, **kw):
            if cmd == ["npm", "ls", "-g", "--prefix", str(self.prefix_a), "--all", "--json"]:
                return done(1, collect.json.dumps({"error": {"code": "ENOENT"}}))
            return self.fake_run(cmd, **kw)

        with patch.object(collect, "run", broken_extra):
            ok, detail, _ = collect.vulnerabilities()
        self.assertFalse(ok, detail)
        self.assertIn("package list failed (ValueError)", detail)
