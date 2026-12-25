"""Find out whether a TLS service still accepts TLS 1.0 or 1.1 (A.8.21).

A refused connection proves something only if this computer can speak the old versions at all. Many systems turn
them off, and some only one of the two. `can_test` therefore first makes a connection with each version in memory.
"""
import socket
import ssl
import warnings

# The answer "protocol version not supported" (alert 70), as OpenSSL names it.
REFUSALS = {"TLSV1_ALERT_PROTOCOL_VERSION"}


def old_versions():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        return ssl.TLSVersion.TLSv1, ssl.TLSVersion.TLSv1_1


def context(side, version):
    """Settings that allow only this old version. They're used for this question and never carry data."""
    result = ssl.SSLContext(side)
    if side == ssl.PROTOCOL_TLS_CLIENT:
        result.check_hostname = False  # who answers doesn't matter here: A.8.24 checks the certificate
        result.verify_mode = ssl.CERT_NONE
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        result.minimum_version, result.maximum_version = version, version
    result.set_ciphers("ALL:@SECLEVEL=0")
    return result


def can_test():
    """Whether both sides of a connection work here with each old version. One of the two alone would hide the other."""
    return all(map(works_here, old_versions()))


def works_here(version):
    """Make a connection in memory. It needs no certificate."""
    to_server, to_client = ssl.MemoryBIO(), ssl.MemoryBIO()
    try:
        client = context(ssl.PROTOCOL_TLS_CLIENT, version).wrap_bio(to_client, to_server)
        server = context(ssl.PROTOCOL_TLS_SERVER, version).wrap_bio(to_server, to_client, server_side=True)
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

    Each version gets its own connection, because a service can refuse one and accept the other. Every other end
    is an error. A cut connection or an unreadable answer can have many reasons."""
    return next(filter(None, (accepts(host, port, version) for version in old_versions())), None)


def accepts(host, port, version):
    """The version if the service agrees to it, or None if it clearly refuses it."""
    with socket.create_connection((host, port), timeout=10) as connection:
        try:
            with context(ssl.PROTOCOL_TLS_CLIENT, version).wrap_socket(connection, server_hostname=host) as tls:
                return tls.version()
        except ssl.SSLError as exc:
            if exc.reason in REFUSALS:
                return None
            raise
