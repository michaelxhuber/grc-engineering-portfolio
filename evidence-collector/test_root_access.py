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
NO_DIFFERENCES = dict.fromkeys(review.PARTS, 0)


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
            "systemctl show backup.service": self.unit(FragmentPath="/etc/systemd/system/backup.service"),
            "systemctl show app.timer": self.unit(LoadState="loaded", Unit="app.service"),
            "systemctl show app.service": self.unit(User="example-app"),
            "sudo example-admin": "Matching Defaults entries for example-admin on host:\n    env_reset, use_pty\n\n"
                                  "User example-admin may run the following commands on host:\n    (ALL : ALL) ALL\n",
            "sudo example-app": "User example-app is not allowed to run sudo on host.\n",
        }
        self.write("root/.ssh/authorized_keys", f"# comment\n{KEY} laptop\n")
        self.write("etc/crontab", "SHELL=/bin/sh\n17 * * * * root run-parts /etc/cron.hourly\n")
        self.write("etc/cron.d/app", "@daily example-app /srv/app/clean\n")
        self.write("etc/cron.daily/rotate", "#!/bin/sh\n")
        self.write("etc/cron.daily/.placeholder", "")
        self.write("etc/systemd/system/backup.service", "[Service]\n")

    @staticmethod
    def unit(**values):
        return {"LoadState": "loaded", "Unit": "", "User": "", "DynamicUser": "no", "FragmentPath": "",
                "DropInPaths": "", **values}

    def write(self, name, text, mode=0o644):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        path.chmod(mode)

    def run(self, cmd, **_):
        name = {"getent": " ".join(cmd), "sshd": "sshd", "sudo": f"sudo {cmd[-1]}"}.get(cmd[0], " ".join(cmd[:3]))
        if cmd[:2] == ["systemctl", "list-units"]:
            name = "systemctl list-units"
        answer = self.answers[name]
        if answer is None:
            return subprocess.CompletedProcess(cmd, 1, "", "failed")
        if isinstance(answer, dict):
            asked = [arg.removeprefix("--property=") for arg in cmd[3:]]
            answer = "".join(f"{key}={answer[key]}\n" for key in asked if key in answer)
        return subprocess.CompletedProcess(cmd, 0, answer, "")


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.host = ExampleHost()
        self.addCleanup(self.host.tmp.cleanup)
        for change in (patch.multiple(review, ROOT=self.host.root, ROOT_UID=os.getuid(),
                                      installed=lambda tool: tool not in self.host.missing),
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
            "root_jobs": {"/etc/crontab": "jobs as root: 1", "/etc/cron.daily/rotate": "runs as root",
                          "backup.timer": "starts backup.service as root"},
            "sudo_rights": {"example-admin: (ALL : ALL) ALL": "allowed"},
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
            "job in cron.d": ("root_jobs", file("etc/cron.d/app", "* * * * * root /srv/app/x\n")),
            "second job in a file": ("root_jobs", file("etc/crontab", "@daily root a\n@daily root b\n")),
            "own crontab of root": ("root_jobs", file("var/spool/cron/crontabs/root", "@reboot /srv/app/x\n")),
            "weekly script": ("root_jobs", file("etc/cron.weekly/new")),
            "script others can change": ("root_jobs", file("etc/cron.daily/rotate", "", 0o775)),
            "timer now runs as root": ("root_jobs", unit("app.service")),
            "timer starts another unit": ("root_jobs", unit("backup.timer", Unit="other.service")),
            "unit file others can change": ("root_jobs", file("etc/systemd/system/backup.service", "", 0o666)),
            "sudo rule": ("sudo_rights", lambda: self.host.answers.update({
                "sudo example-app": "User example-app may run the following commands on host:\n    (root) NOPASSWD: /bin/x\n"})),
            "sudo without a password": ("sudo_rights", answer("sudo example-admin", "env_reset,", "!authenticate,")),
        }
        self.host.answers["systemctl show other.service"] = self.host.unit()
        for label, (part, change) in cases.items():
            with self.subTest(label):
                before = dict(self.host.answers), {p: (p.read_text(), p.stat().st_mode)
                                                   for p in self.host.root.rglob("*") if p.is_file()}
                change()
                code, stamp, printed = self.review()
                self.assertEqual((1, False), (code, stamp["ok"]), printed)
                self.assertGreater(stamp["differences"][part], 0, printed)
                for private in ("example", "root:", "SHA256", "/etc", ".timer"):
                    self.assertNotIn(private, json.dumps(stamp))
                self.host.answers = before[0]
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
        cases = {name: None for name in self.host.answers}
        cases |= {"getent passwd": "", "sudo example-app": "", "systemctl list-units": "", "systemctl show app.service": {},
                  "sshd": ""}
        for name in self.host.answers:
            for value in {None: 0, cases[name] if not isinstance(cases[name], dict) else "": 0}:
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

    def test_units_that_cannot_start_a_root_job_are_left_out(self):
        for name, values in (("backup.timer", {"LoadState": "masked"}), ("backup.timer", {"LoadState": "not-found"}),
                             ("backup.service", {"LoadState": "masked"}), ("backup.service", {"DynamicUser": "yes"})):
            with self.subTest(unit=name, **values):
                self.host.answers["systemctl show app.service"] = self.host.unit()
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
        for change in ({"ok": False}, {"ok": "true"}, {"schema": 2}, {"generated_at": None}, {"generated_at": ago(-1)},
                       {"counts": None}, {"differences": {**NO_DIFFERENCES, "root_jobs": -1}},
                       {"differences": {**NO_DIFFERENCES, "root_jobs": 1}}):
            with self.subTest(change=change):
                self.assertEqual("fail", self.statuses(**change)[0])

    def test_the_missing_setting_is_named(self):
        with SyntheticHost(), patch.object(collect, "ROOT_ACCESS_STAMP", ""):
            for check in (collect.privileged_access, collect.privileged_utilities):
                ok, detail, _ = check()
                self.assertFalse(ok)
                self.assertIn("ISMS_ROOT_ACCESS_STAMP", detail)


if __name__ == "__main__":
    unittest.main()
