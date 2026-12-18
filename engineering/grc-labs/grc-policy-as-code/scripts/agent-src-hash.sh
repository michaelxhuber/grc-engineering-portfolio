#!/usr/bin/env bash
# Prints one stable hash over everything the agent-policy Wasm build depends
# on: the Rego packages, the data document, the build entrypoint, and the OPA
# version. The hash is committed next to the Wasm artifact so CI can enforce
# "the committed Wasm was rebuilt after its inputs last changed" without
# assuming byte-reproducible Wasm builds — `opa build --target wasm` output
# differs between darwin and linux at the same OPA version.
set -euo pipefail

project_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
entrypoint="nsl/agent/decision/result"

sha() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum | awk '{print $1}'
  else
    shasum -a 256 | awk '{print $1}'
  fi
}

cd "${project_dir}"
{
  echo "entrypoint ${entrypoint}"
  # `| { head -1; cat >/dev/null; }` (not `| head -1`) — head-alone closes the
  # pipe after its first line, which can SIGPIPE opa while it's still writing
  # (intermittent exit 141 under pipefail: CI runs 29645636006, 29627304378).
  # Draining the rest keeps the reader open until opa exits normally.
  opa version | { head -1; cat >/dev/null; }
  find agent/policies -type f -name '*.rego' | LC_ALL=C sort | while read -r f; do
    printf '%s %s\n' "$f" "$(sha < "$f")"
  done
  printf 'agent/data/data.json %s\n' "$(sha < agent/data/data.json)"
} | sha
