import { AS_OF, agentRequest, checkAgent, checkExports, checkPlan, planWith, readList } from "./checks.js";

const REPOSITORY = "https://github.com/michaelxhuber/grc-engineering-portfolio";
const REASONS = {
  AGENT_HUMAN_SCOPE_EXCEEDED: "The person isn't allowed to do this, so the agent isn't either.",
  MCP_TOOL_NOT_EXPOSED: "The agent doesn't offer this tool to the person.",
  AGENT_APPROVAL_REQUIRED: "A deployment needs an approval from somebody else.",
};
const VERDICTS = { allow: ["pass", "Allowed"], deny: ["fail", "Denied"], require_approval: ["wait", "Needs approval"] };
const byId = (id) => document.getElementById(id);
const day = (value) => new Date(`${value}T00:00:00Z`).toLocaleDateString("en-GB", { day: "numeric", month: "short", timeZone: "UTC" });

function make(tag, text, attributes = {}) {
  const element = Object.assign(document.createElement(tag), attributes);
  element.append(text);
  return element;
}

function show(id, state, title, lines = [], after = "") {
  const box = byId(id);
  box.hidden = false;
  box.dataset.state = state;
  box.replaceChildren(make("strong", title));
  if (lines.length) {
    const list = document.createElement("ul");
    list.append(...lines.map((parts) => {
      const item = document.createElement("li");
      item.append(...parts);
      return item;
    }));
    box.append(list);
  }
  if (after) box.append(make("p", after));
}

/** Runs a check and shows its result. Only the newest run of a box may write to it, and an error is never a pass. */
const newest = {};
async function run(id, waiting, check) {
  const mine = newest[id] = (newest[id] ?? 0) + 1;
  show(id, "running", waiting);
  let result;
  try {
    result = await check();
  } catch (error) {
    console.error(error);
    result = ["error", "Not tested", [[`The check couldn't run: ${error.message}`]]];
  }
  if (mine === newest[id]) show(id, ...result);
}

let accounts = [];
let pythonLoaded = false;

async function showAccounts() {
  const [rows, people] = await Promise.all([readList("accounts"), readList("people")]);
  accounts = rows;
  const lastDay = Object.fromEntries(people.map((person) => [person.person_id, person.last_day]));
  byId("accounts").replaceChildren(...rows.map((account) => {
    const left = lastDay[account.person_id];
    const choices = new Map([["", "Active"]]);
    if (left) choices.set(left, `Disabled ${day(left)}`);
    if (account.disabled_on) choices.set(account.disabled_on, `Disabled ${day(account.disabled_on)}`);
    choices.set(AS_OF, `Disabled ${day(AS_OF)}`);
    if (left > AS_OF) choices.delete(left); // nobody can disable an account in the future
    const select = document.createElement("select");
    select.setAttribute("aria-label", `Status of ${account.account_id}`);
    select.append(...[...choices].sort().map(([value, label]) => make("option", label, { value })));
    select.value = account.disabled_on;
    select.addEventListener("change", () => {
      account.disabled_on = select.value;
      account.status = select.value ? "disabled" : "active";
      if (pythonLoaded) runLeavers();
      else byId("leavers-result").hidden = true;
    });
    const row = document.createElement("tr");
    const owner = left === undefined ? "Unknown" : left ? day(left) : "None";
    row.append(make("th", make("code", account.account_id), { scope: "row" }), make("td", owner), make("td", select));
    return row;
  }));
}

function runLeavers() {
  return run("leavers-result", pythonLoaded ? "Running" : "Loading Python", async () => {
    if (!accounts.length) throw new Error("the lists didn't load. Reload the page");
    const report = await checkExports({ accounts, only: ["leaver-accounts"] });
    pythonLoaded = true;
    byId("size").hidden = true;
    const [result] = report.results;
    const after = `Not proven: ${result.not_proven}.`;
    const findings = result.findings.map((finding) => [make("code", finding.id), `: ${finding.reason}`]);
    if (result.status === "pass" && !findings.length) return ["pass", "Pass", [], after];
    if (result.status === "fail" && findings.length) return ["fail", `Fail: ${findings.length} ${findings.length === 1 ? "finding" : "findings"}`, findings, after];
    return ["error", "Not tested", [[result.error ?? "The lists have no case for this rule."]]];
  });
}

function runBuckets() {
  const encrypted = ["primary", "log"].filter((name) => byId(`bucket-${name}`).checked);
  return run("buckets-result", "Running", async () => {
    const reasons = await checkPlan(await planWith(encrypted));
    return reasons.length ? ["fail", "Plan rejected", reasons.map((reason) => [reason])] : ["pass", "Plan accepted"];
  });
}

function runAgent() {
  return run("agent-result", "Running", async () => {
    const request = await agentRequest(byId("person").value, byId("tool").value, byId("approval").value === "yes");
    const { verdict, reason_codes: codes } = await checkAgent(request);
    const lines = codes.map((code) => [REASONS[code] ? `${REASONS[code]} ` : "", make("code", code)]);
    return [...VERDICTS[verdict], lines];
  });
}

async function showSource() {
  const { commit } = await (await fetch("files/build.json")).json();
  for (const link of document.querySelectorAll("[data-source]")) link.href = `${REPOSITORY}/blob/${commit}/${link.dataset.source}`;
  Object.assign(byId("commit"), { textContent: commit.slice(0, 7), href: `${REPOSITORY}/commit/${commit}` });
}

byId("run-leavers").addEventListener("click", runLeavers);
for (const id of ["bucket-primary", "bucket-log"]) byId(id).addEventListener("change", runBuckets);
for (const id of ["person", "tool", "approval"]) byId(id).addEventListener("change", runAgent);
showAccounts().catch((error) => show("leavers-result", "error", "Not tested", [[`The lists didn't load: ${error.message}`]]));
showSource().catch(console.error);
runBuckets();
runAgent();
