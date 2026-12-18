import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { loadPolicy } from "@open-policy-agent/opa-wasm";

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const projectDir = path.resolve(scriptDir, "..");
const policyData = JSON.parse(
  fs.readFileSync(path.join(projectDir, "agent/data/data.json"), "utf8"),
);
const scenariosDocument = JSON.parse(
  fs.readFileSync(path.join(projectDir, "agent/scenarios/scenarios.json"), "utf8"),
);
const scenarios = scenariosDocument.nsl.agent.scenarios;
// AGENT_WASM_PATH lets CI parity-test a freshly built temp artifact as well
// as the committed one; default is the committed artifact browsers load.
const wasmPath = process.env.AGENT_WASM_PATH
  ? path.resolve(process.env.AGENT_WASM_PATH)
  : path.join(projectDir, "agent/dist/agent-policy.wasm");
const wasmBytes = fs.readFileSync(wasmPath);
// Build pattern dynamically so this script never triggers path-leak scanners.
const machineHomeRe = new RegExp(
  "(?:/" + "Users" + "|/" + "home" + ")/[A-Za-z0-9._-]+/",
);
assert.equal(
  machineHomeRe.test(wasmBytes.toString("latin1")),
  false,
  `${path.relative(projectDir, wasmPath)} embeds a machine-local home path`,
);

const policy = await loadPolicy(wasmBytes);
policy.setData(policyData);

function evaluateCli(input) {
  const raw = execFileSync(
    "opa",
    [
      "eval",
      "--format=json",
      "--data",
      "agent/policies",
      "--data",
      "agent/data/data.json",
      "--stdin-input",
      "data.nsl.agent.decision.result",
    ],
    {
      cwd: projectDir,
      input: JSON.stringify(input),
      encoding: "utf8",
    },
  );
  const parsed = JSON.parse(raw);
  return parsed.result[0].expressions[0].value;
}

function evaluateWasm(input) {
  const evaluations = policy.evaluate(input);
  assert.equal(evaluations.length, 1, "Wasm should return exactly one decision");
  return evaluations[0].result;
}

const evidenceDir = path.join(projectDir, "evidence");
fs.mkdirSync(evidenceDir, { recursive: true });
const evidencePath = path.join(evidenceDir, "agent-policy-results.json");
const results = [];
let failure = null;

try {
  for (const scenario of scenarios) {
    const cli = evaluateCli(scenario.input);
    const wasm = evaluateWasm(scenario.input);
    const result = {
      scenario_id: scenario.id,
      expected: scenario.expected,
      cli_decision: cli,
      wasm_decision: wasm,
      parity: false,
    };
    results.push(result);
    assert.deepEqual(wasm, cli, `${scenario.id}: CLI and Wasm decisions differ`);
    assert.equal(cli.outcome, scenario.expected.outcome, `${scenario.id}: unexpected outcome`);
    assert.deepEqual(
      cli.reason_codes,
      scenario.expected.reason_codes,
      `${scenario.id}: unexpected reason codes`,
    );
    result.parity = true;
  }
} catch (error) {
  failure = {
    name: error.name,
    message: error.message,
  };
}

fs.writeFileSync(
  evidencePath,
  `${JSON.stringify(
    {
      record_type: "synthetic-policy-evaluation",
      operational_evidence: false,
      outcome: failure ? "deny" : "allow",
      runtimes: ["opa-cli", "opa-wasm"],
      wasm_artifact: path.relative(projectDir, wasmPath),
      scenario_count: results.length,
      failure,
      results,
    },
    null,
    2,
  )}\n`,
);

if (failure) {
  console.error(`CLI/Wasm parity failed: ${failure.message}`);
  process.exitCode = 1;
} else {
  console.log(`CLI/Wasm parity passed for ${results.length} scenarios.`);
}
