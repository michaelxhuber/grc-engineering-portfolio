"""Outside timestamps and the locked copy (evidence_copy.py, evidence_proof.py): change either side and expect a finding.

The timestamp service and the storage are small local servers. The service signs with OpenSSL and its own test certificate.
"""
import contextlib
import datetime as dt
import hashlib
import io
import json
import shutil
import subprocess
import tempfile
import threading
import unittest
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch

import collect
import evidence_copy as ec
import evidence_proof as proof
import evidence_records as er
from synthetic_host import NOW, SyntheticHost

CONFIG = """
[req]
distinguished_name = dn
prompt = no
[dn]
CN = Example timestamp service
[ca]
basicConstraints = critical,CA:TRUE
[tsa]
extendedKeyUsage = critical,timeStamping
[service]
serial = {folder}/serial
signer_digest = sha256
default_policy = 1.2.3.4
digests = sha256
"""


class TimestampService:
    """Certificates and `openssl ts -reply`, which signs with the real time."""

    def __init__(self, folder):
        self.folder = folder
        self.config, self.roots = folder / "config", folder / "roots.pem"
        self.config.write_text(CONFIG.format(folder=folder))
        self.openssl("req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", "ca.key", "-out", "roots.pem", "-days", "2",
                     "-config", "config", "-extensions", "ca")
        self.openssl("req", "-newkey", "rsa:2048", "-nodes", "-keyout", "tsa.key", "-out", "tsa.csr", "-config", "config")
        self.openssl("x509", "-req", "-in", "tsa.csr", "-CA", "roots.pem", "-CAkey", "ca.key", "-CAcreateserial", "-days", "1",
                     "-out", "tsa.pem", "-extfile", "config", "-extensions", "tsa")

    def openssl(self, *args):
        subprocess.run(["openssl", *args], cwd=self.folder, check=True, capture_output=True)

    def answer(self, query):
        (self.folder / "query").write_bytes(query)
        self.openssl("ts", "-reply", "-config", "config", "-section", "service", "-queryfile", "query", "-signer", "tsa.pem",
                     "-inkey", "tsa.key", "-chain", "roots.pem", "-out", "reply")
        return (self.folder / "reply").read_bytes()


def der(tag, content):
    size = len(content)
    length = bytes([size]) if size < 128 else bytes([0x82, size >> 8, size & 255])
    return bytes([tag]) + length + content


def with_status_text(reply, text):
    """The same signed token with another status text, which the service doesn't sign."""
    def content(data):  # of the first element, and what follows it
        extra = data[1] & 127 if data[1] & 128 else 0
        size = int.from_bytes(data[2:2 + extra], "big") if extra else data[1]
        return data[2 + extra:2 + extra + size], data[2 + extra + size:]
    token = content(content(reply)[0])[1]
    return der(0x30, der(0x30, b"\x02\x01\x00" + der(0x30, der(0x0c, text.encode()))) + token)


class Outside(BaseHTTPRequestHandler):
    """POST asks for a timestamp. GET and PUT are the storage, which behaves like R2 with a bucket lock."""

    def log_message(self, *_):
        pass

    def reply(self, status, body=b""):
        self.send_response(status)
        if status == 302:
            self.send_header("Location", "/elsewhere")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def body(self):
        return self.rfile.read(int(self.headers["Content-Length"]))

    def do_POST(self):
        query = self.body()
        self.reply(self.server.service_status, self.server.fake_reply or self.server.service.answer(query))

    def do_PUT(self):
        key, data, server = urllib.parse.unquote(self.path).split("/", 2)[2], self.body(), self.server
        if server.put_status:
            return self.reply(server.put_status)
        if self.headers["x-amz-content-sha256"] != hashlib.sha256(data).hexdigest() or self.headers["If-None-Match"] != "*":
            return self.reply(400)
        if key in server.objects:
            if key in server.unlocked:
                return self.reply(412, b"<Error><Code>PreconditionFailed</Code></Error>")
            return self.reply(409, b"<Error><Code>ObjectLockedByBucketPolicy</Code></Error>")
        server.objects[key] = data
        return self.reply(200)

    def do_GET(self):
        server = self.server
        if server.list_status != 200:
            return self.reply(server.list_status)
        query = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(self.path).query))
        start = int(query.get("continuation-token", "0"))
        keys = sorted(server.objects)
        rows = "".join(f"<Contents><Key>{key}</Key><ETag>&quot;{ec.md5(server.objects[key])}&quot;</ETag></Contents>"
                       for key in keys[start:start + 5])  # small pages
        more = start + 5 < len(keys)
        token = f"<NextContinuationToken>{start + 5}</NextContinuationToken>" if more else ""
        return self.reply(200, (f'<ListBucketResult xmlns="http://s3.amazonaws.com/doc/2006-03-01/">{rows}'
                                f"<IsTruncated>{str(more).lower()}</IsTruncated>{token}</ListBucketResult>").encode())


class CopyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.service = TimestampService(Path(tmp.name))

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.state, self.stamp, self.copy = self.dir / "state", self.dir / "copy.json", self.dir / "copy"
        self.state.mkdir()
        self.now = dt.datetime.now(dt.timezone.utc)
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Outside)
        for name, value in {"service": self.service, "service_status": 200, "fake_reply": None, "put_status": None,
                            "list_status": 200, "objects": {}, "unlocked": set()}.items():
            setattr(self.server, name, value)
        # shutdown() waits for the next poll. The default of 0.5 seconds was most of the time of these tests.
        threading.Thread(target=self.server.serve_forever, args=(0.01,), daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        for target, values in ((ec, {"URLS": (self.url,), "ROOTS": str(self.service.roots), "ENDPOINT": self.url,
                                     "BUCKET": "example-evidence", "KEY_ID": "example", "SECRET": "example"}),
                               (collect, {"STATE": self.state})):
            patcher = patch.multiple(target, **values)
            patcher.start()
            self.addCleanup(patcher.stop)
        for days in range(8, 0, -1):
            self.store(days)

    def store(self, days, content=None):
        when = self.now - dt.timedelta(days=days)
        self.assertTrue(er.store(self.state / "records", content or b'{"day": %d}\n' % days, when))

    def name(self, days, suffix=".json"):
        return f"{self.now - dt.timedelta(days=days):%Y-%m-%d}{suffix}"

    def run_copy(self, ok=True, part=""):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err, \
                patch.object(ec, "settings_problem", lambda: None):
            code = ec.main(["--stamp", str(self.stamp)])
        self.assertEqual(0 if ok else 1, code, err.getvalue())
        self.assertIn(part, err.getvalue())
        return json.loads(self.stamp.read_text())

    def download(self):
        shutil.rmtree(self.copy, ignore_errors=True)
        for key, data in self.server.objects.items():
            path = self.copy / key
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)

    def audit(self, ok, *parts, state=True, **options):
        self.download()
        lines, found = proof.check(self.copy, self.service.roots, self.state if state else None, **options)
        self.assertEqual(ok, found, lines)
        for part in parts:
            self.assertIn(part, "\n".join(lines))

    def change_record(self, days):
        path = self.state / "records" / self.name(days)
        path.chmod(0o640)
        path.write_text("{}")

    def rebuild(self, change=None):
        """What somebody with root rights can do: write all records and the index again."""
        shutil.rmtree(self.state / "records")
        for days in range(8, 0, -1):
            self.store(days, b"{}" if days == change else None)

    # The run on the system

    def test_the_first_run_copies_everything_and_the_next_one_only_new_records(self):
        result = self.run_copy()
        self.assertEqual((8, 1, True), (result["records"], result["timestamps"], result["copied"]))
        self.assertEqual(8 + 8 + 1, len(self.server.objects))
        before = dict(self.server.objects)
        self.run_copy()
        self.assertEqual(before, self.server.objects)
        self.assertEqual(["records"], [path.name for path in self.state.iterdir()])  # read access is enough
        self.store(0)
        self.run_copy()
        self.assertEqual(3, len(self.server.objects) - len(before))
        self.assertEqual(before, {key: self.server.objects[key] for key in before})

    def test_a_rebuilt_index_is_found(self):
        first = self.run_copy()
        self.rebuild(change=3)
        result = self.run_copy(False, "REBUILT")
        self.assertEqual(first["link"], result["link"])  # the next run finds it again
        self.stamp.unlink()  # somebody also removes the last result
        self.run_copy(False, "DIFFERENT IN THE COPY")

    def test_removed_newest_records_are_found(self):
        self.run_copy()
        index = self.state / "records" / er.INDEX
        index.write_bytes(b"".join(index.read_bytes().splitlines(keepends=True)[:-1]))
        (self.state / "records" / self.name(1)).unlink()
        self.run_copy(False, "REBUILT")
        self.stamp.unlink()
        self.run_copy(False, f"ONLY IN THE COPY: records/{self.name(1)}")

    def test_a_changed_record_is_never_copied(self):
        self.change_record(1)
        self.run_copy(False, "CHANGED")
        self.assertEqual({}, self.server.objects)

    def test_a_record_that_is_missing_before_its_first_copy_is_found(self):
        path = self.state / "records" / self.name(1)
        good = path.read_bytes()
        path.unlink()
        for bucket in ("", "example-evidence"):
            with patch.object(ec, "BUCKET", bucket):
                result = self.run_copy(False, f"MISSING HERE: {self.name(1)}")
            self.assertEqual((False, None), (result["copied"], result["link"]))
        self.assertIn(f"records/{self.name(2)}", self.server.objects)  # the others are safe
        path.write_bytes(good)  # somebody finds it in a backup
        self.run_copy()
        self.assertEqual(good, self.server.objects[f"records/{self.name(1)}"])

    def test_an_object_that_differs_or_disappears_is_found(self):
        self.run_copy()
        key = f"records/{self.name(4)}"
        good = self.server.objects[key]
        self.server.objects[key] = b"{}"
        self.run_copy(False, f"DIFFERENT IN THE COPY: {key}")
        del self.server.objects[key]
        self.run_copy(False, f"MISSING IN THE COPY: {key}")
        self.assertNotIn(key, self.server.objects)  # a silent repair would hide it
        self.server.objects[key] = good
        self.run_copy()
        self.server.objects["records/2020-01-01.json"] = b"{}"
        self.run_copy(False, "ONLY IN THE COPY: records/2020-01-01.json")

    def test_storage_without_a_lock_fails(self):
        self.run_copy()
        for key in (f"index/{self.name(8, '.jsonl')}", f"index/{self.name(1, '.jsonl')}",  # a short lock covers only the newest ones
                    f"records/{self.name(8)}", f"records/{self.name(1)}", f"timestamps/{self.name(1, '')}.127.0.0.1.tsr"):
            self.server.unlocked = {key}
            self.run_copy(False, f"NOT LOCKED: {key}")
        # After the retention period, a record may lose its lock. The index and the timestamps prove the later records.
        with patch.object(collect, "RECORDS_KEEP_DAYS", 0.5):  # every record is older
            self.server.unlocked = {f"records/{self.name(8)}"}
            self.run_copy()
            for key in (f"index/{self.name(8, '.jsonl')}", f"timestamps/{self.name(1, '')}.127.0.0.1.tsr"):
                self.server.unlocked = {key}
                self.run_copy(False, f"NOT LOCKED: {key}")
        self.server.unlocked = set()
        self.run_copy()

    def test_after_the_retention_period_the_copy_may_have_more_or_less(self):
        self.run_copy()
        (self.state / "records" / self.name(8)).unlink()
        self.run_copy(False, "ONLY IN THE COPY")
        with patch.object(collect, "RECORDS_KEEP_DAYS", 7.5):
            self.run_copy()
            del self.server.objects[f"records/{self.name(8)}"]
            self.run_copy()
            self.assertNotIn(f"records/{self.name(8)}", self.server.objects)
            options = {"max_delay_hours": 24 * 9}
            self.audit(True, f"deleted after the retention period: {self.name(8)}", keep_days=8, **options)
            self.audit(False, f"MISSING IN THE COPY: {self.name(8)}", keep_days=9, **options)
            self.audit(False, f"MISSING IN THE COPY: {self.name(8)}", **options)
            self.audit(True, f"deleted on the system after the retention period: {self.name(8)}", keep_days=8, **options)
            self.audit(False, f"MISSING ON THE SYSTEM: {self.name(8)}", keep_days=9, **options)
            self.audit(False, f"MISSING ON THE SYSTEM: {self.name(8)}", **options)
            del self.server.objects[f"index/{self.name(8, '.jsonl')}"]  # without it nobody can check the later ones
            self.run_copy(False, f"MISSING IN THE COPY: index/{self.name(8, '.jsonl')}")

    def test_storage_that_refuses_or_answers_nonsense_fails(self):
        for status in (302, 403, 500):
            self.server.list_status = status
            self.run_copy(False, f"HTTP {status}")
        self.server.list_status, self.server.put_status = 200, 403
        self.run_copy(False, "not copied")
        self.assertEqual({}, self.server.objects)
        self.server.put_status = None
        for body in (b"", b"<html/>", b"<ListBucketResult><IsTruncated>true</IsTruncated></ListBucketResult>"):
            with patch.object(ec, "send", lambda request, body=body: (200, body)), patch.object(ec, "URLS", ()):
                self.run_copy(False, "no copy")
        self.run_copy()

    def test_a_service_without_a_usable_timestamp_fails(self):
        self.server.service_status = 503
        self.run_copy(False, "HTTP 503")
        self.server.service_status = 200
        wrong = self.service.folder / "other"
        proof.openssl("-query", "-digest", "0" * 64, "-sha256", "-cert", "-out", wrong)
        for reply in (b"x", self.service.answer(wrong.read_bytes())):
            self.server.fake_reply = reply
            self.run_copy(False, "no timestamp")
        self.server.fake_reply = None
        with tempfile.TemporaryDirectory() as tmp, patch.object(ec, "ROOTS", str(TimestampService(Path(tmp)).roots)):
            self.run_copy(False, "no timestamp")  # signed by a service that isn't approved
        with patch.object(ec, "CLOCK_TOLERANCE", dt.timedelta(seconds=-1)):
            self.run_copy(False, "clock")
        self.assertFalse((self.dir / "timestamps").exists())

    def test_one_of_two_services_is_enough_and_the_other_one_is_named(self):
        with patch.object(ec, "URLS", (self.url, "http://localhost:1/")):
            result = self.run_copy(True, "no timestamp from localhost")
        self.assertEqual((True, 1), (result["ok"], result["timestamps"]))

    def test_each_part_works_without_the_other(self):
        with patch.object(ec, "BUCKET", ""):
            self.assertEqual((1, False), (self.run_copy()["timestamps"], self.run_copy()["copied"]))
        self.assertEqual({}, self.server.objects)
        with patch.object(ec, "URLS", ()):
            result = self.run_copy()
        self.assertEqual((0, True), (result["timestamps"], result["copied"]))

    def test_an_unreadable_last_result_stays(self):
        for text in ("", "{}", "[]", '{"link": "x"}'):
            self.stamp.write_text(text)
            with contextlib.redirect_stderr(io.StringIO()) as err, patch.object(ec, "settings_problem", lambda: None):
                self.assertEqual(1, ec.main(["--stamp", str(self.stamp)]))
            self.assertIn("unreadable", err.getvalue())
            self.assertEqual(text, self.stamp.read_text())

    def test_a_broken_index_fails(self):
        (self.state / "records" / er.INDEX).write_text("x\n")
        self.run_copy(False, "index unusable")

    def test_settings(self):
        good = {"URLS": ("https://example.org",), "ROOTS": str(self.service.roots), "ENDPOINT": "https://example.org"}
        for change, part in (({}, None), ({"URLS": (), "BUCKET": ""}, "or both"), ({"URLS": ("file:///etc/passwd",)}, "http"),
                             ({"URLS": ("https://example.org/a", "https://example.org/b")}, "twice"), ({"ROOTS": ""}, "ROOTS"),
                             ({"ROOTS": "/nowhere"}, "ROOTS"), ({"ENDPOINT": "http://example.org"}, "https"),
                             ({"SECRET": ""}, "SECRET"), ({"KEY_ID": ""}, "KEY_ID")):
            with self.subTest(change=change), patch.multiple(ec, **{**good, **change}):
                self.assertIn(part, ec.settings_problem()) if part else self.assertIsNone(ec.settings_problem())

    def test_the_signature_matches_an_independent_program(self):
        settings = {"ENDPOINT": "https://example.eu.r2.cloudflarestorage.com", "KEY_ID": "EXAMPLEKEYID", "SECRET": "example-secret-value"}
        with patch.multiple(ec, **settings, send=lambda request: request):
            request = ec.Storage().request("PUT", "records/2026-01-15.json", body=b"abc", headers={"if-none-match": "*"},
                                           now="20260115T040000Z")
        # Calculated once with botocore, the library of AWS.
        self.assertTrue(request.get_header("Authorization").endswith("Signature=b6cbd4945338cdd7e02b6e64c140130e5e10c290a0e229c4229940741fe356cf"), request.get_header("Authorization"))

    # The check on another machine

    def test_an_unchanged_copy_passes(self):
        self.run_copy()
        self.audit(False, "LATE")  # the first timestamp can't prove when the earlier records were written
        self.audit(True, "8 records", "2 with an outside timestamp", "UNCHANGED", since=self.name(1, ""), max_delay_hours=49)  # not 48, or a slow run is too late
        self.audit(True, "Not compared with the system", state=False, since=self.name(1, ""))
        self.audit(True, "8 with an outside timestamp", max_delay_hours=24 * 9)

    def test_the_audit_finds_each_change(self):
        self.run_copy()
        options = {"max_delay_hours": 24 * 9}
        self.change_record(3)
        self.audit(False, f"CHANGED ON THE SYSTEM: {self.name(3)}", **options)
        self.rebuild(change=3)
        self.audit(False, f"CHANGED ON THE SYSTEM: the index differs from {self.name(3)}", **options)
        self.rebuild()
        index = self.state / "records" / er.INDEX
        index.write_bytes(b"".join(index.read_bytes().splitlines(keepends=True)[:-2]))
        self.audit(False, f"REMOVED FROM THE SYSTEM: the index differs from {self.name(2)}", **options)
        self.rebuild()
        self.audit(True, **options)
        good = dict(self.server.objects)
        for change, part in (({f"records/{self.name(5)}": b"{}"}, "CHANGED IN THE COPY"),
                             ({f"records/{self.name(5)}": None}, "MISSING IN THE COPY"),
                             ({"records/2020-01-01.json": b"{}"}, "NOT IN THE INDEX"),
                             ({f"timestamps/{self.name(1, '')}.127.0.0.1.tsr": b"x"}, "BAD TIMESTAMP"),
                             ({f"timestamps/{self.name(1, '')}.127.0.0.1.tsr": None}, "NO TIMESTAMP"),
                             ({"timestamps/2020-01-01.example.org.tsr": b"x"}, "TIMESTAMP WITHOUT A RECORD")):
            with self.subTest(part):
                self.server.objects = {key: data for key, data in {**good, **change}.items() if data is not None}
                self.audit(False, part, **options)
        self.server.objects = {key: data for key, data in good.items() if key != f"index/{self.name(5, '.jsonl')}"}
        with self.assertRaises(ValueError):
            self.audit(False, **options)
        moved = {**good, f"timestamps/{self.name(2, '')}.127.0.0.1.tsr": good[f"timestamps/{self.name(1, '')}.127.0.0.1.tsr"]}
        self.server.objects = moved  # a timestamp of another day
        self.audit(False, "BAD TIMESTAMP", **options)

    def test_only_the_signed_time_counts(self):
        """Somebody writes an earlier time into the part of a genuine timestamp that isn't signed."""
        self.run_copy()
        key = f"timestamps/{self.name(1, '')}.127.0.0.1.tsr"
        path, link = self.dir / "changed.tsr", json.loads(self.stamp.read_text())["link"]
        path.write_bytes(self.server.objects[key])
        signed = proof.token_time(path, self.service.roots, link)
        earlier = self.now - dt.timedelta(minutes=30)  # the test certificate must be valid then, or the signature fails anyway
        for text in ("ok", f"ok\nTime stamp: {earlier:%b %d %H:%M:%S %Y} GMT\n", "ok\nTime stamp: Jan  1 00:00:00 2020 GMT\n"):
            with self.subTest(text):
                path.write_bytes(with_status_text(self.server.objects[key], text))
                shown = proof.openssl("-reply", "-in", path, "-text").stdout
                self.assertIn(text.strip(), shown)  # openssl accepts the changed reply
                self.assertEqual(signed, proof.token_time(path, self.service.roots, link))

    def test_records_that_are_not_in_the_copy_yet(self):
        self.run_copy()
        self.store(0)
        self.audit(True, f"NOT IN THE COPY: {self.name(0)}", max_delay_hours=24 * 9)
        path = self.state / "records" / self.name(0)  # nobody outside has it, but its own index does
        good = path.read_bytes()
        path.unlink()
        self.audit(False, f"MISSING ON THE SYSTEM: {self.name(0)}", max_delay_hours=24 * 9)
        path.write_bytes(b"{}")
        self.audit(False, f"CHANGED ON THE SYSTEM: {self.name(0)}", max_delay_hours=24 * 9)
        path.unlink()
        (self.dir / "elsewhere").write_bytes(good)
        path.symlink_to(self.dir / "elsewhere")
        self.audit(False, f"CHANGED ON THE SYSTEM: {self.name(0)}", max_delay_hours=24 * 9)
        shutil.rmtree(self.state / "records")
        for days in range(8, 0, -1):
            self.store(days)
        self.server.objects = {key: data for key, data in self.server.objects.items() if self.name(1, "") not in key}
        self.server.objects = {key: data for key, data in self.server.objects.items() if self.name(2, "") not in key}
        self.server.objects = {key: data for key, data in self.server.objects.items() if self.name(3, "") not in key}
        self.audit(False, f"NOT IN THE COPY: {self.name(3)}", max_delay_hours=36)

    def test_a_copy_that_stopped_is_found_without_newer_records(self):
        self.run_copy()
        self.store(0)
        later = {"since": self.name(1, ""), "as_of": self.now + dt.timedelta(days=10)}
        self.audit(False, f"NOT IN THE COPY: {self.name(0)}", "OLD COPY", **later)
        self.audit(False, "OLD COPY", state=False, **later)
        self.audit(True, f"NOT IN THE COPY: {self.name(0)}", since=self.name(1, ""), as_of=self.now + dt.timedelta(hours=20))

    def test_the_earliest_later_timestamp_counts(self):
        times = {1: [NOW], 3: [NOW + dt.timedelta(days=2), NOW + dt.timedelta(days=1)]}
        self.assertEqual([NOW, NOW, NOW + dt.timedelta(days=1), NOW + dt.timedelta(days=1), None], proof.proven([{}] * 5, times))

    def test_a_record_that_claims_a_time_after_its_timestamp_fails(self):
        self.store(0)
        self.run_copy()
        with patch.object(proof, "CLOCK_TOLERANCE", dt.timedelta(days=-1)):
            self.audit(False, "WRONG TIME", max_delay_hours=24 * 9)

    def test_command_line(self):
        self.run_copy()
        self.download()
        args = ["--copy", str(self.copy), "--roots", str(self.service.roots)]
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(1, proof.main(args))
            self.assertEqual(0, proof.main([*args, "--max-delay-hours", "300"]))
            self.assertEqual(0, proof.main([*args, "--max-delay-hours", "300", "--keep-days", "7", "--as-of", self.name(0, "")]))
            self.assertEqual(1, proof.main(["--copy", str(self.dir / "nothing"), "--roots", str(self.service.roots)]))
        self.assertIn("CAN'T CHECK", out.getvalue())
        for option, wrong in (("--max-delay-hours", "0"), ("--max-delay-hours", "nan"), ("--max-delay-hours", "inf"), ("--keep-days", "0"),
                              ("--as-of", self.name(-1, "")), ("--as-of", "yesterday")):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                proof.main([*args, option, wrong])
        self.assertEqual(dt.datetime(2026, 1, 16, tzinfo=dt.timezone.utc), proof.end_of_day("2026-01-15"))


