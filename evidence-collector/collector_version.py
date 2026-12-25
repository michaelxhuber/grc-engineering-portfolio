#!/usr/bin/env python3
"""Name the version of the collector that wrote a register, so that somebody else can compare it.

The register gets the commit, the files that differ from it, and one SHA-256 over all program files.
A program can't prove its own integrity: a changed collector could write any hash. So compare the hash
on another machine, with a fresh copy of the repository at that commit.

  python3 collector_version.py                         # print the version of this copy
  python3 collector_version.py --register FILE         # compare it with the version in a register
"""
import argparse
import hashlib
import json
import os
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOT_PART = ("test_", "synthetic_host.py", "build_sample.py")  # they never run on a real system


LOADABLE = (".py", ".pyc", ".so", ".pyd")


def loadable(names):
    """The files, named from the collector's folder, that Python could load in a real run.

    A folder with an __init__ file and a compiled module come before a .py file with the same name."""
    packages = {name.split("/")[0] for name in names if name.count("/") == 1 and name.split("/")[1].startswith("__init__.")}
    return sorted(name for name in names if name.endswith(LOADABLE) and not name.startswith(NOT_PART) and "__pycache__" not in name
                  and ("/" not in name or name.split("/")[0] in packages))


def program_files(folder=HERE):
    names = [path.name for path in folder.iterdir() if not path.is_dir()]
    for package in (path for path in folder.iterdir() if path.is_dir() and any(path.glob("__init__.*"))):
        names += [f"{package.name}/{Path(place, name).relative_to(package).as_posix()}"
                  for place, _, files in os.walk(package) for name in files]
    return {name: (folder / name).read_bytes() for name in loadable(names)}


def combined(files):
    """The hash of the list that `sha256sum` prints for the files, sorted by name."""
    lines = "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n" for name, data in sorted(files.items()))
    return hashlib.sha256(lines.encode()).hexdigest()


def git(folder, *args):
    # A setting such as GIT_DIR could point to another repository.
    clean = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    done = subprocess.run(["git", "-C", str(folder), *args], capture_output=True, text=True, timeout=30, env=clean)
    return done.stdout if done.returncode == 0 else ""


def committed(folder):
    """The commit of the folder and {file: blob ID}. (None, {}) for a copy without Git."""
    try:
        commit = git(folder, "rev-parse", "--verify", "HEAD").strip()
        rows = [line.split(maxsplit=3) for line in git(folder, "ls-tree", "-r", "HEAD", "./").splitlines()]
    except (OSError, subprocess.SubprocessError):
        return None, {}
    blobs = {name: blob for _, kind, blob, name in rows if kind == "blob"}
    blobs = {name: blobs[name] for name in loadable(blobs)}
    return (commit, blobs) if commit and "collect.py" in blobs else (None, {})


def blob_id(data, length):
    """The ID that Git gives this content. `git status` can be told to ignore a changed file, this can't."""
    header = b"blob %d\0" % len(data)
    return hashlib.new("sha1" if length == 40 else "sha256", header + data, usedforsecurity=False).hexdigest()


def version(folder=HERE):
    files = program_files(folder)
    commit, blobs = committed(folder)
    changed = sorted(name for name in files.keys() | blobs.keys()
                     if name not in files or name not in blobs or blob_id(files[name], len(blobs[name])) != blobs[name])
    return {"commit": commit, "changed_files": changed if commit else None, "sha256": combined(files)}


def text(found):
    """One line for the readable register."""
    if not isinstance(found, dict) or not found.get("sha256"):
        return "Collector version: not recorded."
    code = f"SHA-256 of the program files: `{found['sha256'][:12]}`"
    if not found.get("commit"):
        return f"Collector version: unknown, this copy has no Git history. {code}."
    changed = found.get("changed_files")
    state = f"**{len(changed)} changed file{'s' * (len(changed) > 1)}**: {', '.join(changed[:5])}" if changed else "no file differs from it"
    return f"Collector version: commit `{found['commit'][:12]}`, {state}. {code}."


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--register", type=Path, metavar="FILE", help="compare this copy with the version in a register")
    args = parser.parse_args(argv)
    here = version()
    if not args.register:
        print(json.dumps(here, indent=2))
        return 0
    try:
        there = json.loads(args.register.read_text(encoding="utf-8"))["collector"]
        digest, commit = there["sha256"], there["commit"]
        if not isinstance(digest, str) or len(digest) != 64:
            raise ValueError
    except (OSError, ValueError, KeyError, TypeError):
        print("The register names no collector version, or it can't be read.")
        return 2
    if digest != here["sha256"]:
        print(f"DIFFERENT: the register was not written by this version. It names commit {commit or 'unknown'}, "
              f"this copy is at {here['commit'] or 'unknown'}.")
        return 1
    if here["changed_files"] is None or here["changed_files"]:
        print("The program files are the same, but this copy isn't a clean copy of a commit, so that proves little.")
        return 1
    print(f"SAME: the register names the program files of commit {here['commit']}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
