#!/usr/bin/env bash
# Builds the page into a folder. Everything comes from this repository or from the locked npm packages of the policy lab.
#   engineering/browser-demo/build.sh OUTPUT_FOLDER
set -euo pipefail

if [[ $# -ne 1 || -e "$1" ]]; then
  echo "Name one folder that doesn't exist yet." >&2
  exit 1
fi
demo="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
root="$(cd "$demo/../.." && pwd)"
lab="$root/engineering/grc-labs/grc-policy-as-code"
exports="$root/engineering/grc-labs/export-checks"
gate="$root/engineering/mcp-policy-gate"
pyodide="$lab/node_modules/pyodide"
if [[ ! -d "$pyodide" ]]; then
  echo "Run npm ci before building the page, in $lab." >&2
  exit 1
fi

mkdir -p "$1/vendor/pyodide" "$1/policies" "$1/files/example"
out="$(cd "$1" && pwd)"
tmp="$(mktemp -d "${TMPDIR:-/tmp}/browser-demo.XXXXXX")"
trap 'rm -rf "$tmp"' EXIT

cp "$demo"/{index.html,style.css,app.js,checks.js} "$out/"
cp "$lab/node_modules/@open-policy-agent/opa-wasm/dist/opa-wasm-browser.js" "$out/vendor/"
cp "$pyodide"/{pyodide.mjs,pyodide.asm.mjs,pyodide.asm.wasm,python_stdlib.zip,pyodide-lock.json} "$out/vendor/pyodide/"
cp "$exports"/{check_exports.py,rules.json} "$out/files/"
cp "$exports"/fixtures/example/* "$out/files/example/"
cp "$root/engineering/compliance-pipeline/plan.json" "$out/files/"

# Relative paths keep the folders of this computer out of the Wasm files.
build_policy() {
  local name="$1" entrypoint="$2"
  shift 2
  (cd "$root" && opa build --target wasm --entrypoint "$entrypoint" --output "$tmp/$name.tar.gz" "$@")
  mkdir "$tmp/$name"
  tar -xzf "$tmp/$name.tar.gz" -C "$tmp/$name"
  cp "$tmp/$name/policy.wasm" "$out/policies/$name.wasm"
  cp "$tmp/$name/data.json" "$out/policies/$name.json"
}
agent=engineering/grc-labs/grc-policy-as-code/agent
build_policy s3 compliance/sc28_aws/deny engineering/compliance-pipeline/policies/sc28_encryption_aws.rego
build_policy gate mcp/gate/result "$agent/policies" "$agent/data/data.json" \
  engineering/mcp-policy-gate/policy/mcp_gate.rego engineering/mcp-policy-gate/policy/data/tool_catalog.json

commit="$(git -C "$root" rev-parse HEAD)"
python3 -B - "$out" "$lab/agent/data/data.json" "$gate/policy/data/tool_catalog.json" "$root/engineering/grc-labs/assurance-dashboard" "$commit" <<'PYTHON'
import json
import sys
from pathlib import Path

out, registry, catalog, tokens, commit = Path(sys.argv[1]), *sys.argv[2:]
sys.path.insert(0, tokens)
import design_tokens  # noqa: E402


def write(name, value):
    (out / name).write_text(json.dumps(value) + "\n", encoding="utf-8")


def css(colours):
    return "".join(f"--{name}:{value};" for name, value in colours.items())


write("files/example/files.json", sorted(path.name for path in (out / "files/example").iterdir()))
write("files/agent.json", {"registry": json.loads(Path(registry).read_text(encoding="utf-8"))["nsl"]["agent"]["registry"],
                           "catalog": json.loads(Path(catalog).read_text(encoding="utf-8"))["mcp"]["tool_catalog"]})
write("files/build.json", {"commit": commit})
(out / "tokens.css").write_text(f":root{{color-scheme:light dark;{css(design_tokens.LIGHT)}}}\n"
                                f"@media (prefers-color-scheme:dark){{:root{{{css(design_tokens.DARK)}}}}}\n", encoding="utf-8")
PYTHON
echo "Built $out"
