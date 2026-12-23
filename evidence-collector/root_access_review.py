#!/usr/bin/env python3
"""Compare the main ways to become root on this host with an approved list (part of A.8.2 and A.8.18).

  sudo python3 root_access_review.py --draft > approved-root-access.json
  sudo python3 root_access_review.py --approved approved-root-access.json --stamp root-access.json

It reads accounts with user ID 0, members of administrator groups, SSH keys of root, cron jobs and timers that
run as root, and the sudo rights of every local account. Only root can read all of them. The collector must not
run as root, so a root timer runs this script and gives the collector only the stamp. The stamp holds counts
and no names.

--draft prints the current state as a list. Check every entry, remove what isn't justified, and set approved_on
to the date of your approval. The exit code is 0 only if the review found no difference.
"""
import argparse
import os
import re
import shutil
import sys
from pathlib import Path

import access_review
import collect

PARTS = tuple(collect.ROOT_ACCESS_PARTS)
ROOT = Path("/")  # tests read an invented file tree instead
ROOT_UID = 0      # owner of files that only root may change
SBIN = "/usr/local/sbin:/usr/sbin:/sbin"
KEY = re.compile(r"(?:^|\s)((?:ssh-|ecdsa-|sk-)[\w.@-]+\s+AAAA[A-Za-z0-9+/]+={0,3})(?:\s|$)")
CRON_FOLDERS = ("cron.hourly", "cron.daily", "cron.weekly", "cron.monthly", "cron.yearly")


def output(*cmd):
    """What a command prints. A failed command raises, so it can't look like "nobody"."""
    result = collect.run(list(cmd), env={**os.environ, "LC_ALL": "C", "PATH": f"{os.environ.get('PATH', '')}:{SBIN}"})
    if result.returncode:
        raise ValueError(f"{cmd[0]} failed with exit code {result.returncode}")
    return result.stdout


def installed(tool):
    return shutil.which(tool, path=f"{os.environ.get('PATH', '')}:{SBIN}") is not None


def accounts():
    """Every local account: {name: (user ID, group ID, home folder)}."""
    found = {}
    for line in output("getent", "passwd").splitlines():
        name, _, uid, gid, _, home, _ = line.split(":")
        found[name] = (int(uid), int(gid), home)
    if not any(uid == 0 for uid, _, _ in found.values()):
        raise ValueError("the account list has no root account")
    return found


def admin_groups(users):
    """{account: its administrator groups}, including the main group. Accounts with user ID 0 are listed elsewhere."""
    member_of = {}
    for line in output("getent", "group").splitlines():
        group, _, gid, members = line.split(":")
        if group in collect.ADMIN_GROUPS or int(gid) == 0:
            names = {name for name in members.split(",") if name}
            names |= {name for name, (_, main_group, _) in users.items() if main_group == int(gid)}
            for name in names:
                member_of.setdefault(name, set()).add(group)
    return {name: ", ".join(sorted(groups)) for name, groups in member_of.items()
            if name not in users or users[name][0] != 0}


def note(right, *paths):
    """The right, with a warning if somebody other than root can change one of these files."""
    for path in paths:
        info = path.stat()
        if info.st_uid != ROOT_UID or info.st_mode & 0o022:
            return f"{right}, others can change it"
    return right


def files(folder):
    """The files in a folder. cron ignores hidden ones. A folder that doesn't exist has none."""
    try:
        return sorted(path for path in (ROOT / folder).iterdir() if path.is_file() and not path.name.startswith("."))
    except FileNotFoundError:
        return []


def ssh_keys(root_accounts):
    """Keys that may log in as root, with their restrictions. Certificates and key commands count as well."""
    found = {}
    for name, home in root_accounts.items():
        patterns = [".ssh/authorized_keys", ".ssh/authorized_keys2"]
        if installed("sshd"):
            settings = dict(line.split(" ", 1) for line in
                            output("sshd", "-T", "-C", f"user={name},host=localhost,addr=127.0.0.1").splitlines()
                            if " " in line)
            patterns = settings["authorizedkeysfile"].split()
            for key in ("authorizedkeyscommand", "trustedusercakeys"):
                if settings.get(key, "none") != "none":
                    found[f"{name}: {key} {settings[key]}"] = "accepted"
        for pattern in patterns:
            if pattern == "none":
                continue
            values = {"%h": home, "%u": name, "%U": "0", "%%": "%"}
            path = Path(home) / re.sub("%[huU%]", lambda match, values=values: values[match[0]], pattern)
            path = ROOT / path.relative_to("/")
            try:
                lines = path.read_text(encoding="utf-8").splitlines()
            except FileNotFoundError:
                continue
            for line in filter(None, map(str.strip, lines)):
                if line.startswith("#"):
                    continue
                key = KEY.search(line)
                if not key:
                    raise ValueError("a key file of root has a line that is no key")
                who = f"{name}: {access_review.key_fingerprint(key[1])}"
                right = note(line[:key.start()].strip() or "no restriction", path)
                if found.setdefault(who, right) != right:
                    raise ValueError("a key of root is listed twice with different restrictions")
    return found


