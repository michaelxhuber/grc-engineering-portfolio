#!/usr/bin/env python3
"""Compare the software that somebody chose to install on this host with an approved list (part of A.8.19).

  sudo python3 software_review.py --draft > approved-software.json
  sudo python3 software_review.py --approved approved-software.json --stamp software.json

It reads the packages that were installed on request, the package sources with their keys, packages from npm, pip,
snap and Flatpak, and programs that no package owns. It leaves out packages that came along as a dependency, and all
versions: both change with normal updates, and comparing them would lead to blind approvals.

Only root can change all of these places, so the script runs as root and trusts nothing that others can change. The
collector must not run as root and gets only the stamp, which holds counts and no names.

--draft prints the current state as a list. Check every entry, remove what isn't justified, and set approved_on
to the date of your approval. The exit code is 0 only if the review found no difference.
"""
import argparse
import os
import re
import sys

import access_review
import collect
import root_access_review as host

PARTS = tuple(collect.SOFTWARE_PARTS)
PROGRAM_FOLDERS = ("usr/local/bin", "usr/local/sbin", "usr/bin", "usr/sbin", "usr/games", "usr/local/games", "opt")
# Settings that let apt accept packages or package lists without a valid signature, or a server without a valid
# certificate. The first kind is unsafe when it is on, the second when it is off.
SWITCHED_ON = re.compile(r"(?:.*::)?(?:AllowUnauthenticated|AllowInsecure\w*|AllowWeak\w*|AllowDowngradeToInsecure\w*)", re.I)
SWITCHED_OFF = re.compile(r"(?:.*::)?(?:Verify-Peer|Verify-Host|Check-Valid-Until|Check-Date)|APT::Hashes::.*::(?:Weak|Untrusted)", re.I)
# Settings that replace the program, folder or certificates that apt uses for these checks. Any value is listed.
REPLACED = re.compile(r"Dir::Bin::(?:gpg\w*|sqv?|apt-key|methods)|APT::(?:Key|Sigv)::.*|Acquire::gpgv::.*|(?:.*::)?CaInfo|(?:.*::)?CaPath|RootDir", re.I)
USUAL_SETTINGS = {"Dir::Bin::methods": "/usr/lib/apt/methods"}
OFF = ("", "0", "no", "false", "without", "off", "disable")  # how apt spells it
# The script reads the files in these places, so apt must use them too.
APT_PLACES = {"Dir": "/", "Dir::Etc": "etc/apt", "Dir::Etc::sourcelist": "sources.list",
              "Dir::Etc::sourceparts": "sources.list.d", "Dir::Etc::trusted": "trusted.gpg",
              "Dir::Etc::trustedparts": "trusted.gpg.d"}


def name_of(path):
    return f"/{path.relative_to(host.ROOT)}"


def entries(folder):
    """Everything in a folder. One that doesn't exist is empty, but one that can't be read is an error."""
    try:
        return sorted(host.inside(folder).iterdir())
    except FileNotFoundError:
        return []


def usual(path):
    """/bin and /usr/bin are one folder on current systems, but some packages still name the old one."""
    return re.sub(r"^/(?=(?:bin|sbin|lib\w*)/)", "/usr/", path)


def owned_paths():
    """{path: package} for every file and folder that belongs to an installed package."""
    merged = host.inside("bin").is_symlink()
    found = {}
    for path in entries("var/lib/dpkg/info"):
        if path.suffix == ".list":
            package = path.stem.split(":")[0]
            for line in path.read_text(encoding="utf-8").splitlines():
                found.setdefault(usual(line) if merged else line, set()).add(package)
    if {"dpkg"} not in found.values():
        raise ValueError("the package database is empty or incomplete")
    # A diversion moves the file of a package to another name: three lines each, with the old name, the new name and
    # the package that asked for it (":" if somebody did it by hand). Only that package still owns the old name.
    diversions = host.inside("var/lib/dpkg/diversions")
    if diversions.exists():
        lines = diversions.read_text(encoding="utf-8").splitlines()
        moved = {}
        for old, new, by in zip(lines[::3], lines[1::3], lines[2::3], strict=True):
            old, new = (usual(path) if merged else path for path in (old, new))
            moved.setdefault(new, set()).update(found.get(old, set()) - {by})
            found[old] = found.get(old, set()) & {by}
        for new, packages in moved.items():
            found[new] = found.get(new, set()) | packages
    return {path: min(packages) for path, packages in found.items() if packages}


