    const WB_CHECKLIST = [
      { id: "scope", label: "ISMS scope statement reviewed for this period" },
      { id: "soa", label: "Statement of Applicability checked against current risks" },
      { id: "owners", label: "Risk and control owners confirmed" },
      { id: "evidence", label: "Evidence freshness sampled for required controls" },
      { id: "incidents", label: "Open incidents and exceptions reviewed" },
      { id: "management-review", label: "Management review inputs prepared" },
      { id: "internal-audit", label: "Internal audit findings tracked to closure" },
      { id: "improvements", label: "Improvement actions prioritised" }
    ];
    function renderDashboard() {
      const root = document.getElementById("dashboard-view");
      if (!root) return;
      root.querySelector('[data-wb-section-link="overview"]').setAttribute("aria-current", "page");

      const required = artefacts.filter(item => item.requirement === "required");
      const controls = artefacts.filter(item => item.type === "control");
      const processList = processes;

      const scenarios = siteConfig.riskScenarios || {};
      const scenarioIds = activeRiskIds(scenarios);
      const frameworks = siteConfig.frameworks || [];
      const phaseCounts = siteConfig.phaseCounts || dashCountBy(artefacts, item => item.pdcaPhase);
      const typeCounts = dashCountBy(artefacts, item => item.type);

      const entries = Object.entries(workbench.items || {});
      const pinned = entries.filter(([, v]) => v.pinned).length;
      const ready = entries.filter(([, v]) => v.status === "ready").length;
      const draft = entries.filter(([, v]) => v.status === "draft").length;
      const review = entries.filter(([, v]) => v.status === "review").length;
      const notes = entries.filter(([, v]) => (v.note || "").trim()).length;
      const checklistDone = WB_CHECKLIST.filter(item => workbench.checklist[item.id]).length;

      const requiredAttention = required.filter(item => {
        const st = wbItem(item.title).status;
        return st !== "ready" && st !== "na";
      });
      const statusAttention = artefacts.filter(item => {
        const st = wbItem(item.title).status;
        return st === "draft" || st === "review";
      });
      const controlsNoRisk = controls.filter(item => !(item.riskRefs || []).length && !RISK_REF_EXEMPT.has(item.title));

      // Clause coverage
      const clauseMap = new Map();
      artefacts.forEach(item => {
        ["ISO 27001", "ISO 27002"].forEach(fw => {
          ((item.clauses || {})[fw] || []).forEach(code => {
            const key = fw + "::" + code;
            if (!clauseMap.has(key)) clauseMap.set(key, []);
            clauseMap.get(key).push(item.title);
          });
        });
      });
      let clausesReady = 0;
      clauseMap.forEach(titles => {
        if (titles.some(title => wbItem(title).status === "ready")) clausesReady += 1;
      });
      const clauseTotal = clauseMap.size || 1;

      // Risk coverage: scenarios with at least one ready-linked artefact
      let risksWithReady = 0;
      let risksUnlinked = 0;
      scenarioIds.forEach(id => {
        const linked = artefacts.filter(item => (item.riskRefs || []).includes(id));
        if (!linked.length) risksUnlinked += 1;
        if (linked.some(item => wbItem(item.title).status === "ready")) risksWithReady += 1;
      });

      const kpis = document.getElementById("dash-kpis");
      if (kpis) {
        kpis.innerHTML = [
          [artefacts.length, "Artefacts", siteConfig.pages.library],
          [required.length, "Required", siteConfig.pages.library + "#requirement=required"],
          [controls.length, "Controls", siteConfig.pages.library + "#type=control"],
          [processList.length, "Processes", siteConfig.pages.processes],
          [scenarioIds.length, "Risk scenarios", siteConfig.pages.pdca],
          [frameworks.length, "Frameworks", siteConfig.pages.library]
        ].map(([n, label, href]) =>
          '<a class="dash-kpi" href="' + escapeHtml(href) + '"><strong>' + n + '</strong><span>' + label + "</span></a>"
        ).join("");
      }

      const wbBody = document.getElementById("dash-wb-body");
      if (wbBody) {
        const totalTracked = entries.length;
        wbBody.innerHTML =
          '<div class="dash-meter"><div class="dash-meter-top"><span>Tracked artefacts</span><strong>' + totalTracked +
          "</strong></div><div class=\"dash-bar-track\"><div class=\"dash-bar-fill\" style=\"width:" +
          Math.min(100, totalTracked ? 100 : 0) + '%"></div></div></div>' +
          '<div class="dash-stack">' +
          '<div class="dash-stack-item"><span>Pinned working set</span><span class="dash-pill">' + pinned + "</span></div>" +
          '<div class="dash-stack-item"><span>Ready</span>' + statusPill("ready", ready) + "</div>" +
          '<div class="dash-stack-item"><span>Draft / in review</span>' + statusPill("review", draft + review) + "</div>" +
          '<div class="dash-stack-item"><span>Notes</span><span class="dash-pill">' + notes + "</span></div>" +
          '<div class="dash-stack-item"><span>Audit prep checklist</span><span class="dash-pill">' +
          checklistDone + " / " + WB_CHECKLIST.length + "</span></div>" +
          "</div>";
      }

      const attnMeta = document.getElementById("dash-attn-meta");
      const attnBody = document.getElementById("dash-attn-body");
      // Site 75: a visitor who has tracked nothing yet gets a welcome, not a list of "Not set" rows.
      const firstVisit = entries.length === 0;
      if (attnMeta) {
        attnMeta.textContent = firstVisit ? "Not started"
          : (requiredAttention.length + statusAttention.length + controlsNoRisk.length) + " signals";
      }
      if (attnBody && firstVisit) {
        attnBody.innerHTML = '<div class="wb-empty"><p><strong>Your private tracker.</strong> Pin artefacts, set a status and add notes to follow an implementation. ' +
          'The ' + required.length + ' required artefacts appear here until you mark them ready. Everything stays in this browser; nothing is sent anywhere.</p>' +
          '<p><a href="' + escapeHtml(siteConfig.pages.library + "#requirement=required") + '">Browse the required artefacts →</a></p></div>';
      } else if (attnBody) {
        const rows = [];
        requiredAttention.slice(0, 6).forEach(item => {
          const st = wbItem(item.title).status;
          rows.push('<div class="dash-stack-item"><a href="' + escapeHtml(artefactHref(item.title)) +
            '" data-artifact-title="' + escapeHtml(item.title) + '">' + escapeHtml(item.title) +
            '</a>' + statusPill("warn", "required · " + escapeHtml(WB_STATUS_LABELS[st] || st)) + "</div>");
        });
        statusAttention.filter(item => item.requirement !== "required").slice(0, 4).forEach(item => {
          const st = wbItem(item.title).status;
          rows.push('<div class="dash-stack-item"><a href="' + escapeHtml(artefactHref(item.title)) +
            '" data-artifact-title="' + escapeHtml(item.title) + '">' + escapeHtml(item.title) +
            '</a>' + statusPill("review", escapeHtml(WB_STATUS_LABELS[st] || st)) + "</div>");
        });
        controlsNoRisk.slice(0, 4).forEach(item => {
          rows.push('<div class="dash-stack-item"><a href="' + escapeHtml(artefactHref(item.title)) +
            '" data-artifact-title="' + escapeHtml(item.title) + '">' + escapeHtml(item.title) +
            '</a>' + statusPill("warn", "no risk link") + "</div>");
        });
        attnBody.innerHTML = rows.length
          ? '<div class="dash-stack">' + rows.join("") + "</div>"
          : '<div class="wb-empty">No attention items. Pin work in Workbench or mark required artefacts ready.</div>';
      }

      const pdcaBody = document.getElementById("dash-pdca-body");
      if (pdcaBody) {
        const total = artefacts.length || 1;
        const order = ["plan", "do", "check", "act"];
        pdcaBody.innerHTML = order.map(phase => {
          const n = phaseCounts[phase] || 0;
          const pct = Math.round((n / total) * 100);
          const label = siteConfig.pdca?.[phase]?.label || phase;
          return '<div class="dash-bar-row"><strong>' + escapeHtml(label) +
            '</strong><div class="dash-bar-track"><div class="dash-bar-fill ' + phase +
            '" style="width:' + pct + '%"></div></div><span>' + n + "</span></div>";
        }).join("");
      }

      const covBody = document.getElementById("dash-cov-body");
      if (covBody) {
        const clausePct = Math.round((clausesReady / clauseTotal) * 100);
        const riskPct = scenarioIds.length ? Math.round((risksWithReady / scenarioIds.length) * 100) : 0;
        covBody.innerHTML =
          '<div class="dash-meter"><div class="dash-meter-top"><span>Clauses with ≥1 ready artefact</span><strong>' +
          clausesReady + " / " + clauseMap.size + " (" + clausePct + "%)</strong></div>" +
          '<div class="dash-bar-track"><div class="dash-bar-fill" style="width:' + clausePct + '%"></div></div></div>' +
          '<div class="dash-meter"><div class="dash-meter-top"><span>Risk scenarios with ready link</span><strong>' +
          risksWithReady + " / " + scenarioIds.length + " (" + riskPct + "%)</strong></div>" +
          '<div class="dash-bar-track"><div class="dash-bar-fill do" style="width:' + riskPct + '%"></div></div></div>' +
          '<div class="dash-stack">' +
          '<div class="dash-stack-item"><span>Risk scenarios with no linked artefact</span>' +
          statusPill(risksUnlinked ? "warn" : "", risksUnlinked) + "</div>" +
          '<div class="dash-stack-item"><span>Controls missing risk link (gaps)</span>' +
          statusPill(controlsNoRisk.length ? "warn" : "ready", controlsNoRisk.length) + "</div>" +
          '<div class="dash-stack-item"><span>MS controls (no RS by design)</span><span class="dash-pill">' +
          controls.filter(item => RISK_REF_EXEMPT.has(item.title)).length + "</span></div>" +
          '<div class="dash-stack-item"><span>Required artefacts not ready</span>' +
          statusPill(requiredAttention.length ? "warn" : "ready", requiredAttention.length) + "</div>" +
          "</div>";
      }

      const nextBody = document.getElementById("dash-next-body");
      if (nextBody) {
        const actions = [];
        if (!pinned) {
          actions.push({
            href: "workbench.html",
            title: "Build a working set",
            body: "Pin the artefacts you are implementing this week."
          });
        }
        if (requiredAttention.length) {
          actions.push({
            href: "workbench.html?filter=required",
            title: "Close required gaps",
            body: requiredAttention.length + " required artefacts are not marked ready."
          });
        }
        if (controlsNoRisk.length) {
          actions.push({
            href: "library.html",
            title: "Fix control–risk traceability",
            body: controlsNoRisk.length + " risk-treating controls still lack riskRefs (MS controls excluded)."
          });
        }
        if (checklistDone < WB_CHECKLIST.length) {
          actions.push({
            href: "workbench.html?coverage=checklist",
            title: "Advance audit prep",
            body: (WB_CHECKLIST.length - checklistDone) + " checklist items still open."
          });
        }
        actions.push({
          href: "assurance.html",
          title: "Explore Engineering Labs",
          body: "Learning portfolio for evidence and automation patterns."
        });
        actions.push({
          href: "control-room.html",
          title: "Open Policy Simulator",
          body: "Evaluate synthetic agent requests against local policy."
        });
        if (siteConfig.soa) {
          actions.push({
            href: "soa.html",
            title: "Review the SoA board",
            body: siteConfig.soa.applicable + " of " + siteConfig.soa.total +
              " Annex A controls applicable — justification and status per control."
          });
        }
        nextBody.innerHTML = actions.slice(0, 8).map(action =>
          '<a class="dash-action" href="' + escapeHtml(action.href) + '"><strong>' +
          escapeHtml(action.title) + "</strong><span>" + escapeHtml(action.body) + "</span></a>"
        ).join("");
      }

      const typesBody = document.getElementById("dash-types-body");
      if (typesBody) {
        const order = ["policy", "procedure", "control", "record"];
        const total = artefacts.length || 1;
        typesBody.innerHTML = order.map(type => {
          const n = typeCounts[type] || 0;
          const pct = Math.round((n / total) * 100);
          return '<div class="dash-bar-row"><strong>' + escapeHtml(typeLabels[type] || type) +
            '</strong><div class="dash-bar-track"><div class="dash-bar-fill" style="width:' + pct +
            '%"></div></div><span>' + n + "</span></div>";
        }).join("");
      }
    }

    pageHooks.renderDashboard = renderDashboard;
    if (initialView === "dashboard") renderDashboard();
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
