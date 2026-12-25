#!/usr/bin/env bash
# Zero-install offline demo of the 93-control Annex A workflow (Python 3.10+ stdlib only).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PYTHON="${PYTHON:-python3}"
AS_OF="2026-12-01"

if ! command -v "$PYTHON" >/dev/null 2>&1; then
  echo "Error: scripts/demo.sh requires Python 3.10 or newer ('$PYTHON' not found)." >&2
  exit 2
fi
if ! "$PYTHON" -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)'; then
  echo "Error: scripts/demo.sh requires Python 3.10 or newer (found $("$PYTHON" --version 2>&1 || true))." >&2
  exit 2
fi

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

echo "==> 1/3 Checking exported lists (invented HR, device, access, and incident data)"
set +e
"$PYTHON" -B "$ROOT/engineering/grc-labs/export-checks/check_exports.py" \
  "$ROOT/engineering/grc-labs/export-checks/fixtures/example" \
  --as-of "$AS_OF" \
  --json > "$tmp/export-checks.json"
export_rc=$?
set -e
if [ "$export_rc" -ne 0 ] && [ "$export_rc" -ne 1 ]; then
  exit "$export_rc"
fi
[ -s "$tmp/export-checks.json" ]
echo "Exported-list check finished (exit $export_rc: fixture findings generated)"

echo
echo "==> 2/3 Listing due manual control tests (CSV with control owners)"
set +e
"$PYTHON" -B "$ROOT/engineering/grc-labs/manual-tests/manual_tests.py" \
  "$ROOT/engineering/grc-labs/manual-tests/fixtures/example.json" \
  --as-of "$AS_OF" \
  --csv > "$tmp/manual-tests.csv"
manual_rc=$?
set -e
if [ "$manual_rc" -ne 0 ] && [ "$manual_rc" -ne 1 ]; then
  exit "$manual_rc"
fi
[ -s "$tmp/manual-tests.csv" ]
head -n 8 "$tmp/manual-tests.csv"

echo
echo "==> 3/3 Joining collector register + export checks + manual tests for all 93 controls"
set +e
"$PYTHON" -B "$ROOT/engineering/grc-labs/control-status/control_status.py" \
  --register "$ROOT/engineering/grc-labs/control-status/fixtures/evidence-register.json" \
  --exports "$tmp/export-checks.json" \
  --tests "$ROOT/engineering/grc-labs/manual-tests/fixtures/example.json" \
  --as-of "$AS_OF" > "$tmp/control-status.md"
status_rc=$?
set -e
if [ "$status_rc" -ne 0 ] && [ "$status_rc" -ne 1 ]; then
  exit "$status_rc"
fi
[ -s "$tmp/control-status.md" ]
head -n 35 "$tmp/control-status.md"
echo
echo "Demo complete (all fixture data is invented; full report had $(wc -l < "$tmp/control-status.md" | tr -d ' ') lines)."
