"""Restore time against its target (A.5.30) and TLS versions of the served endpoints (A.8.21)."""
import json
import socket
import ssl
import threading
import unittest
import warnings
from unittest.mock import patch

import collect
import old_tls
from synthetic_host import SyntheticHost


class HostTests(unittest.TestCase):
    def setUp(self):
        self.host = SyntheticHost()
        self.host.__enter__()
        self.addCleanup(self.host.__exit__)

    def assert_result(self, control, status, *parts):
        with patch.object(collect, "CONTROLS", [c for c in collect.CONTROLS if c[0] == control]):
            row = collect.collect()["controls"][0]
        self.assertEqual(status, row["status"], row["detail"])
        for part in parts:
            self.assertIn(part, row["detail"])

    def stamp(self, **changes):
        path = self.host.dir / "restore.json"
        path.write_text(json.dumps({**json.loads(path.read_text(encoding="utf-8")), **changes}), encoding="utf-8")

    def test_the_restore_time_must_meet_the_target(self):
        for seconds, status, part in ((41, "pass", "target 30 minutes met"), (1800, "pass", "met"), (1801, "fail", "MISSED")):
            with self.subTest(seconds=seconds):
                self.stamp(restore_seconds=seconds)
                self.assert_result("A.5.30", status, part, "rebuilding the system isn't included")

    def test_a_target_is_required(self):
        for target in (0.0, -1.0, float("inf"), float("nan")):
            with self.subTest(target=target), patch.object(collect, "RESTORE_TARGET_MINUTES", target):
                self.assert_result("A.5.30", "fail", "no target")

    def test_a_missing_failed_or_old_drill_does_not_pass(self):
        with patch.object(collect, "RESTORE_STAMP", ""):
            self.assert_result("A.5.30", "fail", "no restore drill")
        with patch.object(collect, "RESTORE_STAMP_MAX_DAYS", 29.0):
            self.assert_result("A.5.30", "stale", "TOO OLD")
        self.stamp(ok=False)
        self.assert_result("A.5.30", "fail", "failed")

    def test_modern_endpoints_pass(self):
        self.assert_result("A.8.21", "pass", "1 TLS endpoints, normal connections use TLSv1.3; all refuse")

    def test_an_endpoint_that_accepts_an_old_version_fails_without_its_name(self):
        self.host.old_tls = "TLSv1.1"
        self.assert_result("A.8.21", "fail", "1 ACCEPT TLS 1.0 or 1.1")
        self.assertNotIn("example.org", collect.network_services()[1])

    def test_a_normal_connection_with_an_old_or_unknown_version_fails(self):
        connection = self.host.tls.create_default_context.return_value.wrap_socket.return_value.__enter__.return_value
        for version in ("TLSv1.1", "SSLv3", None):
            with self.subTest(version=version):
                connection.version.return_value = version
                self.assert_result("A.8.21", "fail")

    def test_an_endpoint_that_does_not_answer_fails(self):
        for error in (ConnectionRefusedError(), TimeoutError(), ssl.SSLError("bad certificate")):
            with self.subTest(error=error), patch.object(collect.ssl.create_default_context.return_value, "wrap_socket", side_effect=error):
                self.assert_result("A.8.21", "fail", type(error).__name__)
        with patch.object(old_tls, "accepted", side_effect=TimeoutError()):
            self.assert_result("A.8.21", "fail", "TimeoutError")

    def test_a_computer_without_the_old_versions_cannot_judge(self):
        with patch.object(old_tls, "can_test", return_value=False):
            self.assert_result("A.8.21", "fail", "prove nothing")

    def test_no_endpoint_is_no_evidence(self):
        with patch.object(collect, "serve_status", return_value={}):
            self.assert_result("A.8.21", "fail", "no TLS endpoint")


