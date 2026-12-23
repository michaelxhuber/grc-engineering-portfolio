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
import hashlib
import os
import re
import shutil
import stat
import sys
from pathlib import Path

import access_review
import collect

PARTS = tuple(collect.ROOT_ACCESS_PARTS)
ROOT = Path("/")  # tests read an invented file tree instead
ROOT_UID = 0      # owner of files that only root may change
# Fixed, because the script runs as root: a caller's PATH could lead to somebody else's program.
TOOLS = "/usr/sbin:/usr/bin:/sbin:/bin"
# An entry in authorized_keys is "[options] type key [comment]". Options can hold quoted text that looks like a key.
OPTIONS = r'(?:\\"|"(?:\\"|[^"\\]|\\(?!"))*"|[^\s"\\]|\\(?!"))+'
KEY = re.compile(rf"(?:({OPTIONS})\s+)??((?:ssh-|ecdsa-|sk-)[\w.@-]+\s+AAAA[A-Za-z0-9+/]+={{0,3}})(?:\s|$)")
KEY_SOURCES = ("authorizedkeysfile", "authorizedkeyscommand", "trustedusercakeys")
CRON_FOLDERS = ("cron.hourly", "cron.daily", "cron.weekly", "cron.monthly", "cron.yearly")
COMMANDS = ("ExecConditionEx", "ExecStartPreEx", "ExecStartEx", "ExecStartPostEx", "ExecStopEx", "ExecStopPostEx")


def output(*cmd):
    """What a command prints. A failed command raises, so it can't look like "nobody"."""
    result = collect.run(list(cmd), env={"LC_ALL": "C", "PATH": TOOLS})
    if result.returncode:
        raise ValueError(f"{cmd[0]} failed with exit code {result.returncode}")
    return result.stdout


def installed(tool, settings):
    """Whether a tool exists. If only its settings do, the script looks in the wrong place and must not go on."""
    found = shutil.which(tool, path=TOOLS) is not None
    if not found and (ROOT / settings).exists():
        raise ValueError(f"{tool} has settings, but isn't in {TOOLS}")
    return found


def fingerprint(lines):
    return "SHA256:" + hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]


def accounts():
    """Every local account: {name: (user ID, group ID, home folder)}."""
    found = {}
    for line in output("getent", "passwd").splitlines():
        name, _, uid, gid, _, home, _ = line.split(":")
        if name in found:
            raise ValueError("an account name exists twice")
        found[name] = (int(uid), int(gid), home)
    if not any(uid == 0 for uid, _, _ in found.values()):
        raise ValueError("the account list has no root account")
    return found


def admin_groups(users):
    """{account: its administrator groups}, including the main group. Accounts with user ID 0 are listed elsewhere."""
    member_of, numbers = {}, set()
    for line in output("getent", "group").splitlines():
        group, _, gid, members = line.split(":")
        numbers.add(int(gid))
        if group in collect.ADMIN_GROUPS or int(gid) == 0:
            names = {name for name in members.split(",") if name}
            names |= {name for name, (_, main_group, _) in users.items() if main_group == int(gid)}
            for name in names:
                member_of.setdefault(name, set()).add(group)
    if 0 not in numbers:
        raise ValueError("the group list has no root group")
    return {name: ", ".join(sorted(groups)) for name, groups in member_of.items()
            if name not in users or users[name][0] != 0}


def changeable(path, top=None):
    """Whether somebody other than root can change this file, or replace it through one of its folders."""
    top = top or ROOT
    for place in {path, path.resolve()}:
        for part in (place, *place.parents):
            try:
                info = part.lstat()
            except FileNotFoundError:  # then its folder decides who can create it
                continue
            shared = info.st_mode & 0o022 and not stat.S_ISLNK(info.st_mode)
            if stat.S_ISDIR(info.st_mode) and info.st_mode & stat.S_ISVTX and part != path:
                shared = False  # in a sticky folder, only the owner of a file can replace it
            if info.st_uid not in (0, ROOT_UID) or shared:
                return True
            if part == top:
                break
    return False


def note(right, *paths):
    """The right, with a warning if somebody other than root can change one of these files."""
    return f"{right}, others can change it" if any(map(changeable, paths)) else right


def files(folder):
    """The files in a folder. cron ignores hidden ones. A folder that doesn't exist has none."""
    try:
        return sorted(path for path in (ROOT / folder).iterdir() if path.is_file() and not path.name.startswith("."))
    except FileNotFoundError:
        return []


def inside(path):
    """An absolute path of the host, in the file tree that is read."""
    return ROOT / path.lstrip("/")


def conditional_key_sources(pattern="etc/ssh/sshd_config", block=None, depth=0):
    """Key settings in Match blocks. sshd -T shows them only for a connection that fits the condition."""
    if depth > 16:
        raise ValueError("the sshd settings include each other")
    found = {}
    for path in sorted(ROOT.glob(pattern)):
        condition = block
        for line in path.read_text(encoding="utf-8").splitlines():
            name, _, value = re.sub(r"[\s=]+", " ", line.strip(), count=1).partition(" ")
            if name.lower() == "match":
                condition = value.strip()
            elif name.lower() == "include":
                for other in value.replace('"', "").split():
                    found |= conditional_key_sources(str(Path("/etc/ssh") / other).lstrip("/"), condition, depth + 1)
            elif condition and condition.lower() != "all" and name.lower() in KEY_SOURCES and value.strip() != "none":
                found[f"Match {condition}: {name.lower()} {value.strip()}"] = "accepted, keys not compared"
    return found


