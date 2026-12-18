    const initialView = document.body.getAttribute("data-page") || "overview";
    // Site 63: a page script registers here what the shared shell may call. A page that is not loaded has no hook.
    const pageHooks = {};

    const typeLabels = {
      policy: "Policy",
      procedure: "Procedure",
      record: "Record",
      control: "Control",
      other: "Other"
    };
    const LIBRARY_TYPE_ORDER = ["policy", "procedure", "control", "record"];
    const state = {
      view: initialView,
      search: "",
      category: "all",
      requirement: "all",
      phase: "all",
      standard: "all",
      libraryLimit: 24,
      filtersOpen: false,
      activeDetail: null,
      previousFocus: null,
      controlRoomScenario: null,
      controlRoomDecision: null
    };

    const byTitle = new Map(artefacts.map(item => [item.title, item]));
    const contentCache = new Map();
    const editorState = {
      available: false,
      open: false,
      saving: false,
      artefact: null,
      originalBody: "",
      previewBody: null
    };
    let inputModality = "pointer";

    function escapeHtml(value) {
      return String(value ?? "").replace(/[&<>"']/g, char => ({
        "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#039;"
      })[char]);
    }

    function slugify(value) {
      return String(value).toLowerCase().trim()
        .replace(/[^a-z0-9]+/g, "-")
        .replace(/^-+|-+$/g, "") || "section";
    }

    function syncLibraryScrollMargin() {
      const tools = document.querySelector(".library-tools");
      if (!tools) return;
      const style = window.getComputedStyle(tools);
      const topbar = document.querySelector(".topbar");
      const fallback = (topbar ? Math.round(topbar.getBoundingClientRect().height) : 0) + 12;
      const top = Number.parseFloat(style.top) || 0;
      const margin = style.position === "sticky" ? Math.round(top + tools.offsetHeight) + 12 : fallback;
      document.documentElement.style.setProperty("--library-scroll-margin", margin + "px");
    }

    function syncTableWrapTabStops() {
      document.querySelectorAll(".table-wrap").forEach(wrap => {
        const overflows = wrap.scrollWidth > wrap.clientWidth;
        if (overflows) wrap.setAttribute("tabindex", "0");
        else if (document.activeElement !== wrap) wrap.removeAttribute("tabindex");
      });
    }

    function watchTableWrapKeyboard() {
      let frame = 0;
      const schedule = () => {
        if (frame) return;
        frame = requestAnimationFrame(() => {
          frame = 0;
          syncTableWrapTabStops();
        });
      };
      schedule();
      window.addEventListener("resize", schedule);
      document.addEventListener("focusout", event => {
        const wrap = event.target instanceof Element && event.target.classList.contains("table-wrap")
          ? event.target : null;
        if (!wrap) return;
        // focusout can share a frame with a resize sync that still sees this
        // wrapper as activeElement. Drop the tab stop now when it no longer overflows.
        if (wrap.scrollWidth <= wrap.clientWidth) wrap.removeAttribute("tabindex");
        schedule();
      });
      if (window.MutationObserver) {
        new MutationObserver(schedule).observe(document.body, {childList: true, subtree: true});
      }
      if (window.ResizeObserver) {
        new ResizeObserver(schedule).observe(document.documentElement);
      }
    }

    // Site 06: long mobile pages collapse their sections and get jump links.
    function compactLayout() {
      return window.matchMedia("(max-width: 760px)").matches;
    }

    function pageJumpLink(id, label, count) {
      return '<a class="page-jump" href="#' + escapeHtml(id) + '" data-page-jump="' + escapeHtml(id) + '">' +
        escapeHtml(label) + "<span>" + count + "</span></a>";
    }

    function renderSectionIndex(id, links) {
      const nav = document.getElementById(id);
      nav.hidden = links.length < 2;
      nav.innerHTML = nav.hidden ? "" : '<span class="section-index-label" aria-hidden="true">On this page</span>' + links.join("");
    }

    function syncPageJumpMargin() {
      const topbar = document.querySelector(".topbar");
      const height = topbar ? Math.round(topbar.getBoundingClientRect().height) : 0;
      // Site 19: a sticky jump row also covers the top of a target.
      const row = document.querySelector("#" + initialView + "-view .section-index:not([hidden])");
      const rowHeight = row && getComputedStyle(row).position === "sticky" ? Math.round(row.getBoundingClientRect().height) : 0;
      document.documentElement.style.setProperty("--page-jump-margin", height + rowHeight + 12 + "px");
      document.documentElement.style.setProperty("--topbar-height", height + "px");
    }

    // Opens a collapsed target, scrolls to it, and moves focus there, so keyboard and
    // screen reader users land in the section they chose.
    function jumpToSection(id, updateHash = true, animate = true) {
      const target = document.getElementById(id);
      if (!target || !document.getElementById(initialView + "-view")?.contains(target)) return false;
      const collapsible = target.matches("details") ? target : target.querySelector("details[data-jump-open]");
      if (collapsible) {
        collapsible.open = true;
        if (collapsible.dataset.soaTheme) soaThemeOpen[collapsible.dataset.soaTheme] = true;
        if (collapsible.dataset.soc2Disclosure) soc2DisclosureOpen[collapsible.dataset.soc2Disclosure] = true;
      }
      syncPageJumpMargin();
      scrollToElement(target, "start", animate);
      const focusTarget = target.matches("button, summary") ? target : target.querySelector("summary") || target;
      if (focusTarget === target && !target.matches("button, summary")) target.setAttribute("tabindex", "-1");
      focusTarget.focus({ preventScroll: true });
      if (updateHash) history.replaceState(null, "", "#" + id);
      return true;
    }

    let cancelSectionHold = () => {};
    function holdSectionFocus(id) {
      cancelSectionHold();
      let releaseTimer = 0;
      const heldHash = location.hash;
      const stillHeld = () => !state.activeDetail && location.hash === heldHash;
      const refocus = event => {
        if (event.relatedTarget) return;
        setTimeout(() => {
          if (cancelSectionHold === cancel && stillHeld() && document.activeElement === document.body) {
            jumpToSection(id, false, false);
          }
        });
      };
      const release = () => { releaseTimer = setTimeout(cancel, 1500); };
      const onLoad = () => { if (stillHeld()) jumpToSection(id, false, false); release(); };
      const cancel = () => {
        clearTimeout(releaseTimer);
        window.removeEventListener("pointerdown", cancel, true);
        window.removeEventListener("keydown", cancel, true);
        window.removeEventListener("load", onLoad);
        document.removeEventListener("focusout", refocus, true);
        cancelSectionHold = () => {};
      };
      cancelSectionHold = cancel;
      window.addEventListener("pointerdown", cancel, true);
      window.addEventListener("keydown", cancel, true);
      document.addEventListener("focusout", refocus, true);
      if (document.readyState === "complete") release();
      else window.addEventListener("load", onLoad, { once: true });
    }

    function scrollToElement(element, block = "start", animate = true) {
      const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (element.classList.contains("artifact-group-head")) syncLibraryScrollMargin();
      element.scrollIntoView({behavior: reduced || !animate ? "auto" : "smooth", block});
    }

    function setModalMotion(overlay) {
      overlay.classList.toggle("instant-motion", inputModality === "keyboard");
      if (inputModality !== "keyboard") return;
      requestAnimationFrame(() => requestAnimationFrame(() => overlay.classList.remove("instant-motion")));
    }

    function phaseClass(phase) {
      return "phase-" + phase;
    }

    function tag(text, className = "") {
      return '<span class="tag ' + className + '">' + escapeHtml(text) + "</span>";
    }

    function tagLink(text, href, className = "") {
      return '<a class="tag tag-link ' + className + '" href="' + escapeHtml(href) + '">' + escapeHtml(text) + "</a>";
    }

    function artefactHref(title) {
      return "#artefact=" + encodeURIComponent(title);
    }


    let lastPageJump = "";
    function markCurrentJump(nav, links, targetOf, marginVar) {
      if (!nav || nav.hidden || !nav.checkVisibility()) return;
      const margin = Number.parseFloat(getComputedStyle(document.documentElement).getPropertyValue(marginVar)) || 96;
      let current = null;
      let currentTop = -Infinity;
      links.forEach(link => {
        const top = targetOf(link)?.getBoundingClientRect().top;
        if (top === undefined) return;
        if (!current || (top <= margin + 8 && Math.round(top) > Math.round(currentTop))) {
          current = link;
          currentTop = top;
        }
      });
      const jumped = links.find(link => link.getAttribute("href") === "#" + lastPageJump);
      const jumpedBox = jumped && targetOf(jumped)?.getBoundingClientRect();
      if (jumpedBox && jumpedBox.top >= 0 && jumpedBox.top < window.innerHeight) current = jumped;
      links.forEach(link => {
        if (link === current) link.setAttribute("aria-current", "location");
        else link.removeAttribute("aria-current");
      });
    }

    // Site 19: the sticky jump row of a long page marks the section in view.
    function markCurrentPageJumps() {
      const nav = document.querySelector("#" + initialView + "-view .section-index:not([hidden])");
      if (nav) markCurrentJump(nav, [...nav.querySelectorAll("a[href^='#']")], link => document.getElementById(decodeURIComponent(link.getAttribute("href").slice(1))), "--page-jump-margin");
    }

    // Featured cards show only the first sentence; the detail view keeps the full text.
    function firstSentence(text) {
      const match = String(text || "").match(/^.+?[.!?](?=\s+[A-Z(]|$)/s);
      return match ? match[0] : String(text || "");
    }


    /* ---- Workbench tool (localStorage) ---- */
    const WB_KEY = "isms-workbench-v1";
    // Management-system artefacts: Annex A "unmapped set" (A.5.1/5.2/5.4/5.37/A.8.34).
    // They enable the ISMS rather than treat a single RS-nn — empty risk_ref is correct.
    const RISK_REF_EXEMPT = new Set([
      "Audit Testing Security Control",
      "Corrective Action Procedure",
      "Documented Procedures Control",
      "ISMS Review and Monitoring",
      "Internal Audit Procedure",
      "Management Responsibilities Control",
      "Management Review Procedure"
    ]);
    const WB_STATUS_LABELS = {
      unset: "Not set",
      draft: "Draft",
      review: "In progress",
      ready: "Ready",
      na: "N/A"
    };

    function defaultWorkbench() {
      return { v: 1, items: {}, checklist: {}, coverageTab: "clauses" };
    }

    function loadWorkbench() {
      try {
        const raw = localStorage.getItem(WB_KEY);
        if (!raw) return defaultWorkbench();
        const data = JSON.parse(raw);
        if (!data || typeof data !== "object") return defaultWorkbench();
        return {
          v: 1,
          items: data.items && typeof data.items === "object" ? data.items : {},
          checklist: data.checklist && typeof data.checklist === "object" ? data.checklist : {},
          coverageTab: ["clauses", "risks", "checklist"].includes(data.coverageTab) ? data.coverageTab : "clauses"
        };
      } catch (error) {
        return defaultWorkbench();
      }
    }

    let workbench = loadWorkbench();
    const wbUndoStack = [];
    let wbPersistOk = true;
    let wbPersistError = "";

    function ensureWorkbenchStatus() {
      if (document.getElementById("wb-status") || !document.getElementById("wb-stats")) return;
      const el = document.createElement("div");
      el.id = "wb-status";
      el.className = "wb-live";
      el.setAttribute("role", "status");
      el.setAttribute("aria-live", "polite");
      el.setAttribute("aria-atomic", "true");
      document.getElementById("wb-stats").before(el);
    }
    ensureWorkbenchStatus();

    function persistWorkbench() {
      try {
        localStorage.setItem(WB_KEY, JSON.stringify(workbench));
        wbPersistOk = true;
        wbPersistError = "";
        return true;
      } catch (error) {
        wbPersistOk = false;
        wbPersistError = error && error.message ? String(error.message) : "The browser refused the write.";
        return false;
      }
    }

    function saveWorkbench() {
      const focused = document.activeElement;
      const focusAttribute = ["data-wb-status", "data-wb-pin"].find(name => focused?.hasAttribute(name));
      const focusValue = focusAttribute ? focused.getAttribute(focusAttribute) : null;
      const saved = persistWorkbench();
      pageHooks.renderWorkbench?.();
      if (state.view === "library") pageHooks.renderLibrary?.();
      if (state.view === "dashboard" || initialView === "dashboard") pageHooks.renderDashboard?.();
      document.querySelectorAll("#detail-panel [data-wb-pin]").forEach(pin => {
        const pinned = wbItem(pin.dataset.wbPin).pinned;
        pin.setAttribute("aria-pressed", String(pinned));
        pin.textContent = pinned ? "Pinned" : "Pin";
      });
      if (focusAttribute && !focused.isConnected) {
        const replacement = [...document.querySelectorAll("[" + focusAttribute + "]")]
          .find(element => element.getAttribute(focusAttribute) === focusValue && element.getClientRects().length);
        const filter = document.getElementById("wb-filter");
        const fallback = filter?.getClientRects().length ? filter : document.querySelector(".wb-tools-disclosure > summary");
        (replacement || fallback)?.focus({preventScroll: true});
      }
      return saved;
    }

    function wbItem(title) {
      const item = workbench.items[title] || {};
      return {
        status: item.status || "unset",
        note: item.note || "",
        pinned: !!item.pinned,
        updated: item.updated || ""
      };
    }

    function setWbItem(title, patch) {
      const current = wbItem(title);
      const next = { ...current, ...patch, updated: new Date().toISOString() };
      if (!next.pinned && next.status === "unset" && !next.note) {
        delete workbench.items[title];
      } else {
        workbench.items[title] = next;
      }
      return saveWorkbench();
    }

    function wbStatusSelect(title, status) {
      return '<select class="wb-status" data-wb-status="' + escapeHtml(title) + '" data-status="' +
        escapeHtml(status) + '" aria-label="Status for ' + escapeHtml(title) + '">' +
        Object.keys(WB_STATUS_LABELS).map(key =>
          '<option value="' + key + '"' + (key === status ? " selected" : "") + '>' +
          WB_STATUS_LABELS[key] + "</option>"
        ).join("") + "</select>";
    }


    function clauseCoverageRows() {
      const map = new Map();
      artefacts.forEach(item => {
        const clauses = item.clauses || {};
        ["ISO 27001", "ISO 27002"].forEach(fw => {
          (clauses[fw] || []).forEach(code => {
            const key = fw + "::" + code;
            if (!map.has(key)) map.set(key, { fw, code, titles: [] });
            map.get(key).titles.push(item.title);
          });
        });
      });
      return [...map.values()].sort((a, b) =>
        a.fw === b.fw ? String(a.code).localeCompare(String(b.code), undefined, { numeric: true }) : a.fw.localeCompare(b.fw)
      );
    }


    function renderDetailWorkbench(item) {
      const stateItem = wbItem(item.title);
      return '<div class="detail-wb">' +
        '<div class="detail-wb-head"><span>Workbench</span>' +
        '<button type="button" class="wb-mini" data-wb-pin="' + escapeHtml(item.title) +
        '" aria-pressed="' + (stateItem.pinned ? "true" : "false") + '">' +
        (stateItem.pinned ? "Pinned" : "Pin") + "</button></div>" +
        '<div class="detail-wb-row">' +
        '<textarea class="wb-note" data-wb-note="' + escapeHtml(item.title) +
        '" placeholder="Private note (local only)">' + escapeHtml(stateItem.note) + "</textarea>" +
        wbStatusSelect(item.title, stateItem.status) +
        "</div>" +
        '<p class="wb-meta">Local to this browser. Export from Workbench to keep a copy.</p>' +
        "</div>";
    }


    // Site 58: a status shows a pinned glyph and a word. A word can name a state that its class does not.
    const STATUS_GLYPHS = {ready: "check", review: "half", draft: "dash", warn: "diamond", na: "slash", unset: "ring", Planned: "target", "Not Started": "ring", "Not applicable": "slash"};
    // Synthetic stays neutral: violet is never a status colour.
    const DECISION_GLYPHS = {pass: "check tone-ok", allow: "check tone-ok", gate: "diamond tone-warn", require_approval: "diamond tone-warn", fail: "cross tone-bad", deny: "cross tone-bad", synthetic: "dash"};
    function glyphHtml(shape) {
      return '<span class="glyph glyph--' + shape + '" aria-hidden="true"></span>';
    }
    const decisionGlyph = status => glyphHtml(DECISION_GLYPHS[status] || "ring");
    function statusPill(status, word) {
      const shape = STATUS_GLYPHS[word] || STATUS_GLYPHS[status];
      return '<span class="dash-pill' + (status ? " " + status : "") + '">' +
        (shape ? glyphHtml(shape) : "") + word + "</span>";
    }

    function soaStatusPill(status) {
      if (status === "Implemented") return "ready";
      if (status === "In Progress") return "review";
      if (status === "Not Started") return "warn";
      return "";
    }

    const soaThemeOpen = {};
    const soc2DisclosureOpen = {};



    function openSoaControl(controlId, updateHash = true) {
      const soa = siteConfig.soa;
      const control = ((soa && soa.controls) || []).find(item => item.id === controlId);
      if (!control) return;
      const code = control.id.slice(2);
      const linked = artefacts
        .filter(item => ((item.clauses || {})["ISO 27002"] || []).map(String).includes(code))
        .sort((a, b) => a.title.localeCompare(b.title));
      state.previousFocus = document.activeElement;
      state.activeDetail = { type: "soa-control", id: control.id };
      document.getElementById("detail-overline").textContent = "Statement of Applicability";
      document.getElementById("detail-title").textContent = control.id + " " + control.name;
      const decisionHtml =
        '<div class="detail-summary">' +
          '<div class="soa-cols" style="margin-bottom:14px">' +
            (control.applicable === "N"
              ? statusPill("warn", "Not applicable")
              : '<span class="dash-pill">Applicable</span>') +
            statusPill(soaStatusPill(control.status), escapeHtml(control.status)) + "</div>" +
          '<p class="soa-why-label">Clause 6.1.3 justification</p>' +
          '<p class="soa-why">' + escapeHtml(control.justification) + "</p>" +
        "</div>";
      const backHtml =
        '<button type="button" class="process-context-link" data-close-detail>' +
        "<span>Back to the SoA board</span><strong>" +
        escapeHtml(String(soa.total) + " Annex A controls") +
        '</strong><span aria-hidden="true">→</span></button>';
      const rows = linked.length
        ? linked.map(item =>
          '<div class="dash-stack-item"><button type="button" data-artifact-title="' + escapeHtml(item.title) + '">' +
          escapeHtml(item.title) + '</button><span class="dash-pill">' +
          escapeHtml(typeLabels[item.type] || item.type) + "</span></div>"
        ).join("")
        : '<div class="wb-empty">No catalogue artefact cites this clause yet.</div>';
      const citeHtml =
        '<section class="soa-cite" aria-labelledby="soa-cite-title">' +
          '<h2 class="soa-cite-head" id="soa-cite-title">Citing artefacts</h2>' +
          '<p class="soa-why-label">ISO 27002 ' + escapeHtml(code) + " (A." + escapeHtml(code) + ")</p>" +
          '<div class="dash-stack">' + rows + "</div></section>";
      document.getElementById("detail-content").innerHTML =
        '<div class="detail-body detail-body-clause soa-decision-layout"><div class="detail-main">' +
        backHtml + '<div class="soa-decision-grid"><section aria-label="Control decision">' + decisionHtml + '</section>' + citeHtml + "</div></div></div>";
      updateDetailEditButton(null);
      showDetail();
      if (updateHash) {
        history.pushState(null, "", "#annex=" + encodeURIComponent(control.id));
        state.detailPushedHistory = true;
      }
    }

    function dashCountBy(list, keyFn) {      const out = {};
      list.forEach(item => {
        const key = keyFn(item);
        out[key] = (out[key] || 0) + 1;
      });
      return out;
    }

    function activeRiskIds(scenarios) {
      return Object.keys(scenarios).filter(function (id) {
        return !scenarios[id].retired;
      });
    }



    /* site38-import-start */
    function plainObject(value) {
      return !!value && typeof value === "object" && !Array.isArray(value);
    }


    function setWorkbenchStatus(message, buttons) {
      const el = document.getElementById("wb-status");
      if (!el) return;
      if (!message) {
        el.replaceChildren();
        return;
      }
      const actions = (buttons || []).map(button =>
        '<button type="button" class="wb-btn" id="' + button.id + '">' + escapeHtml(button.label) + "</button>"
      ).join("");
      el.innerHTML = '<p class="wb-live-text">' + escapeHtml(message) + "</p>" + actions;
    }

    function reportUnsaved(prefix, extraButtons) {
      const lead = prefix ? prefix.replace(/\.\s*$/, "") + ". " : "";
      const buttons = (extraButtons || []).concat([
        {id: "wb-save-export", label: "Export"},
        {id: "wb-save-retry", label: "Retry save"}
      ]);
      setWorkbenchStatus(
        lead + "Not saved. " + (wbPersistError || "The browser refused the write.") + " The change is only in this page.",
        buttons
      );
    }

    function afterWorkbenchPersist(saved, message, extraButtons) {
      if (!saved) {
        reportUnsaved(message || "", extraButtons);
        return false;
      }
      if (message) setWorkbenchStatus(message, extraButtons);
      else if (document.getElementById("wb-save-retry")) setWorkbenchStatus("");
      return true;
    }

    function writeWorkbenchNow() {
      return afterWorkbenchPersist(persistWorkbench(), "");
    }


    function workingSetUnpinFocus(title) {
      if ((document.getElementById("wb-filter")?.value || "") !== "pinned") return null;
      // Only the Workbench page lists items; on any other page the filter is not "pinned" and the code never gets here.
      const items = pageHooks.workbenchListItems?.() || [];
      const index = items.findIndex(item => item.title === title);
      if (index < 0) return {type: "undo"};
      if (items[index + 1]) return {type: "pin", title: items[index + 1].title};
      if (items[index - 1]) return {type: "pin", title: items[index - 1].title};
      return {type: "undo"};
    }

    function applyUnpinFocus(plan) {
      if (!plan) return;
      if (plan.type === "pin") {
        const button = [...document.querySelectorAll("#wb-list [data-wb-pin]")]
          .find(el => el.dataset.wbPin === plan.title);
        if (button) {
          let node = button.parentElement;
          while (node) {
            if (node.tagName === "DETAILS") node.open = true;
            node = node.parentElement;
          }
          button.focus();
          return;
        }
      }
      document.getElementById("wb-undo")?.focus();
    }

    function announceUnpin(title, saved) {
      const text = "Unpinned " + title + ".";
      const buttons = [{id: "wb-undo", label: "Undo"}];
      if (saved) setWorkbenchStatus(text, buttons);
      else reportUnsaved(text, buttons);
    }


    function toggleWorkbenchPin(title) {
      const wasPinned = !!wbItem(title).pinned;
      const focusPlan = wasPinned ? workingSetUnpinFocus(title) : null;
      const snapshot = wasPinned && workbench.items[title] ? {...workbench.items[title]} : null;
      const saved = setWbItem(title, {pinned: !wasPinned});
      if (wasPinned && snapshot) {
        wbUndoStack.push({title, item: snapshot});
        announceUnpin(title, saved);
        applyUnpinFocus(focusPlan);
        return;
      }
      afterWorkbenchPersist(saved, "");
    }



    function artifactCardHtml(item, grouped) {
      // Site 02: the card is a container. One button opens the artefact; Pin and Workbench
      // are sibling buttons, so no interactive control sits inside another (WCAG 4.1.2).
      return '<article class="artifact-card ' + phaseClass(item.pdcaPhase) + '">' +
        '<button class="artifact-card-open" type="button" data-artifact-title="' + escapeHtml(item.title) + '">' +
        '<span class="artifact-card-top"><span>' +
        tag(siteConfig.pdca[item.pdcaPhase].label, "tag-phase") +
        (grouped ? "" : tag(typeLabels[item.type])) +
        (item.requirement === "required" ? tag("Required", "tag-required") : "") +
        (item.publication?.hasExamples ? tag("Example data", "tag-featured") : "") +
        '</span><span class="artifact-open">Open</span></span>' +
        '<span class="artifact-title">' + escapeHtml(item.title) + "</span>" +
        '<span class="artifact-summary">' + escapeHtml(item.summary) + "</span>" +
        '<span class="artifact-card-bottom"><span class="artifact-standards">' +
        item.standards.slice(0, 2).map(value => tag(value)).join("") +
        (item.standards.length > 2 ? tag("+" + (item.standards.length - 2)) : "") +
        '</span><span class="artifact-relations"><span>' + item.outline.length +
        " sections</span></span></span></button>" +
        '<span class="artifact-card-tools">' +
          '<button type="button" class="wb-mini" data-wb-pin="' + escapeHtml(item.title) +
          '" aria-pressed="' + (wbItem(item.title).pinned ? "true" : "false") + '">' +
          (wbItem(item.title).pinned ? "Pinned" : "Pin") + "</button>" +
          '<button type="button" class="wb-mini" data-open-workbench="' + escapeHtml(item.title) +
          '">Workbench</button>' +
        "</span></article>";
    }




    function humanize(value) {
      return String(value || "").replaceAll("_", " ").replace(/\b\w/g, character => character.toUpperCase());
    }


    function formatInputBytes(value) {
      if (value < 1024) return value + " B";
      return (value / 1024).toFixed(1) + " KB";
    }




    // ISO 27002:2022 sections 5-8 mirror ISO 27001 Annex A 1:1 (same 93 controls,
    // "A." prefix dropped). Surface the annex identifier next to the 27002 code so
    // auditor-facing views read A.5.15, not only 5.15.
    function clauseLabel(standard, code) {
      const text = String(code);
      return standard === "ISO 27002" ? text + " (A." + text + ")" : text;
    }

    function renderAnnexIdTags(item) {
      const ids = item.annexIds || [];
      if (!ids.length) return "";
      const shown = ids.slice(0, 4);
      const extra = ids.length - shown.length;
      return shown.map(id =>
        tagLink(id, "soa.html#annex=" + encodeURIComponent(id))
      ).join("") + (extra > 0 ? tag("+" + extra) : "");
    }

    function renderClauseGroups(item) {
      return Object.entries(item.clauses || {}).map(([standard, values]) =>
        '<div class="aside-section"><div class="aside-label">' + escapeHtml(standard) +
        '</div><div class="aside-tags">' + values.map(value =>
          '<button type="button" class="tag tag-link" data-clause-ref="' + escapeHtml(standard + "|" + value) +
          '">' + escapeHtml(clauseLabel(standard, value)) + "</button>"
        ).join("") + "</div></div>"
      ).join("");
    }

    function renderOutline(item) {
      if (!item.outline.length) return "";
      return '<div class="aside-section"><div class="aside-label">Document structure</div>' +
        '<div class="toc" id="detail-toc"><span class="toc-hint">Appears when the full document is expanded.</span></div></div>';
    }

    const byTitleFolded = new Map(artefacts.map(item => [item.title.toLowerCase(), item]));

    function soaOriginFor(standard, code) {
      if (initialView !== "soa" || standard !== "ISO 27002" || !siteConfig.soa) return null;
      const match = (siteConfig.soa.controls || []).find(control => control.id === "A." + code);
      return match ? match.id + " " + match.name : null;
    }

    function openClauseTrace(standard, code, origin) {
      const wanted = String(code);
      const linked = artefacts
        .filter(item => ((item.clauses || {})[standard] || []).map(String).includes(wanted))
        .sort((a, b) => a.title.localeCompare(b.title));
      if (!linked.length) return;
      origin = origin || soaOriginFor(standard, wanted);
      // Opened from an artefact detail (annex tag in the aside)? The trace
      // replaces that detail, so capture the artefact as the return target
      // before activeDetail is overwritten.
      const returnTo = state.activeDetail && state.activeDetail.type === "artefact"
        ? state.activeDetail.id : null;
      state.previousFocus = document.activeElement;
      state.activeDetail = { type: "clause", id: standard + "|" + wanted };
      document.getElementById("detail-overline").textContent =
        "Framework clause / " + linked.length + " linked artefact" + (linked.length === 1 ? "" : "s");
      document.getElementById("detail-title").textContent = standard + " " + clauseLabel(standard, wanted);
      const gistSource = linked.find(item => item.type === "control" && item.summary) ||
        linked.find(item => item.summary);
      const gistHtml = gistSource
        ? '<div class="detail-summary"><div class="aside-label" style="margin:0 0 8px">What the control covers — vault paraphrase, not ISO text</div>' +
          escapeHtml(gistSource.summary) +
          '<div class="wb-meta" style="margin-top:10px">Paraphrased from the vault artefact “' +
          escapeHtml(gistSource.title) + '”.</div></div>'
        : "";
      const backHtml = origin
        ? '<a class="process-context-link" href="soa.html"><span>Back to the SoA board</span><strong>' +
          escapeHtml(origin) + '</strong><span aria-hidden="true">→</span></a>'
        : returnTo
          ? '<button type="button" class="process-context-link" data-artifact-title="' + escapeHtml(returnTo) +
            '"><span>Back to the artefact</span><strong>' + escapeHtml(returnTo) +
            '</strong><span aria-hidden="true">→</span></button>'
          : "";
      const rows = linked.map(item =>
        '<div class="dash-stack-item"><button type="button" data-artifact-title="' + escapeHtml(item.title) + '">' +
        escapeHtml(item.title) + '</button><span class="dash-pill">' +
        escapeHtml(typeLabels[item.type] || item.type) + "</span></div>"
      ).join("");
      // Clause traces have no aside: single-column body, or detail-main lands
      // in the 280px aside track of the artefact-detail grid.
      document.getElementById("detail-content").innerHTML =
        '<div class="detail-body detail-body-clause"><div class="detail-main">' + backHtml + gistHtml +
        '<div class="detail-summary">Catalogue artefacts that cite this clause. Open one to read its template.</div>' +
        '<div class="dash-stack">' + rows + "</div></div></div>";
      updateDetailEditButton(null);
      showDetail();
    }

    // Risk trace: an RS id (artefact risk pills) opens the
    // artefacts treating that risk — the risk-side twin of the clause trace.
    // Same transient-overlay rules, same return affordances.
    function openRiskTrace(riskId, origin) {
      const wanted = String(riskId);
      const linked = artefacts
        .filter(item => (item.riskRefs || []).includes(wanted))
        .sort((a, b) => a.title.localeCompare(b.title));
      const scenario = (siteConfig.riskScenarios || {})[wanted];
      const returnTo = state.activeDetail && state.activeDetail.type === "artefact"
        ? state.activeDetail.id : null;
      state.previousFocus = document.activeElement;
      state.activeDetail = { type: "risk", id: wanted };
      document.getElementById("detail-overline").textContent =
        "Risk scenario / " + linked.length + " treating artefact" + (linked.length === 1 ? "" : "s");
      document.getElementById("detail-title").textContent = wanted;
      const scenarioHtml = scenario
        ? '<div class="detail-summary"><div class="aside-label" style="margin:0 0 8px">Scenario — from the vault Risk Scenario Catalogue</div>' +
          escapeHtml(scenario.scenario) +
          (scenario.retired ? '<div class="aside-label">Retired scenario. Review the control selection.</div>' : "") +
          "</div>"
        : "";
      const backHtml = returnTo
          ? '<button type="button" class="process-context-link" data-artifact-title="' + escapeHtml(returnTo) +
            '"><span>Back to the artefact</span><strong>' + escapeHtml(returnTo) +
            '</strong><span aria-hidden="true">→</span></button>'
          : "";
      const rows = linked.length
        ? linked.map(item =>
          '<div class="dash-stack-item"><button type="button" data-artifact-title="' + escapeHtml(item.title) + '">' +
          escapeHtml(item.title) + '</button><span class="dash-pill">' +
          escapeHtml(typeLabels[item.type] || item.type) + "</span></div>"
        ).join("")
        : '<div class="wb-empty">No artefacts link this risk yet — a treatment gap to close.</div>';
      document.getElementById("detail-content").innerHTML =
        '<div class="detail-body detail-body-clause"><div class="detail-main">' + backHtml + scenarioHtml +
        '<div class="detail-summary">Catalogue artefacts that treat this risk. Open one to read its detail.</div>' +
        '<div class="dash-stack">' + rows + "</div>" +
        '<button type="button" class="process-context-link" data-artifact-title="Information Security Risk Scenario Catalogue" style="margin-top:18px">' +
        '<span>Source of truth</span><strong>Open the Risk Scenario Catalogue</strong><span aria-hidden="true">→</span></button>' +
        "</div></div>";
      updateDetailEditButton(null);
      showDetail();
    }

    // Relationships were computed at build time but never surfaced, which left the
    // catalogue a flat list: no way to walk from a policy to the controls that
    // implement it, or back from a record to what governs it.
    const inboundRelations = new Map();
    artefacts.forEach(item => {
      const outgoing = [...(item.relationships?.policies || []), ...(item.relationships?.controls || [])];
      outgoing.forEach(target => {
        if (!inboundRelations.has(target)) inboundRelations.set(target, new Set());
        inboundRelations.get(target).add(item.title);
      });
    });
    const processesByArtefact = new Map();
    processes.forEach(process => (process.related || []).forEach(title => {
      if (!processesByArtefact.has(title)) processesByArtefact.set(title, new Set());
      processesByArtefact.get(title).add(process.name);
    }));

    function relationList(label, titles, attribute) {
      const values = [...titles].filter(Boolean).sort((a, b) => a.localeCompare(b));
      if (!values.length) return "";
      return '<div class="aside-section"><div class="aside-label">' + escapeHtml(label) + "</div>" +
        values.map(value =>
          '<button class="relation-btn" type="button" ' + attribute + '="' + escapeHtml(value) + '">' +
          escapeHtml(value) + "</button>"
        ).join("") + "</div>";
    }

    function renderRisks(item) {
      const refs = item.riskRefs || [];
      if (!refs.length) return "";
      const scenarios = siteConfig.riskScenarios || {};
      return '<div class="aside-section"><div class="aside-label">Risk addressed</div>' +
        refs.map(ref => {
          const detail = scenarios[ref];
          return '<button class="relation-btn risk-btn" type="button" data-risk-ref="' + escapeHtml(ref) + '">' +
            '<span class="risk-id">' + escapeHtml(ref) + "</span>" +
            (detail ? '<span class="risk-scenario">' + escapeHtml(detail.scenario) + (detail.retired ? " (retired)" : "") + "</span>" : "") +
            "</button>";
        }).join("") + "</div>";
    }

    function renderRelationships(item) {
      const policies = (item.relationships?.policies || []).filter(title => title !== item.title);
      const controls = (item.relationships?.controls || []).filter(title => title !== item.title);
      const governed = new Set(inboundRelations.get(item.title) || []);
      [...policies, ...controls].forEach(title => governed.delete(title));
      governed.delete(item.title);
      return relationList("Governing policies", policies, "data-artifact-title") +
        relationList("Implementing controls", controls, "data-artifact-title") +
        relationList("Referenced by", governed, "data-artifact-title") +
        relationList("Processes", processesByArtefact.get(item.title) || [], "data-process-name");
    }

    function inlineMarkdown(value) {
      return value
        // A wikilink to a published artefact is the traceability edge the author
        // actually wrote. Rendering it as flat text discards the only navigation
        // between a policy, its controls and its evidence.
        .replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g, (_, target, label) => {
          const text = escapeHtml(label || target);
          const item = byTitleFolded.get(target.trim().toLowerCase());
          if (!item) return '<span class="md-link-missing" title="Not part of the public portfolio">' + text + "</span>";
          return '<button type="button" class="md-link" data-artifact-title="' +
            escapeHtml(item.title) + '">' + text + "</button>";
        })
        .replace(/\[([^\]]+)\]\(([^)\s]+)(?:\s+&quot;[^&]*&quot;)?\)/g, (whole, label, href) => {
          const url = href.replace(/&amp;/g, "&");
          if (!/^(?:https?:\/\/|mailto:|#)/i.test(url)) return whole;
          const external = /^https?:/i.test(url);
          return '<a href="' + escapeHtml(url) + '"' +
            (external ? ' target="_blank" rel="noreferrer noopener"' : "") + ">" + label + "</a>";
        })
        .replace(/`([^`]+)`/g, "<code>$1</code>")
        .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
        .replace(/\*([^*]+)\*/g, "<em>$1</em>");
    }

    function mdToHtml(markdown) {
      if (!markdown) return "";
      const escaped = escapeHtml(markdown).replace(/\r\n/g, "\n");
      const lines = escaped.split("\n");
      const output = [];
      let paragraph = [];
      let code = null;
      let lastHeadingText = "";
      let lists = [];

      function visibleMarkdownText(html) {
        return html.replace(/<[^>]+>/g, "").replace(/\s+/g, " ").trim();
      }

      function flushParagraph() {
        if (paragraph.length) {
          output.push("<p>" + inlineMarkdown(paragraph.join(" ")) + "</p>");
          paragraph = [];
        }
      }
      function closeListsTo(indent) {
        while (lists.length && lists[lists.length - 1].indent > indent) {
          output.push("</li></" + lists.pop().type + ">");
        }
      }
      function flushList() {
        closeListsTo(-1);
      }
      function pushListItem(type, indent, text) {
        closeListsTo(indent);
        const current = lists[lists.length - 1];
        if (!current || current.indent < indent) {
          // A deeper level opens inside the <li> that is still open above it.
          output.push("<" + type + ">");
          lists.push({type: type, indent: indent});
        } else if (current.type !== type) {
          output.push("</li></" + lists.pop().type + ">");
          output.push("<" + type + ">");
          lists.push({type: type, indent: indent});
        } else {
          output.push("</li>");
        }
        output.push("<li>" + inlineMarkdown(text));
      }

      for (let index = 0; index < lines.length; index++) {
        const line = lines[index];
        if (code !== null) {
          if (/^```/.test(line)) {
            output.push("<pre><code>" + code.join("\n") + "</code></pre>");
            code = null;
          } else {
            code.push(line);
          }
          continue;
        }
        if (/^```/.test(line)) {
          flushParagraph(); flushList(); code = [];
          continue;
        }
        const heading = line.match(/^(#{1,4})\s+(.+)$/);
        if (heading) {
          flushParagraph(); flushList();
          // The document is rendered inside a dialog whose accessible name is an
          // h2, so a document h1 would sit above its own container in the outline.
          const level = Math.min(heading[1].length + 1, 6);
          const headingHtml = inlineMarkdown(heading[2]);
          lastHeadingText = visibleMarkdownText(headingHtml);
          output.push("<h" + level + ">" + headingHtml + "</h" + level + ">");
          continue;
        }
        if (/^\s*(?:-{3,}|\*{3,}|_{3,})\s*$/.test(line)) {
          flushParagraph(); flushList();
          output.push("<hr>");
          continue;
        }
        if (line.includes("|") && index + 1 < lines.length && /^\s*\|?[\s:|-]+\|[\s:|-]*\s*$/.test(lines[index + 1])) {
          flushParagraph(); flushList();
          const tableLines = [line];
          index += 2;
          while (index < lines.length && lines[index].includes("|") && lines[index].trim()) {
            tableLines.push(lines[index]);
            index++;
          }
          index--;
          const cells = row => row.replace(/^\||\|$/g, "").split("|").map(cell => inlineMarkdown(cell.trim()));
          const headers = cells(tableLines[0]);
          const rows = tableLines.slice(1).map(cells);
          const headerText = visibleMarkdownText(headers.join(", "));
          const tableLabel = "Table: " + (lastHeadingText || headerText || "data");
          output.push('<div class="table-wrap" role="region" aria-label="' + tableLabel + '"><table><thead><tr>' +
            headers.map(cell => "<th>" + cell + "</th>").join("") +
            "</tr></thead><tbody>" +
            rows.map(row => "<tr>" + row.map(cell => "<td>" + cell + "</td>").join("") + "</tr>").join("") +
            "</tbody></table></div>");
          continue;
        }
        const unordered = line.match(/^(\s*)[-*+]\s+(.+)$/);
        const ordered = line.match(/^(\s*)\d+\.\s+(.+)$/);
        if (unordered || ordered) {
          flushParagraph();
          const match = unordered || ordered;
          const indent = match[1].replace(/\t/g, "    ").length;
          pushListItem(unordered ? "ul" : "ol", indent, match[2]);
          continue;
        }
        if (/^&gt;\s?/.test(line)) {
          flushParagraph(); flushList();
          output.push("<blockquote>" + inlineMarkdown(line.replace(/^&gt;\s?/, "")) + "</blockquote>");
          continue;
        }
        if (!line.trim()) {
          flushParagraph(); flushList();
          continue;
        }
        paragraph.push(line.trim());
      }
      flushParagraph(); flushList();
      if (code !== null) output.push("<pre><code>" + code.join("\n") + "</code></pre>");
      return output.join("");
    }

    function buildToc() {
      const content = document.getElementById("document-content");
      const toc = document.getElementById("detail-toc");
      if (!content || !toc) return;
      const used = {};
      // Document headings render one level down (see mdToHtml), so the outline
      // tracks h2-h4 rather than h1-h3.
      const headings = [...content.querySelectorAll("h2, h3, h4")];
      toc.innerHTML = headings.map(heading => {
        const base = slugify(heading.textContent);
        used[base] = (used[base] || 0) + 1;
        heading.id = used[base] > 1 ? base + "-" + used[base] : base;
        return '<a href="#' + heading.id + '" data-level="' + heading.tagName.slice(1) + '">' +
          escapeHtml(heading.textContent) + "</a>";
      }).join("");
    }

    async function editorApi(path, options = {}) {
      const response = await fetch(path, {
        cache: "no-store",
        credentials: "same-origin",
        ...options
      });
      let payload = null;
      try {
        payload = await response.json();
      } catch {
        payload = {ok: false, error: "The local editor returned an invalid response."};
      }
      if (!response.ok || !payload.ok) {
        const error = new Error(payload.error || "The local editor request failed.");
        error.payload = payload;
        error.status = response.status;
        throw error;
      }
      return payload;
    }

    function currentEditableItem() {
      if (state.activeDetail?.type !== "artefact") return null;
      return byTitle.get(state.activeDetail.id) || null;
    }

    function updateDetailEditButton(item = currentEditableItem()) {
      const button = document.getElementById("detail-edit");
      button.hidden = !(editorState.available && item?.artifactId);
      button.disabled = false;
      button.textContent = "Edit locally";
    }

    async function detectLocalEditor() {
      if (!["127.0.0.1", "localhost"].includes(location.hostname)) {
        editorState.available = false;
        updateDetailEditButton();
        return;
      }
      try {
        const payload = await editorApi("/api/status");
        editorState.available = payload.available === true && payload.mode === "localhost-only";
      } catch {
        editorState.available = false;
      }
      updateDetailEditButton();
    }

    function setEditorStatus(message, kind = "") {
      const status = document.getElementById("edit-status");
      status.tabIndex = -1;
      status.textContent = message;
      status.className = "edit-status" + (kind ? " " + kind : "");
    }

    function updateEditorCharacterCount() {
      const length = document.getElementById("edit-body").value.length;
      document.getElementById("edit-character-count").textContent = length.toLocaleString() + " characters";
    }

    function editorHasUnsavedChanges() {
      return editorState.open &&
        document.getElementById("edit-body").value !== editorState.originalBody;
    }

    function showEditor() {
      const overlay = document.getElementById("edit-overlay");
      const panel = document.getElementById("edit-panel");
      setModalMotion(overlay);
      overlay.classList.add("open");
      overlay.setAttribute("aria-hidden", "false");
      panel.removeAttribute("inert");
      document.getElementById("detail-panel").setAttribute("inert", "");
      editorState.open = true;
      const body = document.getElementById("edit-body");
      body.focus();
      body.setSelectionRange(0, 0);
      body.scrollTop = 0;
    }

    function closeEditor(force = false) {
      if (!editorState.open || editorState.saving) return;
      if (!force && editorHasUnsavedChanges()) {
        setEditorStatus("Unsaved changes remain. Click close again to discard them.", "error");
        if (!editorState.confirmDiscard) {
          editorState.confirmDiscard = true;
          return;
        }
      }
      const overlay = document.getElementById("edit-overlay");
      const panel = document.getElementById("edit-panel");
      setModalMotion(overlay);
      overlay.classList.remove("open");
      overlay.setAttribute("aria-hidden", "true");
      panel.setAttribute("inert", "");
      document.getElementById("detail-panel").removeAttribute("inert");
      editorState.open = false;
      editorState.artefact = null;
      editorState.originalBody = "";
      editorState.previewBody = null;
      editorState.confirmDiscard = false;
      document.getElementById("detail-edit").focus();
    }

    async function openLocalEditor() {
      const item = currentEditableItem();
      if (!editorState.available || !item?.artifactId) return;
      const button = document.getElementById("detail-edit");
      if (document.activeElement === button) document.getElementById("detail-close").focus();
      button.disabled = true;
      button.textContent = "Loading";
      try {
        const payload = await editorApi("/api/artefacts/" + encodeURIComponent(item.artifactId));
        const artefact = payload.artefact;
        editorState.artefact = artefact;
        editorState.originalBody = artefact.body;
        editorState.previewBody = null;
        editorState.confirmDiscard = false;
        document.getElementById("edit-title").textContent = artefact.title;
        document.getElementById("edit-revision").textContent = "Revision " + artefact.revision.slice(0, 12);
        document.getElementById("edit-body").value = artefact.body;
        document.getElementById("edit-diff").textContent =
          "Change the Markdown body, then preview the exact diff.";
        document.getElementById("edit-save").disabled = true;
        setEditorStatus("Local changes are not saved until every validation check succeeds.");
        updateEditorCharacterCount();
        showEditor();
      } catch (error) {
        button.textContent = "Editor unavailable";
        button.title = error.message;
      } finally {
        button.disabled = false;
        if (button.textContent === "Loading") button.textContent = "Edit locally";
      }
    }

    async function previewEditorChanges() {
      if (!editorState.artefact || editorState.saving) return;
      const body = document.getElementById("edit-body").value;
      const previewButton = document.getElementById("edit-preview");
      setEditorStatus("Generating unified diff...");
      // Move focus before disabling the activated control. The status remains
      // available throughout the request and precedes the next action in Tab order.
      document.getElementById("edit-status").focus();
      previewButton.disabled = true;
      document.getElementById("edit-save").disabled = true;
      try {
        const payload = await editorApi(
          "/api/artefacts/" + encodeURIComponent(editorState.artefact.artifactId) + "/preview",
          {
            method: "POST",
            headers: {"Content-Type": "application/json", "X-ISMS-Editor": "1"},
            body: JSON.stringify({body, revision: editorState.artefact.revision})
          }
        );
        const preview = payload.preview;
        editorState.previewBody = preview.changed ? body : null;
        document.getElementById("edit-diff").textContent =
          preview.changed ? preview.diff : "No changes detected.";
        document.getElementById("edit-save").disabled = !preview.changed;
        setEditorStatus(
          preview.changed
            ? "Diff ready. Review it before saving and rebuilding the site."
            : "The document body is unchanged.",
          preview.changed ? "success" : ""
        );
      } catch (error) {
        editorState.previewBody = null;
        document.getElementById("edit-diff").textContent = error.message;
        setEditorStatus(error.message, "error");
      } finally {
        previewButton.disabled = false;
      }
    }

    async function saveEditorChanges() {
      if (!editorState.artefact || editorState.saving) return;
      const body = document.getElementById("edit-body").value;
      if (editorState.previewBody !== body) {
        setEditorStatus("The body changed after preview. Generate a new diff before saving.", "error");
        document.getElementById("edit-status").focus();
        document.getElementById("edit-save").disabled = true;
        return;
      }
      editorState.saving = true;
      setEditorStatus("Saving locally, validating the ISMS library, and rebuilding the site...");
      document.getElementById("edit-status").focus();
      document.getElementById("edit-preview").disabled = true;
      document.getElementById("edit-save").disabled = true;
      document.getElementById("edit-close").disabled = true;
      try {
        const payload = await editorApi(
          "/api/artefacts/" + encodeURIComponent(editorState.artefact.artifactId),
          {
            method: "PUT",
            headers: {"Content-Type": "application/json", "X-ISMS-Editor": "1"},
            body: JSON.stringify({body, revision: editorState.artefact.revision})
          }
        );
        editorState.originalBody = body;
        editorState.artefact.revision = payload.result.revision;
        editorState.previewBody = null;
        document.getElementById("edit-revision").textContent =
          "Revision " + payload.result.revision.slice(0, 12);
        setEditorStatus(
          payload.result.unchanged
            ? "No source change was required."
            : "Saved. All validation checks passed. Reloading the rebuilt site...",
          "success"
        );
        if (!payload.result.unchanged) {
          window.setTimeout(() => location.reload(), 700);
        }
      } catch (error) {
        editorState.previewBody = null;
        const checks = error.payload?.checks || [];
        const details = checks.map(check =>
          (check.ok ? "PASS " : "FAIL ") + check.command +
          (check.output ? "\n" + check.output : "")
        ).join("\n\n");
        if (details) document.getElementById("edit-diff").textContent = details;
        setEditorStatus(error.message + " Correct the body, then preview again before saving.", "error");
      } finally {
        editorState.saving = false;
        document.getElementById("edit-preview").disabled = false;
        document.getElementById("edit-close").disabled = false;
      }
    }

    async function loadArtifactContent(item) {
      if (contentCache.has(item.artifactId)) return contentCache.get(item.artifactId);
      // Content-hashed query: a rebuilt artefact must bypass the browser cache,
      // the same contract site.css/site.js already follow.
      const response = await fetch(
        item.publication.contentRef + "?v=" + (item.publication.contentVersion || ""),
        {cache: "default"});
      if (!response.ok) throw new Error("Document body could not be loaded (HTTP " + response.status + ").");
      const payload = await response.json();
      if (payload.artifactId !== item.artifactId || payload.format !== "markdown" || !payload.body) {
        throw new Error("Document body failed its publication contract.");
      }
      contentCache.set(item.artifactId, payload);
      return payload;
    }

    async function openArtifact(title, updateHash = true) {
      const item = byTitle.get(title);
      if (!item) return;
      state.previousFocus = document.activeElement;
      state.activeDetail = {type: "artefact", id: title};
      const phase = siteConfig.pdca[item.pdcaPhase];
      document.getElementById("detail-overline").textContent =
        phase.label + " / " + typeLabels[item.type] + " / full reusable template";
      document.getElementById("detail-title").textContent = item.title;

      // Type / requirement / phase pills deep-link into the filtered library.
      const meta = '<div class="aside-section"><div class="aside-label">Attributes</div><div class="aside-tags">' +
        tagLink(typeLabels[item.type], "library.html#type=" + encodeURIComponent(item.type)) +
        tagLink(item.requirement === "required" ? "Required" : "Supporting",
          "library.html#requirement=" + encodeURIComponent(item.requirement),
          item.requirement === "required" ? "tag-required" : "") +
        tagLink(phase.label, "library.html#phase=" + encodeURIComponent(item.pdcaPhase), "tag-phase") +
        renderAnnexIdTags(item) +
        (item.publication?.hasExamples ? tag("Includes example data") : "") +
        "</div></div>";
      const engineering = item.engineeringPattern
        ? '<div class="engineering-card"><span class="engineering-label">GRC Engineering pattern</span><p>' +
          escapeHtml(item.engineeringPattern) + "</p></div>"
        : "";
      const body = engineering +
        '<div class="template-notice"><strong>Reusable template</strong><span>Document-control fields are intentionally blank. Instantiate the template with real owners, dates, risk references, and evidence sources before operational use.</span></div>' +
        // The full template stays collapsed until asked for: the detail view is
        // for orientation (summary, attributes, links), the body loads on demand.
        '<details class="doc-full" id="doc-full"><summary>Full document<span class="doc-full-hint">loads on demand</span></summary>' +
        '<article class="md content-state" id="document-content" aria-live="polite"><p>Expand the full document to load it.</p></article></details>';

      document.getElementById("detail-content").innerHTML =
        '<div class="detail-body ' + phaseClass(item.pdcaPhase) + '">' +
        '<aside class="detail-aside">' +
        renderDetailWorkbench(item) +
        meta + renderRisks(item) + renderClauseGroups(item) +
        renderRelationships(item) + renderOutline(item) + "</aside>" +
        '<div class="detail-main"><div class="detail-summary">' + escapeHtml(item.summary) + "</div>" +
        body + "</div></div>";
      updateDetailEditButton(item);
      showDetail();
      if (updateHash) {
        const hashType = state.view === "assurance" && item.type === "control" ? "control" : "artefact";
        history.pushState(null, "", "#" + hashType + "=" + encodeURIComponent(item.title));
        state.detailPushedHistory = true;
      }
      const status = document.getElementById("detail-status");
      status.textContent = item.title + " opened. Expand the full document to load it.";
      let docLoadStarted = false;
      document.getElementById("doc-full").addEventListener("toggle", async event => {
        if (!event.target.open || docLoadStarted) return;
        docLoadStarted = true;
        status.textContent = "Loading the full document of " + item.title + "...";
        try {
          const payload = await loadArtifactContent(item);
          if (state.activeDetail?.type !== "artefact" || state.activeDetail.id !== item.title) return;
          const target = document.getElementById("document-content");
          target.classList.remove("content-state");
          target.removeAttribute("aria-live");
          target.innerHTML = (payload.exampleNotice
            ? '<div class="example-notice"><strong>Example content</strong><span>' + escapeHtml(payload.exampleNotice) + "</span></div>"
            : "") + mdToHtml(payload.body);
          buildToc();
          // The body is swapped in after aria-live is removed, so nothing would be
          // announced: a screen-reader user is left with "Loading..." and silence.
          status.textContent = item.title + " loaded. " + item.outline.length + " sections." +
            (payload.exampleNotice ? " Includes example data." : "");
        } catch (error) {
          if (state.activeDetail?.type !== "artefact" || state.activeDetail.id !== item.title) return;
          document.getElementById("document-content").innerHTML =
            '<div class="content-error"><strong>Document unavailable</strong><p>' + escapeHtml(error.message) +
            '</p><button type="button" data-retry-content="' + escapeHtml(item.title) + '">Retry</button></div>';
          status.textContent = item.title + " could not be loaded. " + error.message;
        }
      });
    }

    function flowIoChips(entries, direction) {
      if (!entries || !entries.length) return '<div class="io-empty">None</div>';
      return '<div class="flow-io-list">' + entries.map(entry => {
        const peer = entry.process ? (direction === "in" ? "from " : "to ") + entry.process : "";
        const inner = escapeHtml(entry.label) +
          (peer ? '<span class="io-peer">' + escapeHtml(peer) + "</span>" : "");
        if (entry.link) {
          return '<button class="io-chip" type="button" data-process-name="' + escapeHtml(entry.link) + '">' + inner + "</button>";
        }
        return '<div class="io-chip">' + inner + "</div>";
      }).join("") + "</div>";
    }

    function flowDiagram(flow) {
      const order = {};
      const labels = {};
      flow.steps.forEach((step, index) => { order[step.id] = index; labels[step.id] = step.label; });
      const straight = {};
      const branches = {};
      flow.edges.forEach(item => {
        if (order[item.to] === order[item.from] + 1) straight[item.from] = item.label || "";
        else (branches[item.from] = branches[item.from] || []).push(item);
      });
      return flow.steps.map((step, index) => {
        const jumps = (branches[step.id] || []).map(item =>
          '<button class="flow-branch" type="button" data-flow-jump="' + escapeHtml(item.to) + '">' +
          escapeHtml((item.label ? item.label + " " : "") + (order[item.to] < index ? "↩ " : "↪ ") + labels[item.to]) +
          "</button>"
        ).join("");
        const node = '<div class="flow-node' + (step.kind === "decision" ? " decision" : "") +
          '" data-step-id="' + escapeHtml(step.id) + '">' +
          (step.kind === "decision" ? '<span class="flow-node-kind">Decision</span>' : "") +
          escapeHtml(step.label) +
          (jumps ? '<div class="flow-branches">' + jumps + "</div>" : "") +
          "</div>";
        if (index === flow.steps.length - 1) return node;
        if (!(step.id in straight)) return node + '<div class="flow-gap" aria-hidden="true"></div>';
        return node + '<div class="flow-connector" aria-hidden="true">' +
          (straight[step.id] ? '<span class="flow-connector-label">' + escapeHtml(straight[step.id]) + "</span>" : "") +
          "</div>";
      }).join("");
    }

    function openProcess(name, updateHash = true) {
      const item = processes.find(process => process.name === name);
      if (!item) return;
      if (updateHash && state.view !== "processes") {
        location.href = siteConfig.pages.processes + "#process=" + encodeURIComponent(item.name);
        return;
      }
      state.previousFocus = document.activeElement;
      state.activeDetail = {type: "process", id: name};
      const phase = siteConfig.pdca[item.pdcaPhase];
      document.getElementById("detail-overline").textContent = phase.label + " / process flow / owner: " + item.owner;
      document.getElementById("detail-title").textContent = item.name;
      const flow = item.flow;
      const flowHtml = flow
        ? '<div class="flow-layout">' +
          '<section class="flow-io"><div class="flow-col-label">Inputs (' + flow.inputs.length + ')</div>' + flowIoChips(flow.inputs, "in") + "</section>" +
          '<section class="flow-track-wrap"><div class="flow-col-label">Process flow (' + flow.steps.length + ' steps)</div><div class="flow-track">' + flowDiagram(flow) + "</div></section>" +
          '<section class="flow-io"><div class="flow-col-label">Outputs (' + flow.outputs.length + ')</div>' + flowIoChips(flow.outputs, "out") + "</section>" +
          "</div>"
        : '<div class="catalogue-notice"><h3>Flow unavailable</h3><p>This process flow could not be generated from the flow definitions.</p></div>';
      document.getElementById("detail-content").innerHTML =
        '<div class="process-detail ' + phaseClass(item.pdcaPhase) + '">' +
        flowHtml +
        '<div class="process-caption"><div>' + tag(phase.label, "tag-phase") + tag(item.owner) + '</div><div><div class="aside-label">Linked artefacts</div>' +
        item.related.map(value =>
          '<button class="relation-btn" data-artifact-title="' + escapeHtml(value) + '">' + escapeHtml(value) + "</button>"
        ).join("") + "</div></div></div>";
      updateDetailEditButton(null);
      showDetail();
      if (updateHash) {
        history.pushState(null, "", "#process=" + encodeURIComponent(item.name));
        state.detailPushedHistory = true;
      }
    }

    function showDetail() {
      cancelSectionHold();
      const overlay = document.getElementById("detail-overlay");
      const panel = document.getElementById("detail-panel");
      document.getElementById("detail-scroll").scrollTop = 0;
      setModalMotion(overlay);
      overlay.classList.add("open");
      overlay.setAttribute("aria-hidden", "false");
      panel.removeAttribute("inert");
      document.body.style.overflow = "hidden";
      document.getElementById("detail-close").focus();
    }

    function closeDetail(updateHash = true) {
      const overlay = document.getElementById("detail-overlay");
      const panel = document.getElementById("detail-panel");
      panel?.classList.remove("focus-reading");
      const focusBtn = document.getElementById("detail-focus");
      if (focusBtn) { focusBtn.setAttribute("aria-pressed", "false"); focusBtn.textContent = "Focus reading"; }
      setModalMotion(overlay);
      overlay.classList.remove("open");
      overlay.setAttribute("aria-hidden", "true");
      panel.setAttribute("inert", "");
      document.body.style.overflow = "";
      state.activeDetail = null;
      updateDetailEditButton(null);
      if (updateHash) {
        if (state.detailPushedHistory) {
          state.detailPushedHistory = false;
          history.back();
        } else {
          history.replaceState(null, "", siteConfig.pages[state.view] + location.search);
        }
      } else {
        state.detailPushedHistory = false;
      }
      // Pin and Status rebuild the catalogue behind the panel. The detached
      // opener still carries its title; find its current visible replacement.
      const previous = state.previousFocus;
      const title = previous?.getAttribute("data-artifact-title");
      const visible = element => element?.isConnected && element.getClientRects().length &&
        !element.closest('[inert], [aria-hidden="true"]');
      const replacement = title && [...document.querySelectorAll("[data-artifact-title]")]
        .find(element => element.getAttribute("data-artifact-title") === title && visible(element));
      const target = visible(previous) ? previous : replacement;
      if (target) target.focus();
      else {
        // A filter can remove the opener entirely. Keep a keyboard destination
        // in the active view rather than leaving focus in the now inert panel.
        const heading = document.querySelector(".view.active h1");
        if (heading) { heading.setAttribute("tabindex", "-1"); heading.focus(); }
      }
    }

    function setView(view, updateHash = true) {
      const pageViews = Object.keys(siteConfig.pages || {});
      if (!pageViews.includes(view)) view = "overview";
      if (view !== initialView) {
        const target = siteConfig.pages[view];
        if (updateHash) location.href = target;
        else location.replace(target + location.hash);
        return;
      }
      if (state.activeDetail) closeDetail(false);
      state.view = view;
      document.querySelectorAll(".view").forEach(section =>
        section.classList.toggle("active", section.id === view + "-view")
      );
      document.querySelectorAll(".nav-btn").forEach(button => {
        const active = button.dataset.view === view;
        button.classList.toggle("active", active);
        if (active) button.setAttribute("aria-current", "page");
        // Site 65: a parent link keeps the aria-current="true" that build.py wrote. Only the "page" mark is removed.
        else if (button.getAttribute("aria-current") === "page") button.removeAttribute("aria-current");
      });
      if (updateHash) history.pushState(null, "", siteConfig.pages[view]);
      window.scrollTo(0, 0);
      if (view === "dashboard") pageHooks.renderDashboard?.();
      if (view === "workbench") pageHooks.renderWorkbench?.();
      if (view === "soa") pageHooks.renderSoa?.();
      if (view === "soc2") pageHooks.renderSoc2?.();
    }


    function activateCard(target) {
      const artifact = target.closest("[data-artifact-title]");
      if (artifact) return openArtifact(artifact.dataset.artifactTitle);
      const soaRow = target.closest("[data-soa-control]");
      if (soaRow) return openSoaControl(soaRow.dataset.soaControl);
      const risk = target.closest("[data-risk-ref]");
      if (risk) return openRiskTrace(risk.dataset.riskRef, risk.dataset.riskOrigin || null);
      const clause = target.closest("[data-clause-ref]");
      if (clause) {
        const sep = clause.dataset.clauseRef.indexOf("|");
        return openClauseTrace(clause.dataset.clauseRef.slice(0, sep), clause.dataset.clauseRef.slice(sep + 1),
          clause.dataset.clauseOrigin || null);
      }
      const process = target.closest("[data-process-name]");
      if (process) return openProcess(process.dataset.processName);
    }

    function loadHash() {
      const hash = location.hash;
      // A history move that lands back on the document already on screen must not
      // rebuild it: that would reset scroll position and steal focus.
      const openDetail = state.activeDetail;
      if (openDetail) {
        const current = (openDetail.type === "process" ? "#process=" : "#artefact=") +
          encodeURIComponent(openDetail.id);
        const currentControl = "#control=" + encodeURIComponent(openDetail.id);
        const currentAnnex = "#annex=" + encodeURIComponent(openDetail.id);
        if (hash === current || hash === currentControl || hash === currentAnnex) return;
      }
      if (hash.startsWith("#annex=")) {
        const annexId = decodeURIComponent(hash.slice(7));
        if (initialView !== "soa") {
          location.replace(siteConfig.pages.soa + hash);
          return;
        }
        return openSoaControl(annexId, false);
      }
      if (hash.startsWith("#artefact=")) {
        return openArtifact(decodeURIComponent(hash.slice(10)), false);
      }
      if (hash.startsWith("#library-group-")) {
        if (initialView !== "library") {
          location.replace(siteConfig.pages.library + hash);
          return;
        }
        return pageHooks.jumpToLibraryType?.(decodeURIComponent(hash.slice(15)));
      }
      if (hash.startsWith("#process=")) {
        if (initialView !== "processes") {
          location.replace(siteConfig.pages.processes + hash);
          return;
        }
        setView("processes", false);
        return openProcess(decodeURIComponent(hash.slice(9)), false);
      }
      if (hash.startsWith("#control=")) {
        if (initialView !== "assurance") {
          location.replace(siteConfig.pages.assurance + hash);
          return;
        }
        setView("assurance", false);
        return openArtifact(decodeURIComponent(hash.slice(9)), false);
      }
      if (hash.startsWith("#phase=")) {
        if (initialView !== "library") {
          location.replace(siteConfig.pages.library + hash);
          return;
        }
        state.phase = decodeURIComponent(hash.slice(7));
        if (state.activeDetail) closeDetail(false);
        setView("library", false);
        pageHooks.renderLibrary?.();
        return;
      }
      if (hash.startsWith("#type=") &&
          ["policy", "procedure", "record", "control"].includes(decodeURIComponent(hash.slice(6)))) {
        if (initialView !== "library") {
          location.replace(siteConfig.pages.library + hash);
          return;
        }
        state.category = decodeURIComponent(hash.slice(6));
        if (state.activeDetail) closeDetail(false);
        setView("library", false);
        pageHooks.renderLibrary?.();
        return;
      }
      if (hash.startsWith("#requirement=") &&
          ["required", "supporting"].includes(decodeURIComponent(hash.slice(13)))) {
        if (initialView !== "library") {
          location.replace(siteConfig.pages.library + hash);
          return;
        }
        state.requirement = decodeURIComponent(hash.slice(13));
        if (state.activeDetail) closeDetail(false);
        setView("library", false);
        pageHooks.renderLibrary?.();
        return;
      }
      // Restore the lab anchor after setView resets scrolling during startup.
      if (initialView === "engineering" && hash === "#eng-lab") {
        if (state.activeDetail) closeDetail(false);
        setView(initialView, false);
        if (jumpToSection("eng-lab", false, false)) holdSectionFocus("eng-lab");
        return;
      }
      const sectionHash = hash.match(/^#(?:(soa|pdca|process)-group-|soc2-(?:group-|doc-(?!title-)))/);
      if (sectionHash) {
        const owner = hash.startsWith("#soc2-") ? "soc2" : (sectionHash[1] === "process" ? "processes" : sectionHash[1]);
        if (initialView !== owner) {
          location.replace(siteConfig.pages[owner] + hash);
          return;
        }
        // loadHash also runs at startup, before any view is active.
        if (state.activeDetail) closeDetail(false);
        setView(initialView, false);
        const id = decodeURIComponent(hash.slice(1));
        if (jumpToSection(id, false, false)) {
          holdSectionFocus(id);
          return;
        }
      }
      if (initialView === "assurance" && /^#(?:track-|lab-)/.test(hash)) {
        const target = document.getElementById(decodeURIComponent(hash.slice(1)));
        if (target && document.getElementById("assurance-view").contains(target)) {
          if (target.tagName === "DETAILS") target.open = true;
          target.scrollIntoView({ block: "start", behavior: "instant" });
          return;
        }
      }
      const legacyView = hash.slice(1);
      if (siteConfig.pages[legacyView] && legacyView !== initialView) {
        location.replace(siteConfig.pages[legacyView]);
        return;
      }
      if (state.activeDetail) closeDetail(false);
      setView(initialView, false);
    }

    document.addEventListener("pointerdown", event => {
      inputModality = "pointer";
      document.documentElement.dataset.inputMode = "pointer";
    }, true);
    document.addEventListener("keydown", event => {
      inputModality = "keyboard";
      document.documentElement.dataset.inputMode = "keyboard";
    }, true);

    document.addEventListener("click", event => {
      // Site 19: a plain anchor in a jump row is a jump too; the row marks it.
      const rowLink = event.target.closest(".section-index a[href^='#']");
      if (rowLink && !rowLink.matches("[data-page-jump]")) {
        lastPageJump = rowLink.getAttribute("href").slice(1);
        requestAnimationFrame(markCurrentPageJumps);
      }
      const link = event.target.closest("[data-page-jump]");
      if (!link) return;
      lastPageJump = link.getAttribute("href").slice(1);
      if (jumpToSection(link.dataset.pageJump)) event.preventDefault();
      // At the page end the jump cannot scroll, so no scroll event moves the mark.
      requestAnimationFrame(markCurrentPageJumps);
    });


    document.getElementById("detail-panel")?.addEventListener("change", event => {
      const status = event.target.closest("[data-wb-status]");
      if (status) afterWorkbenchPersist(setWbItem(status.dataset.wbStatus, { status: status.value }), "");
    });
    document.getElementById("detail-panel")?.addEventListener("input", event => {
      const note = event.target.closest("[data-wb-note]");
      if (!note) return;
      const title = note.dataset.wbNote;
      const current = wbItem(title);
      workbench.items[title] = { ...current, note: note.value, updated: new Date().toISOString() };
      writeWorkbenchNow();
    });

    document.addEventListener("click", event => {
      const pin = event.target.closest?.("[data-wb-pin]");
      if (pin && !event.target.closest("#workbench-view")) {
        event.preventDefault();
        event.stopPropagation();
        toggleWorkbenchPin(pin.dataset.wbPin);
        return;
      }
      const toWb = event.target.closest?.("[data-open-workbench]");
      if (toWb) {
        event.preventDefault();
        event.stopPropagation();
        const title = toWb.dataset.openWorkbench;
        afterWorkbenchPersist(setWbItem(title, { pinned: true }), "");
        if (initialView === "workbench") {
          setView("workbench", false);
          pageHooks.renderWorkbench?.();
        } else {
          location.href = siteConfig.pages.workbench;
        }
      }
    }, true);
    document.getElementById("detail-focus")?.addEventListener("click", () => {
      const panel = document.getElementById("detail-panel");
      const btn = document.getElementById("detail-focus");
      const on = !panel.classList.contains("focus-reading");
      panel.classList.toggle("focus-reading", on);
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      btn.textContent = on ? "Show outline" : "Focus reading";
    });
    document.getElementById("detail-edit").addEventListener("click", openLocalEditor);
    document.getElementById("detail-close").addEventListener("click", () => closeDetail());
    document.getElementById("edit-close").addEventListener("click", () => closeEditor());
    document.getElementById("edit-preview").addEventListener("click", previewEditorChanges);
    document.getElementById("edit-save").addEventListener("click", saveEditorChanges);
    document.getElementById("edit-body").addEventListener("input", () => {
      editorState.previewBody = null;
      editorState.confirmDiscard = false;
      document.getElementById("edit-save").disabled = true;
      document.getElementById("edit-diff").textContent =
        "The body changed. Generate a new unified diff before saving.";
      setEditorStatus("Unsaved local changes. Preview the exact diff before saving.");
      updateEditorCharacterCount();
    });
    document.getElementById("edit-overlay").addEventListener("click", event => {
      if (event.target.id === "edit-overlay") closeEditor();
    });
    document.getElementById("detail-overlay").addEventListener("click", event => {
      if (event.target.id === "detail-overlay") closeDetail();
      else {
        const tocLink = event.target.closest(".toc a");
        if (tocLink) {
          event.preventDefault();
          const heading = document.getElementById(tocLink.getAttribute("href").slice(1));
          if (heading) scrollToElement(heading, "start", event.detail !== 0);
          return;
        }
        const jump = event.target.closest("[data-flow-jump]");
        if (jump) {
          const node = document.querySelector('.flow-node[data-step-id="' + jump.dataset.flowJump + '"]');
          if (node) {
            scrollToElement(node, "center", event.detail !== 0);
            node.classList.add("flow-flash");
            setTimeout(() => node.classList.remove("flow-flash"), 1300);
          }
          return;
        }
        const closeTrace = event.target.closest("[data-close-detail]");
        if (closeTrace) {
          event.preventDefault();
          closeDetail();
          return;
        }
        const retry = event.target.closest("[data-retry-content]");
        if (retry) {
          contentCache.delete(byTitle.get(retry.dataset.retryContent)?.artifactId);
          openArtifact(retry.dataset.retryContent, false);
          return;
        }
        activateCard(event.target);
      }
    });
    ["featured-grid", "artifact-grid", "process-grid", "pdca-lifecycle", "soa-themes", "dashboard-view"].forEach(id => {
      const element = document.getElementById(id);
      element.addEventListener("click", event => {
        const card = event.target.closest("a[data-artifact-title], a[data-process-name]");
        if (card && (card.getAttribute("href") || "").startsWith("#")) event.preventDefault();
        activateCard(event.target);
      });
      element.addEventListener("keydown", event => {
        if (event.key === "Enter" || event.key === " ") {
          const card = event.target.closest("[data-artifact-title], [data-process-name]");
          if (card && card.tagName !== "BUTTON") { event.preventDefault(); activateCard(card); }
        }
      });
    });
    document.addEventListener("keydown", event => {
      if (event.key === "Escape" && editorState.open) {
        closeEditor();
        return;
      }
      if (event.key === "Escape" && state.activeDetail) closeDetail();
      if (event.key === "/" && !state.activeDetail && state.view === "library" && !["INPUT", "TEXTAREA"].includes(document.activeElement.tagName)) {
        event.preventDefault();
        document.getElementById("search").focus();
      }
      if (event.key === "k" && (event.metaKey || event.ctrlKey)) {
        event.preventDefault();
        openSearch();
      }
      if (event.key === "Tab" && (editorState.open || state.activeDetail)) {
        const panel = document.getElementById(editorState.open ? "edit-panel" : "detail-panel");
        // Site 02: native summary and select controls are in the Tab order, so the trap
        // must count them; otherwise Tab from Close wraps past "Full document".
        const focusable = [...panel.querySelectorAll('button, textarea, input, select, summary, a[href], [tabindex]:not([tabindex="-1"])')]
          .filter(element => !element.disabled && !element.hidden && element.getClientRects().length > 0);
        if (!focusable.length) return;
        const first = focusable[0];
        const last = focusable[focusable.length - 1];
        if (document.activeElement.id === "edit-status") {
          // Status is programmatically focused, not an extra Tab stop. Follow
          // DOM order, wrapping within the editor while its buttons are disabled.
          const current = document.activeElement;
          const candidates = event.shiftKey ? [...focusable].reverse() : focusable;
          const direction = event.shiftKey ? Node.DOCUMENT_POSITION_PRECEDING : Node.DOCUMENT_POSITION_FOLLOWING;
          const next = candidates.find(element => current.compareDocumentPosition(element) & direction);
          event.preventDefault();
          (next || (event.shiftKey ? last : first)).focus();
          return;
        }
        if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
        if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
      }
    });
    window.addEventListener("beforeunload", event => {
      if (!editorHasUnsavedChanges()) return;
      event.preventDefault();
      event.returnValue = "";
    });
    window.addEventListener("popstate", loadHash);
    const appNav = document.getElementById("app-nav");
    function openSearch() {
      appNav.checkVisibility() || appNav.showPopover();
      document.getElementById("app-search").focus();
    }
    document.querySelector(".topbar-search").onclick = openSearch;
    window.addEventListener("hashchange", () => appNav.matches(":popover-open") && appNav.hidePopover());
    window.addEventListener("hashchange", loadHash);
