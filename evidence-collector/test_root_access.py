"""A.8.2 and A.8.18: every way to become root must be on the approved list, and nothing unreadable passes."""
import contextlib
import io
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import collect
import root_access_review as review
from synthetic_host import NOW, SyntheticHost, ago

KEY = "ssh-ed25519 AAAAZXhhbXBsZSBwdWJsaWMga2V5"
FINGERPRINT = review.access_review.key_fingerprint(KEY)
ORIGINAL_INSTALLED = review.installed
NO_DIFFERENCES = dict.fromkeys(review.PARTS, 0)


def command(line, flags="", started="n/a"):
    """One command as systemctl shows it. Everything after the flags changes with each run."""
    return (f"{{ path={line.split()[0]} ; argv[]={line} ; flags={flags} ; start_time=[{started}] ; stop_time=[n/a] ; "
            "pid=0 ; code=(null) ; status=0/0 }")


class ExampleHost:
    """An invented file tree and invented answers of the system tools."""

    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.missing = set()  # tools that aren't installed
        self.answers = {
            "getent passwd": "root:x:0:0:root:/root:/bin/bash\nexample-admin:x:1000:1000::/srv/example-admin:/bin/bash\n"
                             "example-app:x:1500:1500::/srv/app:/usr/sbin/nologin\n",
            "getent group": "root:x:0:\nsudo:x:27:example-admin\ndocker:x:999:\nusers:x:100:example-app\n",
            "sshd": "port 22\nauthorizedkeysfile .ssh/authorized_keys /etc/ssh/keys/%u\n"
                    "authorizedkeyscommand none\ntrustedusercakeys none\n",
            "systemctl list-units": "backup.timer loaded active waiting Backup\napp.timer loaded active waiting App\n",
            "systemctl show backup.timer": self.unit(LoadState="loaded", Unit="backup.service"),
            "systemctl show backup.service": self.unit(FragmentPath="/etc/systemd/system/backup.service",
                                                        ExecStartEx=[command("/usr/bin/backup")]),
            "systemctl show app.timer": self.unit(LoadState="loaded", Unit="app.service"),
            "systemctl show app.service": self.unit(User="example-app", ExecStartEx=[command("/srv/app/run")]),
            "sudo example-admin": "Matching Defaults entries for example-admin on host:\n    env_reset, use_pty\n\n"
                                  "User example-admin may run the following commands on host:\n    (ALL : ALL) ALL\n",
            "sudo example-app": "User example-app is not allowed to run sudo on host.\n",
        }
        self.write("root/.ssh/authorized_keys", f"# comment\n{KEY} laptop\n")
        self.write("etc/crontab", "SHELL=/bin/sh\n17 * * * * root run-parts /etc/cron.hourly\n")
        self.write("etc/sudoers", "Defaults env_reset\n@includedir /etc/sudoers.d\n%sudo ALL=(ALL:ALL) ALL\n")
        self.write("etc/cron.d/app", "@daily example-app /srv/app/clean\n")
        self.write("etc/cron.daily/rotate", "#!/bin/sh\n")
        self.write("etc/cron.daily/.placeholder", "")
        self.write("etc/systemd/system/backup.service", "[Service]\n")

    @staticmethod
    def unit(**values):
        return {"LoadState": "loaded", "Unit": "", "User": "", "DynamicUser": "no", "FragmentPath": "",
                "DropInPaths": "", "Group": "", "SupplementaryGroups": "", "AmbientCapabilities": "", **values}

    def write(self, name, text, mode=0o644):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        path.chmod(mode)

    def run(self, cmd, env=None, **_):
        # Nothing from the caller's environment may reach a program that runs as root.
        assert env == {"LC_ALL": "C", "PATH": "/usr/sbin:/usr/bin:/sbin:/bin"}, env
        assert cmd[0] != "sudo" or cmd[1:4] == ["-n", "-l", "-U"], cmd
        assert cmd[0] != "sshd" or cmd[1:3] == ["-T", "-C"], cmd
        name = {"getent": " ".join(cmd), "sshd": "sshd", "sudo": f"sudo {cmd[-1]}"}.get(cmd[0], " ".join(cmd[:3]))
        if cmd[:2] == ["systemctl", "list-units"]:
            name = "systemctl list-units"
        answer = self.answers[name]
        if answer is None:
            return subprocess.CompletedProcess(cmd, 1, "", "failed")
        if isinstance(answer, dict):
            asked = [arg.removeprefix("--property=") for arg in cmd[3:]]
            answer = "".join(f"{key}={value}\n" for key in asked if key in answer
                             for value in ([answer[key]] if isinstance(answer[key], str) else answer[key]))
        return subprocess.CompletedProcess(cmd, 0, answer, "")


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.host = ExampleHost()
        self.addCleanup(self.host.tmp.cleanup)
        for change in (patch.multiple(review, ROOT=self.host.root, ROOT_UID=os.getuid(),
                                      installed=lambda tool, _: tool not in self.host.missing),
                       patch.multiple(collect, NOW=NOW, run=self.host.run),
                       patch.object(review.os, "geteuid", return_value=0)):
            change.start()
            self.addCleanup(change.stop)
        self.approved = {"schema": 1, "approved_on": "2026-01-02", **review.current_root_access()}

    def review(self):
        """Run the script and return (exit code, stamp, everything it printed)."""
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()) as out, \
                contextlib.redirect_stderr(out):
            listed, stamp = Path(tmp) / "approved.json", Path(tmp) / "stamp.json"
            listed.write_text(json.dumps(self.approved), encoding="utf-8")
            code = review.main(["--approved", str(listed), "--stamp", str(stamp)])
            return code, json.loads(stamp.read_text(encoding="utf-8")), out.getvalue()

    def test_the_current_state_holds_every_way_to_become_root(self):
        self.assertEqual({
            "root_accounts": {"root": "user ID 0"},
            "admin_group_members": {"example-admin": "sudo"},
            "root_ssh_keys": {f"root: {FINGERPRINT}": "no restriction"},
            "root_jobs": {
                "/etc/crontab": "jobs as root: 1, " + review.fingerprint(
                    ["SHELL=/bin/sh", "17 * * * * root run-parts /etc/cron.hourly"]),
                "/etc/cron.daily/rotate": "runs as root",
                "backup.timer": "starts backup.service as root, " + review.fingerprint(
                    ["ExecStartEx { path=/usr/bin/backup ; argv[]=/usr/bin/backup ; flags="])},
            "sudo_rights": {"example-admin: (ALL : ALL) ALL": "allowed with env_reset, use_pty"},
        }, review.current_root_access())

    def test_an_approved_state_passes_and_the_collector_accepts_the_stamp(self):
        code, stamp, _ = self.review()
        self.assertEqual((0, True, NO_DIFFERENCES), (code, stamp["ok"], stamp["differences"]))
        with SyntheticHost() as host:
            host.write("root-access.json", json.dumps(stamp))
            self.assertEqual(["pass", "pass"], [host.statuses()[control] for control in ("A.8.2", "A.8.18")])

    def test_each_new_way_to_become_root_fails_and_no_name_reaches_the_stamp(self):
        def answer(name, old, new):
            return lambda: self.host.answers.update({name: self.host.answers[name].replace(old, new)})

        def unit(name, **values):
            return lambda: self.host.answers.update({f"systemctl show {name}": self.host.unit(**values)})

        def file(name, text="", mode=0o644):
            return lambda: self.host.write(name, text, mode)

        def service(name, *commands, **values):
            return unit(name, ExecStartEx=[command("/srv/app/run"), *commands], **values)

        def folder(name, mode):
            return lambda: (self.host.root / name).chmod(mode)

        def link(name, target):
            return lambda: (self.host.root / name).symlink_to(self.host.root / target)

        root_key = "root/.ssh/authorized_keys"
        cases = {
            "second account with user ID 0": ("root_accounts", answer("getent passwd", "example-app:x:1500", "example-app:x:0")),
            "docker group": ("admin_group_members", answer("getent group", "docker:x:999:", "docker:x:999:example-app")),
            "administrator group as main group": ("admin_group_members", answer("getent passwd", "1500:1500", "1500:999")),
            "new key": ("root_ssh_keys", file("etc/ssh/keys/root", f"{KEY}QQ== other\n")),
            "key without its restriction": ("root_ssh_keys", file(root_key, f'command="ssh-add x",no-pty {KEY}\n')),
            "key file others can change": ("root_ssh_keys", file(root_key, f"{KEY}\n", 0o666)),
            "certificates": ("root_ssh_keys", answer("sshd", "trustedusercakeys none", "trustedusercakeys /etc/ssh/ca")),
            "key command": ("root_ssh_keys", answer("sshd", "keyscommand none", "keyscommand /usr/bin/example")),
            "key hidden behind a quoted one": ("root_ssh_keys", file(
                root_key, f'command="echo {KEY} " {KEY}QQ== other\n')),
            "empty key file others can change": ("root_ssh_keys", file("etc/ssh/keys/root", "", 0o666)),
            "key folder others can change": ("root_ssh_keys", folder("root/.ssh", 0o777)),
            "certificate file others can change": ("root_ssh_keys", answer(
                "sshd", "trustedusercakeys none", "trustedusercakeys /etc/ssh/ca")),
            "keys for one address": ("root_ssh_keys", file(
                "etc/ssh/sshd_config", "Match Address 203.0.113.5\n  AuthorizedKeysFile=/etc/ssh/other\n")),
            "key command in an included file": ("root_ssh_keys", lambda: (
                self.host.write("etc/ssh/sshd_config", "Include sshd_config.d/*.conf\n"),
                self.host.write("etc/ssh/sshd_config.d/a.conf", "match localport 2222\nauthorizedkeyscommand /srv/x\n"))),
            "job in cron.d": ("root_jobs", file("etc/cron.d/app", "* * * * * root /srv/app/x\n")),
            "second job in a file": ("root_jobs", file("etc/crontab", "@daily root a\n@daily root b\n")),
            "own crontab of root": ("root_jobs", file("var/spool/cron/crontabs/root", "@reboot /srv/app/x\n")),
            "job with user and group": ("root_jobs", file("etc/cron.d/app", "* * * * * root:root /srv/app/x\n")),
            "job with a user number": ("root_jobs", file("etc/cron.d/app", "* * * * * 0 /srv/app/x\n")),
            "job that isn't logged": ("root_jobs", file("etc/cron.d/app", "-@daily root /srv/app/x a b c d\n")),
            "other command in a crontab": ("root_jobs", file("etc/crontab", "SHELL=/bin/sh\n17 * * * * root /srv/app/x\n")),
            "other shell in a crontab": ("root_jobs", file(
                "etc/crontab", "SHELL=/srv/x\n17 * * * * root run-parts /etc/cron.hourly\n")),
            "anacron job": ("root_jobs", file("etc/anacrontab", "1 5 example /srv/app/x\n")),
            "cron folder others can change": ("root_jobs", folder("etc/cron.daily", 0o777)),
            "link to a script others can change": ("root_jobs", lambda: (
                self.host.write("srv/x", "", 0o666), link("etc/cron.daily/new", "srv/x")())),
            "other command in a unit": ("root_jobs", unit("backup.service", ExecStartEx=[command("/srv/app/x")])),
            "command with root rights": ("root_jobs", service("app.service", command("/srv/x", "privileged"), User="example-app")),
            "command with root rights before the start": ("root_jobs", service(
                "app.service", ExecStartPreEx=[command("/srv/x", "ignore-failure privileged")], DynamicUser="yes")),
            "capabilities": ("root_jobs", service("app.service", User="example-app", AmbientCapabilities="cap_sys_admin")),
            "administrator group of a service": ("root_jobs", service(
                "app.service", User="example-app", SupplementaryGroups="audio docker")),
            "unit file for a target others can change": ("root_jobs", lambda: (
                self.host.write("etc/systemd/system/x.timer", "", 0o666),
                unit("app.timer", Unit="x.target", FragmentPath="/etc/systemd/system/x.timer")())),
            "weekly script": ("root_jobs", file("etc/cron.weekly/new")),
            "script others can change": ("root_jobs", file("etc/cron.daily/rotate", "", 0o775)),
            "timer now runs as root": ("root_jobs", service("app.service")),
            "timer starts another unit": ("root_jobs", unit("backup.timer", Unit="other.service")),
            "unit file others can change": ("root_jobs", file("etc/systemd/system/backup.service", "", 0o666)),
            "sudo rule": ("sudo_rights", lambda: self.host.answers.update({
                "sudo example-app": "User example-app may run the following commands on host:\n    (root) NOPASSWD: /bin/x\n"})),
            "sudo without a password": ("sudo_rights", answer("sudo example-admin", "env_reset,", "!authenticate,")),
            "sudo keeps the environment": ("sudo_rights", answer("sudo example-admin", "env_reset,", "!env_reset,")),
        }
        self.host.answers["systemctl show other.service"] = self.host.unit(ExecStartEx=[command("/srv/other")])
        for label, (part, change) in cases.items():
            with self.subTest(label):
                before = dict(self.host.answers), {p: (p.read_text(), p.stat().st_mode)
                                                   for p in self.host.root.rglob("*") if p.is_file()}, {
                    p: p.stat().st_mode for p in self.host.root.rglob("*") if p.is_dir()}
                change()
                code, stamp, printed = self.review()
                self.assertEqual((1, False), (code, stamp["ok"]), printed)
                self.assertGreater(stamp["differences"][part], 0, printed)
                for private in ("example", "root:", "SHA256", "/etc", ".timer"):
                    self.assertNotIn(private, json.dumps(stamp))
                self.host.answers = before[0]
                for path, mode in before[2].items():
                    path.chmod(mode)
                for path in [p for p in self.host.root.rglob("*") if p.is_file()]:
                    if path not in before[1]:
                        path.unlink()
                    else:
                        path.write_text(before[1][path][0])
                        path.chmod(before[1][path][1])
                self.assertEqual(0, self.review()[0])

    def test_an_approved_entry_that_no_longer_exists_fails(self):
        self.approved["sudo_rights"]["example-old: ALL"] = "allowed"
        self.assertEqual((1, 1), (self.review()[0], self.review()[1]["differences"]["sudo_rights"]))

    def test_anything_unreadable_fails_the_review(self):
        root = "root:x:0:0:root:/root:/bin/bash\n"
        for name, value in [(name, value) for name in self.host.answers for value in (None, "")] + [
                ("getent passwd", root + root.replace(":0:0:", ":1500:1500:")),
                ("systemctl show backup.service", self.host.unit()),
                ("systemctl show backup.service", self.host.unit(ExecStartEx=["{ path=/usr/bin/backup }"])),
                ("sudo example-app", "User example-app may run the following commands on host:\n    (root) /bin/a,\n    /bin/b\n")]:
            with self.subTest(command=name, answer=value), patch.dict(self.host.answers, {name: value}):
                self.check_failed_review()
        for path, text in (("root/.ssh/authorized_keys", "no key\n"), ("etc/crontab", "* * root\n")):
            with self.subTest(path=path):
                self.host.write(path, text)
                self.check_failed_review()
        with patch.object(review.os, "geteuid", return_value=1500):
            self.check_failed_review()

    def check_failed_review(self):
        code, stamp, printed = self.review()
        self.assertEqual((1, False), (code, stamp["ok"]))
        self.assertIn("Review failed", printed)
        with SyntheticHost() as host:
            host.write("root-access.json", json.dumps(stamp))
            self.assertEqual(["fail", "fail"], [host.statuses()[control] for control in ("A.8.2", "A.8.18")])

    def test_a_host_without_sudo_or_ssh_server_can_be_reviewed(self):
        self.host.missing = {"sudo", "sshd"}
        current = review.current_root_access()
        self.assertEqual({}, current["sudo_rights"])
        self.assertEqual({f"root: {FINGERPRINT}": "no restriction"}, current["root_ssh_keys"])

    def test_a_tool_in_another_place_fails_the_review(self):
        with patch.object(review, "installed", ORIGINAL_INSTALLED), patch.object(review, "TOOLS", "/nonexistent"):
            self.assertFalse(review.installed("sudo", "etc/missing"))
            self.check_failed_review()

    def test_sudo_settings_count_when_sudo_does_not_show_them(self):
        """sudo-rs lists the rules, but not the Defaults lines that apply to them."""
        self.host.answers["sudo example-admin"] = (
            "User example-admin may run the following commands on host:\n    (ALL : ALL) ALL\n")

        def right():
            return review.current_root_access()["sudo_rights"]["example-admin: (ALL : ALL) ALL"]

        self.assertEqual("allowed with Defaults env_reset", right())
        self.host.write("etc/sudoers.d/ignored.bak", "Defaults use_pty\n")
        self.host.write("etc/sudoers.d/ignored~", "Defaults use_pty\n")
        self.assertEqual("allowed with Defaults env_reset", right())
        self.host.write("etc/sudoers.d/extra", "Defaults:example-admin \\\n  !authenticate\n#include other\n")
        self.host.write("etc/other", "Defaults!/bin/x env_keep+=X\nDefaultsX\n# Defaults y\n")
        self.assertEqual("allowed with Defaults env_reset; Defaults:example-admin !authenticate; "
                         "Defaults!/bin/x env_keep+=X", right())
        self.host.write("etc/sudoers-rs", "Defaults use_pty\n")
        self.assertEqual("allowed with Defaults use_pty", right())
        for text in ("@include missing\n", "@include /etc/%h\n", "@include sudoers-rs\n"):
            with self.subTest(text=text):
                self.host.write("etc/sudoers-rs", text)
                self.check_failed_review()

    def test_files_of_another_account_count_as_changeable(self):
        path = self.host.root / "etc/crontab"
        self.assertFalse(review.changeable(path))
        with patch.object(review, "ROOT_UID", os.getuid() + 1), patch.object(review.Path, "lstat", lambda path: os.stat_result(
                (0o100600, 0, 0, 1, 1500, 0, 0, 0, 0, 0))):
            self.assertTrue(review.changeable(path))

    def test_a_sticky_folder_protects_the_files_of_root(self):
        self.host.write("var/spool/cron/crontabs/root", "@daily /usr/bin/x\n", 0o600)
        (self.host.root / "var/spool/cron/crontabs").chmod(0o1730)
        self.assertNotIn("others", review.current_root_access()["root_jobs"]["/var/spool/cron/crontabs/root"])

    def test_a_new_run_of_the_same_command_is_no_difference(self):
        self.host.answers["systemctl show backup.service"]["ExecStartEx"] = [
            command("/usr/bin/backup", started="Thu 2026-01-15 03:00:00 UTC")]
        self.assertEqual(0, self.review()[0])

    def test_an_argument_with_a_line_break_hides_nothing(self):
        self.host.answers["systemctl show app.service"] = self.host.unit(
            User="example-app", ExecStartEx=[command("/bin/sh -c a\nb"), command("/srv/x", "privileged")])
        self.assertIn("app.timer", review.current_root_access()["root_jobs"])

    def test_an_approved_list_that_is_unusable_fails(self):
        good = self.approved
        for change in ({"schema": True}, {"schema": 2}, {"approved_on": "2025-01-01"}, {"approved_on": "2026-02-01"},
                       {"approved_on": None}, {"root_accounts": ["root"]}, {"extra": {}}):
            with self.subTest(change=change):
                self.approved = {**good, **change}
                self.check_failed_review()
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stderr(io.StringIO()) as err:
            listed, stamp = Path(tmp) / "approved.json", Path(tmp) / "out" / "stamp.json"
            stamp.parent.mkdir()
            for label, text, mode, folder_mode in (
                    ("missing", None, 0, 0o755), ("no JSON", "{", 0o600, 0o755),
                    ("named twice", json.dumps(good).replace('"schema": 1', '"schema": 1, "schema": 1'), 0o600, 0o755),
                    ("others can change it", json.dumps(good), 0o666, 0o755),
                    ("others can change the stamp", json.dumps(good), 0o600, 0o777)):
                with self.subTest(label):
                    if text is not None:
                        listed.write_text(text, encoding="utf-8")
                        listed.chmod(mode)
                    stamp.parent.chmod(folder_mode)
                    self.assertEqual(1, review.main(["--approved", str(listed), "--stamp", str(stamp)]))
                    self.assertFalse(json.loads(stamp.read_text(encoding="utf-8"))["ok"])
            self.assertEqual(2, err.getvalue().count("others can change"))

    def test_units_that_cannot_start_a_root_job_are_left_out(self):
        for name, values in (("backup.timer", {"LoadState": "masked"}), ("backup.timer", {"LoadState": "not-found"}),
                             ("backup.service", {"LoadState": "masked"}), ("backup.service", {"DynamicUser": "yes", "ExecStartEx": [command("/x")]})):
            with self.subTest(unit=name, **values):
                self.host.answers["systemctl show app.service"] = self.host.unit(ExecStartEx=[command("/srv/app/run")])
                with patch.dict(self.host.answers, {f"systemctl show {name}": self.host.unit(
                        **{"Unit": "backup.service", **values})}):
                    self.assertNotIn("backup.timer", review.current_root_access()["root_jobs"])

    def test_a_draft_needs_an_approval_date_before_it_counts(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(0, review.main(["--draft"]))
        self.approved = json.loads(out.getvalue())
        self.assertEqual(1, self.review()[0])
        self.approved["approved_on"] = "2026-01-15"
        self.assertEqual(0, self.review()[0])
        del self.approved["root_jobs"]
        self.assertEqual(1, self.review()[0])


class CollectorTests(unittest.TestCase):
    def statuses(self, **changes):
        with SyntheticHost() as host:
            data = json.loads((host.dir / "root-access.json").read_text(encoding="utf-8"))
            host.write("root-access.json", json.dumps({**data, **changes}))
            status = host.statuses()
            return status["A.8.2"], status["A.8.18"]

    def test_a_sudo_difference_fails_both_checks_and_any_other_only_the_first(self):
        for part in review.PARTS:
            with self.subTest(part=part):
                expected = ("fail", "fail" if part == "sudo_rights" else "pass")
                self.assertEqual(expected, self.statuses(ok=False, differences={**NO_DIFFERENCES, part: 1}))

    def test_an_old_clean_review_is_stale_and_an_old_failed_one_fails(self):
        self.assertEqual(("pass", "pass"), self.statuses(generated_at=ago(26)))
        self.assertEqual(("stale", "stale"), self.statuses(generated_at=ago(26.1)))
        self.assertEqual(("fail", "fail"), self.statuses(
            generated_at=ago(26.1), ok=False, differences={**NO_DIFFERENCES, "sudo_rights": 1}))

    def test_damaged_stamps_fail(self):
        for change in ({"ok": False}, {"ok": "true"}, {"schema": 2}, {"schema": True}, {"generated_at": None}, {"generated_at": ago(-1)},
                       {"counts": None}, {"differences": {**NO_DIFFERENCES, "root_jobs": -1}},
                       {"differences": {**NO_DIFFERENCES, "root_jobs": 1}}):
            with self.subTest(change=change):
                self.assertEqual(("fail", "fail"), self.statuses(**change))
        for text in (None, "", "{", "[]"):
            with self.subTest(text=text), SyntheticHost() as host:
                (host.dir / "root-access.json").unlink()
                if text is not None:
                    host.write("root-access.json", text)
                self.assertEqual(["fail", "fail"], [host.statuses()[control] for control in ("A.8.2", "A.8.18")])
        with SyntheticHost() as host:
            (host.dir / "root-access.json").rename(host.dir / "real.json")
            (host.dir / "root-access.json").symlink_to(host.dir / "real.json")
            self.assertEqual(["fail", "fail"], [host.statuses()[control] for control in ("A.8.2", "A.8.18")])

    def test_the_collector_process_and_the_review_must_both_be_fine(self):
        for process, hours, expected in ((True, 1, "pass"), (True, 27, "stale"), (False, 1, "fail"), (False, 27, "fail")):
            with self.subTest(process=process, hours=hours), \
                    patch.object(collect, "collector_privileges", return_value=(process, "")):
                self.assertEqual(expected, self.statuses(generated_at=ago(hours))[0])

    def test_the_evidence_time_of_the_sudo_check_is_the_time_of_the_review(self):
        with SyntheticHost() as host:
            data = json.loads((host.dir / "root-access.json").read_text(encoding="utf-8"))
            host.write("root-access.json", json.dumps({**data, "generated_at": ago(7)}))
            self.assertEqual(collect.ts(ago(7)), collect.privileged_utilities()[2])

    def test_the_missing_setting_is_named(self):
        with SyntheticHost(), patch.object(collect, "ROOT_ACCESS_STAMP", ""):
            for check in (collect.privileged_access, collect.privileged_utilities):
                ok, detail, _ = check()
                self.assertFalse(ok)
                self.assertIn("ISMS_ROOT_ACCESS_STAMP", detail)


if __name__ == "__main__":
    unittest.main()
