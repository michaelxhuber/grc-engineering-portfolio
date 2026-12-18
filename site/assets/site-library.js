    function filterDefinitions() {
      return [
        {
          key: "category",
          label: "Category",
          options: ["all", ...["policy", "procedure", "record", "control"].filter(value => artefacts.some(item => item.type === value))],
          display: value => value === "all" ? "All" : typeLabels[value]
        },
        {
          key: "requirement",
          label: "Requirement",
          options: ["all", "required", "supporting"],
          display: value => value === "all" ? "All" : value[0].toUpperCase() + value.slice(1)
        },
        {
          key: "phase",
          label: "PDCA",
          options: ["all", "plan", "do", "check", "act"],
          display: value => value === "all" ? "All" : siteConfig.pdca[value].label
        },
        {
          key: "standard",
          label: "Framework",
          options: ["all", ...siteConfig.frameworks],
          display: value => value === "all" ? "All" : value
        }
      ];
    }

    function renderFilters() {
      const focused = document.activeElement?.dataset;
      const focusKey = focused?.filterKey && focused?.filterValue
        ? focused.filterKey + "::" + focused.filterValue
        : null;
      document.getElementById("filters").innerHTML = filterDefinitions().map(group =>
        '<div class="filter-row" role="group" aria-label="' + escapeHtml(group.label) + '"><span class="filter-label">' + escapeHtml(group.label) + '</span><div class="filter-options">' +
        group.options.map(value =>
          '<button class="filter-btn' + (state[group.key] === value ? " active" : "") +
          '" type="button" data-filter-key="' + group.key + '" data-filter-value="' + escapeHtml(value) +
          '" aria-pressed="' + (state[group.key] === value ? "true" : "false") + '">' +
          escapeHtml(group.display(value)) + "</button>"
        ).join("") + "</div></div>"
      ).join("");
      if (focusKey) {
        const [key, value] = focusKey.split("::");
        document.querySelector('[data-filter-key="' + CSS.escape(key) + '"][data-filter-value="' + CSS.escape(value) + '"]')?.focus();
      }
    }

    function artefactSearchText(item) {
      const clauses = Object.values(item.clauses || {}).flat().join(" ");
      const outline = (item.outline || []).map(entry => entry.title).join(" ");
      return [
        item.title, item.type, item.requirement, item.pdcaPhase,
        item.standards.join(" "), clauses, item.summary, outline, item.content || ""
      ].join(" ").toLowerCase();
    }

    function filteredArtefacts() {
      const query = state.search.trim().toLowerCase();
      return artefacts.filter(item =>
        (state.category === "all" || item.type === state.category) &&
        (state.requirement === "all" || item.requirement === state.requirement) &&
        (state.phase === "all" || item.pdcaPhase === state.phase) &&
        (state.standard === "all" || item.standards.includes(state.standard)) &&
        (!query || artefactSearchText(item).includes(query))
      );
    }

    function activeFilterCount() {
      let count = 0;
      if (state.category !== "all") count += 1;
      if (state.requirement !== "all") count += 1;
      if (state.phase !== "all") count += 1;
      if (state.standard !== "all") count += 1;
      if (state.search.trim()) count += 1;
      return count;
    }

    function updateFilterChrome() {
      const filters = document.getElementById("filters");
      const toggle = document.getElementById("filter-toggle");
      const countEl = document.getElementById("filter-active-count");
      const summary = document.getElementById("filter-summary");
      if (!filters || !toggle) return;
      filters.classList.toggle("is-collapsed", !state.filtersOpen);
      filters.hidden = !state.filtersOpen;
      toggle.setAttribute("aria-expanded", state.filtersOpen ? "true" : "false");
      const n = activeFilterCount();
      if (countEl) {
        countEl.hidden = n === 0;
        countEl.textContent = String(n);
      }
      if (summary) {
        const bits = [];
        bits.push(state.category === "all" ? "All categories" : (typeLabels[state.category] || state.category));
        if (state.requirement !== "all") bits.push(state.requirement === "required" ? "Required only" : "Supporting only");
        if (state.phase !== "all") bits.push(siteConfig.pdca[state.phase]?.label || state.phase);
        bits.push(state.standard === "all" ? "all frameworks" : state.standard);
        if (state.search.trim()) bits.push('search “' + state.search.trim() + '”');
        summary.innerHTML = bits.map((bit, index) => index === 0 ? "<strong>" + escapeHtml(bit) + "</strong>" : escapeHtml(bit)).join(" · ");
      }
    }

    function libraryTypeBuckets(items) {
      const buckets = Object.fromEntries(LIBRARY_TYPE_ORDER.map(type => [type, []]));
      const other = [];
      items.forEach(item => (buckets[item.type] || other).push(item));
      return { buckets, other, ordered: LIBRARY_TYPE_ORDER.flatMap(type => buckets[type]).concat(other) };
    }

    function jumpToLibraryType(type) {
      const { buckets, other, ordered } = libraryTypeBuckets(filteredArtefacts());
      const group = type === "other" ? other : buckets[type];
      if (!group?.length) return;
      state.libraryLimit = Math.max(state.libraryLimit, Math.min(ordered.length, ordered.indexOf(group[0]) + 24));
      renderLibrary();
      const head = document.getElementById("library-group-" + type);
      if (head) {
        syncLibraryScrollMargin();
        scrollToElement(head);
        head.focus({ preventScroll: true });
      }
      if (initialView === "library") history.replaceState(null, "", "#library-group-" + type);
    }
    function renderLibrary() {
      renderFilters();
      updateFilterChrome();
      const items = filteredArtefacts();
      const grid = document.getElementById("artifact-grid");
      const empty = document.getElementById("empty-state");
      const more = document.getElementById("library-more");
      const results = document.getElementById("results-info");
      if (!items.length) {
        grid.innerHTML = "";
        more.innerHTML = "";
        empty.style.display = "block";
        if (results) results.textContent = "Showing 0 of " + artefacts.length + " artefacts";
        return;
      }
      empty.style.display = "none";
      const groupByType = state.category === "all";
      const { buckets, ordered } = libraryTypeBuckets(items);
      let visibleItems = (groupByType ? ordered : items).slice(0, state.libraryLimit);
      if (groupByType && visibleItems.length && visibleItems.length < ordered.length) {
        const lastType = visibleItems[visibleItems.length - 1].type;
        const shownOfLast = visibleItems.filter(item => item.type === lastType).length;
        const totalOfLast = buckets[lastType] ? buckets[lastType].length : shownOfLast;
        const groupStart = visibleItems.findIndex(item => item.type === lastType);
        if (shownOfLast < totalOfLast && shownOfLast < 8 && groupStart > 0) {
          visibleItems = visibleItems.slice(0, groupStart);
        }
      }
      if (results) {
        results.textContent = items.length === artefacts.length
          ? "Showing " + visibleItems.length + " of " + artefacts.length + " artefacts"
          : "Showing " + visibleItems.length + " of " + items.length + " matches";
      }
      let html = "";
      if (groupByType) {
        LIBRARY_TYPE_ORDER.forEach(type => {
          const group = visibleItems.filter(item => item.type === type);
          if (!group.length) return;
          const totalOfType = buckets[type].length;
          html += '<div class="artifact-group-head" id="library-group-' + type +
            '" tabindex="-1"><span>' +
            escapeHtml(typeLabels[type] || type) + '</span><span class="artifact-group-count">' +
            group.length + (totalOfType > group.length ? " of " + totalOfType : "") +
            "</span></div>";
          html += group.map(item => artifactCardHtml(item, true)).join("");
        });
        const rest = visibleItems.filter(item => !LIBRARY_TYPE_ORDER.includes(item.type));
        if (rest.length) {
          html += '<div class="artifact-group-head" id="library-group-other" tabindex="-1"><span>Other</span><span class="artifact-group-count">' +
            rest.length + "</span></div>";
          html += rest.map(item => artifactCardHtml(item, true)).join("");
        }
      } else {
        html = visibleItems.map(item => artifactCardHtml(item)).join("");
      }
      grid.innerHTML = html;
      syncLibraryScrollMargin();
      const remaining = items.length - visibleItems.length;
      more.innerHTML = remaining > 0
        ? '<button class="library-more-button" type="button" data-library-more>Show ' +
          Math.min(24, remaining) + ' more</button><span>' + remaining + ' still hidden</span>'
        : '<span>All ' + items.length + ' matching artefacts are shown.</span>';
    }
    function resetFilters() {
      state.search = "";
      state.category = "all";
      state.requirement = "all";
      state.phase = "all";
      state.standard = "all";
      state.libraryLimit = 24;
      state.filtersOpen = false;
      document.getElementById("search").value = "";
      renderLibrary();
    }
    document.getElementById("filters").addEventListener("click", event => {
      const button = event.target.closest("[data-filter-key]");
      if (!button) return;
      state[button.dataset.filterKey] = button.dataset.filterValue;
      state.libraryLimit = 24;
      renderLibrary();
    });
    document.getElementById("filter-toggle")?.addEventListener("click", () => {
      state.filtersOpen = !state.filtersOpen;
      updateFilterChrome();
      syncLibraryScrollMargin();
      if (state.filtersOpen) {
        document.querySelector("#filters .filter-btn")?.focus();
      } else {
        document.getElementById("filter-toggle")?.focus();
      }
    });

    document.getElementById("search").addEventListener("input", event => {
      state.search = event.target.value;
      state.libraryLimit = 24;
      renderLibrary();
    });
    document.getElementById("library-more").addEventListener("click", event => {
      if (!event.target.closest("[data-library-more]")) return;
      const shownBefore = document.querySelectorAll("#artifact-grid .artifact-card").length;
      state.libraryLimit += 24;
      renderLibrary();
      // Re-rendering replaced the button that was activated, which drops focus to
      // the body and loses the reader's place. Move it to the first card that the
      // press actually revealed, falling back to the new button.
      const revealed = document.querySelectorAll("#artifact-grid .artifact-card-open")[shownBefore];
      const nextButton = document.querySelector("#library-more [data-library-more]");
      (revealed || nextButton)?.focus();
    });
    document.getElementById("reset-filters").addEventListener("click", resetFilters);

    pageHooks.renderLibrary = renderLibrary;
    pageHooks.jumpToLibraryType = jumpToLibraryType;
    renderLibrary();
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
