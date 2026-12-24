"""A.8.19: software that somebody chose to install must be on the approved list, and nothing unreadable passes."""
import contextlib
import io
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import collect
import software_review as review
from synthetic_host import NOW, SyntheticHost, ago

NO_DIFFERENCES = dict.fromkeys(review.PARTS, 0)
CONFIG = "".join(f'{name} "{value}";\n' for name, value in review.APT_PLACES.items())
SAFE = 'Acquire::AllowInsecureRepositories "0";\nAcquire::https::Verify-Peer "true";\n'


class ExampleHost:
    """An invented file tree and invented answers of the package tools."""

    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.answers = {
            "apt": "Listing...\neditor/stable,now 1.0 amd64 [installed]\n"
                   "server/stable-security 2.1 amd64 [upgradable from: 2.0]\nexample-tool/now 0.9 all [installed,local]\n",
            "apt-config": CONFIG + SAFE,
        }
        self.write("var/lib/dpkg/info/dpkg.list", "/.\n/usr\n/usr/bin\n/usr/bin/dpkg\n")
        self.write("var/lib/dpkg/info/editor:amd64.list", "/bin/editor-basic\n/opt/editor\n/usr/share/keyrings/editor.gpg\n"
                   "/usr/lib/python3/dist-packages/packaged-1.0.dist-info\n")
        self.write("var/lib/dpkg/info/server.list", "/usr/bin/editor-basic\n")
        self.write("var/lib/dpkg/diversions", "/bin/editor-basic\n/bin/editor-basic.old\nserver\n")
        (self.root / "bin").symlink_to("usr/bin")
        for name in ("dpkg", "editor-basic", "editor-basic.old"):
            self.write(f"usr/bin/{name}", "x")
        self.write("etc/alternatives/README", "x")
        self.link("etc/alternatives/editor", "../../usr/bin/editor-basic")
        self.link("usr/bin/editor", "../../etc/alternatives/editor")
        self.write("opt/editor/file", "x")
        self.write("usr/share/keyrings/editor.gpg", "packaged key")
        self.write("etc/apt/keyrings/vendor.asc", "vendor key")
        self.write("etc/apt/trusted.gpg.d/extra.gpg", "extra key")
        self.write("etc/apt/sources.list", "# deb http://old.example.org stable main\n")
        self.write("etc/apt/sources.list.d/vendor.list",
                   "deb [arch=amd64 signed-by=/etc/apt/keyrings/vendor.asc] https://vendor.example.org stable main # note\n")
        self.write("etc/apt/sources.list.d/main.sources",
                   "# The main source\nTypes: deb\nURIs: https://deb.example.org\nSuites: stable\n stable-security\n"
                   "Signed-By: /usr/share/keyrings/editor.gpg\n\nEnabled: no\nTypes: deb\nURIs: https://off.example.org\n")
        self.write("etc/apt/sources.list.d/vendor.list.save", "deb https://ignored.example.org stable main\n")
        self.write("usr/local/bin/deploy", "x")
        self.write("usr/lib/node_modules/builder/cli.js", "x")
        self.write("usr/lib/node_modules/@example/tool/cli.js", "x")
        self.write("usr/lib/node_modules/.package-lock.json", "{}")
        self.link("usr/bin/builder", "../lib/node_modules/builder/cli.js")
        self.write("usr/local/lib/python3.12/dist-packages/helper-1.2.dist-info/METADATA", "x")
        self.write("usr/lib/python3/dist-packages/packaged-1.0.dist-info", "x")

    def write(self, name, text, mode=0o644):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        path.chmod(mode)

    def link(self, name, target):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.symlink_to(target)

    def run(self, cmd, env=None, **_):
        # Nothing from the caller's environment may reach a program that runs as root.
        assert env == {"LC_ALL": "C", "PATH": "/usr/sbin:/usr/bin:/sbin:/bin"}, env
        assert cmd in (["apt", "list", "--manual-installed"], ["apt-config", "dump"]), cmd
        answer = self.answers[cmd[0]]
        return subprocess.CompletedProcess(cmd, 1 if answer is None else 0, answer or "", "")


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.host = ExampleHost()
        self.addCleanup(self.host.tmp.cleanup)
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name).resolve()
        self.dir.chmod(0o755)
        self.stamp, self.approved = self.dir / "stamp.json", self.dir / "approved.json"
        for patcher in (patch.object(collect, "run", self.host.run), patch.object(collect, "NOW", NOW),
                        patch.object(collect, "NPM_PREFIXES", ()),
                        patch.multiple(review.host, ROOT=self.host.root, ROOT_UID=self.host.root.stat().st_uid),
                        patch.object(review.os, "geteuid", lambda: 0)):
            patcher.start()
            self.addCleanup(patcher.stop)

    def main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = review.main(list(args))
        return code, out.getvalue(), err.getvalue()

    def draft(self):
        code, text, error = self.main("--draft")
        self.assertEqual((0, ""), (code, error))
        return json.loads(text)

    def approve(self, **changes):
        self.approved.write_text(json.dumps({**self.draft(), "approved_on": "2026-01-10", **changes}), encoding="utf-8")

    def review(self):
        code, text, error = self.main("--approved", str(self.approved), "--stamp", str(self.stamp))
        return code, json.loads(self.stamp.read_text(encoding="utf-8")), text + error

    def assert_change(self, part, text, count=1):
        code, stamp, output = self.review()
        self.assertEqual(1, code)
        self.assertEqual({**NO_DIFFERENCES, part: count}, stamp.get("differences"), output)
        self.assertIn(text, output)

    def assert_no_review(self, text):
        code, stamp, output = self.review()
        self.assertEqual((1, False), (code, stamp["ok"]))
        self.assertNotIn("counts", stamp)
        self.assertIn(text, output)
        self.assertEqual(1, self.main("--draft")[0])

    def test_the_draft_lists_what_somebody_chose(self):
        draft = self.draft()
        self.assertEqual({"editor:amd64": "from a package source", "server:amd64": "from a package source",
                          "example-tool:all": "in no package source"}, draft["requested_packages"])
        fingerprint = review.host.fingerprint
        self.assertEqual({
            "/etc/apt/sources.list.d/vendor.list: deb [arch=amd64 signed-by=/etc/apt/keyrings/vendor.asc] "
            "https://vendor.example.org stable main": "active",
            "/etc/apt/sources.list.d/main.sources: Types: deb; URIs: https://deb.example.org; "
            "Suites: stable stable-security; Signed-By: /usr/share/keyrings/editor.gpg": "active",
            "/etc/apt/trusted.gpg.d/extra.gpg": f"key {fingerprint([b'extra key'.hex()])}",
            "/etc/apt/keyrings/vendor.asc": f"key {fingerprint([b'vendor key'.hex()])}",
            "/usr/share/keyrings/editor.gpg": "key from package editor"}, draft["package_sources"])
        self.assertEqual({"npm: @example/tool (/usr/lib/node_modules/@example)": "installed",
                          "npm: builder (/usr/lib/node_modules)": "installed",
                          "pip: helper (/usr/local/lib/python3.12/dist-packages)": "installed"}, draft["other_packages"])
        self.assertEqual({"/usr/local/bin/deploy": "no package"}, draft["unowned_programs"])
        self.assertIsNone(draft["approved_on"])

    def test_an_approved_host_passes_and_the_stamp_has_no_names(self):
        self.approve()
        code, stamp, output = self.review()
        self.assertEqual((0, True, NO_DIFFERENCES), (code, stamp["ok"], stamp["differences"]), output)
        self.assertEqual({"schema", "ok", "generated_at", "counts", "differences"}, set(stamp))
        with SyntheticHost() as host:
            host.write("software.json", json.dumps(stamp))
            self.assertEqual("pass", host.statuses()["A.8.19"])

    def test_a_normal_update_changes_nothing(self):
        self.approve()
        self.host.answers["apt"] = self.host.answers["apt"].replace("1.0 amd64", "1.1 amd64").replace(
            "stable-security 2.1 amd64 [upgradable from: 2.0]", "stable,now 2.1 amd64 [installed]")
        self.host.write("usr/share/keyrings/editor.gpg", "newer packaged key")
        self.host.write("usr/local/bin/deploy", "newer version")
        self.assertEqual(0, self.review()[0])

    def test_a_program_that_replaces_a_packaged_one_is_found(self):
        self.approve()
        diversions = "var/lib/dpkg/diversions"
        text = (self.host.root / diversions).read_text(encoding="utf-8")
        self.host.write(diversions, text + "/usr/bin/dpkg\n/usr/bin/dpkg.real\n:\n")
        self.host.write("usr/bin/dpkg.real", "x")  # the packaged program, moved by hand
        self.assert_change("unowned_programs", "/usr/bin/dpkg (no package)")
        self.host.write(diversions, text + "/usr/bin/dpkg\n")
        self.assert_no_review("")

    def test_a_link_into_an_npm_folder_hides_nothing(self):
        for name in (".hidden/cli.js", "loose.js", ".loose.js"):
            with self.subTest(name=name):
                self.host.write(f"usr/lib/node_modules/{name}", "x")
                self.host.link("usr/local/bin/new", f"../../lib/node_modules/{name}")
                self.assertIn("/usr/local/bin/new", self.draft()["unowned_programs"])
                (self.host.root / "usr/local/bin/new").unlink()

    def test_settings_that_replace_the_signature_check_are_found(self):
        self.approve()
        for name, value in (("APT::Key::gpgvcommand", "/x"), ("Dir::Bin::gpgv", "/x"), ("Dir::Bin::gpg", "/x"), ("Dir::Bin::sqv", "/x"),
                            ("Dir::Bin::apt-key", "/x"), ("Dir::Bin::methods", "/x"), ("Acquire::gpgv::Options::", "--x"),
                            ("APT::Hashes::SHA1::Weak", "no"), ("APT::Hashes::MD5::Untrusted", "false"), ("RootDir", "/x"),
                            ("Acquire::https::CaInfo", "/x"), ("Acquire::https::CaPath", "/x")):
            with self.subTest(name=name):
                self.host.answers["apt-config"] = f'{CONFIG}{SAFE}{name} "{value}";\n'
                self.assert_change("package_sources", f"{name} = {value}")
        self.host.answers["apt-config"] = CONFIG + SAFE + 'Dir::Bin::methods "/usr/lib/apt/methods";\nRootDir "";\n'
        self.assertEqual(0, self.review()[0])

    def test_every_value_of_a_repeated_setting_is_compared(self):
        last = 'Acquire::gpgv::Options:: "--last";\n'
        self.host.answers["apt-config"] = CONFIG + SAFE + last
        self.approve()
        self.host.answers["apt-config"] = CONFIG + SAFE + 'Acquire::gpgv::Options:: "--new";\n' + last
        self.assert_change("package_sources", "--new")
        self.host.answers["apt-config"] = 'Dir::Etc "/other";\n' + CONFIG + SAFE + last
        self.assert_no_review("unusual place")

    def test_apt_3_has_no_setting_for_the_old_key_file(self):
        self.host.answers["apt-config"] = (CONFIG + SAFE).replace('Dir::Etc::trusted "trusted.gpg";\n', "")
        self.approve()
        self.assertEqual(0, self.review()[0])
        for name in review.APT_PLACES:
            if name != "Dir::Etc::trusted":
                with self.subTest(missing=name):
                    self.host.answers["apt-config"] = CONFIG.replace(f'{name} "{review.APT_PLACES[name]}";\n', "") + SAFE
                    self.assert_no_review("unusual place")
        self.host.answers["apt-config"] = CONFIG.replace('"trusted.gpg"', '"other.gpg"') + SAFE
        self.assert_no_review("unusual place")

    def test_a_missing_or_empty_key_is_no_review(self):
        self.approve()
        for name in ("usr/share/keyrings/editor.gpg", "etc/apt/keyrings/vendor.asc"):
            with self.subTest(name=name):
                path = self.host.root / name
                content = path.read_text(encoding="utf-8")
                path.write_text("", encoding="utf-8")
                self.assert_no_review("is empty")
                path.unlink()
                self.assert_no_review("")
                path.write_text(content, encoding="utf-8")

    def test_unusual_fields_of_a_source_are_not_dropped(self):
        path = "etc/apt/sources.list.d/new.sources"
        block = "Types: deb\nURIs: https://new.example.org\nSuites: stable\n"
        self.approve()
        self.host.write(path, "Enabled: no\nEnabled: yes\n" + block)
        self.assert_change("package_sources", "new.example.org")
        self.host.write(path, block + "Trusted : yes\n")
        self.assert_change("package_sources", "Trusted: yes")
        for text in (block + "Trusted\n", " Trusted: yes\n" + block):
            self.host.write(path, text)
            self.assert_no_review("has an unknown format")

    def test_each_new_kind_of_software_is_found(self):
        new = {
            "npm": ("usr/lib/node_modules/new/cli.js", "other_packages", "npm: new"),
            "npm in another place": ("usr/local/lib/node_modules/new/cli.js", "other_packages", "npm: new"),
            "npm scope": ("usr/lib/node_modules/@example/new/cli.js", "other_packages", "npm: @example/new"),
            "pip": ("usr/local/lib/python3.12/dist-packages/new-1.dist-info/METADATA", "other_packages", "pip: new"),
            "pip beside packages": ("usr/lib/python3/dist-packages/new-1.dist-info/METADATA", "other_packages", "pip: new"),
            "old pip format": ("usr/local/lib/python3.12/dist-packages/new-1.egg/x", "other_packages", "pip: new"),
            "snap": ("var/lib/snapd/snaps/new_12.snap", "other_packages", "snap: new"),
            "Flatpak": ("var/lib/flatpak/app/org.example.new/x", "other_packages", "Flatpak: org.example.new"),
            "program": ("usr/local/bin/new", "unowned_programs", "/usr/local/bin/new"),
            "admin program": ("usr/local/sbin/new", "unowned_programs", "/usr/local/sbin/new"),
            "hidden between packages": ("usr/bin/new", "unowned_programs", "/usr/bin/new"),
            "admin program between packages": ("usr/sbin/new", "unowned_programs", "/usr/sbin/new"),
            "game": ("usr/games/new", "unowned_programs", "/usr/games/new"),
            "local game": ("usr/local/games/new", "unowned_programs", "/usr/local/games/new"),
            "folder": ("opt/new/bin/new", "unowned_programs", "/opt/new"),
            "key for every source": ("etc/apt/trusted.gpg.d/new.gpg", "package_sources", "/etc/apt/trusted.gpg.d/new.gpg"),
            "old key file": ("etc/apt/trusted.gpg", "package_sources", "/etc/apt/trusted.gpg"),
        }
        for label, (path, part, text) in new.items():
            with self.subTest(label):
                self.setUp()
                self.approve()
                self.host.write(path, "x")
                self.assert_change(part, f"not approved: {text}")

    def test_changed_packages_are_found(self):
        self.approve()
        original = self.host.answers["apt"]
        self.host.answers["apt"] = original + "new/stable,now 1.0 amd64 [installed]\n"
        self.assert_change("requested_packages", "not approved: new:amd64")
        self.host.answers["apt"] = original.replace("editor/stable,now 1.0 amd64 [installed]", "editor/now 9.9 amd64 [installed,local]")
        self.assert_change("requested_packages", "has in no package source: editor:amd64")
        self.host.answers["apt"] = original.replace("server/stable-security 2.1 amd64 [upgradable from: 2.0]\n", "")
        self.assert_change("requested_packages", "no longer present: server:amd64")

    def test_changed_sources_are_found(self):
        vendor, main = "etc/apt/sources.list.d/vendor.list", "etc/apt/sources.list.d/main.sources"
        for name, old, new, count in (
                (vendor, "arch=amd64", "arch=amd64 trusted=yes", 2),
                (vendor, "https://vendor", "http://vendor", 2),
                (vendor, "main # note", "main\ndeb https://new.example.org stable main", 1),
                (main, "Enabled: no\n", "Enabled: yes\n", 1),
                (main, "Enabled: no\n", "Enabled:\n", 1),
                (main, "Suites: stable\n", "Trusted: yes\nSuites: stable\n", 2),
                ("etc/apt/sources.list", "# deb", "deb", 1),
                ("etc/apt/keyrings/vendor.asc", "vendor", "another", 1)):
            with self.subTest(file=name, new=new):
                self.setUp()
                self.approve()
                text = (self.host.root / name).read_text(encoding="utf-8")
                self.assertIn(old, text)
                self.host.write(name, text.replace(old, new))
                self.assert_change("package_sources", "not approved" if "asc" not in name else "approved as key", count)

    def test_every_key_of_a_source_is_read(self):
        for value in ("signed-by=/etc/apt/a.gpg,/etc/apt/b.gpg", "arch=all signed-by=/etc/apt/a.gpg", "Signed-By=/etc/apt/b.gpg"):
            with self.subTest(value=value):
                self.host.write("etc/apt/sources.list", f"deb [{value}] https://x.example.org stable main\n")
                for key in ("a", "b"):
                    self.host.write(f"etc/apt/{key}.gpg", key)
                found = self.draft()["package_sources"]
                for key in ("a", "b"):
                    self.assertEqual(f"/{key}.gpg" in value, f"/etc/apt/{key}.gpg" in found)
        self.host.write("etc/apt/sources.list.d/two.sources", "Types: deb\nURIs: https://x.example.org\nSigned-By: /etc/apt/a.gpg\n /etc/apt/b.gpg\n")
        self.assertIn("/etc/apt/a.gpg", self.draft()["package_sources"])

    def test_a_key_inside_a_source_is_compared(self):
        key = "Types: deb\nURIs: https://x.example.org\nSigned-By:\n -----BEGIN PGP PUBLIC KEY BLOCK-----\n .\n {}\n"
        self.host.write("etc/apt/sources.list.d/inline.sources", key.format("first"))
        self.approve()
        self.assertEqual(0, self.review()[0])
        self.host.write("etc/apt/sources.list.d/inline.sources", key.format("second"))
        self.assert_change("package_sources", "SHA256:", 2)

    def test_unsafe_apt_settings_are_found(self):
        self.approve()
        for line in ('APT::Get::AllowUnauthenticated "true";', 'Acquire::AllowInsecureRepositories "1";',
                     'Acquire::AllowWeakRepositories "yes";', 'Acquire::https::Verify-Peer "false";',
                     'Acquire::https::x.example.org::Verify-Host "0";', 'Acquire::Check-Valid-Until "no";'):
            with self.subTest(line):
                self.host.answers["apt-config"] = CONFIG + line + "\n"
                self.assert_change("package_sources", "unsafe apt setting")

    def test_passwords_in_sources_are_not_printed(self):
        self.host.write("etc/apt/sources.list", "deb https://example-user:example-pass@x.example.org stable main\n")
        self.assertNotIn("example-pass", self.main("--draft")[1])

    def test_links_count_unless_a_package_explains_them(self):
        self.approve()
        for name, target in (("usr/local/bin/dpkg", "../../bin/dpkg"), ("usr/bin/other", "../../srv/other"),
                             ("usr/bin/home-tool", "../../srv/tool")):
            with self.subTest(name):
                self.host.write("srv/tool", "x")
                self.host.link(name, target)
                self.assert_change("unowned_programs", f"not approved: /{name} (link to {target}")
                (self.host.root / name).unlink()
        self.host.link("usr/lib/node_modules/linked", "../../../srv")
        self.assert_change("other_packages", "npm: linked (link to ../../../srv)")

    def test_a_file_that_others_can_change_is_found(self):
        self.approve()
        for name, part in (("usr/local/bin/deploy", "unowned_programs"), ("etc/apt/sources.list.d/vendor.list", "package_sources"),
                           ("etc/apt/keyrings/vendor.asc", "package_sources"), ("usr/lib/node_modules/builder", "other_packages")):
            with self.subTest(name):
                path = self.host.root / name
                mode = path.stat().st_mode & 0o777
                path.chmod(0o777)
                self.assert_change(part, "others can change it")
                path.chmod(mode)

    def test_an_answer_that_is_missing_or_unknown_stops_the_review(self):
        self.approve()
        original = dict(self.host.answers)
        for tool, answer, text in (
                ("apt", None, "apt failed"), ("apt", "", "no requested package"), ("apt", "Listing...\n", "no requested package"),
                ("apt", original["apt"] + "something else\n", "unknown package list"),
                ("apt", original["apt"] + "gone/now 1 amd64 [residual-config]\n", "unknown package list"),
                ("apt-config", None, "apt-config failed"), ("apt-config", "", "unusual place"),
                ("apt-config", CONFIG.replace("sources.list.d", "other.d"), "unusual place")):
            with self.subTest(tool=tool, answer=answer):
                self.host.answers = {**original, tool: answer}
                self.assert_no_review(text)

    def test_missing_files_stop_the_review(self):
        cases = {
            "package database": ("var/lib/dpkg/info/dpkg.list", "package database"),
            "key of a source": ("etc/apt/keyrings/vendor.asc", "vendor.asc"),
        }
        for label, (name, text) in cases.items():
            with self.subTest(label):
                self.setUp()
                self.approve()
                (self.host.root / name).unlink()
                self.assert_no_review(text)
        self.setUp()
        self.approve()
        for path in (self.host.root / "etc/apt/sources.list.d").iterdir():
            path.unlink()
        self.assert_no_review("no package source")
        self.setUp()
        self.approve()
        self.host.write("etc/apt/sources.list.d/bad.sources", "no fields here\n")
        self.assert_no_review("unknown format")

    def test_a_configured_npm_folder_is_read_and_must_exist(self):
        self.approve()
        with patch.object(collect, "NPM_PREFIXES", ("/srv/npm",)):
            self.assert_no_review("ISMS_NPM_PREFIXES")
            self.host.write("srv/npm/lib/node_modules/new/cli.js", "x")
            self.assert_change("other_packages", "npm: new (/srv/npm/lib/node_modules)")

    def test_a_folder_that_cannot_be_read_stops_the_review(self):
        self.approve()
        real = Path.iterdir

        def iterdir(path):
            if path == self.host.root / "usr/local/bin":
                raise PermissionError("usr/local/bin")
            return real(path)
        with patch.object(Path, "iterdir", iterdir):
            self.assert_no_review("usr/local/bin")

    def test_only_root_can_run_the_review(self):
        self.approve()
        with patch.object(review.os, "geteuid", lambda: 1000):
            self.assert_no_review("only root")

    def test_a_list_that_is_old_incomplete_or_open_to_others_fails(self):
        for changes, text in (({"approved_on": None}, "no approval date"), ({"approved_on": "2024-01-01"}, "out of date"),
                              ({"approved_on": "2026-02-01"}, "in the future"), ({"more": {}}, "unknown format"),
                              ({"package_sources": []}, "must be an object")):
            with self.subTest(changes=changes):
                self.approve(**changes)
                code, stamp, output = self.review()
                self.assertEqual((1, False), (code, stamp["ok"]))
                self.assertIn(text, output)
        self.approve()
        self.approved.chmod(0o666)
        self.assertIn("others can change the approved list", self.review()[2])


class CollectorTests(unittest.TestCase):
    def result(self, **changes):
        with SyntheticHost() as host:
            data = json.loads((host.dir / "software.json").read_text(encoding="utf-8"))
            host.write("software.json", json.dumps({**data, **changes}))
            return host.statuses()["A.8.19"]

    def test_the_stamp_decides(self):
        self.assertEqual("pass", self.result())
        self.assertEqual("stale", self.result(generated_at=ago(27)))
        one = {**NO_DIFFERENCES, "package_sources": 1}
        for changes in ({"ok": False, "differences": one}, {"differences": one}, {"counts": None}, {"ok": False},
                        {"generated_at": ago(-5)}, {"generated_at": None}, {"schema": 2}):
            with self.subTest(changes=changes):
                self.assertEqual("fail", self.result(**changes))

    def test_a_host_without_the_setting_fails_and_names_it(self):
        with SyntheticHost(), patch.object(collect, "SOFTWARE_STAMP", ""):
            ok, detail, when = collect.software_installation()
        self.assertEqual((False, None), (ok, when))
        self.assertIn("ISMS_SOFTWARE_STAMP", detail)


if __name__ == "__main__":
    unittest.main()
