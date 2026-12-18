#!/usr/bin/env bash
# Collect raw ITGC evidence on a Linux host you own. Read-only checks.
# Run as root on the host:   ./collect-evidence.sh <output-dir>
# Then copy the folder back and redact it before committing (see README).
set -euo pipefail

OUT="${1:?usage: collect-evidence.sh <output-dir>}"
mkdir -p "$OUT"

# ITGC-ACC-04: effective SSH daemon settings.
sshd -T > "$OUT/sshd-T.txt"

# ITGC-OPS-04: only the baseline kernel keys (the full sysctl dump is noise).
sysctl net.ipv4.ip_forward net.ipv4.conf.all.accept_redirects \
  net.ipv4.tcp_syncookies kernel.randomize_va_space > "$OUT/sysctl-baseline.txt"

# ITGC-OPS-03: Lynis audit. Lynis must already be installed (apt install lynis).
if command -v lynis >/dev/null 2>&1; then
  lynis audit system --quick --no-colors --report-file "$OUT/lynis-report.dat" \
    > "$OUT/lynis-console.txt" 2>&1 || true
else
  echo "lynis not installed: skipping ITGC-OPS-03 evidence" >&2
fi

date -u +%Y-%m-%dT%H:%M:%SZ > "$OUT/collected-at.txt"
echo "Raw evidence in $OUT. Redact before committing."
