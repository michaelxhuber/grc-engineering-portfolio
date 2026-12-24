"""Find out whether a TLS service still accepts TLS 1.0 or 1.1 (A.8.21).

A refused connection proves something only if this computer can speak the old versions at all. Many systems turn
them off. `can_test` therefore first makes a connection with the old versions in memory.
"""
import socket
import ssl
import warnings

# The answer "protocol version not supported" (alert 70), as OpenSSL names it.
REFUSALS = {"TLSV1_ALERT_PROTOCOL_VERSION"}


def context(side):
    """Settings that allow only TLS 1.0 and 1.1. They're used for this question and never carry data."""
    result = ssl.SSLContext(side)
    if side == ssl.PROTOCOL_TLS_CLIENT:
        result.check_hostname = False  # who answers doesn't matter here: A.8.24 checks the certificate
        result.verify_mode = ssl.CERT_NONE
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        result.minimum_version, result.maximum_version = ssl.TLSVersion.TLSv1, ssl.TLSVersion.TLSv1_1
    result.set_ciphers("ALL:@SECLEVEL=0")
    return result


def can_test():
    """Whether both sides of a connection with an old version work here. It needs no certificate."""
    to_server, to_client = ssl.MemoryBIO(), ssl.MemoryBIO()
    try:
        client = context(ssl.PROTOCOL_TLS_CLIENT).wrap_bio(to_client, to_server)
        server = context(ssl.PROTOCOL_TLS_SERVER).wrap_bio(to_server, to_client, server_side=True)
        waiting = [client, server]
        for _ in range(10):
            for side in list(waiting):
                try:
                    side.do_handshake()
                    waiting.remove(side)
                except ssl.SSLWantReadError:
                    pass
    except (ssl.SSLError, ValueError):
        return False
    return not waiting


def accepted(host, port):
    """The old version that the service agrees to, or None if it says that it doesn't support the version.

    Every other end is an error. A cut connection or an unreadable answer can have many reasons."""
    with socket.create_connection((host, port), timeout=10) as connection:
        try:
            with context(ssl.PROTOCOL_TLS_CLIENT).wrap_socket(connection, server_hostname=host) as tls:
                return tls.version()
        except ssl.SSLError as exc:
            if exc.reason in REFUSALS:
                return None
            raise
