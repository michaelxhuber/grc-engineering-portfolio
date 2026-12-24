#!/usr/bin/env python3
"""Run the reviews that need root against the real tools of a machine, instead of prepared examples.

  sudo env RUNNER_ENVIRONMENT="$RUNNER_ENVIRONMENT" python3 tools/try_reviews.py

The unit tests use prepared answers of apt, sudo, sshd and systemctl. A new version of such a tool can answer
differently, and only a run on a real system shows that. For each review this script

1. creates the draft list, approves it unread and expects a review without a difference,
2. makes at least one change in every part, such as a new root account or an unsigned package source,
3. expects the review to fail and to name exactly these changes.

The changes open the machine to others, and the script doesn't undo them. It runs only on a runner that GitHub hosts:
GitHub deletes that machine after the job, also when the script fails or is killed halfway. A self-hosted runner, a
server or your own computer would stay open, so there the script stops before the first change.
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

COLLECTOR = Path(__file__).resolve().parents[1] / "evidence-collector"


def run(*cmd):
    return subprocess.run(cmd, check=True, stdout=subprocess.PIPE, text=True, timeout=300).stdout


def write(path, text):
    path = Path(path)
    if path.exists():
        raise ValueError(f"{path} exists already, so it would be no change")
    path.parent.mkdir(mode=0o755, parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    path.chmod(0o644)


def change_root_access(folder):
    """Add a way to become root to every part. Returns how the review has to name each of them."""
    run("useradd", "--non-unique", "--uid", "0", "--no-create-home", "try-root")
    run("useradd", "--no-create-home", "--groups", "sudo", "try-admin")
    run("useradd", "--no-create-home", "try-user")
    write("/etc/sudoers.d/try-rule", "try-user ALL=(root) NOPASSWD: /usr/bin/true\n")
    run("ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", "try", "-f", str(folder / "key"))
    key = (folder / "key.pub").read_text(encoding="utf-8")
    fingerprint = run("ssh-keygen", "-l", "-f", str(folder / "key.pub")).split()[1]
    keys = Path("/root/.ssh/authorized_keys")
    keys.parent.mkdir(mode=0o700, exist_ok=True)
    with keys.open("a", encoding="utf-8") as file:
        file.write(f"\n{key}")
    write("/etc/cron.d/try-job", "17 3 * * * root /usr/bin/true\n")
    write("/etc/systemd/system/try-timer.service", "[Service]\nType=oneshot\nExecStart=/usr/bin/true\n")
    write("/etc/systemd/system/try-timer.timer", "[Timer]\nOnCalendar=yearly\n")
    run("systemctl", "daemon-reload")
    run("systemctl", "start", "try-timer.timer")
    return {"root_accounts": ["try-root"],
            "admin_group_members": ["try-admin"],
            "root_ssh_keys": [f"root: {fingerprint}"],
            "root_jobs": ["/etc/cron.d/try-job", "try-timer.timer"],
            "sudo_rights": ["try-admin: (ALL : ALL) ALL", "try-user: (root) NOPASSWD: /usr/bin/true"]}


def change_software(folder):
    """Add software, or a way to get it, to every part. Returns how the review has to name each of them."""
    package = run("apt-mark", "showauto").split()[0]
    run("apt-mark", "manual", package)
    source = "deb [trusted=yes] https://packages.example.invalid/ stable main"
    write("/etc/apt/sources.list.d/try-source.list", f"{source}\n")
    write("/etc/apt/apt.conf.d/99try-setting", 'APT::Get::AllowUnauthenticated "true";\n')
    write("/usr/local/lib/node_modules/try-package/package.json", "{}\n")
    write("/usr/local/bin/try-program", "#!/bin/sh\n")
    return {"requested_packages": [run("dpkg-query", "--show", "--showformat=${Package}:${Architecture}", package)],
            "package_sources": [f"/etc/apt/sources.list.d/try-source.list: {source}",
                                "APT::Get::AllowUnauthenticated = true"],
            "other_packages": ["npm: try-package"],
            "unowned_programs": ["/usr/local/bin/try-program"]}


# Every review that needs root. tools/test_try_reviews.py compares this with the scripts.
REVIEWS = {"root_access_review.py": change_root_access, "software_review.py": change_software}


def differences_in(output):
    """{part: its lines} from the output of a review."""
    found, part = {}, None
    for line in output.splitlines():
        heading = re.fullmatch(r"(\w+): \d+ found, \d+ differences", line)
        if heading:
            part = heading[1]
            found[part] = []
        elif line.strip():
            found[part].append(line.strip())
    return found


def problems_in(output, stamp, expected):
    """What is wrong with a review after the changes: it has to name each of them once, and nothing else."""
    found = differences_in(output)
    problems = [f"no change was made in this part: {part}" for part in found if not expected.get(part)]
    if stamp.get("ok") is not False:
        problems.append("the stamp doesn't say that the review failed")
    if stamp.get("differences") != {part: len(names) for part, names in expected.items()}:
        problems.append(f"the stamp has other numbers: {stamp.get('differences')}")
    for part, names in expected.items():
        lines = found.get(part, [])
        for name in names:
            named = [line for line in lines if line.startswith(f"not approved: {name} (")]
            if len(named) != 1:
                problems.append(f"{part} names this {len(named)} times: {name}")
            lines = [line for line in lines if line not in named]
        problems += [f"{part} has an unexpected line: {line}" for line in lines]
    return problems


def try_review(script, change, folder):
    """Returns the problems of one review."""
    command = [sys.executable, "-B", str(COLLECTOR / script)]
    draft = subprocess.run([*command, "--draft"], capture_output=True, text=True, timeout=300)
    if draft.returncode:
        return [f"no draft list: {draft.stderr.strip()}"]
    approved, stamp = folder / f"approved-{script}.json", folder / f"stamp-{script}.json"
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    write(approved, json.dumps({**json.loads(draft.stdout), "approved_on": today}))

    def review():
        stamp.unlink(missing_ok=True)
        result = subprocess.run([*command, "--approved", str(approved), "--stamp", str(stamp)],
                                capture_output=True, text=True, timeout=300)
        print(result.stdout + result.stderr, flush=True)
        return result, json.loads(stamp.read_text(encoding="utf-8"))

    result, content = review()
    if result.returncode or content["ok"] is not True:
        return ["the review fails without a change"]
    expected = change(folder)
    result, content = review()
    return problems_in(result.stdout, content, expected) + ([] if result.returncode == 1 else ["the exit code isn't 1"])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.parse_args(argv)
    if os.environ.get("RUNNER_ENVIRONMENT") != "github-hosted":
        parser.error("this opens the machine to others, so it runs only on a runner that GitHub hosts and deletes")
    if os.geteuid() != 0:
        parser.error("the reviews need root")
    os.umask(0o022)  # otherwise others could change the new files, which is one more difference
    failed = False
    folder = Path(tempfile.mkdtemp(prefix="try-reviews-"))
    for script, change in REVIEWS.items():
        print(f"== {script}", flush=True)
        problems = try_review(script, change, folder)
        failed = failed or bool(problems)
        print(f"{'FAIL' if problems else 'PASS'} {script}")
        for problem in problems:
            print(f"  - {problem}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
