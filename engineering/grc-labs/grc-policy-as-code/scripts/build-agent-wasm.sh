#!/usr/bin/env bash
set -euo pipefail

project_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
agent_dir="${project_dir}/agent"
# AGENT_DIST_DIR lets CI build into a temp dir for freshness/parity checks
# without overwriting the committed artifact (Wasm builds are not
# byte-reproducible across platforms).
dist_dir="${AGENT_DIST_DIR:-${agent_dir}/dist}"
vendor_dir="${project_dir}/vendor"
tmp_dir="$(mktemp -d "${TMPDIR:-/tmp}/agent-policy-wasm.XXXXXX")"
trap 'rm -rf "${tmp_dir}"' EXIT

if [[ ! -d "${project_dir}/node_modules/@open-policy-agent/opa-wasm" ]]; then
  echo "Run npm ci before building the browser policy." >&2
  exit 1
fi

(
  cd "${project_dir}"
  opa test \
    agent/policies \
    agent/data/data.json \
    agent/scenarios/scenarios.json \
    --fail-on-empty

  # Pass relative paths so OPA does not embed machine-local builder directories
  # inside the compiled Wasm policy location table.
  opa build \
    --target wasm \
    --entrypoint nsl/agent/decision/result \
    --output "${tmp_dir}/agent-policy.tar.gz" \
    agent/policies \
    agent/data/data.json
)

mkdir -p "${tmp_dir}/bundle" "${dist_dir}" "${vendor_dir}"
tar -xzf "${tmp_dir}/agent-policy.tar.gz" -C "${tmp_dir}/bundle"

policy_wasm="$(find "${tmp_dir}/bundle" -name policy.wasm -type f -print -quit)"
if [[ -z "${policy_wasm}" ]]; then
  echo "OPA bundle did not contain policy.wasm." >&2
  exit 1
fi

cp "${policy_wasm}" "${dist_dir}/agent-policy.wasm"
"${project_dir}/scripts/agent-src-hash.sh" > "${dist_dir}/agent-policy.srchash"

browser_sdk="${project_dir}/node_modules/@open-policy-agent/opa-wasm/dist/opa-wasm-browser.js"
if [[ ! -f "${browser_sdk}" ]]; then
  echo "Unable to locate the OPA Wasm browser SDK." >&2
  exit 1
fi

cp "${browser_sdk}" "${vendor_dir}/opa-wasm-browser.js"

echo "Wasm policy: ${dist_dir}/agent-policy.wasm"
echo "Browser SDK: ${vendor_dir}/opa-wasm-browser.js"