def cron_lines(path):
    """The job lines of a crontab, without comments and settings."""
    lines = map(str.strip, path.read_text(encoding="utf-8").splitlines())
    return [line for line in lines if line and not line.startswith("#") and not re.match(r"\w+\s*=", line)]


def cron_jobs(root_accounts):
    """Cron files with jobs that run as root, and how many jobs each one has."""
    found = {}

    def add(path, right):
        found[f"/{path.relative_to(ROOT)}"] = note(right, path)

    for path in [p for p in files("etc") if p.name == "crontab"] + files("etc/cron.d"):
        jobs = 0
        for line in cron_lines(path):
            fields = line.split()
            position = 1 if line.startswith("@") else 5  # "@daily root command" or five time fields first
            if len(fields) < position + 2:
                raise ValueError(f"/{path.relative_to(ROOT)} has a line that is no job")
            jobs += fields[position] in root_accounts
        if jobs:
            add(path, f"jobs as root: {jobs}")
    for folder in ("var/spool/cron/crontabs", "var/spool/cron"):
        for path in files(folder):
            if path.name in root_accounts and cron_lines(path):
                add(path, f"jobs as root: {len(cron_lines(path))}")
    for path in [p for p in files("etc") if p.name == "anacrontab"]:
        add(path, f"jobs as root: {len(cron_lines(path))}")
    for folder in CRON_FOLDERS:
        for path in files(f"etc/{folder}"):
            add(path, "runs as root")
    return found


def timers(root_accounts):
    """Loaded systemd timers whose service runs as root."""
    found = {}

    def show(unit, *names):
        lines = output("systemctl", "show", unit, *(f"--property={name}" for name in names)).splitlines()
        values = dict(line.split("=", 1) for line in lines)
        if set(values) != set(names):
            raise ValueError(f"systemctl doesn't show {unit}")
        return values

    for line in output("systemctl", "list-units", "--type=timer", "--all", "--plain", "--no-legend",
                       "--no-pager").splitlines():
        timer = line.lstrip("●*× ").split()[0]
        if not timer.endswith(".timer"):
            raise ValueError("unknown timer list from systemctl")
        settings = show(timer, "LoadState", "Unit", "FragmentPath", "DropInPaths")
        if settings["LoadState"] in ("not-found", "masked"):  # it can't start anything
            continue
        if not settings["Unit"].endswith(".service"):  # a target, for example, has no user of its own
            found[timer] = f"starts {settings['Unit']}"
            continue
        service = show(settings["Unit"], "LoadState", "User", "DynamicUser", "FragmentPath", "DropInPaths")
        user = service["User"]
        if service["LoadState"] == "masked" or service["DynamicUser"] == "yes" or (user and user != "0" and user not in root_accounts):
            continue
        paths = [ROOT / path.lstrip("/") for unit in (settings, service)
                 for path in [unit["FragmentPath"], *unit["DropInPaths"].split()] if path]
        found[timer] = note(f"starts {settings['Unit']} as root", *paths)
    if not found:
        raise ValueError("no timer runs as root, which is not plausible on a systemd host")
    return found


def sudo_rights(users):
    """What sudo itself allows each account. Reading the sudoers files by hand could miss a rule."""
    if not installed("sudo"):
        return {}
    found = {}
    for name, (uid, _, _) in users.items():
        if uid == 0:
            continue
        text = output("sudo", "-n", "-l", "-U", name)
        settings, allowed, rules = text.partition(f"User {name} may run the following commands on ")
        rules = [line.strip() for line in rules.splitlines()[1:] if line.strip()]
        if not allowed and f"User {name} is not allowed to run sudo on " in text:
            continue
        if not rules:
            raise ValueError("unknown answer from sudo")
        no_password = re.search(r"(?:^|[\s,])!authenticate(?:$|[\s,])", settings)
        for rule in rules:
            found[f"{name}: {rule}"] = "allowed, never asks for a password" if no_password else "allowed"
    return found


def current_root_access():
    """The ways to become root now, one {who: right} mapping for each part."""
    if os.geteuid() != 0:
        raise ValueError("only root can read all of this, so start the script as root")
    users = accounts()
    root_accounts = {name: home for name, (uid, _, home) in users.items() if uid == 0}
    return {"root_accounts": dict.fromkeys(root_accounts, "user ID 0"),
            "admin_group_members": admin_groups(users),
            "root_ssh_keys": ssh_keys(root_accounts),
            "root_jobs": {**cron_jobs(root_accounts), **timers(root_accounts)},
            "sudo_rights": sudo_rights(users)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    access_review.add_arguments(parser)
    return access_review.run_review(
        parser, parser.parse_args(argv), {},
        lambda path: access_review.read_list(path, collect.NOW.date(), PARTS), current_root_access)


if __name__ == "__main__":
    sys.exit(main())
