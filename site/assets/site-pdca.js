    function renderPdcaView() {
      const phases = ["plan", "do", "check", "act"];
      const byPhase = {plan: [], do: [], check: [], act: []};
      artefacts.forEach(item => { (byPhase[item.pdcaPhase] || (byPhase[item.pdcaPhase] = [])).push(item); });
      // Risk assessment and treatment (clauses 6.1.2/6.1.3) are Plan activities,
      // so the Plan phase leads with the risk scenarios from the vault catalogue.
      const scenarios = siteConfig.riskScenarios || {};
      const riskIds = activeRiskIds(scenarios).sort();
      const riskBlock = riskIds.length
        ? '<div class="pdca-type-head">Risk scenarios assessed in this phase · ' + riskIds.length + "</div>" +
          '<div class="pdca-phase-list" style="margin-bottom:14px">' + riskIds.map(id => {
            const treating = artefacts.filter(item => (item.riskRefs || []).includes(id)).length;
            const text = scenarios[id].scenario || "";
            const short = text.length > 70 ? text.slice(0, 70).replace(/\s+\S*$/, "") + "…" : text;
            return '<button class="pdca-chip" type="button" data-risk-ref="' + escapeHtml(id) + '">' +
              '<span class="pdca-chip-type">' + escapeHtml(id) + " · treats " + treating + " artefact" +
              (treating === 1 ? "" : "s") + "</span>" +
              '<span class="pdca-chip-title">' + escapeHtml(short) + "</span></button>";
          }).join("") + "</div>"
        : "";
      renderSectionIndex("pdca-jumps", phases.filter(phase => byPhase[phase]?.length || (phase === "plan" && riskIds.length)).map(phase =>
        pageJumpLink("pdca-group-" + phase, siteConfig.pdca[phase].label, (byPhase[phase] || []).length)));
      const openPlan = !compactLayout();
      document.getElementById("pdca-lifecycle").innerHTML = phases.map(phase => {
        const info = siteConfig.pdca[phase];
        const items = (byPhase[phase] || []).slice().sort((a, b) => a.title.localeCompare(b.title));
        return '<details class="pdca-phase page-jump-target ' + phaseClass(phase) + '" id="pdca-group-' + phase + '"' +
          (phase === "plan" && openPlan ? " open" : "") + ">" +
          '<summary class="pdca-phase-head">' +
            '<span class="pdca-phase-verb"><span class="pdca" aria-hidden="true"></span>' + escapeHtml(info.label) + "</span>" +
            '<span class="pdca-phase-heading"><h2>' + escapeHtml(info.intent) + '</h2><span>' +
              escapeHtml(info.system) + "</span></span>" +
            '<span class="pdca-phase-count">' + items.length + " artefacts</span>" +
            '<span class="pdca-phase-marker" aria-hidden="true"></span>' +
          "</summary>" +
          '<div class="pdca-phase-content"><p class="pdca-phase-engineering"><strong>GRC Engineering:</strong> ' +
            escapeHtml(info.engineering) + "</p>" +
          (phase === "plan" ? riskBlock : "") +
          '<div class="pdca-phase-list">' +
            (function () {
              const order = ["policy", "procedure", "control", "record"];
              let out = "";
              order.forEach(type => {
                const group = items.filter(item => item.type === type);
                if (!group.length) return;
                out += '<div class="pdca-type-head">' + escapeHtml(typeLabels[type] || type) +
                  " · " + group.length + "</div>";
                out += group.map(item =>
                  '<button class="pdca-chip" type="button" data-artifact-title="' + escapeHtml(item.title) + '">' +
                    '<span class="pdca-chip-type">' +
                    (item.requirement === "required" ? "Required" : "Supporting") + "</span>" +
                    '<span class="pdca-chip-title">' + escapeHtml(item.title) + "</span>" +
                  "</button>"
                ).join("");
              });
              const rest = items.filter(item => !order.includes(item.type));
              if (rest.length) {
                out += '<div class="pdca-type-head">Other · ' + rest.length + "</div>";
                out += rest.map(item =>
                  '<button class="pdca-chip" type="button" data-artifact-title="' + escapeHtml(item.title) + '">' +
                    '<span class="pdca-chip-type">' + escapeHtml(typeLabels[item.type] || item.type) + "</span>" +
                    '<span class="pdca-chip-title">' + escapeHtml(item.title) + "</span>" +
                  "</button>"
                ).join("");
              }
              return out;
            })() +
          "</div></div>" +
        "</details>";
      }).join("");
    }

    renderPdcaView();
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
