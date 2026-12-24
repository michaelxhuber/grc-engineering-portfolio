"""No check may pass when a tool, a file or a named job that it relies on is missing or broken."""
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import collect
from synthetic_host import FILES, SyntheticHost

FAULTS = {
    "missing": FileNotFoundError("tool"),
    "timeout": subprocess.TimeoutExpired("tool", 1),
    "crash without output": subprocess.CompletedProcess([], 1, "", ""),
    "crash with an error document": subprocess.CompletedProcess([], 1, '{"error": {"code": "E"}}', "error"),
    "success without output": subprocess.CompletedProcess([], 0, "", ""),
}
# Empty output with exit code 0 is a real answer here: nothing differs from the packages, the file has an owner.
EMPTY_IS_AN_ANSWER = {("dpkg", "--verify"), ("dpkg", "-S")}
# Exit code 1 means "owned by no package". A.8.9 then requires the unit in the repository, the stricter case.
CRASH_IS_AN_ANSWER = {("A.8.9", ("dpkg", "-S"))}
# A host without npm has no global npm packages to check.
MAY_BE_MISSING = {("npm", "ls")}

# A.5.36 reads only the results of the others. test_policy_compliance.py tests it.
SINGLE = [control for control in collect.CONTROLS if control[0] != "A.5.36"]


def used_by_each_control():
    """Map each control to the commands that it runs on the healthy host."""
    used = {}
    with SyntheticHost() as host:
        for control in SINGLE:
            host.commands.clear()
            with patch.object(collect, "CONTROLS", [control]):
                status = host.statuses()[control[0]]
            used[control[0]] = (status, set(host.commands))
    return used


class FailClosedTests(unittest.TestCase):
    def test_every_control_passes_on_the_healthy_host(self):
        self.assertEqual({c[0]: "pass" for c in SINGLE}, {cid: status for cid, (status, _) in used_by_each_control().items()})
        with SyntheticHost() as host:
            self.assertEqual({c[0]: "pass" for c in collect.CONTROLS}, host.statuses())

    def test_no_control_passes_when_a_command_it_uses_is_broken(self):
        for control in SINGLE:
            for command in sorted(used_by_each_control()[control[0]][1]):
                for label, fault in FAULTS.items():
                    if label == "success without output" and command in EMPTY_IS_AN_ANSWER:
                        continue
                    if label.startswith("crash") and (control[0], command) in CRASH_IS_AN_ANSWER:
                        continue
                    if label == "missing" and command in MAY_BE_MISSING:
                        continue
                    with self.subTest(control=control[0], command=command, fault=label), SyntheticHost() as host, \
                            patch.object(collect, "CONTROLS", [control]):
                        host.break_command(command, fault)
                        self.assertNotEqual("pass", host.statuses()[control[0]])

    def test_each_evidence_file_is_required(self):
        for name in FILES:
            with self.subTest(file=name), SyntheticHost() as host:
                host.remove_file(name)
                self.assertIn("fail", host.statuses().values())

    def test_a_host_without_npm_can_pass_and_says_so(self):
        with SyntheticHost() as host:
            host.break_command(("npm", "ls"), FileNotFoundError("npm"))
            ok, detail, _ = collect.vulnerabilities()
        self.assertTrue(ok, detail)
        self.assertIn("npm not installed", detail)

    def test_npm_problems_with_a_usable_package_list_do_not_fail(self):
        tree = json.dumps({"problems": ["extraneous"], "dependencies": {"example-tool": {"version": "1.0.0"}}})
        with SyntheticHost() as host:
            host.break_command(("npm", "ls"), subprocess.CompletedProcess([], 1, tree, ""))
            ok, detail, _ = collect.vulnerabilities()
        self.assertTrue(ok, detail)
        self.assertIn("1 packages", detail)

    def test_a_green_run_without_the_named_job_does_not_pass(self):
        for jobs in ([], [{"name": "lint", "conclusion": "success"}], [{"name": "tests", "conclusion": "skipped"},
                                                                       {"name": "secret-scan", "conclusion": "skipped"}]):
            with self.subTest(jobs=jobs), SyntheticHost() as host:
                host.break_command(("gh", "run view"), subprocess.CompletedProcess([], 0, json.dumps({"jobs": jobs}), ""))
                status = host.statuses()
                self.assertEqual("fail", status["A.8.29"])
                self.assertEqual("fail", status["A.8.12"])

    def test_a_repository_is_no_backup_evidence(self):
        with SyntheticHost(), patch.multiple(collect, BACKUP_UNIT="", BACKUP_STAMP="", GIT_DIR="/srv/example.git"):
            ok, detail, when = collect.backup()
        self.assertFalse(ok)
        self.assertIsNone(when)
        self.assertIn("not configured", detail)

    def test_age_archives_must_be_age_files(self):
        with SyntheticHost(), tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "example.tar.age"
            with patch.multiple(collect, BACKUP_DIR=tmp, BACKUP_GLOB="*.age", BACKUP_MIN_BYTES=10,
                                BACKUP_UNIT="", BACKUP_MAX_HOURS=1e9):
                for content, expected in ((b"plain text, not encrypted", False),
                                          (b"age-encryption.org/v1\n-> X25519 example", True),
                                          (b"-----BEGIN AGE ENCRYPTED FILE-----\nexample", True)):
                    with self.subTest(content=content[:12]):
                        archive.write_bytes(content)
                        os.utime(archive, (collect.NOW.timestamp(),) * 2)
                        ok, detail, _ = collect.backup()
                        self.assertEqual(expected, ok, detail)

    def test_a_unit_that_does_not_exist_is_no_evidence(self):
        # systemd reports Result=success for a unit name it does not know.
        def unknown_unit(cmd, **_):
            values = {"Result": "success", "LoadState": "not-found"}
            return subprocess.CompletedProcess(cmd, 0, f"{cmd[-1]}={values[cmd[-1]]}\n", "")
        with SyntheticHost(), tempfile.TemporaryDirectory() as tmp:
            log, archive = Path(tmp) / "log", Path(tmp) / "example.age"
            log.write_text(f"[{collect.dt.datetime.now():%Y-%m-%d %H:%M:%S}] ok\n")
            archive.write_bytes(b"age-encryption.org/v1\n")
            with patch.multiple(collect, run=unknown_unit, SYNC_METRICS="", BRIDGE_LOG=log, BACKUP_DIR=tmp,
                                BACKUP_GLOB="*.age", BACKUP_MIN_BYTES=1, BACKUP_MAX_HOURS=1e9,
                                NOW=collect.dt.datetime.now(collect.dt.timezone.utc)):
                self.assertFalse(collect.monitoring()[0])
                self.assertFalse(collect.backup()[0])

    def test_a_log_file_alone_does_not_prove_that_journald_runs(self):
        with SyntheticHost() as host, tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "log"
            log.write_text("x")
            with patch.multiple(collect, SYNC_METRICS="", BRIDGE_LOG=log):
                self.assertTrue(collect.logging_control()[0])
                host.break_command(("systemctl", "show"),
                                   subprocess.CompletedProcess([], 0, "ActiveState=inactive\n", ""))
                self.assertFalse(collect.logging_control()[0])

    def test_settings_from_an_include_inside_a_match_block_are_not_global(self):
        off = "PasswordAuthentication no\nKbdInteractiveAuthentication no\n"
        with tempfile.TemporaryDirectory() as tmp:
            main, extra = Path(tmp) / "sshd_config", Path(tmp) / "extra.conf"
            extra.write_text(off)
            for text, expected in ((f"Match User example\nInclude {extra}\n", False),
                                   (f"match user example\n\tinclude {extra}\n", False),
                                   (f"Include {extra}\nMatch User example\n", True)):
                with self.subTest(config=text), patch.multiple(collect, SSHD_STAMP="", SSHD_CONFIG=main):
                    main.write_text(text)
                    ok, detail, _ = collect.secure_authentication()
                    self.assertEqual(expected, ok, detail)