def requested_packages():
    """Packages that somebody asked for, and whether a configured package source offers them."""
    found = {}
    for line in host.output("apt", "list", "--manual-installed").splitlines():
        if not line or line.startswith("Listing"):
            continue
        package = re.fullmatch(r"([^/\s]+)/\S* \S+ (\S+) \[(installed.*|upgradable from: .*)\]", line)
        if not package:
            raise ValueError("unknown package list from apt")
        local = "local" in package[3].split(",")
        found[f"{package[1]}:{package[2]}"] = "in no package source" if local else "from a package source"
    if not found:
        raise ValueError("apt names no requested package, which is not plausible")
    return found


def source_entries(path):
    """The active entries of a sources file: one line each in *.list, one block each in *.sources."""
    text = path.read_text(encoding="utf-8")
    if path.suffix != ".sources":
        lines = (line.split(" #")[0].strip() for line in text.splitlines())
        return [" ".join(line.split()) for line in lines if line and not line.startswith("#")]
    text = "\n".join(line for line in text.splitlines() if not line.startswith("#"))
    blocks = []
    for block in re.split(r"\n[ \t]*\n", text):
        if not block.strip():
            continue
        block = block.strip("\n")
        fields = re.findall(r"^([^\s:]+)[ \t]*:[ \t]*(.*(?:\n[ \t].*)*)", block, flags=re.MULTILINE)
        if len(fields) != len(re.findall(r"^\S", block, flags=re.MULTILINE)) or block[0].isspace():
            raise ValueError(f"{name_of(path)} has an unknown format")  # never drop a line that apt may use
        enabled = [value.strip().lower() for name, value in fields if name.lower() == "enabled"]
        if len(enabled) == 1 and enabled[0] in OFF[1:]:  # with two such fields, only apt knows which one counts
            continue
        shown = []
        for name, value in fields:
            if "BEGIN PGP" in value:  # a key inside the file
                value = host.fingerprint([value])
            shown.append(f"{name}: {' '.join(value.split())}")
        blocks.append("; ".join(shown))
    return blocks


def package_sources(owned):
    """Where apt gets packages from, which keys it trusts, and settings that weaken or replace its signature checks."""
    config = host.output("apt-config", "dump")
    # Pairs, not a mapping: a setting with several values has one line for each of them.
    settings = re.findall(r'^(\S+) "(.*)";$', config, flags=re.MULTILINE)
    places = {place: [value for name, value in settings if name == place] for place in APT_PLACES}
    if not places["Dir::Etc::trusted"]:  # apt 3 has no such setting any more
        del places["Dir::Etc::trusted"]
    if any(values != [APT_PLACES[place]] for place, values in places.items()):
        raise ValueError("apt reads its sources from an unusual place")
    found = {f"{name} = {value}": "apt setting" if REPLACED.fullmatch(name) else "unsafe apt setting" for name, value in settings
             if (SWITCHED_ON.fullmatch(name) and value.lower() not in OFF)
             or (SWITCHED_OFF.fullmatch(name) and value.lower() in OFF[1:])
             or (REPLACED.fullmatch(name) and value and USUAL_SETTINGS.get(name) != value)}
    keys = [path for path in [host.inside("etc/apt/trusted.gpg"), *entries("etc/apt/trusted.gpg.d")] if path.exists()]
    files = [path for path in [host.inside("etc/apt/sources.list"), *entries("etc/apt/sources.list.d")]
             if path.exists() and path.suffix in (".list", ".sources")]
    sources = 0
    for path in files:
        for entry in source_entries(path):
            sources += 1
            keys += [host.inside(key) for value in re.findall(r"signed-by\+?[=:]([^;\]]+)", entry, flags=re.IGNORECASE)
                     for key in re.split(r"[\s,]+", value) if key.startswith("/")]
            entry = re.sub(r"//[^/@\s]+@", "//***@", entry)  # never print a password
            found[f"{name_of(path)}: {entry}"] = host.note("active", path)
    if not sources:
        raise ValueError("apt has no package source")
    for path in keys:
        content = path.read_bytes()  # an error if the key is gone, whoever owns it
        if not content:
            raise ValueError(f"{name_of(path)} is empty")
        package = owned.get(name_of(path))
        # An update of the package may replace its key. Any other key is compared.
        right = f"key from package {package}" if package else f"key {host.fingerprint([content.hex()])}"
        found[name_of(path)] = host.note(right, path)
    return found


