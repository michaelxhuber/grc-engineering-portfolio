// Runs the built page in a real browser and compares its results with the command line tools.
//   node --test engineering/browser-demo/tests/browser.test.mjs
// SITE is the folder from build.sh and BROWSER_PATH a Chrome or Chromium. It also needs opa in the PATH.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import http from "node:http";
import { createRequire } from "node:module";
import path from "node:path";
import { after, before, test } from "node:test";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../..");
const lab = path.join(root, "engineering/grc-labs/grc-policy-as-code");
const { chromium } = createRequire(path.join(lab, "package.json"))("playwright-core");
const site = path.resolve(process.env.SITE ?? "");
const types = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".mjs": "text/javascript", ".json": "application/json", ".wasm": "application/wasm" };
const agent = "engineering/grc-labs/grc-policy-as-code/agent";
const GATE = [`${agent}/policies`, `${agent}/data/data.json`, "engineering/mcp-policy-gate/policy/mcp_gate.rego", "engineering/mcp-policy-gate/policy/data/tool_catalog.json"];
const S3 = ["engineering/compliance-pipeline/policies/sc28_encryption_aws.rego"];

let server, browser, address;
before(async () => {
  assert.ok(process.env.SITE && process.env.BROWSER_PATH, "set SITE and BROWSER_PATH");
  server = http.createServer((request, response) => {
    // GitHub Pages serves the page in a folder, so an address that starts at the top of the host must fail here too.
    const name = decodeURIComponent(new URL(request.url, "http://localhost").pathname).replace(/^\/demo\//, "");
    const file = path.join(site, name || "index.html");
    if (!request.url.startsWith("/demo/") || !file.startsWith(site + path.sep) || !fs.existsSync(file)) return response.writeHead(404).end();
    response.writeHead(200, { "content-type": types[path.extname(file)] ?? "application/octet-stream" });
    return fs.createReadStream(file).pipe(response);
  });
  await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
  address = `http://127.0.0.1:${server.address().port}/demo/`;
  browser = await chromium.launch({ executablePath: process.env.BROWSER_PATH, headless: true });
});
after(async () => {
  await browser?.close();
  server?.close();
});

async function open({ block, width = 390 } = {}) {
  const page = await browser.newPage({ viewport: { width, height: 844 } });
  page.problems = [];
  page.on("pageerror", (error) => page.problems.push(error.message));
  page.on("console", (message) => message.type() === "error" && page.problems.push(message.text()));
  page.on("request", (request) => request.url().startsWith(address) || request.url().startsWith("data:") || page.problems.push(`other address: ${request.url()}`));
  if (block) await page.route(block, (route) => route.abort());
  await page.goto(address);
  return page;
}

async function settled(page, id) {
  await page.waitForFunction((name) => ["pass", "fail", "wait", "error"].includes(document.getElementById(name).dataset.state), id, { timeout: 60_000 });
  return page.$eval(`#${id}`, (box) => ({ state: box.dataset.state, text: box.innerText }));
}

function opa(files, query, input) {
  return JSON.parse(execFileSync("opa", ["eval", "--format=raw", "--stdin-input", ...files.flatMap((file) => ["-d", file]), query],
    { cwd: root, input: JSON.stringify(input), encoding: "utf8" }));
}

test("Python in the browser writes the same report as the command line", async () => {
  const page = await open();
  const report = await page.evaluate(async () => (await import("./checks.js")).checkExports({ markdown: true }));
  assert.equal(report, fs.readFileSync(path.join(root, "engineering/grc-labs/export-checks/reports/example.md"), "utf8"));
  assert.deepEqual(page.problems, []);
  await page.close();
});

test("the bucket rule decides like OPA for every choice", async () => {
  const page = await open();
  const broken = JSON.parse(fs.readFileSync(path.join(root, "engineering/compliance-pipeline/evidence/plan-broken-sc28.json"), "utf8"));
  for (const encrypted of [["primary", "log"], ["primary"], ["log"], []]) {
    const [plan, reasons] = await page.evaluate(async (names) => {
      const checks = await import("./checks.js");
      const made = await checks.planWith(names);
      return [made, await checks.checkPlan(made)];
    }, encrypted);
    assert.equal(reasons.length, 2 - encrypted.length);
    assert.deepEqual(reasons, opa(S3, "data.compliance.sc28_aws.deny", plan).sort());
    if (!encrypted.length) assert.deepEqual(reasons, opa(S3, "data.compliance.sc28_aws.deny", broken).sort());
  }
  await page.close();
});

test("the agent rules decide like OPA for every choice", async () => {
  const page = await open();
  const verdicts = {};
  for (const person of ["employee-042", "employee-017"]) {
    for (const tool of ["read_ticket", "deploy_release"]) {
      for (const approved of [true, false]) {
        const [request, decision] = await page.evaluate(async (choice) => {
          const checks = await import("./checks.js");
          const made = await checks.agentRequest(...choice);
          return [made, await checks.checkAgent(made)];
        }, [person, tool, approved]);
        assert.deepEqual(decision, opa(GATE, "data.mcp.gate.result", request));
        verdicts[`${person} ${tool} ${approved}`] = decision.verdict;
      }
    }
  }
  assert.deepEqual(verdicts, {
    "employee-042 read_ticket true": "allow", "employee-042 read_ticket false": "allow",
    "employee-042 deploy_release true": "deny", "employee-042 deploy_release false": "deny",
    "employee-017 read_ticket true": "allow", "employee-017 read_ticket false": "allow",
    "employee-017 deploy_release true": "allow", "employee-017 deploy_release false": "require_approval",
  });
  await page.close();
});

test("a visitor can fix every finding", async () => {
  const page = await open();
  await page.click("#run-leavers");
  assert.match((await settled(page, "leavers-result")).text, /^Fail: 3 findings/);

  const choose = async (account, value) => {
    await page.selectOption(`[aria-label="Status of ${account}"]`, value);
    return settled(page, "leavers-result");
  };
  assert.match((await choose("acc-03", "2026-12-01")).text, /acc-03: disabled 18 days after/);
  assert.match((await choose("acc-03", "2026-11-13")).text, /^Fail: 2 findings/);
  assert.match((await choose("acc-99", "2026-12-01")).text, /^Fail: 1 finding\n/);
  const fixed = await choose("acc-04-admin", "2026-10-30");
  assert.equal(fixed.state, "pass");
  assert.match(fixed.text, /^Pass\n[\s\S]*Not proven: /);

  assert.equal((await settled(page, "buckets-result")).state, "pass");
  await page.click("#bucket-log");
  const rejected = await settled(page, "buckets-result");
  assert.equal(rejected.state, "fail");
  assert.match(rejected.text, /aws_s3_bucket\.log/);
  assert.doesNotMatch(rejected.text, /aws_s3_bucket\.primary/);

  assert.match((await settled(page, "agent-result")).text, /^Denied[\s\S]*AGENT_HUMAN_SCOPE_EXCEEDED/);
  await page.selectOption("#person", "employee-017");
  assert.match((await settled(page, "agent-result")).text, /^Allowed/);
  await page.selectOption("#approval", "no");
  assert.match((await settled(page, "agent-result")).text, /^Needs approval/);
  assert.deepEqual(page.problems, []);
  await page.close();
});

test("a check that can't run is never a pass", async () => {
  await Promise.all([["**/policies/s3.wasm", "buckets-result"], ["**/policies/s3.json", "buckets-result"], ["**/files/plan.json", "buckets-result"],
    ["**/policies/gate.wasm", "agent-result"], ["**/files/agent.json", "agent-result"], ["**/opa-wasm-browser.js", "agent-result"]].map(async ([block, id]) => {
    const page = await open({ block });
    const result = await settled(page, id);
    assert.equal(result.state, "error", block);
    assert.match(result.text, /^Not tested/);
    await page.close();
  }));
  await Promise.all(["**/pyodide.asm.wasm", "**/pyodide.asm.mjs", "**/python_stdlib.zip", "**/check_exports.py", "**/rules.json", "**/example/people.csv", "**/example/accounts.csv"].map(async (block) => {
    const page = await open({ block });
    await page.click("#run-leavers");
    await page.waitForFunction(() => document.getElementById("leavers-result").innerText.startsWith("Not tested"), null, { timeout: 60_000 });
    assert.equal((await settled(page, "leavers-result")).state, "error", block);
    await page.close();
  }));
});

test("the page fits a small phone and a computer", async () => {
  for (const width of [320, 390, 1280]) {
    const page = await open({ width });
    await page.waitForSelector("#accounts tr");
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), `scrolls sideways at ${width}`);
    assert.equal(await page.$$eval("a", (links) => links.filter((link) => !link.href.startsWith("https://")).length), 0, "a link has no address");
    await page.close();
  }
});
