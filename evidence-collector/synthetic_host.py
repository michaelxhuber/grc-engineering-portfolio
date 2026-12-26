"""A synthetic host on which every collector check passes. Used by the tests and the sample, with no real host data.

`SyntheticHost` answers every command, HTTPS request and file read of the collector with invented
values. `break_command` and `remove_file` then take away one source of evidence at a time.
"""
import datetime as dt
import functools
import io
import json
import os
import ssl
import subprocess
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import collect
import collector_version
import evidence_records
import old_tls

REPO = "example-org/example-config"
BLOCK = 2 ** 26  # invented block size: a disk has 1000 blocks
NOW = dt.datetime(2026, 1, 15, 12, 0, tzinfo=dt.timezone.utc)
VERSION = {"commit": "1" * 40, "changed_files": [], "sha256": "2" * 64}  # invented, or every edit would change the sample
FILES = ("ufw.conf", "ufw-default", "20auto-upgrades", "apt-stamp", "sync.prom", "backup.json", "restore.json", "sshd.json",
         "access.json", "root-access.json", "software.json", "status", "mounts", "meminfo", "os-release")


def ago(hours):
    return (NOW - dt.timedelta(hours=hours)).isoformat().replace("+00:00", "Z")


def disk(used, inodes=9, total=1000):
    """statvfs() of a disk with `total` blocks. The numbers are percentages; 5% is reserved for root."""
    taken = total * used // 100
    return SimpleNamespace(f_frsize=BLOCK, f_blocks=total, f_bfree=total - taken, f_bavail=total - taken - total // 20,
                           f_files=1000, f_ffree=1000 - 10 * inodes)


@functools.cache
def example_records():
    """{file: (content, mode)} of 40 daily records. Each new record reads all older ones, so hosts share one set."""
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / "records"
        for days in range(40, 0, -1):
            evidence_records.store(folder, b'{"example": %d}\n' % days, NOW - dt.timedelta(days=days))
        return {path.name: (path.read_bytes(), path.stat().st_mode & 0o777) for path in folder.iterdir()}


