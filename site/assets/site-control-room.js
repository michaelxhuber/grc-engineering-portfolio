    let controlRoomPolicyPromise = null;
    function controlRoomScenarios() {
      return siteConfig.controlRoom?.scenarios || [];
    }

    function activeControlRoomScenario() {
      const scenarios = controlRoomScenarios();
      return scenarios.find(scenario => scenario.id === state.controlRoomScenario) || scenarios[0] || null;
    }

    function controlRoomStatusClass(value) {
      return String(value || "unknown").toLowerCase().replace(/[^a-z0-9_-]/g, "");
    }

    function renderScenarioInput(scenario) {
      if (!scenario) return;
      const input = scenario.input;
      const request = input.request;
      document.getElementById("scenario-input").innerHTML =
        '<h3>Request context</h3><dl>' +
        '<dt>Agent</dt><dd>' + escapeHtml(input.agent_id) + '</dd>' +
        '<dt>Actor chain</dt><dd>' + escapeHtml(input.actor_chain.map(actor => actor.type + ":" + actor.id).join(" → ")) + '</dd>' +
        '<dt>Scope</dt><dd>' + escapeHtml(request.requested_scope) + '</dd>' +
        '<dt>Action</dt><dd>' + escapeHtml(request.action) + '</dd>' +
        '<dt>Environment</dt><dd>' + escapeHtml(request.environment) + '</dd>' +
        '<dt>Data</dt><dd>' + escapeHtml(request.data_classification) + '</dd>' +
        '<dt>Task</dt><dd>' + escapeHtml(request.task_sensitivity) + '</dd>' +
        '<dt>Route</dt><dd>' + escapeHtml(request.model_route) + '</dd>' +
        '<dt>Approval</dt><dd>' + escapeHtml(input.approval.status) + '</dd>' +
        '</dl>';
    }

    function renderControlRoomSelector() {
      const scenarios = controlRoomScenarios();
      if (!state.controlRoomScenario && scenarios.length) state.controlRoomScenario = scenarios[0].id;
      document.getElementById("scenario-selector").innerHTML = scenarios.map((scenario, index) =>
        '<button class="scenario-button" type="button" aria-pressed="' +
        (scenario.id === state.controlRoomScenario ? "true" : "false") +
        '" data-scenario-id="' + escapeHtml(scenario.id) + '">' +
        '<span class="scenario-number">' + String(index + 1).padStart(2, "0") + '</span>' +
        '<span><strong>' + escapeHtml(scenario.title) + '</strong><small>' +
        escapeHtml(scenario.summary) + '</small></span></button>'
      ).join("");
      renderScenarioInput(activeControlRoomScenario());
    }

    async function loadControlRoomPolicy() {
      if (controlRoomPolicyPromise) return controlRoomPolicyPromise;
      controlRoomPolicyPromise = (async () => {
        if (typeof opa === "undefined" || typeof opa.loadPolicy !== "function") {
          throw new Error("The local OPA Wasm runtime did not load.");
        }
        const response = await fetch(siteConfig.controlRoom.policyAsset, {cache: "default"});
        if (!response.ok) throw new Error("The local policy asset could not be loaded (HTTP " + response.status + ").");
        const policy = await opa.loadPolicy(await response.arrayBuffer());
        policy.setData(siteConfig.controlRoom.policyData);
        return policy;
      })();
      return controlRoomPolicyPromise;
    }

    function syntheticControlRoomRecord(scenario, decision) {
      return {
        record_type: "synthetic-policy-evaluation",
        operational_evidence: false,
        enforcement_performed: false,
        generated_by: "offline OPA WebAssembly demonstration",
        scenario: {
          id: scenario.id,
          title: scenario.title,
          summary: scenario.summary
        },
        input: scenario.input,
        decision
      };
    }

    function renderControlRoomDecision(scenario, decision) {
      state.controlRoomDecision = decision;
      document.getElementById("decision-runtime").textContent =
        "OPA Wasm / policy " + decision.policy_revision + " / " + decision.evaluation_id;
      document.getElementById("decision-path").innerHTML = decision.stages.map(stage =>
        '<div class="decision-stage" role="listitem">' +
        '<strong>' + escapeHtml(stage.label) + '</strong><span>' + decisionGlyph(stage.status) + escapeHtml(humanize(stage.status)) + '</span></div>'
      ).join("");

      const reasons = decision.reasons || [];
      const reasonHtml = reasons.length
        ? '<div class="reason-list">' + reasons.map(reason =>
          '<article class="reason-item"><strong>' + escapeHtml(reason.code) + '</strong><p>' +
          escapeHtml(reason.message) + '</p></article>'
        ).join("") + '</div>'
        : '<p class="reason-empty">No denial or approval-gate reason was returned. The request remains within the tested synthetic policy boundary.</p>';
      const route = decision.recommended_route
        ? siteConfig.controlRoom.policyData.nsl.agent.registry.models[decision.recommended_route]
        : null;
      const routing = route
        ? '<p class="reason-empty"><strong>Approved alternative route:</strong> ' +
          escapeHtml(decision.recommended_route) + ' / ' + escapeHtml(route.provider) + ' / ' +
          escapeHtml(route.route_type) + ' / ' + escapeHtml(route.retention_posture) + '</p>'
        : '';
      const remediation = decision.remediation?.length
        ? '<p class="reason-empty"><strong>Required approval or remediation:</strong> ' +
          escapeHtml(decision.remediation.join(" ")) + '</p>'
        : '';
      const references = decision.matched_controls?.length || decision.matched_risks?.length
        ? '<p class="reason-empty"><strong>Matched references:</strong> controls ' +
          escapeHtml((decision.matched_controls || []).join(", ") || "none") + '; risks ' +
          escapeHtml((decision.matched_risks || []).join(", ") || "none") + '.</p>'
        : '';
      document.getElementById("decision-summary").innerHTML =
        '<div class="outcome-panel"><span class="outcome-label">Outcome</span><strong class="outcome-value outcome-' +
        controlRoomStatusClass(decision.outcome) + '">' + decisionGlyph(decision.outcome) + escapeHtml(humanize(decision.outcome)) +
        '</strong></div><div class="decision-reasons"><h3>Reason path</h3>' +
        reasonHtml + routing + remediation + references + '</div>';

      const record = syntheticControlRoomRecord(scenario, decision);
      document.getElementById("decision-record").textContent = JSON.stringify(record, null, 2);
      document.getElementById("download-decision").disabled = false;
    }

    async function evaluateControlRoomScenario() {
      const scenario = activeControlRoomScenario();
      if (!scenario) return;
      state.controlRoomDecision = null;
      document.getElementById("decision-record").classList.remove("control-error");
      document.getElementById("decision-record").removeAttribute("role");
      document.querySelector(".control-decision").setAttribute("aria-busy", "true");
      document.getElementById("decision-runtime").textContent = "Evaluating through local OPA Wasm…";
      document.getElementById("decision-path").innerHTML = "";
      document.getElementById("decision-summary").innerHTML =
        '<div class="outcome-panel"><span class="outcome-label">Outcome</span><strong class="outcome-value">' + decisionGlyph("pending") + 'Pending</strong></div>' +
        '<div class="decision-reasons"><h3>Reason path</h3><p class="reason-empty">The local policy runtime is evaluating the selected synthetic request.</p></div>';
      document.getElementById("decision-record").textContent = "No decision record exists until policy evaluation completes.";
      document.getElementById("download-decision").disabled = true;
      try {
        const policy = await loadControlRoomPolicy();
        const evaluations = policy.evaluate(scenario.input);
        if (!Array.isArray(evaluations) || evaluations.length !== 1 || !evaluations[0].result) {
          throw new Error("The policy returned an unexpected decision shape.");
        }
        const decision = evaluations[0].result;
        if (
          decision.outcome !== scenario.expected.outcome ||
          JSON.stringify(decision.reason_codes) !== JSON.stringify(scenario.expected.reason_codes)
        ) {
          throw new Error("Browser policy integrity check failed: the decision differs from the verified scenario contract.");
        }
        renderControlRoomDecision(scenario, decision);
      } catch (error) {
        document.getElementById("decision-runtime").textContent = "Local policy runtime unavailable";
        document.getElementById("decision-summary").innerHTML =
          '<div class="outcome-panel"><span class="outcome-label">Outcome</span><strong class="outcome-value outcome-deny">' + decisionGlyph("deny") + 'No decision</strong></div>' +
          '<div class="decision-reasons"><h3>Runtime boundary</h3><p class="reason-empty">No fallback decision was invented. Start the portfolio through its local server and reload the page.</p></div>';
        const record = document.getElementById("decision-record");
        record.classList.add("control-error");
        record.setAttribute("role", "alert");
        record.textContent = error.message;
      } finally {
        document.querySelector(".control-decision").setAttribute("aria-busy", "false");
      }
    }

    function renderControlRoom() {
      document.getElementById("control-room-disclosure").textContent = siteConfig.controlRoom.disclosure;
      renderControlRoomSelector();
      evaluateControlRoomScenario();
    }

    function downloadControlRoomDecision() {
      const scenario = activeControlRoomScenario();
      if (!scenario || !state.controlRoomDecision) return;
      const record = syntheticControlRoomRecord(scenario, state.controlRoomDecision);
      const blob = new Blob([JSON.stringify(record, null, 2) + "\n"], {type: "application/json"});
      const href = URL.createObjectURL(blob);
      const link = document.createElement("a");
      link.href = href;
      link.download = scenario.id + ".synthetic-policy-evaluation.json";
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.setTimeout(() => URL.revokeObjectURL(href), 0);
    }
    document.getElementById("scenario-selector").addEventListener("click", event => {
      const button = event.target.closest("[data-scenario-id]");
      if (!button || button.dataset.scenarioId === state.controlRoomScenario) return;
      state.controlRoomScenario = button.dataset.scenarioId;
      document.querySelectorAll(".scenario-button").forEach(scenarioButton => {
        scenarioButton.setAttribute("aria-pressed", String(scenarioButton === button));
      });
      renderScenarioInput(activeControlRoomScenario());
      evaluateControlRoomScenario();
    });
    document.getElementById("download-decision").addEventListener("click", downloadControlRoomDecision);

    if (initialView === "control-room") renderControlRoom();
    syncLibraryScrollMargin();
    syncPageJumpMargin();
    watchTableWrapKeyboard();
    window.addEventListener("resize", syncLibraryScrollMargin);
    window.addEventListener("resize", syncPageJumpMargin);
    let pageJumpFrame = 0;
    window.addEventListener("scroll", () => {
      if (pageJumpFrame) return;
      pageJumpFrame = requestAnimationFrame(() => {
        pageJumpFrame = 0;
        markCurrentPageJumps();
      });
    }, { passive: true });
    requestAnimationFrame(markCurrentPageJumps);
    const libraryTools = document.querySelector(".library-tools");
    if (libraryTools && window.ResizeObserver) {
      new ResizeObserver(syncLibraryScrollMargin).observe(libraryTools);
    }
    detectLocalEditor();
    if (window.GRCCommandGraph) {
      window.GRCCommandGraph.mount(document.getElementById("command-graph"));
    }
    loadHash();
