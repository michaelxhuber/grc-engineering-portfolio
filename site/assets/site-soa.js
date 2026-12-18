    let soaStatusFilter = "all";
    // A theme the reader opened or closed keeps that state when the status filter re-renders.
    const soaMoreOpen = {};
    // A SOC 2 section the reader opened or closed keeps that state when the view re-renders.
    function renderSoa() {
      const root = document.getElementById("soa-view");
      if (!root) return;
      const soa = siteConfig.soa;
      if (!soa) {
        document.getElementById("soa-kpis").innerHTML =
          '<div class="wb-empty">No SoA data parsed. Check the vault SoA record and rebuild.</div>';
        return;
      }
      const counts = soa.statusCounts || {};
      const implemented = soa.controls.filter(c => c.applicable === "Y" && c.status === "Implemented").length;
      const excluded = soa.controls.filter(c => c.applicable === "N").length;
      const remaining = soa.applicable - implemented;
      const percent = soa.applicable ? Math.round(implemented / soa.applicable * 100) : 0;
      document.getElementById("soa-kpis").innerHTML =
        '<div class="soa-summary-main"><div><strong>' + percent + '%</strong><span> of applicable controls implemented</span></div>' +
        '<p>' + implemented + ' of ' + soa.applicable + ' applicable controls in the source SoA. Status values describe the designed target.</p></div>' +
        '<div class="soa-summary-breakdown"><div class="soa-progress" role="img" aria-label="' + implemented + ' implemented, ' + remaining + ' other applicable, ' + excluded + ' excluded">' +
        '<span style="flex:' + implemented + ';background:var(--ok)"></span><span style="flex:' + remaining + ';background:var(--info)"></span><span style="flex:' + excluded + ';background:var(--ink-3)"></span></div>' +
        '<div class="soa-summary-counts">' + [[implemented,"Implemented"],[remaining,"Other applicable"],[excluded,"Excluded"]].map(([n,label]) => '<div><span>' + label + '</span><strong>' + n + '</strong></div>').join('') + '</div></div>';

      const statusOptions = ["all", "Implemented", "In Progress", "Planned", "Not Started", "Excluded"];
      document.getElementById("soa-status-filter").innerHTML =
        '<span class="filter-label">Status</span><div class="filter-options">' +
        statusOptions.map(value => {
          const count = value === "all" ? soa.total : value === "Excluded" ? excluded : soa.controls.filter(c => c.applicable === "Y" && c.status === value).length;
          const selected = soaStatusFilter === value;
          return '<button class="filter-btn' + (selected ? " active" : "") +
            '" type="button" data-soa-status="' + escapeHtml(value) +
            '" aria-pressed="' + (selected ? "true" : "false") + '">' +
            (value === "Implemented" ? glyphHtml("check") : value === "In Progress" ? glyphHtml("half") : "") +
            "<span>" + escapeHtml(value === "all" ? "All" : value) + "</span><strong>" + count + "</strong></button>";
        }).join("") + "</div>";

      const previewCount = matchMedia("(max-width: 760px)").matches ? 3 : 5;
      const themeKey = theme => theme.id.replace(".", "-");
      const themeCounts = new Map(soa.themes.map(theme => [theme.id, soa.controls.filter(control =>
        control.theme === theme.id && (soaStatusFilter === "all" || (soaStatusFilter === "Excluded" ? control.applicable === "N" : control.applicable === "Y" && control.status === soaStatusFilter))).length]));
      renderSectionIndex("soa-jumps", soa.themes.filter(theme => themeCounts.get(theme.id) > 0).map(theme =>
        pageJumpLink("soa-group-" + themeKey(theme), theme.id + " " + theme.title, themeCounts.get(theme.id))));

      // Rows carry data-clause-ref with the ISO 27002 twin (A. prefix dropped);
      // the global activateCard delegation turns a click into a clause trace.
      document.getElementById("soa-themes").innerHTML = soa.themes.map(theme => {
        const themeRows = soa.controls.filter(control => control.theme === theme.id);
        const rows = themeRows.filter(control =>
          soaStatusFilter === "all" || (soaStatusFilter === "Excluded" ? control.applicable === "N" : control.applicable === "Y" && control.status === soaStatusFilter));
        const filterMeta = soaStatusFilter === "all" ? "" :
          " · " + rows.length + " shown (" + escapeHtml(soaStatusFilter) + ")";
        const open = soaThemeOpen[theme.id] ?? true;
        return '<section class="inst-panel page-jump-target" style="margin-bottom:18px" id="soa-group-' +
          escapeHtml(themeKey(theme)) + '" aria-labelledby="soa-theme-' +
          escapeHtml(themeKey(theme)) + '">' +
          '<details class="soa-theme-rows" data-jump-open data-soa-theme="' + escapeHtml(theme.id) + '"' + (open ? " open" : "") + ">" +
          '<summary class="soa-theme-toggle" id="soa-theme-' + escapeHtml(themeKey(theme)) + '"><span class="soa-group-code">' + escapeHtml(theme.id) + '</span><span>' + escapeHtml(theme.title) + '</span><span class="group-count">' + rows.length + '</span></summary>' +
          '<div class="soa-columns" aria-hidden="true"><span>Control</span><span>Title / justification</span><span>Status</span></div>' +
          '<div class="soa-register">' + (rows.length ? rows.map((control, index) => {
            return (index === previewCount ? '<details class="soa-more" data-soa-more="' + escapeHtml(theme.id) + '"' + (soaMoreOpen[theme.id] ? ' open' : '') + '><summary>Show ' + (rows.length - previewCount) + ' more controls</summary>' : '') + '<button type="button" class="soa-row" data-soa-control="' + escapeHtml(control.id) +
              '" title="Open the SoA decision for ' + escapeHtml(control.id) + '">' +
              '<span class="soa-id">' + escapeHtml(control.id) + "</span>" +
              "<div>" +
                '<div class="soa-name">' + escapeHtml(control.name) + "</div>" +
                '<div class="soa-just">' + escapeHtml(control.justification) + "</div>" +
              "</div>" +
              '<span class="soa-cols">' +
                (control.applicable === "N" ? statusPill("na", "Excluded") : statusPill(soaStatusPill(control.status), escapeHtml(control.status))) +
              "</span>" +
            "</button>";
          }).join("") + (rows.length > previewCount ? '</details>' : '') : '<p class="wb-meta">No controls with this status in this theme.</p>') +
          "</div></details></section>";
      }).join("");
    }
    document.getElementById("soa-themes")?.addEventListener("click", event => {
      const more = event.target.closest(".soa-more > summary")?.parentElement;
      if (more) soaMoreOpen[more.dataset.soaMore] = !more.open;
      // The click (also sent by Enter and Space) runs before the details toggles.
      const details = event.target.closest(".soa-theme-toggle")?.parentElement;
      if (details?.dataset.soaTheme) soaThemeOpen[details.dataset.soaTheme] = !details.open;
    });
    document.getElementById("soa-status-filter")?.addEventListener("click", event => {
      const button = event.target.closest("[data-soa-status]");
      if (!button) return;
      soaStatusFilter = button.dataset.soaStatus;
      renderSoa();
      // Re-rendering replaced the pressed button; keep the reader's place.
      document.querySelector('#soa-status-filter [data-soa-status="' + CSS.escape(soaStatusFilter) + '"]')?.focus();
    });

    pageHooks.renderSoa = renderSoa;
    if (initialView === "soa") renderSoa();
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