class SyntheticHost:
    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.commands = []  # (tool, subcommand) pairs in the order the checks used them
        self.broken = {}
        (self.dir / "apt.conf.d").mkdir()
        (self.dir / "units").mkdir()
        self.write("units/backup.service", "[Unit]\n")
        self.write("ufw.conf", "ENABLED=yes\n")
        self.write("ufw-default", 'DEFAULT_INPUT_POLICY="DROP"\n')
        self.write("apt.conf.d/20auto-upgrades", 'APT::Periodic::Unattended-Upgrade "1";\n')
        self.write("apt-stamp", "")
        os.utime(self.dir / "apt-stamp", ((NOW - dt.timedelta(hours=6)).timestamp(),) * 2)
        minute = NOW.timestamp() - 60
        self.write("sync.prom", "sync_client_up 1\nsync_client_restarts 0\n"
                   f"sync_client_last_synced_timestamp_seconds {minute}\n"
                   f"sync_client_metrics_last_run_timestamp_seconds {minute}\n")
        self.write("backup.json", json.dumps({"ok": True, "completed_at": ago(8), "backend": "restic"}))
        self.write("restore.json", json.dumps({
            "schema": 1, "ok": True, "generated_at": ago(24 * 30), "backup_time": ago(24 * 30 + 6), "files": 1840,
            "bytes": 52_428_800, "databases": 1, "restore_seconds": 41}))
        self.write("sshd.json", json.dumps({"schema": 1, "ok": True, "generated_at": ago(0.5), "settings": {
            "passwordauthentication": "no", "kbdinteractiveauthentication": "no",
            "pubkeyauthentication": "yes", "permitrootlogin": "no"}, "match_overrides": []}))
        parts = ("collaborators", "invitations", "deploy_keys", "bypass_actors")
        self.write("access.json", json.dumps({
            "schema": 1, "repository": REPO, "ok": True, "generated_at": ago(24 * 20),
            "counts": dict(zip(parts, (2, 0, 1, 0), strict=True)), "differences": dict.fromkeys(parts, 0)}))
        parts = tuple(collect.ROOT_ACCESS_PARTS)
        self.write("root-access.json", json.dumps({
            "schema": 1, "ok": True, "generated_at": ago(7), "counts": dict(zip(parts, (1, 1, 2, 9, 3), strict=True)),
            "differences": dict.fromkeys(parts, 0)}))
        parts = tuple(collect.SOFTWARE_PARTS)
        self.write("software.json", json.dumps({
            "schema": 1, "ok": True, "generated_at": ago(7), "counts": dict(zip(parts, (24, 5, 3, 4), strict=True)),
            "differences": dict.fromkeys(parts, 0)}))
        self.write("status", "Uid:\t1500\t1500\t1500\t1500\nGid:\t4294967000\t4294967000\t4294967000\t4294967000\nGroups:\t4294967000 \n"
                   "CapPrm:\t0000000000000000\nCapEff:\t0000000000000000\nNoNewPrivs:\t1\n")
        self.write("mounts", "20 1 254:1 / / rw,relatime shared:1 - ext4 /dev/vda1 rw\n21 20 0:5 / /proc rw - proc proc rw\n"
                   "22 20 254:17 / /srv rw shared:2 - ext4 /dev/vdb1 rw\n")
        self.write("meminfo", "MemTotal:        8000000 kB\nMemFree:          900000 kB\nMemAvailable:    5200000 kB\n")
        self.disks = {"/": disk(used=42), "/srv": disk(used=61, inodes=4)}
        self.usage({mount: [info.f_blocks - info.f_bfree - 30 + n for n in range(30)] for mount, info in self.disks.items()})
        (self.dir / "state/records").mkdir(mode=0o750)
        for name, (content, mode) in example_records().items():
            path = self.dir / "state/records" / name
            path.write_bytes(content)
            path.chmod(mode)
        self.write("os-release", 'NAME="Ubuntu"\nID=ubuntu\nVERSION_ID="24.04"\nVERSION="24.04 LTS"\n')
        self.packages = ("example-pkg\texample-src\t1.0.0-1\t1.0.0-1\tinstall ok installed\n"
                         "linux-image-6.8.0-1-generic\tlinux-signed\t6.8.0-1.1\t6.8.0-1.1\tinstall ok installed\n")
        self.catalogue = [f"CVE-2000-{number}" for number in range(10000, 11200)]  # invented
        self.catalogue_time = ago(24 * 3)
        self.osv = {"openssl": ["UBUNTU-CVE-2001-0001"], "example-src": ["UBUNTU-CVE-2001-0002"]}
        self.advisories = {}
        self.severities = {}
        self.write("state/history.log", "".join(
            f"{ago(24 * days)} " + " ".join(f"{control[0]}=pass" for control in collect.CONTROLS) + "\n" for days in range(20, 0, -1)))
        tls = MagicMock()
        tls.create_default_context.return_value.wrap_socket.return_value.__enter__.return_value \
            .getpeercert.return_value = {"notAfter": "Mar 16 12:00:00 2026 GMT"}
        tls.create_default_context.return_value.wrap_socket.return_value.__enter__.return_value.version.return_value = "TLSv1.3"
        tls.SSLError = ssl.SSLError
        tls.TLSVersion = ssl.TLSVersion
        self.tls, self.old_tls = tls, None
        self.patches = [
            patch.multiple(
                collect, DATA="invented", platform=SimpleNamespace(node=lambda: "example-host"), NOW=NOW, STATE=self.dir / "state", OUT=self.dir / "out", SAVE_STATE=True, run=self.run,
                GIT_DIR="", WORK_TREE="", CHANGE_REPO=REPO,
                ACCESS_REPO="", ACCESS_CHECKS={"tests"}, ACCESS_STAMP=str(self.dir / "access.json"),
                ROOT_ACCESS_STAMP=str(self.dir / "root-access.json"),
                SOFTWARE_STAMP=str(self.dir / "software.json"), CONFIG_REPO=REPO, TEST_REPO=REPO, TEST_WORKFLOW="ci.yml",
                CI_WORKFLOW="ci.yml", TEST_JOB="tests", MERGE_AUDIT_JOB="", DLP_REPOS=f"{REPO}:ci.yml:secret-scan",
                SYNC_METRICS=str(self.dir / "sync.prom"), SYNC_METRIC_PREFIX="sync_client_",
                SYNC_UNIT="sync-client.service", BACKUP_DIR="", BACKUP_UNIT="backup.service",
                BACKUP_TIMER="backup.timer", BACKUP_STAMP=str(self.dir / "backup.json"),
                RESTORE_STAMP=str(self.dir / "restore.json"), RESTORE_TARGET_MINUTES=30.0,
                SSHD_STAMP=str(self.dir / "sshd.json"), PUBLIC_PORTS={"22"}, UNIT_DIR=self.dir / "units",
                UFW_CONF=self.dir / "ufw.conf", UFW_DEFAULT=self.dir / "ufw-default",
                APT_CONF_DIR=self.dir / "apt.conf.d", APT_STAMP=self.dir / "apt-stamp",
                REBOOT_FLAG=self.dir / "reboot-required", PROC_STATUS=self.dir / "status",
                MOUNTS=self.dir / "mounts", MEMINFO=self.dir / "meminfo", statvfs=lambda mount: self.disks[str(mount)],
                OS_RELEASE=self.dir / "os-release", KERNEL="6.8.0-1-generic",
                NPM_GLOBAL=True, NPM_PREFIXES=(), VULN_IGNORE=(), SBOM=True, ssl=tls, socket=MagicMock()),
            patch.dict(collect.LIMITS, ISMS_RESTORE_TARGET_MINUTES=30.0),  # the register names the limit that applied
            patch.object(urllib.request, "urlopen", self.urlopen),
            patch.object(collector_version, "version", lambda: dict(VERSION)),
            patch.multiple(old_tls, can_test=lambda: True, accepted=lambda host, port: self.old_tls),
        ]
        for p in self.patches:
            p.start()
        return self

    def __exit__(self, *_):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def write(self, name, text):
        (self.dir / name).write_text(text, encoding="utf-8")

    def usage(self, blocks):
        """Store the used blocks of the last days, the newest value for yesterday."""
        (self.dir / "state").mkdir(mode=0o755, exist_ok=True)
        self.write("state/capacity-history.json", json.dumps({"used_bytes": {
            mount: {(NOW.date() - dt.timedelta(days=len(values) - n)).isoformat(): value * BLOCK
                    for n, value in enumerate(values)} for mount, values in blocks.items()}}))

    def remove_file(self, name):
        path = self.dir / ("apt.conf.d/" + name if name == "20auto-upgrades" else name)
        path.unlink()

    def break_command(self, command, fault):
        """`fault` is an exception to raise or a CompletedProcess to return."""
        self.broken[command] = fault

    def statuses(self):
        return {row["control"]: row["status"] for row in collect.collect()["controls"]}

    def fault(self, command):
        self.commands.append(command)
        return self.broken.get(command)

    def urlopen(self, request, timeout=None):
        catalogue = request.full_url == collect.KEV_URL
        fault = self.fault(("https", "kev" if catalogue else "osv"))
        if isinstance(fault, Exception):
            raise fault
        if fault:
            return io.BytesIO(fault.stdout.encode())
        if catalogue:
            return io.BytesIO(json.dumps({"count": len(self.catalogue), "dateReleased": self.catalogue_time,
                                          "vulnerabilities": [{"cveID": cve} for cve in self.catalogue]}).encode())
        if "/vulns/" in request.full_url:
            name = request.full_url.rsplit("/", 1)[-1]
            if name not in self.advisories and name not in self.severities:
                raise urllib.error.HTTPError(request.full_url, 404, "Not Found", None, None)
            record = {"id": name}
            if name in self.advisories:
                record["upstream"] = self.advisories[name]
            if name in self.severities:
                record["severity"] = self.severities[name]
            return io.BytesIO(json.dumps(record).encode())
        queries = json.loads(request.data)["queries"]
        answers = [{"vulns": [{"id": name} for name in ids]} if (ids := self.osv.get(query["package"]["name"])) else {} for query in queries]
        return io.BytesIO(json.dumps({"results": answers}).encode())

    def run(self, cmd, timeout=120, **_):
        name = " ".join(cmd[1:3]) if cmd[0] == "gh" and cmd[1] == "run" else cmd[1]
        if cmd[:2] == ["gh", "api"]:
            name = "api " + cmd[2].split("?")[0].rsplit("/", 1)[-1]
        fault = self.fault((cmd[0], name))
        if isinstance(fault, Exception):
            raise fault
        if fault:
            return fault
        if cmd[:2] == ["dpkg", "-S"] and cmd[2].endswith("/units/backup.service"):
            return subprocess.CompletedProcess(cmd, 1, "", "")  # added on this host, owned by no package
        out = self.answer(cmd)
        return subprocess.CompletedProcess(cmd, 0, out if isinstance(out, str) else json.dumps(out), "")

    def answer(self, cmd):
        tool = cmd[0]
        if tool == "gh":
            return self.github(cmd[1:])
        if tool == "systemctl":
            prop = cmd[-1]
            return prop + "=" + {"ActiveState": "active", "Result": "success", "LoadState": "loaded", "ExecMainStatus": "0",
                                 "ExecMainExitTimestamp": "Thu 2026-01-15 04:00:00 UTC"}[prop] + "\n"
        if cmd[:2] == ["dpkg", "--verify"]:
            return ""
        if cmd[0] == "dpkg-query" and "${source:Package}" in cmd[2]:
            return self.packages
        if cmd[:2] == ["dpkg", "-S"]:
            return "example: " + cmd[2] + "\n"
        return {
            "tailscale": {"Web": {"service.example.org:443": {}}},
            "ss": "LISTEN 0 128 0.0.0.0:22 0.0.0.0:*\nLISTEN 0 128 127.0.0.1:8080 0.0.0.0:*\n",
            "apt": "Listing...\n",
            "dpkg-query": "example-pkg\t1.0.0-1\tamd64\tinstall ok installed\n",
            "npm": {"dependencies": {"example-tool": {"version": "1.0.0"}}},
            "timedatectl": "NTP=yes\nNTPSynchronized=yes\n",
            "find": "/usr/bin/example\n",
        }[tool]

    def github(self, args):
        if args[:2] == ["run", "list"]:
            return [{"status": "completed", "conclusion": "success", "createdAt": ago(5), "databaseId": 1,
                     "displayTitle": "Example", "name": "Example CI", "headSha": "merge1", "workflowDatabaseId": 10}]
        if args[:2] == ["run", "view"]:
            return {"jobs": [{"name": n, "conclusion": "success"} for n in ("tests", "secret-scan")]}
        resource = args[1].split("?")[0]
        if resource.endswith("/rules/branches/main"):
            return [[{"type": "deletion", "ruleset_id": 1}, {"type": "non_fast_forward", "ruleset_id": 1},
                     {"type": "pull_request", "ruleset_id": 1, "parameters": {}},
                     {"type": "required_status_checks", "ruleset_id": 1,
                      "parameters": {"required_status_checks": [{"context": "tests"}]}}]]
        if resource.endswith("/commits"):
            return [[{"sha": "merge1", "parents": [], "commit": {"committer": {"date": ago(5)}}}]]
        if resource.endswith("/pulls"):
            return [[{"number": 1, "merged_at": ago(5), "merge_commit_sha": "merge1", "user": {"id": 1},
                      "head": {"sha": "head1"}, "base": {"ref": "main", "repo": {"full_name": REPO}}}]]
        if resource.endswith("/reviews"):
            return [[{"state": "APPROVED", "commit_id": "head1", "submitted_at": ago(6),
                      "user": {"id": 2, "type": "User", "login": "reviewer"}}]]
        if resource.endswith("/collaborators/reviewer/permission"):
            return {"permission": "write", "user": {"id": 2}}
        if resource.endswith("/git/ref/heads/main"):
            return {"object": {"sha": "merge1"}}
        if resource.endswith("/git/trees/merge1"):
            return {"tree": [{"path": "systemd/backup.service"}]}
        raise AssertionError(f"unexpected GitHub call {args}")