class OldVersionTests(unittest.TestCase):
    """Real connections to a small local server. It uses ciphers without a certificate."""

    def ask(self, lowest, highest, answer=None):
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", DeprecationWarning)
            context.minimum_version, context.maximum_version = lowest, highest
        context.set_ciphers("ALL:@SECLEVEL=0")

        def serve():
            while True:  # one connection for each old version
                try:
                    connection, _ = server.accept()
                except OSError:  # the test has its answer
                    return
                with connection:
                    try:
                        if answer is None:
                            context.wrap_socket(connection, server_side=True).close()
                        else:
                            connection.recv(1000)
                            connection.sendall(answer)
                    except OSError:
                        pass

        with socket.create_server(("127.0.0.1", 0)) as server:
            thread = threading.Thread(target=serve)
            thread.start()
            try:
                return old_tls.accepted("127.0.0.1", server.getsockname()[1])
            finally:
                server.shutdown(socket.SHUT_RDWR)
                thread.join(10)

    def test_old_versions_are_found_and_their_refusal_too(self):
        self.assertTrue(old_tls.can_test())
        versions = ssl.TLSVersion
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", DeprecationWarning)
            old, less_old = versions.TLSv1, versions.TLSv1_1
        self.assertEqual("TLSv1", self.ask(old, old))
        self.assertEqual("TLSv1.1", self.ask(less_old, versions.TLSv1_3))
        self.assertEqual("TLSv1.1", self.ask(less_old, less_old))
        self.assertIsNone(self.ask(versions.TLSv1_2, versions.TLSv1_3))

    def test_only_a_clear_refusal_counts_as_one(self):
        old = ssl.TLSVersion.TLSv1_2  # the local server answers with fixed bytes and doesn't use it
        alert = b"\x15\x03\x01\x00\x02\x02"
        self.assertIsNone(self.ask(old, old, alert + bytes([70])))
        unclear = {"not TLS": b"not TLS", "closed without an answer": b"", "handshake failure": alert + bytes([40]),
                   "internal error": alert + bytes([80]), "cut off": alert[:4]}
        for name, answer in unclear.items():
            with self.subTest(name), self.assertRaises(OSError):
                self.ask(old, old, answer)

    def test_a_reset_connection_is_an_error(self):
        with patch.object(ssl.SSLContext, "wrap_socket", side_effect=ConnectionResetError), self.assertRaises(ConnectionResetError):
            self.ask(ssl.TLSVersion.TLSv1_2, ssl.TLSVersion.TLSv1_3, b"")

    def test_a_closed_port_is_an_error(self):
        with socket.create_server(("127.0.0.1", 0)) as server:
            port = server.getsockname()[1]
        with self.assertRaises(ConnectionRefusedError):
            old_tls.accepted("127.0.0.1", port)

    def test_a_server_that_never_answers_is_an_error(self):
        connect = socket.create_connection
        with socket.create_server(("127.0.0.1", 0)) as server, \
                patch.object(socket, "create_connection", lambda address, timeout: connect(address, timeout=0.2)):
            with self.assertRaises(TimeoutError):
                old_tls.accepted("127.0.0.1", server.getsockname()[1])

    def test_an_unfinished_connection_is_not_a_working_one(self):
        with patch.object(old_tls, "context") as context:
            context.return_value.wrap_bio.return_value.do_handshake.side_effect = ssl.SSLWantReadError
            self.assertFalse(old_tls.can_test())

    def test_a_blocked_old_version_is_noticed(self):
        real = old_tls.context

        def modern(side, version):
            return ssl.SSLContext(side)

        def broken(side, version):
            raise ssl.SSLError("not supported")
        with patch.object(old_tls, "context", broken):
            self.assertFalse(old_tls.can_test())
        with patch.object(old_tls, "context", modern):  # no common cipher without a certificate
            self.assertFalse(old_tls.can_test())
        for blocked in old_tls.old_versions():  # some systems turn off only one of the two
            with patch.object(old_tls, "context", lambda side, version, off=blocked: broken(side, version) if version == off else real(side, version)):
                self.assertFalse(old_tls.can_test(), blocked)


if __name__ == "__main__":
    unittest.main()
