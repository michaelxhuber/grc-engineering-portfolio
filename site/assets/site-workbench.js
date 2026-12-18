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
    let pendingWorkbenchImport = null;
    function renderWorkbenchStats() {
      const el = document.getElementById("wb-stats");
      if (!el) return;
      const entries = Object.values(workbench.items);
      const pinned = entries.filter(item => item.pinned).length;
      const ready = entries.filter(item => item.status === "ready").length;
      const attention = entries.filter(item => item.status === "draft" || item.status === "review").length;
      const notes = entries.filter(item => (item.note || "").trim()).length;
      el.innerHTML =
        '<div class="wb-stat"><strong>' + pinned + '</strong><span>Pinned in working set</span></div>' +
        '<div class="wb-stat" data-summary="ready"><strong>' + ready + '</strong><span>Marked ready</span></div>' +
        '<div class="wb-stat" data-summary="attention"><strong>' + attention + '</strong><span>Draft or in progress</span></div>' +
        '<div class="wb-stat"><strong>' + notes + '</strong><span>With personal notes</span></div>';
    }

    function workbenchListItems() {
      const filter = document.getElementById("wb-filter")?.value || "pinned";
      const statusFilter = document.getElementById("wb-status-filter")?.value || "all";
      const query = (document.getElementById("wb-search")?.value || "").trim().toLowerCase();
      let items = artefacts.slice();
      if (filter === "pinned") items = items.filter(item => wbItem(item.title).pinned);
      else if (filter === "required") items = items.filter(item => item.requirement === "required");
      else if (filter === "controls") items = items.filter(item => item.type === "control");
      else if (filter === "attention") {
        items = items.filter(item => {
          const stateItem = wbItem(item.title);
          return stateItem.status === "draft" || stateItem.status === "review" || (stateItem.note && stateItem.status === "unset");
        });
      }
      if (statusFilter !== "all") {
        items = items.filter(item => wbItem(item.title).status === statusFilter);
      }
      if (query) {
        items = items.filter(item => {
          const clauses = Object.entries(item.clauses || {}).flatMap(([fw, list]) =>
            (list || []).map(code => fw + " " + code)
          ).join(" ").toLowerCase();
          return (item.title + " " + item.summary + " " + clauses).toLowerCase().includes(query);
        });
      }
      return items.sort((a, b) => {
        const ap = wbItem(a.title).pinned ? 0 : 1;
        const bp = wbItem(b.title).pinned ? 0 : 1;
        if (ap !== bp) return ap - bp;
        return a.title.localeCompare(b.title);
      });
    }

    const wbDisclosureState = new Map();
    function wbDisclosureAttrs(key, initiallyOpen = false) {
      return ' data-wb-disclosure="' + escapeHtml(key) + '"' + ((wbDisclosureState.get(key) ?? initiallyOpen) ? ' open' : '');
    }
    function renderWorkbenchList() {
      const list = document.getElementById("wb-list");
      const meta = document.getElementById("wb-list-meta");
      if (!list) return;
      list.querySelectorAll("details[data-wb-disclosure]").forEach(node => wbDisclosureState.set(node.dataset.wbDisclosure, node.open));
      const items = workbenchListItems();
      if (meta) meta.textContent = items.length + " shown";
      if (!items.length && (document.getElementById("wb-search").value.trim() || document.getElementById("wb-status-filter").value !== "all" || document.getElementById("wb-filter").value !== "pinned")) {
        list.innerHTML = '<div class="wb-empty"><h3>No matching artefacts.</h3><p>Try another search or status filter.</p><a class="eng-link" href="workbench.html?filter=all">Show all artefacts →</a></div>';
        return;
      }
      if (!items.length) {
        list.innerHTML = '<div class="wb-empty"><span class="eng-step">BUILD A WORKING SET</span><h3>Start with the artefacts that matter.</h3><p>Pin a policy, control, or record from the Library. Set its status and keep your implementation notes here.</p><a class="eng-link" href="library.html">Choose artefacts from the Library <span aria-hidden="true">→</span></a><p><a href="workbench.html?filter=required">Or review the required artefacts</a></p></div>';
        return;
      }
      document.getElementById("wb-catalogue-summary").textContent = artefacts.length + " artefacts across Plan, Do, Check and Act.";
      const phases = ["plan", "do", "check", "act"];
      list.innerHTML = phases.map(phase => {
        const group = items.filter(item => String(item.pdcaPhase).toLowerCase() === phase);
        if (!group.length) return "";
        return '<details class="wb-phase"' + wbDisclosureAttrs("phase:" + phase, true) + '><summary class="wb-phase-heading"><span class="pdca" data-phase="' + phase + '" aria-hidden="true"></span>' +
          escapeHtml(siteConfig.pdca[phase]?.label || phase) + '<span class="group-count">' + group.length + '</span></summary>' +
          '<div class="wb-phase-rows"><div class="wb-columns" aria-hidden="true"><span>Pin</span><span>Artefact / type / note</span><span>Local progress</span></div>' + group.map((item, index) => {
        const stateItem = wbItem(item.title);
        return (index === 5 ? '<details class="wb-more"' + wbDisclosureAttrs('more:' + phase) + '><summary>Show ' + (group.length - 5) + ' more</summary>' : '') + '<article class="wb-row">' +
          '<button type="button" class="wb-pin" data-wb-pin="' + escapeHtml(item.title) +
          '" aria-pressed="' + (stateItem.pinned ? "true" : "false") + '" aria-label="' +
          (stateItem.pinned ? "Unpin" : "Pin") + ' ' + escapeHtml(item.title) + '">' +
          (stateItem.pinned ? "★" : "☆") + "</button>" +
          '<div class="wb-row-main">' +
            '<button type="button" class="wb-row-title" data-artifact-title="' + escapeHtml(item.title) + '">' +
              escapeHtml(item.title) + "</button>" +
            '<div class="wb-row-meta">' +
              '<span>' + escapeHtml(typeLabels[item.type] || item.type) + "</span>" +
              '<span>' + escapeHtml(siteConfig.pdca[item.pdcaPhase]?.label || item.pdcaPhase) + "</span>" +
              (item.requirement === "required" ? "<span>Required</span>" : "") +
              (item.riskRefs?.length ? "<span>" + item.riskRefs.length + " risks</span>" : "") +
            "</div>" +
            '<details class="wb-note-disclosure"' + wbDisclosureAttrs('note:' + item.title) + '><summary>' + (stateItem.note ? 'Personal note' : 'Add note') + '</summary><textarea class="wb-note" aria-label="Private note for ' + escapeHtml(item.title) + '" data-wb-note="' + escapeHtml(item.title) +
            '" placeholder="Private note (local only)">' + escapeHtml(stateItem.note) + "</textarea></details>" +
          "</div>" +
          wbStatusSelect(item.title, stateItem.status) +
        "</article>";
        }).join("") + (group.length > 5 ? "</details>" : "") + "</div></details>";
      }).join("");
    }
    function renderWorkbenchCoverage() {
      const body = document.getElementById("wb-coverage-body");
      if (!body) return;
      const tab = workbench.coverageTab || "clauses";
      document.querySelectorAll(".wb-tab").forEach(btn => {
        const active = btn.dataset.wbTab === tab;
        btn.classList.toggle("active", active);
        btn.setAttribute("aria-selected", active ? "true" : "false");
      });
      if (tab === "checklist") {
        body.innerHTML = WB_CHECKLIST.map(item =>
          '<div class="wb-check-row"><label>' +
          '<input type="checkbox" data-wb-check="' + item.id + '"' +
          (workbench.checklist[item.id] ? " checked" : "") + " />" +
          "<span>" + escapeHtml(item.label) + "</span></label></div>"
        ).join("");
        return;
      }
      if (tab === "risks") {
        const scenarios = siteConfig.riskScenarios || {};
        const rows = activeRiskIds(scenarios).sort().map(id => {
          const meta = scenarios[id] || {};
          const linked = artefacts.filter(item => (item.riskRefs || []).includes(id));
          const statuses = linked.map(item => wbItem(item.title).status);
          const dots = statuses.map(wbDot).join("");
          return '<div class="wb-risk-row">' +
            '<div class="wb-clause-id">' + escapeHtml(id) + "</div>" +
            '<div>' + escapeHtml(meta.scenario || meta.assetClass || "Risk scenario") + "</div>" +
            '<div class="wb-risk-arts">' + (dots && dots + "<br>") + linked.length + " linked artefacts" +
            (linked.length ? " · " + linked.slice(0, 3).map(item => escapeHtml(item.title)).join("; ") : "") +
            (linked.length > 3 ? "…" : "") +
            "</div></div>";
        }).join("");
        body.innerHTML = rows || '<div class="wb-empty">No risk scenarios in catalogue.</div>';
        return;
      }
      // clauses
      const rows = clauseCoverageRows().map(row => {
        const statuses = row.titles.map(title => wbItem(title).status);
        const ready = statuses.filter(status => status === "ready").length;
        const dots = statuses.slice(0, 8).map(wbDot).join("");
        return '<div class="wb-clause-row">' +
          '<div class="wb-clause-id"><button type="button" class="tag tag-link" data-clause-ref="' +
          escapeHtml(row.fw + "|" + row.code) + '">' +
          escapeHtml(row.fw) + " " + escapeHtml(clauseLabel(row.fw, row.code)) + "</button></div>" +
          '<div class="wb-clause-arts">' + (dots && dots + "<br>") + row.titles.length + " artefacts · " + ready + " ready" +
          "<br>" + row.titles.slice(0, 4).map(escapeHtml).join(" · ") +
          (row.titles.length > 4 ? "…" : "") +
          "</div></div>";
      }).join("");
      body.innerHTML = rows || '<div class="wb-empty">No ISO 27001/27002 clause links found.</div>';
    }

    function renderWorkbench() {
      if (!document.getElementById("workbench-view")) return;
      const focused = document.activeElement;
      const title = focused?.closest("#wb-list [data-artifact-title]")?.getAttribute("data-artifact-title");
      renderWorkbenchStats();
      renderWorkbenchList();
      renderWorkbenchCoverage();
      // Closing a detail panel also updates browser history, which renders this
      // view again. Keep the restored opener through that second render.
      if (title && !focused.isConnected) {
        const opener = [...document.querySelectorAll("#wb-list [data-artifact-title]")]
          .find(element => element.getAttribute("data-artifact-title") === title && element.getClientRects().length);
        (opener || document.getElementById("wb-search")).focus();
      }
    }

    /* Deep-link: workbench.html?filter=…&status=…&q=…&coverage=… */
    const WB_FILTER_VALUES = ["pinned", "required", "controls", "attention", "all"];
    const WB_COVERAGE_TABS = ["clauses", "risks", "checklist"];

    function applyWorkbenchQueryParams() {
      const params = new URLSearchParams(window.location.search);
      const filter = params.get("filter");
      const status = params.get("status");
      const query = params.get("q");
      const coverage = params.get("coverage");
      const filterEl = document.getElementById("wb-filter");
      const statusEl = document.getElementById("wb-status-filter");
      const searchEl = document.getElementById("wb-search");
      if (filter && filterEl && WB_FILTER_VALUES.includes(filter)) filterEl.value = filter;
      if (status && statusEl && Object.keys(WB_STATUS_LABELS).includes(status)) statusEl.value = status;
      if (query && searchEl) searchEl.value = query;
      if (coverage && WB_COVERAGE_TABS.includes(coverage)) workbench.coverageTab = coverage;
      const section = params.get("section") === "coverage" || WB_COVERAGE_TABS.includes(coverage) ? "coverage" : "artefacts";
      document.getElementById("workbench-view").dataset.section = section;
      document.querySelectorAll("#workbench-view [data-wb-section-link]").forEach(link => {
        if (link.dataset.wbSectionLink === section) link.setAttribute("aria-current", "page");
        else link.removeAttribute("aria-current");
      });
    }
    function wbDot(status) {
      return '<span class="wb-dot ' + escapeHtml(status) + '">' + glyphHtml(STATUS_GLYPHS[status] || "ring") +
        escapeHtml(WB_STATUS_LABELS[status] || status) + "</span>";
    }
    function exportWorkbench() {
      const payload = {
        exportedAt: new Date().toISOString(),
        tool: "ISMS Workbench",
        disclosure: "Personal planning data only. Not operational assurance evidence.",
        workbench,
        snapshot: Object.keys(workbench.items).map(title => {
          const art = artefacts.find(item => item.title === title);
          const stateItem = wbItem(title);
          return {
            title,
            type: art?.type || null,
            requirement: art?.requirement || null,
            status: stateItem.status,
            pinned: stateItem.pinned,
            note: stateItem.note,
            riskRefs: art?.riskRefs || [],
            clauses: art?.clauses || {}
          };
        })
      };
      const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "isms-workbench-" + new Date().toISOString().slice(0, 10) + ".json";
      a.click();
      URL.revokeObjectURL(url);
    }
    function workbenchImportProblem(value) {
      if (Array.isArray(value)) return "This file is a list. Workbench items must be an object.";
      if (!plainObject(value)) return "This file is not a Workbench object.";
      const source = Object.prototype.hasOwnProperty.call(value, "workbench") ? value.workbench : value;
      if (!plainObject(source)) return "The workbench value is not an object.";
      if (!Object.prototype.hasOwnProperty.call(source, "items")) return "This file has no items object.";
      if (!plainObject(source.items)) return "Workbench items must be an object.";
      return "";
    }

    function workbenchFromImport(value) {
      const container = plainObject(value) ? value : {};
      const source = Object.prototype.hasOwnProperty.call(container, "workbench") && plainObject(container.workbench)
        ? container.workbench
        : container;
      const items = plainObject(source.items) ? source.items : {};
      const checklist = plainObject(source.checklist) ? source.checklist : {};
      const coverageTab = ["clauses", "risks", "checklist"].includes(source.coverageTab) ? source.coverageTab : "clauses";
      return {v: 1, items, checklist, coverageTab};
    }

    function stageWorkbenchImport(value, write) {
      const problem = workbenchImportProblem(value);
      if (problem) return {ok: false, problem, count: 0, next: null};
      const next = workbenchFromImport(value);
      return {ok: true, problem: "", count: Object.keys(next.items).length, next};
    }
    /* site38-import-end */
    function retryWorkbenchSave() {
      afterWorkbenchPersist(persistWorkbench(), "Saved.");
    }

    function confirmWorkbenchImport() {
      if (!pendingWorkbenchImport) return;
      const next = pendingWorkbenchImport;
      const count = Object.keys(next.items || {}).length;
      pendingWorkbenchImport = null;
      workbench = next;
      const noun = count === 1 ? "item" : "items";
      afterWorkbenchPersist(saveWorkbench(), "Imported " + count + " " + noun + ".");
    }

    function cancelWorkbenchImport() {
      pendingWorkbenchImport = null;
      setWorkbenchStatus("Import cancelled. The Workbench data was not changed.");
    }
    function undoWorkbenchUnpin() {
      const entry = wbUndoStack.pop();
      if (!entry) return;
      workbench.items[entry.title] = {...entry.item};
      const saved = saveWorkbench();
      const restored = "Restored " + entry.title + ".";
      if (!wbUndoStack.length) {
        afterWorkbenchPersist(saved, restored);
        return;
      }
      const older = wbUndoStack[wbUndoStack.length - 1];
      const text = restored + " Unpinned " + older.title + ".";
      if (saved) setWorkbenchStatus(text, [{id: "wb-undo", label: "Undo"}]);
      else reportUnsaved(text, [{id: "wb-undo", label: "Undo"}]);
    }
    function importWorkbench(file) {
      const reader = new FileReader();
      reader.onload = () => {
        let parsed;
        try {
          parsed = JSON.parse(String(reader.result ?? ""));
        } catch (error) {
          pendingWorkbenchImport = null;
          setWorkbenchStatus("This file is not valid JSON. The Workbench data was not changed.");
          return;
        }
        const staged = stageWorkbenchImport(parsed, function () {});
        if (!staged.ok) {
          pendingWorkbenchImport = null;
          setWorkbenchStatus(staged.problem + " The Workbench data was not changed.");
          return;
        }
        pendingWorkbenchImport = staged.next;
        const noun = staged.count === 1 ? "item" : "items";
        setWorkbenchStatus(
          "This file has " + staged.count + " " + noun + ". Replace the current Workbench data?",
          [
            {id: "wb-import-replace", label: "Replace data"},
            {id: "wb-import-cancel", label: "Keep current data"}
          ]
        );
      };
      reader.readAsText(file);
    }
    document.getElementById("wb-filter")?.addEventListener("change", renderWorkbenchList);
    document.getElementById("wb-status-filter")?.addEventListener("change", renderWorkbenchList);
    document.getElementById("wb-search")?.addEventListener("input", renderWorkbenchList);
    document.getElementById("wb-export")?.addEventListener("click", exportWorkbench);
    // Site 37: a button opens the hidden file input. Enter and Space use the button's click.
    document.getElementById("wb-import-open")?.addEventListener("click", () => {
      document.getElementById("wb-import")?.click();
    });
    document.getElementById("wb-import")?.addEventListener("change", event => {
      const file = event.target.files?.[0];
      if (file) importWorkbench(file);
      event.target.value = "";
    });
    document.getElementById("wb-clear")?.addEventListener("click", () => {
      if (!confirm("Clear all local workbench data on this device?")) return;
      const cleared = Object.keys(workbench.items).length;
      workbench = defaultWorkbench();
      pendingWorkbenchImport = null;
      wbUndoStack.length = 0;
      const noun = cleared === 1 ? "item" : "items";
      afterWorkbenchPersist(saveWorkbench(), "Cleared " + cleared + " " + noun + ".");
    });
    document.getElementById("wb-status")?.addEventListener("click", event => {
      const button = event.target.closest("button");
      if (!button) return;
      if (button.id === "wb-import-replace") confirmWorkbenchImport();
      else if (button.id === "wb-import-cancel") cancelWorkbenchImport();
      else if (button.id === "wb-undo") undoWorkbenchUnpin();
      else if (button.id === "wb-save-export") exportWorkbench();
      else if (button.id === "wb-save-retry") retryWorkbenchSave();
    });
    document.getElementById("workbench-view")?.addEventListener("click", event => {
      const artifact = event.target.closest("[data-artifact-title]");
      if (artifact) {
        openArtifact(artifact.dataset.artifactTitle);
        return;
      }
      const pin = event.target.closest("[data-wb-pin]");
      if (pin) {
        toggleWorkbenchPin(pin.dataset.wbPin);
        return;
      }
      const clause = event.target.closest("[data-clause-ref]");
      if (clause) {
        const sep = clause.dataset.clauseRef.indexOf("|");
        openClauseTrace(clause.dataset.clauseRef.slice(0, sep), clause.dataset.clauseRef.slice(sep + 1),
          clause.dataset.clauseOrigin || null);
        return;
      }
      const tab = event.target.closest("[data-wb-tab]");
      if (tab) {
        workbench.coverageTab = tab.dataset.wbTab;
        writeWorkbenchNow();
        renderWorkbenchCoverage();
      }
    });
    document.getElementById("workbench-view")?.addEventListener("change", event => {
      const status = event.target.closest("[data-wb-status]");
      if (status) {
        afterWorkbenchPersist(setWbItem(status.dataset.wbStatus, { status: status.value }), "");
        return;
      }
      const check = event.target.closest("[data-wb-check]");
      if (check) {
        workbench.checklist[check.dataset.wbCheck] = !!check.checked;
        writeWorkbenchNow();
      }
    });
    document.getElementById("workbench-view")?.addEventListener("input", event => {
      const note = event.target.closest("[data-wb-note]");
      if (!note) return;
      // debounce lightly via direct write; input is fine for local tool
      const title = note.dataset.wbNote;
      const current = wbItem(title);
      workbench.items[title] = { ...current, note: note.value, updated: new Date().toISOString() };
      if (!workbench.items[title].pinned && workbench.items[title].status === "unset" && !workbench.items[title].note.trim()) {
        delete workbench.items[title];
      }
      writeWorkbenchNow();
      renderWorkbenchStats();
    });

    pageHooks.renderWorkbench = renderWorkbench;
    pageHooks.workbenchListItems = workbenchListItems;
    if (initialView === "workbench") { applyWorkbenchQueryParams(); renderWorkbench(); }
    if (initialView === "workbench") document.querySelector(".wb-tools-disclosure").open = !matchMedia("(max-width: 760px)").matches;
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
