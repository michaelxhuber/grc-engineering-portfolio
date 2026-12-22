from __future__ import annotations

import contextlib
import hashlib
import io
import json
import sys
import tempfile
import unittest
import urllib.parse
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from integrations import kaitosec_push as kp  # noqa: E402

# Built at runtime so no token-like literal lives in the repository.
KEY = "".join(["ks", "_", "live", "_", "x" * 24])
ORG = "-".join(["org", "dummy", "1234"])
BASE = "https://" + ".".join(["api", "example", "test"]) + "/v2/public"
UPLOAD_HOST = "https://" + ".".join(["files", "example", "test"])


class Fake:
    """Fake transport that mimics the KaitoSec endpoints used."""

    def __init__(self, reqs=None, existing_docs=None, existing_controls=None, upload_method="PUT"):
        self.calls: list[tuple[str, str, dict, bytes | None]] = []
        self.reqs = reqs if reqs is not None else []
        self.docs = existing_docs or []
        self.controls = existing_controls or []
        self.upload_method = upload_method
        self.n = 0

    def __call__(self, method, url, headers, body, timeout):
        assert timeout and timeout > 0
        self.calls.append((method, url, headers, body))
        u = urllib.parse.urlsplit(url)
        path = u.path.replace("/v2/public", "")
        if url.startswith(UPLOAD_HOST):
            return 200, b""
        j = json.loads(body) if body and headers.get("Content-Type") == "application/json" else None
        if (method, path) == ("GET", "/controls"):
            return self._ok({"items": self.controls, "nextCursor": None})
        if (method, path) == ("GET", "/requirements"):
            return self._ok({"items": self.reqs, "nextCursor": None})
        if (method, path) == ("GET", "/documents"):
            # Like the real list: no versions array.
            return self._ok({"items": [{k: v for k, v in d.items() if k != "versions"} for d in self.docs],
                             "nextCursor": None})
        if method == "GET" and path.startswith("/documents/"):
            doc = next((d for d in self.docs if d["id"] == path.rsplit("/", 1)[1]), None)
            return self._ok(doc) if doc else (404, b"{}")
        if (method, path) == ("GET", "/plan-entries"):
            return self._ok({"items": [], "nextCursor": None})
        if (method, path) == ("GET", "/links"):
            return self._ok({"links": [], "linkable": []})
        if (method, path) == ("POST", "/controls/bulk-upsert"):
            out = []
            for i, it in enumerate(j["controls"]):
                out.append({"outcome": "updated" if "id" in it else "created",
                            "record": {"id": it.get("id", f"c{i}"), "scopeId": "scope1"}})
            return self._ok(out)
        if (method, path) == ("POST", "/links"):
            return self._ok({"links": [], "linkable": []})
        if (method, path) == ("POST", "/documents/uploads"):
            self.n += 1
            up = {"method": "PUT", "url": f"{UPLOAD_HOST}/o/{self.n}", "headers": {"x-amz-test": "1"}}
            if self.upload_method == "POST":
                up = {"method": "POST", "url": f"{UPLOAD_HOST}/o/{self.n}", "fields": {"key": "k"}}
            return self._ok({"evidenceId": j.get("evidenceId") or f"e{self.n}",
                             "versionId": f"v{self.n}", "upload": up}, 201)
        if method == "POST" and path.endswith("/complete"):
            return self._ok({"links": []})
        if method == "POST" and path.endswith("/links"):
            return self._ok({"links": []})
        if (method, path) == ("POST", "/plan-entries/bulk-upsert"):
            return self._ok([{"outcome": "updated" if "id" in it else "created", "record": {"id": it.get("id", f"t{i}")}}
                             for i, it in enumerate(j["entries"])])
        return 404, b'{"error":"unexpected"}'

    @staticmethod
    def _ok(obj, status=200):
        return status, json.dumps(obj).encode()

    def find(self, method, suffix):
        return [c for c in self.calls if c[0] == method and urllib.parse.urlsplit(c[1]).path.endswith(suffix)]


