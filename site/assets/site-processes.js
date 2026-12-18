    function renderProcesses() {
      const phaseCounts = {};
      processes.forEach(item => phaseCounts[item.pdcaPhase] = (phaseCounts[item.pdcaPhase] || 0) + 1);
      const phases = ["plan", "do", "check", "act"];
      renderSectionIndex("process-summary", phases.filter(phase => phaseCounts[phase]).map(phase =>
        pageJumpLink("process-group-" + phase, siteConfig.pdca[phase].label, phaseCounts[phase])));
      // Grouped by phase, so each jump link lands on the first process of its phase.
      const ordered = processes.slice().sort((a, b) => phases.indexOf(a.pdcaPhase) - phases.indexOf(b.pdcaPhase));
      document.getElementById("process-grid").innerHTML = ordered.map((item, index) => {
        const steps = item.flow ? item.flow.steps : [];
        const preview = steps.slice(0, 3).map(step =>
          '<span class="mini-flow-step' + (step.kind === "decision" ? " decision" : "") + '">' + escapeHtml(step.label) + "</span>"
        ).join('<span class="mini-flow-arrow" aria-hidden="true">&#9660;</span>');
        const more = steps.length > 3 ? '<span class="mini-flow-more">+' + (steps.length - 3) + " further steps</span>" : "";
        const first = index === 0 || ordered[index - 1].pdcaPhase !== item.pdcaPhase;
        return '<button class="process-card ' + phaseClass(item.pdcaPhase) + (first ? " page-jump-target" : "") +
          '" type="button"' + (first ? ' id="process-group-' + escapeHtml(item.pdcaPhase) + '"' : "") +
          ' data-process-name="' + escapeHtml(item.name) + '">' +
          '<span class="process-preview" aria-hidden="true">' + preview + more + "</span>" +
          '<span class="process-card-body">' +
          tag(siteConfig.pdca[item.pdcaPhase].label, "tag-phase") +
          '<span class="process-title">' + escapeHtml(item.name) + "</span>" +
          '<span class="process-owner">Owner · ' + escapeHtml(item.owner) + "</span>" +
          '<span class="process-related-count">' + steps.length + " steps &middot; " + item.related.length + " linked artefacts</span>" +
          "</span></button>";
      }).join("");
    }

    renderProcesses();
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
