// Runs the checks of this repository without a server. Python runs in Pyodide, the Rego rules run as WebAssembly.
// Each function throws when a check can't run, so the page never shows a missing result as a pass.
import { loadPyodide } from "./vendor/pyodide/pyodide.mjs";

export const AS_OF = "2026-12-01"; // the export date of the invented lists

async function get(path, type = "json") {
  const response = await fetch(path);
  if (!response.ok) throw new Error(`can't load ${path} (${response.status})`);
  return response[type]();
}

function once(make) {
  let made;
  return () => (made ??= make().catch((error) => {
    made = undefined; // a later attempt loads it again
    throw error;
  }));
}

export async function readList(name) {
  const [header, ...rows] = (await get(`files/example/${name}.csv`, "text")).trim().split(/\r?\n/).map((line) => line.split(","));
  // This page writes the rows back without quotes, so it can't handle a list that needs them.
  if (rows.some((row) => row.length !== header.length || row.join().includes('"'))) throw new Error(`can't read ${name}.csv`);
  return rows.map((row) => Object.fromEntries(header.map((column, place) => [column, row[place]])));
}

const python = once(async () => {
  // Pyodide waits forever if this file is missing. The browser keeps the file, so it isn't loaded twice.
  await get("vendor/pyodide/pyodide.asm.wasm", "arrayBuffer");
  const runtime = await loadPyodide({ indexURL: new URL("vendor/pyodide/", import.meta.url).href });
  const names = await get("files/example/files.json");
  runtime.FS.mkdirTree("/demo/example");
  for (const [target, source] of [["check_exports.py", "check_exports.py"], ["rules.json", "rules.json"],
    ...names.map((name) => [`example/${name}`, `example/${name}`])]) {
    runtime.FS.writeFile(`/demo/${target}`, new Uint8Array(await get(`files/${source}`, "arrayBuffer")));
  }
  runtime.runPython(`
import json, sys
from pathlib import Path
sys.path.insert(0, "/demo")
import check_exports

def run(as_of, only, markdown):
    report = check_exports.evaluate(Path("/demo/example"), check_exports.load_rules(Path("/demo/rules.json")),
                                    check_exports.date("as_of", as_of), json.loads(only))
    return check_exports.render(report) if markdown else json.dumps(report)
`);
  return runtime;
});

/** The report of check_exports.py on the invented lists. `accounts` replaces the rows of the account list. */
export async function checkExports({ accounts, only = null, markdown = false } = {}) {
  const runtime = await python();
  if (accounts) {
    const columns = Object.keys(accounts[0]);
    const lines = [columns, ...accounts.map((row) => columns.map((column) => row[column]))];
    runtime.FS.writeFile("/demo/example/accounts.csv", lines.map((line) => `${line.join(",")}\n`).join(""));
  }
  const run = runtime.globals.get("run");
  try {
    const result = run(AS_OF, JSON.stringify(only), markdown);
    return markdown ? result : JSON.parse(result);
  } finally {
    run.destroy();
  }
}

function policy(name) {
  return once(async () => {
    const loaded = await globalThis.opa.loadPolicy(await get(`policies/${name}.wasm`, "arrayBuffer"));
    loaded.setData(await get(`policies/${name}.json`));
    return loaded;
  });
}

async function decide(load, input) {
  const results = (await load()).evaluate(input);
  if (results.length !== 1 || results[0].result === undefined) throw new Error("the policy gave no decision");
  return results[0].result;
}

const s3 = policy("s3");
const gate = policy("gate");
export const savedPlan = once(() => get("files/plan.json"));

/** The Terraform plan with encryption for these buckets only. */
export async function planWith(encrypted) {
  const plan = structuredClone(await savedPlan());
  const root = plan.configuration.root_module;
  root.resources = root.resources.filter((item) => item.type !== "aws_s3_bucket_server_side_encryption_configuration"
    || encrypted.some((name) => item.expressions.bucket.references.includes(`aws_s3_bucket.${name}`)));
  return plan;
}

/** The reasons to reject a Terraform plan. An empty list means that the plan meets the rule. */
export async function checkPlan(plan) {
  const reasons = await decide(s3, plan);
  if (!Array.isArray(reasons)) throw new Error("the policy gave no list of reasons");
  return reasons.sort();
}

/** What the gate asks the policy when a person calls a tool through the release agent. */
export async function agentRequest(person, tool, approved) {
  const { registry, catalog } = await get("files/agent.json");
  const spec = catalog[tool];
  const args_sha256 = "a".repeat(64); // stands for the hash of the arguments, which this page doesn't have
  const evaluation_id = "browser-demo";
  const request = {
    agent_id: "release-agent",
    actor_chain: [{ type: "human", id: person }, { type: "agent", id: "release-agent" }],
    claimed_autonomy_tier: registry.agents["release-agent"].autonomy_tier,
    evaluation_id,
    request: {
      action: spec.action, requested_scope: spec.required_scope, modifies_own_controls: false, model_route: "nsl-private",
      data_classification: "internal", task_sensitivity: spec.impact === "high" ? "high-impact" : "routine",
    },
    mcp: { tool, args_sha256 },
  };
  if (approved) {
    request.approval = {
      status: "approved", approver_type: "human", approver: "change-manager", justification: "Reviewed synthetic change",
      evaluation_id, action: spec.action, requested_scope: spec.required_scope, args_sha256, policy_revision: registry.policy_revision,
    };
  }
  return request;
}

export async function checkAgent(request) {
  const result = await decide(gate, request);
  if (!["allow", "deny", "require_approval"].includes(result.verdict)) throw new Error("the policy gave an unknown verdict");
  return result;
}