def annex_reqs():
    codes = ["A.5.15", "A.5.18", "A.6.5", "A.8.2", "A.8.5", "A.8.8", "A.8.9", "A.8.13", "A.8.15", "A.8.32"]
    r = [{"id": f"r-{c}", "code": c, "catalog": {"adoptionId": "a", "title": "ISO/IEC 27001:2022"}}
         for c in codes]
    r += [{"id": f"g-{c}", "code": c[2:], "catalog": {"adoptionId": "g", "title": "ISO/IEC 27002:2022"}}
          for c in codes]
    r += [
        {"id": "gdpr32", "code": "Art. 32", "catalog": {"title": "DSGVO – Datenschutz-Grundverordnung"}},
    ] + [
        {"id": f"c5-{c}", "code": c, "catalog": {"title": "C5:2026"}}
        for c in ("IAM-04-02B", "IAM-04-03B", "OPS-08-01B", "PSS-02-03B", "OPS-14-01B", "IAM-02-01B",
                  "IAM-05-01B", "IAM-05-02B", "IAM-05-03B", "DEV-03-01B", "DEV-07-02B", "DEV-08-01B",
                  "OPS-08-04B", "OPS-27-03B", "OPS-28-01B", "OPS-26-05B", "OPS-26-02B")
    ] + [
        {"id": "bc85", "code": "8.5", "catalog": {"title": "ISO 22301"}},
    ]
    r.append({"id": "other", "code": "A.5.15", "catalog": {"adoptionId": "b", "title": "Other framework"}})
    return r


def make_client(fake):
    return kp.Client(BASE, KEY, ORG, fake)


class WorkbookTests(unittest.TestCase):
    def test_dry_run_plan_from_real_workbook(self):
        controls, findings = kp.load_workbook(ROOT)
        self.assertEqual(len(controls), 10)
        lines = kp.build_plan(controls, findings)
        self.assertEqual(sum(ln.startswith("control ") for ln in lines), 10)
        self.assertTrue(any("ITGC-ACC-01 <-> ISO/IEC 27001:2022 requirement A.5.15" in ln for ln in lines))
        self.assertTrue(any("ITGC-OPS-03 test result: lynis-result.json" in ln for ln in lines))
        self.assertFalse(any("EXC-01.md" in ln for ln in lines))
        self.assertEqual(sum(ln.startswith("task ") for ln in lines), len(findings))

    def test_dry_run_touches_no_network_and_no_credentials(self):
        buf = io.StringIO()
        called = []
        with contextlib.redirect_stdout(buf):
            rc = kp.main([], env={}, transport=lambda *a: called.append(a))
        self.assertEqual(rc, 0)
        self.assertEqual(called, [])
        self.assertIn("DRY RUN", buf.getvalue())

    def test_effectiveness_mapping(self):
        self.assertEqual(kp.effectiveness_for("PASS"), "effective")
        self.assertEqual(kp.effectiveness_for("EXCEPTION"), "partially_effective")
        self.assertEqual(kp.effectiveness_for("FAIL"), "ineffective")
        self.assertIsNone(kp.effectiveness_for("To test"))
        self.assertIsNone(kp.effectiveness_for("Pending run"))

    def test_missing_files_reported_and_paths_stay_relative(self):
        controls, findings = kp.load_workbook(ROOT)
        text = "\n".join(kp.build_plan(controls, findings))
        self.assertNotIn(str(ROOT), text)


class ListTests(unittest.TestCase):
    def test_a_list_that_is_cut_off_is_an_error(self):
        def pages(count):
            left = iter(range(count, 0, -1))
            return lambda *_: (200, json.dumps({"items": [{}], "nextCursor": "next" if next(left) > 1 else None}).encode())
        self.assertEqual(3, len(make_client(pages(3)).list_all("/controls", max_pages=3)))
        with self.assertRaisesRegex(kp.ApiError, "more than 3 pages"):
            make_client(pages(4)).list_all("/controls", max_pages=3)

    def test_a_bulk_answer_with_missing_results_is_an_error(self):
        def answers(body):
            return make_client(lambda *_: (200, json.dumps(body).encode()))
        good = [{"outcome": "created", "record": {"id": "a"}}, {"outcome": "updated", "record": {"id": "b"}}]
        items = [{"title": "first"}, {"id": "b"}]
        self.assertEqual(good, answers(good).bulk_upsert("/controls", "controls", items))
        for bad in ([{}, {}], good[::-1], good[:1] * 2, [None, good[1]], [dict(good[0], outcome="failed"), good[1]],
                    [dict(good[0], record={"id": "a", "title": "other"}), good[1]]):
            with self.subTest(bad=bad), self.assertRaises(kp.ApiError):
                answers(bad).bulk_upsert("/controls", "controls", items)
        for body in ([{}], [], {"items": [{}, {}]}):
            with self.subTest(body=body), self.assertRaisesRegex(kp.ApiError, "incomplete answer"):
                answers(body).bulk_upsert("/controls", "controls", [{}, {}])


    def test_require_complete_list_pages(self):
        for page in ({"items": []}, {"items": [{"title": "example"}]}, {"items": [{}], "nextCursor": None}):
            self.assertEqual(make_client(lambda *_, p=page: Fake._ok(p)).list_all("/controls"), page["items"])
        for page in ({}, {"items": [None]}, {"items": [], "nextCursor": False}, {"items": "[]"}, None):
            with self.subTest(page=page), self.assertRaises(kp.ApiError):
                make_client(lambda *_, p=page: Fake._ok(p)).list_all("/controls")

    def test_transport_refuses_redirects_without_sending_a_second_request(self):
        with patch.object(kp.urllib.request, "build_opener") as build:
            build.return_value.open.return_value.__enter__.return_value.status = 200
            kp.urllib_transport("GET", BASE, {}, None, 10)
            handler = build.call_args.args[0]()
            for code in (301, 302, 303, 307, 308):
                with self.subTest(code=code), self.assertRaises(kp.PushError):
                    handler.redirect_request(None, None, code, "", {}, UPLOAD_HOST)
                client = make_client(lambda *_, status=code: (status, b""))
                with self.assertRaises(kp.ApiError):
                    client.call("GET", "/controls")
                with self.assertRaises(kp.ApiError):
                    client.send_bytes({"url": UPLOAD_HOST}, b"sample", "text/plain", "sample.txt")


