"""Put personal data in a temporary repository and expect the check to notice.

The values are invented. They are put together here, so that this file passes the check itself.
"""
import contextlib
import gzip
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
import unittest
from unittest import mock
import zipfile
import zlib

from tools import personal_data_check as check

AT = "@"
MAIL = "anna.muster" + AT + "firma.de"
IBAN = "DE89 3704 0044 " + "0532 0130 00"  # the example of the IBAN registry
CARD = "4111 1111 " + "1111 1111"  # a test number of the card schemes
PHONES = ["+49 30 " + "901820", "+49 (0)171 " + "1234567", "0049-30-" + "901820", "Tel.: 030 " + "901820",
          "Phone: (030) " + "90 18 20", "+1 (202) " + "456-1111", "+4930" + "901820"]


def kinds(text):
    return [kind for _, kind, _ in check.find(text)]


class PatternTests(unittest.TestCase):
    def test_personal_data_is_found(self):
        cases = {check.EMAIL: [MAIL, MAIL.upper(), f"<{MAIL}>", f"mailto:{MAIL}.", "jörg" + AT + "müller.example.de",
                               "a" + AT + "example.com.firma.de", "a" + AT + "notexample.com", "o'neil+x" + AT + "mail.co.uk",
                               "a" + AT + "example.com'b" + AT + "firma.de", "a" + AT + "example.com%b" + AT + "firma.de"],
                 check.IBAN: [IBAN, IBAN.replace(" ", ""), IBAN.lower(), IBAN.replace(" ", "\u00a0"), IBAN + " Musterbank",
                              "IBAN:" + IBAN.replace(" ", "-"), "GB82 WEST 1234 " + "5698 7654 32",
                              "AE07 0331 2345 6789 " + "0123 456", "TR33 0006 1005 1978 6457 " + "8413 26"],
                 check.CARD: [CARD, CARD.replace(" ", ""), CARD.replace(" ", "-"), "3782 822463 " + "10005",
                              *(start + "0" * (15 - len(start)) + end for start, end in (
                                  ("51", "8"), ("2221", "9"), ("2720", "5"), ("6011", "4"), ("644", "5"), ("649", "4"), ("65", "2")))],
                 check.PHONE: PHONES}
        for kind, values in cases.items():
            for value in values:
                for text in (value, f"a, {value}, b", f'"{value}"', f"|{value}|", f"am24 Dezember {value} 12"):
                    with self.subTest(kind=kind, text=text):
                        self.assertIn(kind, kinds(text))

    def test_every_character_that_a_mailbox_name_may_hold_is_known(self):
        for char in "!#$%&'*+-/=?^_`{|}~.0Zß":
            for name in ("anna" + char, char + "anna", "an" + char + "na"):
                with self.subTest(name=name):
                    self.assertEqual([check.EMAIL], kinds(name + AT + "firma.de"))
        for name in ('"anna muster"', '"anna' + AT + 'x"', '"anna\\""', '"' + "a" * 64 + '"', '"' + '\\"' * 63 + 'a"'):
            with self.subTest(name=name):
                self.assertEqual(check.EMAIL, kinds(f'to {name}' + AT + "firma.de")[-1])
        self.assertEqual([(1, check.EMAIL, MAIL)], check.find("to=" + MAIL))
        for text in ("'@media.print'", '{"name": "@scope.pkg"}', "`@decorator.name`"):
            with self.subTest(text=text):
                self.assertEqual([], kinds(text))

    def test_other_values_are_not_found(self):
        for text in ("anna" + AT + "example.com", "a" + AT + "sub.example.org", "a" + AT + "firma.example", "root" + AT + "localhost",
                     "example-tool@1.0.0", "pkg@1.0.0-1", "actions/checkout@v7.0.1", "2026-12-24 10:00:00", "1766570400000",
                     "123456789012", "0" * 16, "4111 1111 1111 1112", "DE00 3704 0044 0532 0130 00", "sha256:" + "4111" * 16,
                     "ISO/IEC 27001:2022", "+1 day", "100.0000000000001"):
            with self.subTest(text=text):
                self.assertEqual([], kinds(text))

    def test_long_lines_take_no_more_time_than_their_length(self):
        # A pattern that tries every start and every length needs minutes for these.
        started = time.monotonic()
        for text in ("a", "a.", "a@", "a@a.", "+1", "+1 ", "00 1", "tel 0", "tel ", "DE12", "DE12 ", "4 ", "-", " ", "=", "=@a.de", '"', '"@a.de', "\\", MAIL + "\n"):
            check.find(text * (50_000 // len(text)))
        self.assertLess(time.monotonic() - started, 30)

    def test_the_line_is_the_line_of_the_value(self):
        self.assertEqual([(3, check.EMAIL, MAIL), (5, check.EMAIL, MAIL)], check.find(f"one\ntwo\n{MAIL}\n\n{MAIL}\n"))


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "tools").mkdir()
        self.allow()
        self.write("a.md", "Nothing here\n")
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        patcher = mock.patch.dict(os.environ, env, clear=True)
        patcher.start()
        self.addCleanup(patcher.stop)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(["git", "add", "-A"], cwd=self.root, check=True)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode())

    def allow(self, *entries):
        self.write(check.ALLOWED, json.dumps({"allowed": entries}))

    def entry(self, **changes):
        return {"kind": check.EMAIL, "value": MAIL, "files": ["b.md"], "reason": "Invented", **changes}

    def found(self):
        return check.problems(self.root)[0]

    def test_a_clean_repository_passes_and_counts_its_files(self):
        self.assertEqual(([], 2), check.problems(self.root))

    def test_new_files_file_names_and_link_targets_are_read(self):
        self.write("b.md", f"one\n{MAIL}\n")
        self.write(f"{MAIL}.txt", "text")
        (self.root / "link").symlink_to(MAIL)
        self.assertEqual(3, len(self.found()))
        self.assertIn(f"b.md:2: email address that isn't in {check.ALLOWED}", self.found())

    def test_compressed_files_are_read(self):
        inner = io.BytesIO()
        with zipfile.ZipFile(inner, "w") as archive:
            archive.writestr("xl/sharedStrings.xml", f"<t>{MAIL}</t>")
        for name, data in (("b.gz", gzip.compress(MAIL.encode())), ("b.xlsx", inner.getvalue()),
                           ("b.xlsx.gz", gzip.compress(inner.getvalue()))):
            with self.subTest(name=name):
                self.write(name, data)
                self.assertEqual(1, len(self.found()))
                (self.root / name).unlink()

    def test_the_notes_of_an_archive_are_read(self):
        def zipped(change):
            data = io.BytesIO()
            with zipfile.ZipFile(data, "w") as archive:
                member = zipfile.ZipInfo("safe.txt")
                change(archive, member)
                archive.writestr(member, "safe")
            return data.getvalue()
        note, packed = MAIL.encode(), gzip.compress(b"safe")
        header, rest = packed[:3], packed[4:10]
        size = len(note).to_bytes(2, "little")
        cases = {"comment": zipped(lambda archive, member: setattr(archive, "comment", note)),
                 "member comment": zipped(lambda archive, member: setattr(member, "comment", note)),
                 "member extra": zipped(lambda archive, member: setattr(member, "extra", b"\x99\x99" + size + note)),
                 "folder": zipped(lambda archive, member: archive.writestr(MAIL + "/", "")),
                 "gzip name": header + b"\x08" + rest + note + b"\0" + packed[10:],
                 "gzip comment": header + b"\x18" + rest + b"safe\0" + note + b"\0" + packed[10:],
                 "gzip extra": header + b"\x0c" + rest + size + note + b"safe\0" + packed[10:]}
        for name, data in cases.items():
            with self.subTest(name=name):
                self.write("b.bin", data)
                self.assertEqual([f"b.bin:1: email address that isn't in {check.ALLOWED}"], self.found())

    def test_no_byte_of_an_archive_stays_unread(self):
        def zipped(name, content, kind=zipfile.ZIP_STORED):
            data = io.BytesIO()
            with zipfile.ZipFile(data, "w", kind) as archive:
                archive.writestr(name, content)
            return data.getvalue()
        note, plain = MAIL.encode(), zipped("a.txt", "safe")
        listing = plain.index(b"PK\x01\x02")
        end = plain.index(b"PK\x05\x06")
        moved = (listing + len(note)).to_bytes(4, "little")
        gap = plain[:listing] + note + plain[listing:end + 16] + moved + plain[end + 20:]
        hidden = zipped("a.txt", "safe" + MAIL)
        cut = hidden.index(b"PK\x01\x02")
        shorter = hidden[:cut] + hidden[cut:cut + 16] + zlib.crc32(b"safe").to_bytes(4, "little") + hidden[cut + 20:]
        shorter = shorter[:cut + 24] + (4).to_bytes(4, "little") + shorter[cut + 28:]
        packed = zipped("a.txt", "safe", zipfile.ZIP_DEFLATED)
        cut = packed.index(b"PK\x01\x02")
        size = int.from_bytes(packed[cut + 20:cut + 24], "little") + len(note)
        tail = (packed[:cut] + note + packed[cut:cut + 20] + size.to_bytes(4, "little") + packed[cut + 24:-6]
                + (cut + len(note)).to_bytes(4, "little") + packed[-2:])
        extra = io.BytesIO()
        with zipfile.ZipFile(extra, "w") as archive:
            member = zipfile.ZipInfo("a.txt")
            member.extra = b"\x99\x99" + len(note).to_bytes(2, "little") + note
            archive.writestr(member, "safe")
        first, _, last = extra.getvalue().rpartition(note)  # the listing at the end repeats the notes of each member
        cases = {"only in front of the content": first + b"\0" * len(note) + last, "content of a folder": zipped("notes/", MAIL), "gap": gap, "longer than stated": shorter, "after the packed data": tail,
                 "second gzip stream": gzip.compress(b"safe") + gzip.compress(b"")[:3] + b"\x08" + b"\0" * 6 + note + b"\0"
                 + gzip.compress(b"")[10:], "after gzip": gzip.compress(b"safe") + note,
                 "unknown packing": zipped("a.txt", "safe", zipfile.ZIP_LZMA),
                 "wrong checksum": plain[:listing + 16] + b"\0" * 4 + plain[listing + 20:]}
        for name, data in cases.items():
            with self.subTest(name=name):
                if name not in ("after gzip", "content of a folder", "wrong checksum"):
                    opened = gzip.decompress(data) if data[:1] == b"\x1f" else zipfile.ZipFile(io.BytesIO(data)).read("a.txt")
                    self.assertIn(opened, (b"safe", note))  # other programs open it without an error
                self.write("b.bin", data)
                self.assertTrue(self.found())

    def test_nested_archives_share_one_limit(self):
        def zipped(*members):
            data = io.BytesIO()
            with zipfile.ZipFile(data, "w") as archive:
                for number, member in enumerate(members):
                    archive.writestr(str(number), member)
            return data.getvalue()
        part = gzip.compress(b"a" * 900)
        with mock.patch.object(check, "MAX_BYTES", 2000):
            for name, data, fits in (("one", zipped(part), True), ("two", zipped(part, part), True),
                                     ("three", zipped(part, part, part), False), ("zip in zip", zipped(zipped(part, part), part), False),
                                     ("zip in gzip", gzip.compress(zipped(b"a" * 1100)), False),
                                     ("gzip in gzip", gzip.compress(gzip.compress(b"a" * 1990)), False)):
                with self.subTest(name=name):
                    self.write("b.bin", data)
                    self.assertEqual(fits, not self.found())

    def test_a_file_that_cannot_be_read_fails(self):
        with mock.patch.object(check, "MAX_BYTES", 1000):
            for data in (MAIL.encode("utf-16"), MAIL.encode("utf-16-le"), b"\xff\xfe", b"\x89PNG\r\n\x1a\n\0", b"\x1f\x8bcut", b"PK\x03\x04cut",
                         gzip.compress(MAIL.encode())[:-6], gzip.compress(b"a" * 1001), b"a" * 1001):
                with self.subTest(data=data[:8]):
                    self.write("b.bin", data)
                    self.assertIn("b.bin: can't be read", "".join(self.found()))
            self.write("b.bin", b"a" * 1000)
            self.assertEqual([], self.found())
        (self.root / "b.bin").unlink()
        (self.root / "a.md").unlink()  # Git still lists it
        self.assertIn("a.md: can't be read", "".join(self.found()))

    def test_an_entry_allows_one_value_of_one_kind_in_the_named_files(self):
        self.write("b.md", MAIL)
        self.allow(self.entry())
        self.assertEqual([], self.found())
        self.allow(self.entry(value="*" + AT + "firma.de"))
        self.assertEqual([], self.found())
        for change in ({"value": "b" + MAIL}, {"value": "*" + AT + "de.de"}, {"files": ["a.md"]}, {"kind": check.PHONE}):
            with self.subTest(change=change):
                self.allow(self.entry(**change))
                self.assertIn(f"b.md:1: email address that isn't in {check.ALLOWED}", self.found())
        self.allow(self.entry())
        self.write("c.md", MAIL)
        self.assertEqual([f"c.md:1: email address that isn't in {check.ALLOWED}"], self.found())

    def test_an_entry_that_nothing_needs_fails(self):
        self.write("b.md", MAIL)
        self.allow(self.entry(files=["b.md", "gone.md"]))
        self.assertEqual([f"{check.ALLOWED}: entry 1 isn't needed for gone.md. Remove it"], self.found())

    def test_a_broken_list_is_an_error(self):
        for entry in (self.entry(reason=" "), self.entry(files=[]), self.entry(files=["*"]), self.entry(files="b.md"),
                      self.entry(value="*"), self.entry(value="*" + AT + "de"), self.entry(value="a*" + AT + "firma.de"),
                      self.entry(kind="name"), self.entry(owner="x"), {"value": MAIL}):
            with self.subTest(entry=entry):
                self.allow(entry)
                self.assertRaises(ValueError, self.found)
        (self.root / check.ALLOWED).unlink()
        self.assertRaises(OSError, self.found)

    def run_main(self):
        output = io.StringIO()
        real = check.problems
        with mock.patch.object(check, "problems", lambda: real(self.root)), \
                contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            return check.main(), output.getvalue()

    def test_the_exit_code_and_the_output_never_show_the_value(self):
        self.assertEqual(0, self.run_main()[0])
        self.write("b.md", f"{MAIL} {IBAN} {CARD} {PHONES[0]}")
        code, output = self.run_main()
        self.assertEqual(1, code)
        self.assertEqual(4, output.count("b.md:1:"))
        for value in (MAIL, IBAN, CARD, PHONES[0]):
            self.assertNotIn(value, output)
        self.write(check.ALLOWED, "{")
        self.assertEqual(1, self.run_main()[0])

    def test_the_output_never_shows_personal_data_in_a_name(self):
        self.write(f"{MAIL}.txt", "text")
        self.write(f"{MAIL}/b.md", CARD)
        self.write(f"c/{MAIL}.bin", b"\xff\xfe")
        self.write("+49/30/" + "901820.md", "text")  # only the whole path is a phone number
        self.allow(self.entry(files=[f"{MAIL}.gone"]))
        code, output = self.run_main()
        self.assertEqual(1, code)
        for line in ("[hidden name]:1: email address", "[hidden name]/b.md:1: payment card number", "c/[hidden name]: can't be read",
                     "[hidden path]:1: phone number", "isn't needed for [hidden name]. Remove it"):
            self.assertIn(line, output)
        self.assertNotIn(MAIL, output)
        self.assertNotIn("901820", output)

    def test_ci_and_the_local_run_use_the_check(self):
        for name, line in ((".github/workflows/checks.yml", "          python3 -B tools/personal_data_check.py"),
                           ("scripts/verify-all.sh", '"$PYTHON" -B tools/personal_data_check.py')):
            with self.subTest(name=name):
                self.assertIn(line, (check.ROOT / name).read_text(encoding="utf-8").splitlines())

    def test_no_files_or_no_repository_never_passes(self):
        subprocess.run(["git", "rm", "-rq", "--cached", "."], cwd=self.root, check=True)
        self.write(".git/info/exclude", "*\n")
        self.assertEqual((["Git lists no files, so nothing was checked"], 0), check.problems(self.root))
        with tempfile.TemporaryDirectory() as folder, mock.patch.dict(os.environ, {"GIT_CEILING_DIRECTORIES": folder}):
            self.assertRaises(subprocess.CalledProcessError, check.problems, Path(folder))


if __name__ == "__main__":
    unittest.main()