def ssh_keys(root_accounts):
    """Keys that may log in as root, with their restrictions. Certificates and key commands count as well."""
    server = installed("sshd", "etc/ssh/sshd_config")
    found = conditional_key_sources() if server else {}
    for name, home in root_accounts.items():
        patterns = [".ssh/authorized_keys", ".ssh/authorized_keys2"]
        if server:
            settings = dict(line.split(" ", 1) for line in
                            output("sshd", "-T", "-C", f"user={name},host=localhost,addr=127.0.0.1").splitlines()
                            if " " in line)
            patterns = settings["authorizedkeysfile"].split()
            for key in KEY_SOURCES[1:]:
                if settings.get(key, "none") != "none":
                    found[f"{name}: {key} {settings[key]}"] = note("accepted", inside(settings[key].split()[0]))
        for pattern in patterns:
            if pattern == "none":
                continue
            values = {"%h": home, "%u": name, "%U": "0", "%%": "%"}
            path = inside(str(Path(home) / re.sub("%[huU%]", lambda match, values=values: values[match[0]], pattern)))
            if changeable(path):  # also without a key in it: somebody else could add one
                found[f"{name}: /{path.relative_to(ROOT)}"] = "others can change it"
            if not path.exists():
                continue
            if not path.is_file():
                raise ValueError("a key file of root is no regular file")
            for line in filter(None, map(str.strip, path.read_text(encoding="utf-8").splitlines())):
                if line.startswith("#"):
                    continue
                key = KEY.match(line)
                if not key:
                    raise ValueError("a key file of root has a line that is no key")
                who = f"{name}: {access_review.key_fingerprint(key[2])}"
                right = key[1] or "no restriction"
                if found.setdefault(who, right) != right:
                    raise ValueError("a key of root is listed twice with different restrictions")
    return found


def cron_lines(path):
    """The lines of a crontab that count: (jobs, settings such as PATH)."""
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()]
    lines = [line for line in lines if line and not line.startswith("#")]
    settings = [line for line in lines if re.match(r"""["']?\w+["']?\s*=""", line)]
    return [line for line in lines if line not in settings], settings


def cron_jobs(root_accounts):
    """Cron files with jobs that run as root, how many each one has, and a fingerprint of these lines."""
    found = {}

    def add(path, right):
        found[f"/{path.relative_to(ROOT)}"] = note(right, path)

    def add_jobs(path, jobs, settings):
        if jobs:
            add(path, f"jobs as root: {len(jobs)}, {fingerprint([*settings, *jobs])}")

    for path in [p for p in files("etc") if p.name == "crontab"] + files("etc/cron.d"):
        lines, settings = cron_lines(path)
        jobs = []
        for line in lines:
            fields = line.lstrip("-").split()  # some cron versions accept "-" for a job that isn't logged
            position = 1 if fields[0].startswith("@") else 5  # "@daily root command" or five time fields first
            if len(fields) < position + 2:
                raise ValueError(f"/{path.relative_to(ROOT)} has a line that is no job")
            if fields[position].split(":")[0] in {*root_accounts, "0"}:  # some accept user:group
                jobs.append(line)
        add_jobs(path, jobs, settings)
    for folder in ("var/spool/cron/crontabs", "var/spool/cron"):
        for path in files(folder):
            if path.name in root_accounts:
                add_jobs(path, *cron_lines(path))
    for path in [p for p in files("etc") if p.name == "anacrontab"]:
        add_jobs(path, *cron_lines(path))
    for folder in CRON_FOLDERS:
        for path in files(f"etc/{folder}"):
            add(path, "runs as root")
    return found


def show(unit, *names, commands=()):
    """Properties of a systemd unit. A property for commands has one line for each of them, or none at all."""
    text = output("systemctl", "show", unit, *(f"--property={name}" for name in (*names, *commands)))
    # An argument can hold a line break, so a value goes on until the next property.
    _, *parts = re.split(rf"^({'|'.join((*names, *commands))})=", text, flags=re.MULTILINE)
    pairs = list(zip(parts[::2], (value.rstrip("\n") for value in parts[1::2]), strict=True))
    values = dict(pair for pair in pairs if pair[0] in names)
    if set(values) != set(names):
        raise ValueError(f"systemctl doesn't show {unit}")
    return values, [(name, value) for name, value in pairs if name in commands and value]