class MatchTests(unittest.TestCase):
    def test_requirement_matching(self):
        reqs = annex_reqs()
        self.assertEqual(kp.match_requirement(reqs, "A.5.15")["id"], "r-A.5.15")
        self.assertEqual(kp.match_requirement(reqs, "5.15")["id"], "r-A.5.15")
        self.assertIsNone(kp.match_requirement(reqs, "A.9.99"))
        other_only = [r for r in reqs if r["id"] == "other"]
        self.assertIsNone(kp.match_requirement(other_only, "A.5.15"))


class ApplyTests(unittest.TestCase):
    def setUp(self):
        self.controls, self.findings = kp.load_workbook(ROOT)

    def run_apply(self, fake, **kw):
        out: list[str] = []
        n, unmatched = kp.apply_push(make_client(fake), self.controls, self.findings,
                                     out=out.append, **kw)
        return n, unmatched, out

    def test_full_sequence_and_ids(self):
        fake = Fake(reqs=annex_reqs())
        n, unmatched, _ = self.run_apply(fake)
        self.assertEqual(n["created controls"], 10)
        self.assertEqual(unmatched, [])
        files = sum(len(c.files) for c in self.controls)
        self.assertGreater(files, 0)
        self.assertEqual(len(fake.find("POST", "/documents/uploads")), files)
        self.assertEqual(len(fake.find("POST", "/complete")), files)
        self.assertEqual(n["created evidence"], files)
        # requestUpload -> upload bytes -> complete, in that order for the first file
        order = [(c[0], urllib.parse.urlsplit(c[1]).path) for c in fake.calls
                 if "documents/uploads" in c[1] or c[1].startswith(UPLOAD_HOST)]
        self.assertEqual(order[0][1], "/v2/public/documents/uploads")
        self.assertTrue(order[1][1].startswith("/o/"))
        self.assertTrue(order[2][1].endswith("/complete"))
        req = json.loads(fake.find("POST", "/documents/uploads")[0][3])
        self.assertEqual(req["subject"]["kind"], "control")
        self.assertEqual(len(req["sha256"]), 64)
        # byte upload carries no API credentials to the storage host
        put = [c for c in fake.calls if c[1].startswith(UPLOAD_HOST)][0]
        self.assertNotIn("Authorization", put[2])
        self.assertEqual(put[2].get("x-amz-test"), "1")

    def test_titles_are_stable_and_rerun_versions_not_duplicates(self):
        fake = Fake(reqs=annex_reqs())
        self.run_apply(fake)
        titles = [json.loads(c[3])["title"] for c in fake.find("POST", "/documents/uploads")]
        self.assertEqual(len(titles), len(set(titles)))
        self.assertTrue(all(" test result: " in t or " exception write-up: " in t for t in titles))
        docs = [{"id": f"d{i}", "title": t, "versions": [], "currentVersionId": None}
                for i, t in enumerate(titles)]
        ctrls = [{"id": f"x{i}", "version": 3, "title": c.title, "customFields": {}}
                 for i, c in enumerate(self.controls)]
        fake2 = Fake(reqs=annex_reqs(), existing_docs=docs, existing_controls=ctrls)
        n, _, _ = self.run_apply(fake2)
        self.assertEqual(n["updated controls"], 10)
        self.assertNotIn("created evidence", n)
        for c in fake2.find("POST", "/documents/uploads"):
            body = json.loads(c[3])
            self.assertIn("evidenceId", body)
            self.assertNotIn("title", body)

    def test_post_multipart_upload(self):
        fake = Fake(reqs=annex_reqs(), upload_method="POST")
        self.run_apply(fake)
        post = [c for c in fake.calls if c[1].startswith(UPLOAD_HOST)][0]
        self.assertEqual(post[0], "POST")
        self.assertIn("multipart/form-data", post[2]["Content-Type"])
        self.assertIn(b'name="key"', post[3])
        self.assertIn(b'name="file"', post[3])

    def test_requirement_not_found_is_reported_and_run_continues(self):
        reqs = [r for r in annex_reqs() if r["code"] != "A.8.32"]
        fake = Fake(reqs=reqs)
        n, unmatched, _ = self.run_apply(fake)
        self.assertEqual(unmatched, ["ITGC-CHG-01 A.8.32"])
        self.assertIn("created evidence", n)

    def test_findings_become_tasks(self):
        fake = Fake(reqs=annex_reqs())
        self.run_apply(fake)
        body = json.loads(fake.find("POST", "/plan-entries/bulk-upsert")[0][3])
        e = {x["title"].split()[0]: x for x in body["entries"]}
        self.assertEqual(set(e), {f.finding_id for f in self.findings if not f.closed})
        f1 = e["F-01"]
        self.assertEqual(f1["kind"], "task")
        self.assertEqual(f1["subject"]["kind"], "control")
        self.assertTrue(f1["title"].startswith("F-01 ITGC-ACC-04: "))
        self.assertEqual(f1["dueOn"], "2027-06-05")

    def test_closed_findings_skipped(self):
        fake = Fake(reqs=annex_reqs())
        self.findings[0].closed = True
        n, _, _ = self.run_apply(fake)
        self.assertEqual(n["skipped closed findings"], 1)

    def test_missing_file_is_skipped(self):
        self.controls[0].missing = ["evidence/nope.json"]
        n, _, out = self.run_apply(Fake(reqs=annex_reqs()))
        self.assertEqual(n["skipped missing files"], 1)
        self.assertTrue(any("not found: evidence/nope.json" in ln for ln in out))

    def test_http_error_stops_with_truncated_body_no_key(self):
        def boom(method, url, headers, body, timeout):
            return 500, (b"x" * 5000) + KEY.encode()
        with self.assertRaises(kp.ApiError) as cm:
            kp.apply_push(make_client(boom), self.controls, self.findings, out=lambda s: None)
        msg = str(cm.exception)
        self.assertIn("HTTP 500", msg)
        self.assertLess(len(msg), 700)
        self.assertNotIn(KEY, msg)

    def test_headers_sent(self):
        fake = Fake(reqs=annex_reqs())
        self.run_apply(fake)
        h = fake.calls[0][2]
        self.assertEqual(h["Authorization"], f"Bearer {KEY}")
        self.assertEqual(h["x-organization-id"], ORG)
        self.assertEqual(h["KaitoSec-Version"], "2026-10-01")


