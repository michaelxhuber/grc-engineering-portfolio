"""Unit and schema-conformance tests for evidence-collector/sbom.py (CycloneDX 1.6)."""
import hashlib
import io
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import collect
import sbom


def _done(code=0, stdout="", stderr=""):
    return subprocess.CompletedProcess([], code, stdout, stderr)


class CycloneDxSbomTests(unittest.TestCase):
    def test_deb_and_npm_purl_encoding_and_validation(self):
        self.assertEqual(
            sbom.deb_purl("openssl", "3.0.13-0ubuntu3.4", "amd64", distro="Ubuntu"),
            "pkg:deb/ubuntu/openssl@3.0.13-0ubuntu3.4?arch=amd64",
        )
        self.assertEqual(
            sbom.deb_purl("tzdata", "1:2026a-1", "all", distro="invalid distro!"),
            "pkg:deb/debian/tzdata@1%3A2026a-1?arch=all",
        )
        self.assertEqual(
            sbom.npm_purl("@example/cli-tool", "1.2.3"),
            ("@example", "cli-tool", "pkg:npm/%40example/cli-tool@1.2.3"),
        )
        self.assertEqual(
            sbom.npm_purl("example-lib", "4.5.6"),
            (None, "example-lib", "pkg:npm/example-lib@4.5.6"),
        )
        for bad_name, bad_ver in (("", "1.0.0"), ("@scope", "1.0.0"), ("@/pkg", "1.0.0"), ("a/b", "1.0.0"), ("pkg", "1 0")):
            with self.subTest(bad=(bad_name, bad_ver)), self.assertRaises(ValueError):
                sbom.npm_purl(bad_name, bad_ver)
        with self.assertRaises(ValueError):
            sbom.deb_purl("pkg", "", "amd64")

    def test_build_sbom_is_deterministic_deduplicated_and_binds_register_sha256(self):
        digest = "a" * 64
        deb = [("zlib1g", "1:1.3-1", "amd64"), ("zlib1g", "1:1.3-1", "amd64")]
        npm = [("@example/tool", "0.2.0"), ("example-lib", "1.0.0"), ("example-lib", "1.0.0")]
        first = sbom.build_sbom(
            "2026-12-22T10:00:00+00:00", deb, npm,
            distro="ubuntu", npm_prefixes_scanned=2, register_sha256=digest,
        )
        second = sbom.build_sbom(
            "2026-12-22T10:00:00Z", list(reversed(deb)), list(reversed(npm)),
            distro="ubuntu", npm_prefixes_scanned=2, register_sha256=digest,
        )
        self.assertEqual(first, second)
        self.assertEqual([], sbom.validate_document(first))
        props = {p["name"]: p["value"] for p in first["metadata"]["properties"]}
        self.assertEqual(props["components-total"], "3")
        self.assertEqual(props["components-deb"], "1")
        self.assertEqual(props["components-npm"], "2")
        self.assertEqual(props["npm-prefixes-scanned"], "2")
        self.assertEqual(props["register-sha256"], digest)
        scoped = next(c for c in first["components"] if c["name"] == "tool")
        self.assertEqual(scoped["group"], "@example")
        self.assertEqual(scoped["purl"], "pkg:npm/%40example/tool@0.2.0")
        with self.assertRaises(ValueError):
            sbom.build_sbom("2026-12-22T10:00:00Z", register_sha256="not-a-digest")

    def test_validate_document_rejects_broken_structures_and_dangling_refs(self):
        self.assertTrue(sbom.validate_document([]))
        doc = sbom.build_sbom("2026-12-22T10:00:00Z", [("openssl", "3.0.1", "amd64")], [("lib", "1.0.0")])
        doc["bomFormat"] = "SPDX"
        doc["specVersion"] = "1.4"
        doc["serialNumber"] = "not-a-urn"
        doc["version"] = 0
        doc["metadata"]["timestamp"] = "yesterday"
        doc["components"].append(dict(doc["components"][0]))
        doc["components"][0]["purl"] = "pkg:unknown/foo@1"
        doc["dependencies"].append({"ref": "missing-ref", "dependsOn": ["missing-target"]})
        errors = sbom.validate_document(doc)
        self.assertTrue(any("bomFormat" in e for e in errors), errors)
        self.assertTrue(any("specVersion" in e for e in errors), errors)
        self.assertTrue(any("serialNumber" in e for e in errors), errors)
        self.assertTrue(any("Duplicate component bom-ref" in e for e in errors), errors)
        self.assertTrue(any("unexpected purl" in e for e in errors), errors)
        self.assertTrue(any("Dangling dependency ref" in e for e in errors), errors)
        self.assertTrue(any("Dangling dependsOn target" in e for e in errors), errors)

    def test_os_distro_reads_os_release_and_falls_back_safely(self):
        with tempfile.TemporaryDirectory() as td:
            rel = Path(td) / "os-release"
            rel.write_text('NAME="Ubuntu"\nID="ubuntu"\n', encoding="utf-8")
            self.assertEqual("ubuntu", collect.os_distro(rel))
            rel.write_text('ID="bad value with spaces"\n', encoding="utf-8")
            self.assertEqual("debian", collect.os_distro(rel))
            self.assertEqual("debian", collect.os_distro(Path(td) / "missing"))

    def test_dpkg_installed_packages_filters_status_and_fails_closed(self):
        stdout = (
            "openssl\t3.0.13-1\tamd64\tinstall ok installed\n"
            "nginx\t1.24.0-2\tamd64\thold ok installed\n"
            "libssl3\t3.0.13-1\tamd64\tinstall ok half-configured\n"
            "openssh-server\t1:9.6p1-3\tamd64\thold ok half-configured\n"
            "brokenpkg\t2.1-1\tamd64\tinstall reinstreq half-installed\n"
            "unpackedpkg\t1.4-1\tamd64\tinstall ok unpacked\n"
            "awaitedpkg\t0.9-1\tall\tinstall ok triggers-awaited\n"
            "pendingpkg\t0.8-1\tall\tinstall ok triggers-pending\n"
            "oldpkg\t1.0-1\tamd64\tdeinstall ok config-files\n"
            "purgedpkg\t\t\tpurge ok not-installed\n"
            "neverpkg\t1.0-1\tamd64\tunknown ok not-installed\n"
            "ca-certificates\t20260101\tall\tinstall ok installed\n"
        )
        with patch.object(collect, "run", return_value=_done(0, stdout)):
            pkgs = collect.dpkg_installed_packages()
        self.assertEqual(
            pkgs,
            [
                ("awaitedpkg", "0.9-1", "all"),
                ("brokenpkg", "2.1-1", "amd64"),
                ("ca-certificates", "20260101", "all"),
                ("libssl3", "3.0.13-1", "amd64"),
                ("nginx", "1.24.0-2", "amd64"),
                ("openssh-server", "1:9.6p1-3", "amd64"),
                ("openssl", "3.0.13-1", "amd64"),
                ("pendingpkg", "0.8-1", "all"),
                ("unpackedpkg", "1.4-1", "amd64"),
            ],
        )
        with patch.object(collect, "run", return_value=_done(1, "")), self.assertRaises(RuntimeError):
            collect.dpkg_installed_packages()
        with patch.object(collect, "run", return_value=_done(0, "broken-line\n")), self.assertRaises(ValueError):
            collect.dpkg_installed_packages()
        for incomplete_line in (
            "pkg\t\tamd64\tinstall ok installed\n",
            "pkg\t\tamd64\thold ok installed\n",
            "pkg\t1.0-1\t\tinstall ok half-configured\n",
            "\t1.0-1\tamd64\thold ok half-configured\n",
        ):
            with self.subTest(line=incomplete_line), \
                    patch.object(collect, "run", return_value=_done(0, incomplete_line)), \
                    self.assertRaises(ValueError):
                collect.dpkg_installed_packages()

    def test_dpkg_installed_packages_rejects_malformed_and_unknown_status(self):
        bad_statuses = (
            "",
            "installed",
            "install ok",
            "install ok installed extra",
            "install ok unknown-state",
            "install ok INSTALLED",
            "deinstall ok config-file",
            "purge ok removed",
        )
        for bad_status in bad_statuses:
            line = f"openssl\t3.0.13-1\tamd64\t{bad_status}\n"
            with self.subTest(status=bad_status), \
                    patch.object(collect, "run", return_value=_done(0, line)), \
                    self.assertRaises(ValueError):
                collect.dpkg_installed_packages()

        bad_line = "openssl\t3.0.13-1\tamd64\tinstall ok mystery\n"
        with patch.object(collect, "run", return_value=_done(0, bad_line)), \
                patch.object(collect, "NPM_GLOBAL", False):
            deb, npm, incomplete, _ = collect.collect_sbom_inventory(strict=False)
            self.assertEqual((deb, npm, incomplete), ([], [], ["dpkg-query"]))
            with self.assertRaises(ValueError):
                collect.collect_sbom_inventory(strict=True)

    def test_sbom_includes_held_and_half_configured_packages_end_to_end(self):
        dpkg_stdout = (
            "openssl\t3.0.13-1\tamd64\tinstall ok installed\n"
            "held-pkg\t2.4.1-1\tamd64\thold ok installed\n"
            "half-cfg-pkg\t1.2.3-4\tamd64\tinstall ok half-configured\n"
            "held-half-cfg\t5.0.0-1\tarm64\thold ok half-configured\n"
            "leftover-pkg\t0.5-1\tamd64\tdeinstall ok config-files\n"
            "purged-pkg\t0.4-1\tamd64\tpurge ok not-installed\n"
        )
        reg = {"collected_at": "2026-12-22T10:00:00+00:00", "controls": []}
        buf = io.StringIO()
        with patch.object(collect, "collect", return_value=reg), \
                patch.object(collect, "run", return_value=_done(0, dpkg_stdout)), \
                patch.object(collect, "os_distro", return_value="ubuntu"), \
                patch.object(collect, "NPM_GLOBAL", False), \
                patch("sys.stdout", buf):
            self.assertEqual(0, collect.main(["--check", "--sbom"]))
        doc = json.loads(buf.getvalue())
        self.assertEqual([], sbom.validate_document(doc))
        names = [c["name"] for c in doc["components"]]
        self.assertEqual(names, ["half-cfg-pkg", "held-half-cfg", "held-pkg", "openssl"])
        self.assertNotIn("leftover-pkg", names)
        self.assertNotIn("purged-pkg", names)
        props = {p["name"]: p["value"] for p in doc["metadata"]["properties"]}
        self.assertEqual(props["components-deb"], "4")
        self.assertNotIn("incomplete-sources", props)
        depends_on = doc["dependencies"][0]["dependsOn"]
        self.assertIn("pkg:deb/ubuntu/held-pkg@2.4.1-1?arch=amd64", depends_on)
        self.assertIn("pkg:deb/ubuntu/half-cfg-pkg@1.2.3-4?arch=amd64", depends_on)
        self.assertIn("pkg:deb/ubuntu/held-half-cfg@5.0.0-1?arch=arm64", depends_on)

    def test_collect_sbom_inventory_handles_missing_tools_and_incomplete_sources(self):
        def missing_tools(cmd, **kw):
            raise FileNotFoundError(cmd[0])

        with patch.object(collect, "run", missing_tools), \
                patch.object(collect, "NPM_GLOBAL", True), \
                patch.object(collect, "NPM_PREFIXES", ()):
            deb, npm, incomplete, prefixes = collect.collect_sbom_inventory(strict=False)
        self.assertEqual((deb, npm, incomplete, prefixes), ([], [], [], 0))

        def broken_tools(cmd, **kw):
            return _done(2, "error")

        with patch.object(collect, "run", broken_tools), \
                patch.object(collect, "NPM_GLOBAL", True), \
                patch.object(collect, "NPM_PREFIXES", ()):
            deb, npm, incomplete, prefixes = collect.collect_sbom_inventory(strict=False)
        self.assertEqual(deb, [])
        self.assertEqual(npm, [])
        self.assertEqual(incomplete, ["dpkg-query", "npm"])
        self.assertEqual(prefixes, 0)
        with patch.object(collect, "run", broken_tools), self.assertRaises(RuntimeError):
            collect.collect_sbom_inventory(strict=True)

    def test_collect_main_publishes_sbom_and_respects_flags(self):
        reg = {"collected_at": "2026-12-22T10:00:00+00:00", "controls": []}
        inventory = ([("openssl", "3.0.1", "amd64")], [("example-tool", "1.0.0")], [], 1)
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            state_dir = root / "state"
            out_dir = root / "out"
            with patch.object(collect, "collect", return_value=reg), \
                    patch.object(collect, "collect_sbom_inventory", return_value=inventory), \
                    patch.object(collect, "os_distro", return_value="ubuntu"), \
                    patch.object(collect, "STATE", state_dir), \
                    patch.object(collect, "OUT", out_dir), \
                    patch.object(collect, "HISTORY", False), \
                    patch.object(collect, "OSCAL", False), \
                    patch.object(collect, "SBOM", True):
                buf = io.StringIO()
                with patch("sys.stdout", buf):
                    self.assertEqual(0, collect.main(["--check", "--sbom"]))
                self.assertFalse(state_dir.exists())
                checked = json.loads(buf.getvalue())
                self.assertEqual([], sbom.validate_document(checked))
                self.assertEqual(len(checked["components"]), 2)

                with patch("sys.stderr", io.StringIO()), self.assertRaises(SystemExit) as cm:
                    collect.main(["--check", "--oscal", "--sbom"])
                self.assertEqual(cm.exception.code, 2)

                with patch("sys.stdout", io.StringIO()):
                    self.assertEqual(0, collect.main([]))
                state_sbom = state_dir / sbom.OUTPUT_NAME
                out_sbom = out_dir / sbom.OUTPUT_NAME
                self.assertTrue(state_sbom.is_file())
                self.assertTrue(out_sbom.is_file())
                self.assertEqual(state_sbom.read_text(encoding="utf-8"), out_sbom.read_text(encoding="utf-8"))
                parsed = json.loads(out_sbom.read_text(encoding="utf-8"))
                self.assertEqual([], sbom.validate_document(parsed))
                reg_sha = hashlib.sha256((state_dir / "evidence-register.json").read_bytes()).hexdigest()
                props = {p["name"]: p["value"] for p in parsed["metadata"]["properties"]}
                self.assertEqual(props["register-sha256"], reg_sha)

            disabled_dir = root / "disabled"
            with patch.object(collect, "collect", return_value=reg), \
                    patch.object(collect, "STATE", disabled_dir), \
                    patch.object(collect, "OUT", disabled_dir), \
                    patch.object(collect, "HISTORY", False), \
                    patch.object(collect, "OSCAL", False), \
                    patch.object(collect, "SBOM", False), \
                    patch("sys.stdout", io.StringIO()):
                self.assertEqual(0, collect.main([]))
                self.assertFalse((disabled_dir / sbom.OUTPUT_NAME).exists())

    def test_sbom_cli_validate_passes_and_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            good = sbom.write_sbom(root, "2026-12-22T10:00:00Z", [("openssl", "3.0.1", "amd64")], [])
            with patch("sys.stdout", io.StringIO()):
                self.assertEqual(0, sbom.main(["--validate", str(good)]))
            bad = root / "bad.cdx.json"
            bad.write_text(json.dumps({"bomFormat": "wrong"}) + "\n", encoding="utf-8")
            with patch("sys.stderr", io.StringIO()):
                self.assertEqual(1, sbom.main(["--validate", str(bad)]))

    def test_sbom_contains_no_host_paths_or_hostnames(self):
        doc = sbom.build_sbom(
            "2026-12-22T10:00:00Z",
            [("openssl", "3.0.1", "amd64")],
            [("@example/tool", "1.0.0")],
            npm_prefixes_scanned=2,
            incomplete_sources=["npm"],
        )
        rendered = json.dumps(doc)
        for forbidden in ("/usr/local", "/" + "home/", "/" + "Users/", "." + "ts" + ".net"):
            self.assertNotIn(forbidden, rendered)

    def test_official_cyclonedx_16_json_schema_conformance(self):
        schema_dir = os.environ.get("CYCLONEDX_SCHEMA_DIR", "")
        if not schema_dir:
            self.skipTest("CYCLONEDX_SCHEMA_DIR not set (validated in CI against CycloneDX 1.6.2 schema)")
        import jsonschema  # type: ignore[import-untyped]
        from referencing import Registry, Resource  # type: ignore[import-untyped]

        base = Path(schema_dir)
        bom_schema = json.loads((base / "bom-1.6.schema.json").read_text(encoding="utf-8"))
        spdx_schema = json.loads((base / "spdx.schema.json").read_text(encoding="utf-8"))
        jsf_schema = json.loads((base / "jsf-0.82.schema.json").read_text(encoding="utf-8"))
        registry = Registry().with_resources(
            [
                ("http://cyclonedx.org/schema/spdx.schema.json", Resource.from_contents(spdx_schema)),
                ("http://cyclonedx.org/schema/jsf-0.82.schema.json", Resource.from_contents(jsf_schema)),
            ]
        )
        validator = jsonschema.Draft7Validator(bom_schema, registry=registry)
        synthetic_doc = sbom.build_sbom(
            "2026-12-22T10:00:00Z",
            [("openssl", "3.0.13-0ubuntu3.4", "amd64"), ("tzdata", "1:2026a-1", "all")],
            [("@example/cli", "0.1.0"), ("example-lib", "2.0.0")],
            distro="ubuntu",
            npm_prefixes_scanned=2,
            register_sha256="b" * 64,
        )
        sample_doc = json.loads((Path(__file__).resolve().parent / "sample" / "sbom.cdx.json").read_text(encoding="utf-8"))
        for label, doc in (("synthetic", synthetic_doc), ("sample", sample_doc)):
            with self.subTest(doc=label):
                self.assertEqual([], sbom.validate_document(doc))
                errors = sorted(validator.iter_errors(doc), key=lambda e: list(e.path))
                self.assertEqual(
                    [],
                    [f"{'/'.join(map(str, e.path))}: {e.message}" for e in errors],
                    f"{label} CycloneDX 1.6 SBOM failed schema validation",
                )


if __name__ == "__main__":
    unittest.main()