def npm_folders():
    """The global package folders of npm. One that you configured must exist."""
    folders = [host.inside(f"{prefix.rstrip('/')}/lib/node_modules") for prefix in ("usr", "usr/local", *collect.NPM_PREFIXES)]
    for folder in folders[2:]:
        if not folder.is_dir():
            raise ValueError("a folder in ISMS_NPM_PREFIXES has no global npm packages")
    return [folder for folder in dict.fromkeys(folders) if folder.is_dir()]


def other_packages(owned):
    """Packages from npm, pip, snap and Flatpak. apt doesn't know them."""
    found = {}

    def add(kind, name, path):
        if name_of(path) not in owned:
            place = f"link to {os.readlink(path)}" if path.is_symlink() else name_of(path.parent)
            found[f"{kind}: {name} ({place})"] = host.note("installed", path)

    for folder in npm_folders():
        for path in sorted(folder.iterdir()):
            if path.name.startswith("."):
                continue
            for package in sorted(path.iterdir()) if path.name.startswith("@") else [path]:
                add("npm", str(package.relative_to(folder)), package)
    for folder in sorted({*host.ROOT.glob("usr/local/lib/python3*/*-packages"), *host.ROOT.glob("usr/lib/python3*/*-packages")}):
        for path in sorted(folder.iterdir()):
            if path.suffix in (".dist-info", ".egg-info", ".egg-link", ".egg"):
                add("pip", path.stem.split("-")[0], path)
    for path in entries("var/lib/snapd/snaps"):
        if path.suffix == ".snap":
            found[f"snap: {path.stem.rsplit('_', 1)[0]}"] = "installed"
    for path in entries("var/lib/flatpak/app"):
        found[f"Flatpak: {path.name}"] = "installed"
    return found


def unowned_programs(owned):
    """Files, links and folders in the program folders that belong to no package."""
    # Only packages that other_packages() lists, so nothing hidden and no loose file.
    npm = [path.resolve() for folder in npm_folders() for path in folder.iterdir() if path.is_dir() and not path.name.startswith(".")]
    found = {}
    for folder in PROGRAM_FOLDERS:
        for path in entries(folder):
            name = name_of(path)
            if name in owned:
                continue
            right = "no package"
            if path.is_symlink():
                # Packages create links such as /usr/bin/editor themselves. npm packages are compared elsewhere.
                target = path.resolve()
                packaged = usual(f"/{os.path.relpath(target, host.ROOT.resolve())}") in owned
                if (packaged and "local" not in folder and folder != "opt") or any(map(target.is_relative_to, npm)):
                    continue
                right = f"link to {os.readlink(path)}"
            found[name] = host.note(right, path)
    return found


def current_software():
    """The chosen software now, one {what: state} mapping for each part."""
    if os.geteuid() != 0:
        raise ValueError("only root can read all of this, so start the script as root")
    owned = owned_paths()
    return {"requested_packages": requested_packages(),
            "package_sources": package_sources(owned),
            "other_packages": other_packages(owned),
            "unowned_programs": unowned_programs(owned)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    access_review.add_arguments(parser)
    args = parser.parse_args(argv)
    return access_review.run_review(parser, args, {}, lambda path: host.read_list(path, args.stamp, PARTS), current_software)


if __name__ == "__main__":
    sys.exit(main())