class CollectorTests(unittest.TestCase):
    """What A.5.28 says about the result of evidence_copy.py."""

    def setUp(self):
        self.host = SyntheticHost()
        self.host.__enter__()
        self.addCleanup(self.host.__exit__)
        self.stamp = self.host.dir / "copy.json"
        patcher = patch.object(collect, "COPY_STAMP", str(self.stamp))
        patcher.start()
        self.addCleanup(patcher.stop)
        entries, newest = er.read_index(self.host.dir / "state/records")
        self.chain = proof.links(entries, newest)

    def assert_result(self, status, part, **change):
        good = {"schema": 1, "ok": True, "generated_at": (NOW - dt.timedelta(hours=20)).isoformat(), "records": 40,
                "link": self.chain[-1], "timestamps": 2, "copied": True, "problems": []}
        self.stamp.write_text(json.dumps({**good, **change}))
        self.check(status, part)

    def check(self, status, part):
        row = next(row for row in collect.collect()["controls"] if row["control"] == "A.5.28")
        self.assertEqual(status, row["status"], row["detail"])
        self.assertIn(part, row["detail"])

    def test_results(self):
        self.check("fail", "missing")
        self.assert_result("pass", "timestamped by 2 outside services and copied to locked storage 20 hours ago")
        self.assert_result("pass", "copied", link=self.chain[-2])  # today's record is copied after this run
        self.assert_result("pass", "timestamped", copied=False)
        self.assert_result("pass", "copied to locked storage", timestamps=0)
        self.assert_result("stale", "TOO OLD", generated_at=(NOW - dt.timedelta(hours=49)).isoformat())
        self.assert_result("fail", "implausible", generated_at=(NOW + dt.timedelta(hours=1)).isoformat())
        self.assert_result("fail", "implausible", generated_at="x")
        self.assert_result("fail", "FAILED", ok=False)
        self.assert_result("fail", "FAILED", ok=1)
        self.assert_result("fail", "FAILED", timestamps=0, copied=False)
        self.assert_result("fail", "ANOTHER INDEX", link="0" * 64)
        self.assert_result("fail", "ANOTHER INDEX", link=None)
        for change in ({"schema": 2}, {"schema": True}, {"timestamps": "2"}, {"timestamps": None}):
            self.assert_result("fail", "unknown format", **change)
        for text in ("", "[]", "{}", '"x"'):
            self.stamp.write_text(text)
            self.check("fail", "malformed")
        self.stamp.unlink()
        self.stamp.symlink_to(self.host.dir / "backup.json")
        self.check("fail", "not a regular file")

    def test_without_the_setting_the_detail_says_so(self):
        with patch.object(collect, "COPY_STAMP", ""):
            self.check("pass", "no outside copy configured")


if __name__ == "__main__":
    unittest.main()