def timers(root_accounts):
    """Loaded systemd timers whose service runs as root, or has root rights in another way."""
    found = {}

    def unit_files(*units):
        return [inside(path) for unit in units
                for path in [unit["FragmentPath"], *re.split(r"\s+(?=/)", unit["DropInPaths"])] if path]

    for line in output("systemctl", "list-units", "--type=timer", "--all", "--plain", "--no-legend",
                       "--no-pager").splitlines():
        timer = line.lstrip("●*× ").split()[0]
        if not timer.endswith(".timer"):
            raise ValueError("unknown timer list from systemctl")
        settings, _ = show(timer, "LoadState", "Unit", "FragmentPath", "DropInPaths")
        if settings["LoadState"] in ("not-found", "masked"):  # it can't start anything
            continue
        if not settings["Unit"].endswith(".service"):  # a target, for example, has no user of its own
            found[timer] = note(f"starts {settings['Unit']}", *unit_files(settings))
            continue
        service, commands = show(settings["Unit"], "LoadState", "User", "DynamicUser", "Group", "SupplementaryGroups",
                                 "AmbientCapabilities", "FragmentPath", "DropInPaths", commands=COMMANDS)
        if service["LoadState"] == "masked":
            continue
        lines, flags = [], set()
        for name, value in commands:
            # "{ path=... ; argv[]=... ; flags=... ; start_time=..." The rest changes with every run.
            command = re.fullmatch(r"(\{ path=.* ; flags=(.*?)) ; start_time=.*", value, flags=re.DOTALL)
            if not command:
                raise ValueError(f"systemctl doesn't show the commands of {settings['Unit']}")
            lines.append(f"{name} {command[1]}")
            flags.update(command[2].split())
        if service["LoadState"] == "loaded" and not lines:
            raise ValueError(f"systemctl doesn't show the commands of {settings['Unit']}")
        user = service["User"]
        groups = {service["Group"], *service["SupplementaryGroups"].split()}
        if service["DynamicUser"] != "yes" and (user in ("", "0") or user in root_accounts):
            right = f"starts {settings['Unit']} as root"
        elif flags & {"privileged", "no-setuid", "ambient"} or service["AmbientCapabilities"] \
                or groups & {*collect.ADMIN_GROUPS, "0"}:
            right = f"starts {settings['Unit']} with root rights"  # "+" before a command, capabilities or a group
        else:
            continue
        found[timer] = note(f"{right}, {fingerprint(lines)}", *unit_files(settings, service))
    if not found:
        raise ValueError("no timer runs as root, which is not plausible on a systemd host")
    return found


def sudo_settings(path, depth=0):
    """The Defaults lines of the sudoers files. sudo-rs applies them, but doesn't show them with "sudo -l"."""
    if depth > 16:
        raise ValueError("the sudoers files include each other")
    found = []
    for line in path.read_text(encoding="utf-8").replace("\\\n", " ").splitlines():
        line = line.strip()
        if re.match(r"Defaults(?:[\s:@!>]|$)", line):
            found.append(" ".join(line.split()))
        include = re.match(r"[@#](include|includedir)\s+(.+)", line)
        if include:
            target = include[2].strip().strip('"')
            if "%" in target or "\\" in target:
                raise ValueError("a sudoers file includes a path that the script can't resolve")
            target = inside(str(Path("/etc") / target))
            others = [target] if include[1] == "include" else [
                other for other in files(target.relative_to(ROOT)) if "." not in other.name and other.name[-1] != "~"]
            for other in others:
                found += sudo_settings(other, depth + 1)
    return found


def sudo_rights(users):
    """What sudo itself allows each account. Reading the sudoers files by hand could miss a rule."""
    if not installed("sudo", "etc/sudoers"):
        return {}
    found = {}
    own_file = inside("/etc/sudoers-rs")  # sudo-rs prefers it
    from_files = "; ".join(sudo_settings(own_file if own_file.exists() else inside("/etc/sudoers")))
    for name, (uid, _, _) in users.items():
        if uid == 0:
            continue
        text = output("sudo", "-n", "-l", "-U", name)
        settings, allowed, rules = text.partition(f"User {name} may run the following commands on ")
        rules = [line.strip() for line in rules.splitlines()[1:] if line.strip()]
        if not allowed and f"User {name} is not allowed to run sudo on " in text:
            continue
        if not rules or not all(rule.startswith("(") for rule in rules):  # "(user) command"
            raise ValueError("unknown answer from sudo")
        # The settings count as well: "!authenticate" or "!env_reset" can turn a harmless rule into full root rights.
        settings = "; ".join(line.strip() for line in settings.splitlines() if line.startswith((" ", "\t"))) or from_files
        for rule in rules:
            found[f"{name}: {rule}"] = f"allowed with {settings}" if settings else "allowed"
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


def read_list(approved, stamp, parts=PARTS):
    """The approved list. Its own file and the stamp are worth nothing if somebody else can change them."""
    if any(changeable(Path(path).absolute(), Path("/")) for path in (approved, Path(stamp).absolute().parent)):
        raise ValueError("others can change the approved list or the folder of the stamp")
    return access_review.read_list(approved, collect.NOW.date(), parts)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    access_review.add_arguments(parser)
    args = parser.parse_args(argv)
    return access_review.run_review(parser, args, {}, lambda path: read_list(path, args.stamp), current_root_access)


if __name__ == "__main__":
    sys.exit(main())
