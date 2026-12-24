# Browser demo

[Open the demo](https://michaelxhuber.github.io/grc-engineering-portfolio/). It runs three checks of this repository in your browser. You need no account and no installation, and all data is invented.

| Check | What you can change | Code that runs |
|---|---|---|
| Leavers with active accounts · A.6.5, A.5.18 | The status of each account | [`check_exports.py`](../grc-labs/export-checks/check_exports.py) with Pyodide |
| Buckets without encryption · A.8.24 | The encryption settings of two S3 buckets | [SC-28 rule](../compliance-pipeline/policies/sc28_encryption_aws.rego) as WebAssembly |
| An AI agent acts for a person · A.8.2 | Who asks, what the agent should do, who approved it | [MCP gate policy](../mcp-policy-gate/policy/mcp_gate.rego) as WebAssembly |

The page has no copy of the rules. [`build.sh`](build.sh) takes them, the lists and the Terraform plan from this repository, and the footer names the commit.

## What the tests compare

CI builds the page, opens it in Chrome and runs [`browser.test.mjs`](tests/browser.test.mjs):

- Python in the browser must write the [example report](../grc-labs/export-checks/reports/example.md) exactly as the command line does.
- For every choice of buckets, person, tool and approval, the page must decide like OPA.
- If a file is missing, the page must say "Not tested". It must never show a pass.

## What the demo leaves out

- The agent check has only the policy. The [full simulation](../mcp-policy-gate/README.md#run-the-demo) also runs the proxy, checks the signature of the approval and reads the log of the mock server.
- The page fills in the hash of the arguments and the approval by itself, so it can't show a changed argument or a used approval.
- CI tests Chrome only, not Safari or Firefox.

## Build it yourself

You need Node.js 22, Python 3 and OPA 1.x. From the repository root:

```bash
(cd engineering/grc-labs/grc-policy-as-code && npm ci --ignore-scripts)
engineering/browser-demo/build.sh /tmp/browser-demo
python3 -m http.server --directory /tmp/browser-demo 8000
```

Then open `http://localhost:8000`. To run the tests, set `SITE` to the folder and `BROWSER_PATH` to Chrome or Chromium:

```bash
SITE=/tmp/browser-demo BROWSER_PATH=/usr/bin/google-chrome node --test engineering/browser-demo/tests/browser.test.mjs
```

The npm packages are locked in the [policy lab](../grc-labs/grc-policy-as-code/package-lock.json), which also uses OPA in WebAssembly. The page loads nothing from other hosts.

[Engineering projects](../README.md) · [Portfolio overview](../../README.md)