class CliTests(unittest.TestCase):
    def run_main(self, argv, env, transport=None):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = kp.main(argv, env=env, transport=transport)
        return rc, out.getvalue(), err.getvalue()

    def test_missing_credentials_in_apply_mode(self):
        for argv in (["--apply"], ["--check"]):
            rc, out, err = self.run_main(argv, {}, transport=lambda *a: self.fail("network"))
            self.assertEqual(rc, 1)
            self.assertIn("KAITOSEC_API_KEY", err)
            self.assertIn("KAITOSEC_ORG_ID", err)

    def test_default_push_sends_no_custom_fields(self):
        fake = Fake(reqs=annex_reqs())
        env = {"KAITOSEC_API_KEY": KEY, "KAITOSEC_ORG_ID": ORG}
        rc, out, err = self.run_main(["--apply"], env, fake)
        self.assertEqual(rc, 0, err)
        bodies = [b for m, u, h, b in fake.calls if u.endswith("/controls/bulk-upsert")]
        self.assertTrue(bodies)
        for body in bodies:
            for item in json.loads(body)["controls"]:
                self.assertNotIn("customFields", item)
                self.assertIn("Latest workbook result", item["description"])

    def test_json_and_markdown_upload_as_text(self):
        self.assertEqual(kp.upload_name_and_type("cis-check-result.json"), ("cis-check-result.json.txt", "text/plain"))
        self.assertEqual(kp.upload_name_and_type("EXC-01.md"), ("EXC-01.md.txt", "text/plain"))
        self.assertEqual(kp.upload_name_and_type("ITGC-ACC-01.csv")[0], "ITGC-ACC-01.csv")

    def test_annex_match_prefers_27001_over_27002(self):
        reqs = [
            {"id": "r27002", "code": "5.15", "catalog": {"title": "ISO/IEC 27002:2022"}},
            {"id": "r27001", "code": "A.5.15", "catalog": {"title": "ISO/IEC 27001:2022"}},
        ]
        self.assertEqual(kp.match_requirement(reqs, "A.5.15")["id"], "r27001")
        self.assertIsNone(kp.match_requirement(reqs[:1], "A.5.15"))

    def test_mapped_framework_matches_exact_code_in_named_catalog(self):
        reqs = [
            {"id": "a", "code": "A.5.15", "catalog": {"title": "ISO/IEC 27001:2022"}},
            {"id": "b", "code": "5.15", "catalog": {"title": "ISO/IEC 27002:2022"}},
            {"id": "c", "code": "5.15", "catalog": {"title": "Other"}},
        ]
        self.assertEqual(kp.match_mapped(reqs, "ISO/IEC 27002", "5.15")["id"], "b")
        self.assertIsNone(kp.match_mapped(reqs, "ISO/IEC 27002", "5.16"))

    def test_workbook_loads_27002_mappings(self):
        controls, _ = kp.load_workbook()
        acc01 = next(c for c in controls if c.control_id == "ITGC-ACC-01")
        self.assertIn(("ISO/IEC 27002", "5.15"), acc01.mapped)

    def test_catalog_summary(self):
        lines = kp.catalog_summary([{"code": "A.5.15", "catalog": {"title": "ISO/IEC 27001:2022"}}])
        self.assertEqual(lines, ["catalog   ISO/IEC 27001:2022: 1 requirement(s), e.g. A.5.15"])

    def test_check_lists_codes_of_named_catalogs(self):
        fake = Fake(reqs=annex_reqs())
        lines = []
        kp.run_check(make_client(fake), "scp_test", out=lines.append, list_codes="27002")
        codes = [ln for ln in lines if ln.startswith("code ")]
        self.assertEqual(len(codes), 10)
        self.assertTrue(all("27002" in ln for ln in codes))

    def test_skip_unchanged_reads_versions_from_document(self):
        controls, findings = kp.load_workbook()
        docs = []
        for c in controls:
            for i, f in enumerate(c.files):
                name, _ = kp.upload_name_and_type(f.path.name)
                vid = f"v-{c.control_id}-{i}"
                docs.append({"id": f"d-{c.control_id}-{i}", "title": f.title, "currentVersionId": vid,
                             "versions": [{"id": vid, "fileName": name, "sizeBytes": f.path.stat().st_size,
                                           "sha256": hashlib.sha256(f.path.read_bytes()).hexdigest()}]})
        fake = Fake(reqs=annex_reqs(), existing_docs=docs)
        kp.apply_push(make_client(fake), controls, findings, skip_unchanged=True, out=lambda s: None)
        self.assertEqual(fake.find("POST", "/documents/uploads"), [])
        docs[0]["versions"][0]["sha256"] = docs[0]["versions"][0]["sha256"].upper()
        upper = Fake(reqs=annex_reqs(), existing_docs=docs)
        kp.apply_push(make_client(upper), controls, findings, skip_unchanged=True, out=lambda s: None)
        self.assertEqual(upper.find("POST", "/documents/uploads"), [])
        docs[0]["versions"][0]["sha256"] = "0" * 64
        del docs[1]["versions"][0]["sha256"]
        changed = Fake(reqs=annex_reqs(), existing_docs=docs)
        kp.apply_push(make_client(changed), controls, findings, skip_unchanged=True, out=lambda s: None)
        self.assertEqual(len(changed.find("POST", "/documents/uploads")), 2)

    def test_exception_writeup_goes_into_task_note(self):
        _, findings = kp.load_workbook()
        f01 = next(f for f in findings if f.finding_id == "F-01")
        self.assertIn("Expected: permitrootlogin no", f01.note)
        self.assertIn("## Management response and remediation", f01.note)
        self.assertNotIn("<!--", f01.note)
        self.assertLessEqual(max(len(f.note) for f in findings), 2000)

    def _plan_with_existing_tasks(self, reset):
        controls, findings = kp.load_workbook()
        fake = Fake(reqs=annex_reqs())
        existing = [{"id": f"p{i}", "version": 1, "title": f.title} for i, f in enumerate(findings)]
        orig = fake.__call__

        def call(method, url, headers, body, timeout):
            if method == "GET" and urllib.parse.urlsplit(url).path.endswith("/plan-entries"):
                fake.calls.append((method, url, headers, body))
                return 200, json.dumps({"items": existing, "nextCursor": None}).encode()
            return orig(method, url, headers, body, timeout)

        kp.apply_push(make_client(call), controls, findings, reset_task_notes=reset, out=lambda s: None)
        return fake.find("POST", "/plan-entries/bulk-upsert")

    def test_existing_tasks_are_kept(self):
        self.assertEqual(self._plan_with_existing_tasks(reset=False), [])

    def test_reset_task_notes_overwrites(self):
        sent = self._plan_with_existing_tasks(reset=True)
        self.assertEqual(len(sent), 1)
        self.assertTrue(all("id" in e for e in json.loads(sent[0][3])["entries"]))

    def test_org_id_without_key_is_refused(self):
        rc, out, err = self.run_main(["--check"], {"KAITOSEC_ORG_ID": ORG}, transport=lambda *a: self.fail("network"))
        self.assertEqual(rc, 1)
        self.assertIn("KAITOSEC_API_KEY", err)

    def test_key_never_in_output_and_default_base_url(self):
        fake = Fake(reqs=annex_reqs())
        rc, out, err = self.run_main(["--apply"], {"KAITOSEC_API_KEY": KEY, "KAITOSEC_ORG_ID": ORG}, fake)
        self.assertEqual(rc, 0)
        self.assertNotIn(KEY, out + err)
        self.assertNotIn(ORG, out + err)
        self.assertTrue(fake.calls[0][1].startswith(kp.DEFAULT_BASE_URL))
        self.assertEqual(kp.DEFAULT_BASE_URL, "https://demo.kaitosec.app/v2/public")

    def test_base_url_from_env(self):
        fake = Fake(reqs=annex_reqs())
        env = {"KAITOSEC_API_KEY": KEY, "KAITOSEC_ORG_ID": ORG, "KAITOSEC_BASE_URL": BASE}
        self.run_main(["--check"], env, fake)
        self.assertTrue(fake.calls[0][1].startswith(BASE))

    def test_check_mode_is_read_only(self):
        fake = Fake(reqs=annex_reqs())
        env = {"KAITOSEC_API_KEY": KEY, "KAITOSEC_ORG_ID": ORG}
        rc, out, err = self.run_main(["--check", "--scope-id", "scope1"], env, fake)
        self.assertEqual(rc, 0)
        self.assertTrue(all(c[0] == "GET" for c in fake.calls))
        self.assertIn("auth      OK", out)
        self.assertIn("Annex A requirements visible: 10", out)
        self.assertNotIn(KEY, out + err)

    def test_check_mode_without_framework(self):
        fake = Fake(reqs=[])
        env = {"KAITOSEC_API_KEY": KEY, "KAITOSEC_ORG_ID": ORG}
        rc, out, _ = self.run_main(["--check", "--scope-id", "s"], env, fake)
        self.assertEqual(rc, 2)
        self.assertIn("visible: 0", out)

    def test_dry_run_with_temp_workbook_copy(self):
        with tempfile.TemporaryDirectory() as d:
            wb = Path(d) / "workbook"
            wb.mkdir()
            (wb / "controls.csv").write_text(
                "control_id,domain,control_statement,objective,annex_a,isms_criteria,test_type,procedure,"
                "population,sample_method,sample_size,pass_fail_rule,automation,result,evidence_ref,exception_id\n"
                "ITGC-X-01,D,Statement.,Obj.,A.5.1,Crit,T,Proc,P,M,1,Rule,Manual,PASS,evidence/a.txt,\n",
                encoding="utf-8")
            (wb / "findings-log.csv").write_text(
                "finding_id,control_id,date_found,severity,condition,status,exception_ref,owner,due_date\n",
                encoding="utf-8")
            controls, _ = kp.load_workbook(Path(d))
            self.assertEqual(controls[0].effectiveness, "effective")
            self.assertEqual(controls[0].missing, ["evidence/a.txt"])


if __name__ == "__main__":
    unittest.main()
