    // Career 01: the SOC 2 criteria, mapped in the vault project notes, beside the SoA status.
    // Site 25: documents start closed. Criteria groups follow compactLayout unless the reader set a state.
    function renderSoc2() {
      const soc2 = siteConfig.soc2;
      const content = document.getElementById("soc2-content");
      if (!soc2 || !content) return;
      const status = new Map(((siteConfig.soa && siteConfig.soa.controls) || []).map(control => [control.id, control.status]));
      const pill = {Full: "ready", Partial: "review", Gap: "warn"};
      const counts = soc2.coverageCounts;
      document.getElementById("soc2-kpis").innerHTML = [
        [soc2.total, "Criteria in scope"], [counts.Full, "Full match"], [counts.Partial, "Partial match"],
        [counts.Gap, "Gap"], [soc2.mappedControls + " / 93", "Annex A controls mapped"]
      ].map(([value, label]) =>
        '<div class="dash-kpi"><strong>' + escapeHtml(String(value)) + "</strong><span>" + escapeHtml(label) + "</span></div>"
      ).join("");
      renderSectionIndex("soc2-jumps", [
        ...soc2.groups.map(group => pageJumpLink("soc2-group-" + group.id, group.id + " " + group.title, group.criteria.length)),
        ...soc2.documents.map(doc => pageJumpLink("soc2-doc-" + doc.id, doc.title, ""))
      ]);
      const notOperating = ids => ["In Progress", "Planned", "Not Started"].map(value => {
        const list = ids.filter(id => status.get(id) === value);
        return list.length ? value + ": " + list.join(", ") : "";
      }).filter(Boolean).join(" · ");
      const soc2Details = (id, headingId, label, defaultOpen, body) => {
        const labelId = headingId + "-label";
        return '<details class="soc2-disclosure" data-jump-open data-soc2-disclosure="' + escapeHtml(id) + '"' +
          (defaultOpen ? ' data-soc2-default="1"' : "") + ((soc2DisclosureOpen[id] ?? defaultOpen) ? " open" : "") + '><summary class="soa-theme-toggle" aria-labelledby="' +
          escapeHtml(headingId + " " + labelId) + '"><span class="pdca-phase-marker" aria-hidden="true"></span><span id="' +
          escapeHtml(labelId) + '">' + escapeHtml(label) + "</span></summary>" + body + "</details>";
      };
      content.innerHTML = soc2.groups.map(group => {
        const headingId = "soc2-title-" + group.id;
        const count = group.criteria.length;
        return '<section class="inst-panel page-jump-target" style="margin-bottom:18px" id="soc2-group-' + escapeHtml(group.id) +
          '" aria-labelledby="' + escapeHtml(headingId) + '"><h2 id="' + escapeHtml(headingId) + '">' +
          escapeHtml(group.id + " " + group.title) + "</h2>" +
          soc2Details(group.id, headingId, count === 1 ? "1 criterion" : count + " criteria",
            !compactLayout(), '<div class="soa-register">' + group.criteria.map(item => {
          const ready = notOperating(item.controls);
          return '<div class="soc2-row"><span class="soa-id">' + escapeHtml(item.id) + "</span><div>" +
            '<div class="soa-name">' + escapeHtml(item.summary) + "</div>" +
            (item.note ? '<p class="soc2-note">' + inlineMarkdown(escapeHtml(item.note)) + "</p>" : "") +
            '<p class="soc2-map">' + (item.clauses.length ? "Clauses " + escapeHtml(item.clauses.join(", ")) + " · " : "") +
            "Annex A " + item.controls.map(id => '<a href="soa.html#annex=' + escapeHtml(id) + '">' + escapeHtml(id) + "</a>").join(", ") +
            (ready ? "<br>Not yet operating (SoA example) · " + escapeHtml(ready) : "") + "</p></div>" +
            '<span class="soa-cols">' + statusPill(pill[item.coverage], escapeHtml(item.coverage)) + "</span></div>";
        }).join("") + "</div>") + "</section>";
      }).join("") + soc2.documents.map(doc => {
        const headingId = "soc2-doc-title-" + doc.id;
        const html = mdToHtml(doc.body);
        const probe = document.createElement("div");
        probe.innerHTML = html;
        const text = (probe.textContent || "").trim();
        const words = text ? text.split(/\s+/).length : 0;
        return '<section class="inst-panel page-jump-target soc2-doc" style="margin-bottom:18px" id="soc2-doc-' + escapeHtml(doc.id) +
          '" aria-labelledby="' + escapeHtml(headingId) + '"><h2 id="' + escapeHtml(headingId) + '">' +
          escapeHtml(doc.title) + "</h2>" +
          soc2Details(doc.id, headingId, "Full text · " + words.toLocaleString("en-GB") + " words",
            false, '<div class="md">' + html + "</div>") + "</section>";
      }).join("");
    }
    document.getElementById("soc2-content")?.addEventListener("click", event => {
      // The click (also sent by Enter and Space) runs before the details toggles.
      const details = event.target.closest(".soa-theme-toggle")?.parentElement;
      if (details?.dataset.soc2Disclosure) soc2DisclosureOpen[details.dataset.soc2Disclosure] = !details.open;
    });
    // Site 56: find-in-page opens a closed disclosure with no click and no jump. Record that from the toggle event,
    // which does not bubble, so the listener captures. It records only a change from what the next render would show,
    // so the open attribute written by a render or by print does not become the reader's choice.
    document.getElementById("soc2-content")?.addEventListener("toggle", event => {
      const details = event.target;
      const id = details.dataset?.soc2Disclosure;
      if (!id || soc2PrintState) return;
      if (details.open !== (soc2DisclosureOpen[id] ?? details.dataset.soc2Default === "1")) soc2DisclosureOpen[id] = details.open;
    }, true);
    // Site 25: print shows every SOC 2 section. Each disclosure then returns to its prior state.
    let soc2PrintState = null;
    window.addEventListener("beforeprint", () => {
      if (soc2PrintState) return;
      soc2PrintState = [...document.querySelectorAll("details.soc2-disclosure")].map(node => [node, node.open]);
      soc2PrintState.forEach(([node]) => { node.open = true; });
    });
    window.addEventListener("afterprint", () => {
      soc2PrintState?.forEach(([node, open]) => { node.open = open; });
      soc2PrintState = null;
    });

    pageHooks.renderSoc2 = renderSoc2;
    if (initialView === "soc2") renderSoc2();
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