class PrivilegeTests(unittest.TestCase):
    """A.8.2 judges the process itself: sudo always refuses under no-new-privileges, so probing it proves nothing."""

    def check(self, uid=1500, groups="", caps="0000000000000000", permitted="", nnp=1, names=None):
        names = names or {}

        def group(gid):
            if gid not in names:
                raise KeyError(gid)
            return type("Group", (), {"gr_name": names[gid]})
        with SyntheticHost() as host, patch.object(collect.grp, "getgrgid", group):
            host.write("status", f"Uid:\t{uid}\t{uid}\t{uid}\t{uid}\nGid:\t1500\t1500\t1500\t1500\nGroups:\t{groups}\n"
                       f"CapPrm:\t{permitted or caps}\nCapEff:\t{caps}\nNoNewPrivs:\t{nnp}\n")
            return collect.privileged_access()

    def test_ordinary_user_passes(self):
        self.assertTrue(self.check(groups="1500 1600", names={1500: "example", 1600: "users"})[0])

    def test_each_source_of_privilege_fails(self):
        for label, case in {
            "no-new-privileges off": {"nnp": 0},
            "root": {"uid": 0},
            "capabilities": {"caps": "0000000000000400"},
            "permitted capabilities": {"permitted": "0000000000000400"},
            "admin group": {"groups": "27", "names": {27: "sudo"}},
            "container group": {"groups": "1500 999", "names": {999: "docker"}},
            "primary group": {"names": {1500: "wheel"}},
        }.items():
            with self.subTest(case=label):
                self.assertFalse(self.check(**case)[0])

    def test_incomplete_process_status_is_an_error(self):
        with SyntheticHost() as host:
            host.write("status", "NoNewPrivs:\t1\n")
            self.assertEqual("fail", host.statuses()["A.8.2"])


if __name__ == "__main__":
    unittest.main()
