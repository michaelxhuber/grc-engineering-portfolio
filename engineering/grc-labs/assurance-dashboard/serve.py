from __future__ import annotations

import argparse
import json
import socket
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Callable
from urllib.parse import urlparse

from generate import DEFAULT_OUT, DEFAULT_SNAPSHOTS, load_snapshots
from refresh import DEFAULT_SLA_HOURS, main as refresh_main

ROOT = Path(__file__).resolve().parent
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8765
LOOPBACK_HOSTS = {"127.0.0.1", "::1", "localhost"}
DEFAULT_REPORT = ROOT / "fixtures" / "reporter-2026-09-17.json"
DEFAULT_RESPONSES = ROOT / "fixtures" / "response-overdue.json"


def assert_loopback(host: str) -> None:
    if host not in LOOPBACK_HOSTS:
        raise ValueError(f"Refusing to bind {host}. Use 127.0.0.1.")


def health_payload(snapshots_dir: Path) -> dict[str, Any]:
    snapshots = load_snapshots(snapshots_dir)
    latest = snapshots[-1]
    summary = latest.get("summary") or {}
    freshness = latest.get("freshness") or {}
    return {
        "ok": True,
        "latest": latest.get("_date"),
        "fail": int(summary.get("fail") or 0),
        "pass": int(summary.get("pass") or 0),
        "stale": int(freshness.get("stale_count") or summary.get("stale") or 0),
        "open_responses": len(latest.get("open_responses") or []),
        "bind": "127.0.0.1",
    }


def make_handler(
    html_dir: Path,
    snapshots_dir: Path,
    refresh_argv: list[str],
) -> type[BaseHTTPRequestHandler]:
    class AssuranceHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:
            return

        def do_GET(self) -> None:
            self._answer(self._get)

        def do_POST(self) -> None:
            self._answer(self._post)

        def _answer(self, action: Callable[[], None]) -> None:
            try:
                action()
            except (Exception, SystemExit) as exc:  # argparse raises SystemExit
                print(f"{self.command} {self.path}: {type(exc).__name__}: {exc}", file=sys.stderr)
                self._send(500, "text/plain; charset=utf-8", b"internal error, see the server output\n")

        def _get(self) -> None:
            path = urlparse(self.path).path
            if path in {"/", "/index.html"}:
                page = html_dir / "index.html"
                if not page.is_file():
                    self._send(404, "text/plain; charset=utf-8", b"no dashboard yet, run generate.py first\n")
                    return
                body = page.read_bytes()
                self._send(200, "text/html; charset=utf-8", body)
                return
            if path == "/health":
                payload = json.dumps(health_payload(snapshots_dir)).encode("utf-8")
                self._send(200, "application/json", payload)
                return
            self._send(404, "text/plain; charset=utf-8", b"not found\n")

        def _post(self) -> None:
            path = urlparse(self.path).path
            if path != "/refresh":
                self._send(404, "text/plain; charset=utf-8", b"not found\n")
                return
            code = refresh_main(refresh_argv)
            if code != 0:
                self._send(500, "text/plain; charset=utf-8", b"refresh failed\n")
                return
            self.send_response(303)
            self.send_header("Location", "/")
            self.end_headers()

        def _send(self, status: int, content_type: str, body: bytes) -> None:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    return AssuranceHandler


class IPv6Server(ThreadingHTTPServer):
    address_family = socket.AF_INET6


def build_server(
    host: str,
    port: int,
    html_dir: Path,
    snapshots_dir: Path,
    refresh_argv: list[str],
) -> ThreadingHTTPServer:
    assert_loopback(host)
    handler = make_handler(html_dir, snapshots_dir, refresh_argv)
    server_class = IPv6Server if ":" in host else ThreadingHTTPServer
    return server_class((host, port), handler)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Serve the local assurance dashboard on loopback only."
    )
    parser.add_argument("--host", default=DEFAULT_HOST)
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--snapshots", type=Path, default=DEFAULT_SNAPSHOTS)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--responses", type=Path, default=DEFAULT_RESPONSES)
    parser.add_argument("--sla-hours", type=float, default=DEFAULT_SLA_HOURS)
    args = parser.parse_args(argv)
    assert_loopback(args.host)
    refresh_argv = [
        "--report",
        str(args.report),
        "--responses",
        str(args.responses),
        "--sla-hours",
        str(args.sla_hours),
        "--snapshots",
        str(args.snapshots),
        "--out",
        str(args.out),
    ]
    server = build_server(args.host, args.port, args.out, args.snapshots, refresh_argv)
    bound_host, bound_port = server.server_address[:2]
    if ":" in bound_host:
        bound_host = f"[{bound_host}]"
    print(f"Serving http://{bound_host}:{bound_port}/ (loopback only). Ctrl-C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
