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

    (function initOscalViewer() {
      const kpisEl = document.getElementById("oscal-kpis");
      const findingsEl = document.getElementById("oscal-findings");
      const metaEl = document.getElementById("oscal-meta");
      const rawEl = document.getElementById("oscal-raw-code");
      const filterButtons = [...document.querySelectorAll("[data-oscal-filter]")];
      if (!kpisEl || !findingsEl || !metaEl || !rawEl) return;

      const sampleHref = "assets/learning-artifacts/applied-oscal/assessment-results-sample.json";
      let currentFilter = "all";
      let parsedFindings = [];

      function el(tag, className, text) {
        const node = document.createElement(tag);
        if (className) node.className = className;
        if (text !== undefined) node.textContent = text;
        return node;
      }

      function propValue(list, name) {
        const match = (list || []).find((p) => p && p.name === name);
        return match ? String(match.value) : "";
      }

      function renderKpis(doc, res, registerHash) {
        kpisEl.replaceChildren();
        const props = res.props || [];
        const total = propValue(props, "controls-total") || String((res.findings || []).length);
        const passed = propValue(props, "controls-pass") || "0";
        const failed = propValue(props, "controls-fail") || "0";
        const stale = propValue(props, "controls-stale") || "0";
        const notSat = String(Number(failed) + Number(stale));

        const cards = [
          { label: "Schema", value: "OSCAL " + (doc.metadata?.["oscal-version"] || "1.2.2"), sub: propValue(props, "framework") || "ISO/IEC 27001:2022" },
          { label: "Satisfied", value: passed + " / " + total, sub: "pass within freshness window", tone: "ok" },
          { label: "Not satisfied", value: notSat, sub: failed + " fail · " + stale + " stale", tone: Number(notSat) > 0 ? "bad" : "ok" },
          { label: "Register SHA-256", value: registerHash ? registerHash.slice(0, 12) : "—", sub: "back-matter bound" },
        ];
        cards.forEach((card) => {
          const box = el("div", "oscal-kpi");
          if (card.tone) box.dataset.tone = card.tone;
          box.append(
            el("span", "oscal-kpi-label", card.label),
            el("strong", "oscal-kpi-value", card.value),
            el("span", "oscal-kpi-sub", card.sub)
          );
          kpisEl.appendChild(box);
        });
      }

      function addField(dl, label, value, opts) {
        if (!value) return;
        const wrap = el("div", "oscal-field" + (opts && opts.wide ? " oscal-field-wide" : ""));
        wrap.append(
          el("dt", "", label),
          el("dd", opts && opts.mono ? "mono" : "", value)
        );
        dl.appendChild(wrap);
      }

      function renderFindings() {
        findingsEl.replaceChildren();
        const visible = parsedFindings.filter((item) => currentFilter === "all" || item.state === currentFilter);
        if (!visible.length) {
          findingsEl.appendChild(el("p", "oscal-meta", "No findings match this filter."));
          return;
        }
        visible.forEach((item) => {
          const details = el("details", "oscal-finding");
          details.dataset.state = item.state;
          if (item.state === "not-satisfied") details.open = true;

          const summary = el("summary");
          const stateBadge = el("span", "oscal-state", item.state);
          stateBadge.dataset.state = item.state;
          summary.append(
            el("span", "oscal-cid", item.controlId),
            el("span", "oscal-name", item.controlName),
            el("span", "oscal-methods", item.methods),
            stateBadge
          );

          const dl = el("dl", "oscal-detail");
          addField(dl, "Observation", item.observationText, { wide: true });
          addField(dl, "Target", item.targetId + " (" + item.targetType + ")", { mono: true });
          addField(dl, "Status / reason", item.state + " / " + item.reason, { mono: true });
          addField(dl, "Collected (UTC)", item.collected, { mono: true });
          addField(dl, "Freshness expires (UTC)", item.expires || "n/a", { mono: true });
          addField(dl, "Applies template", item.template);
          addField(dl, "Assessment platform", item.platformTitle);
          if (item.remarks) addField(dl, "Remarks", item.remarks, { wide: true });

          details.append(summary, dl);
          findingsEl.appendChild(details);
        });
      }

      filterButtons.forEach((btn) => {
        btn.addEventListener("click", () => {
          currentFilter = btn.dataset.oscalFilter || "all";
          filterButtons.forEach((b) => b.setAttribute("aria-pressed", b === btn ? "true" : "false"));
          renderFindings();
        });
      });

      fetch(sampleHref, { cache: "default" })
        .then((response) => {
          if (!response.ok) throw new Error("HTTP " + response.status);
          return response.json();
        })
        .then((payload) => {
          const ar = payload["assessment-results"];
          const res = ar?.results?.[0];
          if (!ar || !res) throw new Error("Unexpected OSCAL structure");

          const obsByUuid = new Map((res.observations || []).map((o) => [o.uuid, o]));
          const platforms = res["local-definitions"]?.["assessment-assets"]?.["assessment-platforms"] || [];
          const platformTitle = platforms[0]?.title || "evidence/collect.py";
          const resources = ar["back-matter"]?.resources || [];
          const regRes = resources.find((r) => (r.rlinks || []).some((l) => l.href === "evidence-register.json"));
          const registerHash = regRes?.rlinks?.[0]?.hashes?.[0]?.value || "";

          parsedFindings = (res.findings || []).map((f) => {
            const cid = propValue(f.props, "control-id") || f.target?.["target-id"] || "";
            const obsUuid = f["related-observations"]?.[0]?.["observation-uuid"];
            const obs = obsByUuid.get(obsUuid) || {};
            const target = f.target || {};
            const st = target.status || {};
            const titleText = String(target.title || f.title || "");
            const controlName = titleText.startsWith(cid + " ") ? titleText.slice(cid.length + 1) : titleText;
            return {
              controlId: cid,
              controlName: controlName || cid,
              state: st.state || "not-satisfied",
              reason: st.reason || "other",
              remarks: st.remarks || "",
              targetId: target["target-id"] || "",
              targetType: target.type || "objective-id",
              methods: (obs.methods || []).join(" · "),
              collected: obs.collected || res.start || "",
              expires: obs.expires || "",
              observationText: obs.description || f.description || "",
              template: propValue(f.props, "applies-template"),
              platformTitle: platformTitle,
            };
          });

          const total = parsedFindings.length;
          const sat = parsedFindings.filter((f) => f.state === "satisfied").length;
          const notSat = total - sat;
          filterButtons.forEach((btn) => {
            const mode = btn.dataset.oscalFilter;
            if (mode === "all") btn.textContent = "All (" + total + ")";
            else if (mode === "satisfied") btn.textContent = "Satisfied (" + sat + ")";
            else if (mode === "not-satisfied") btn.textContent = "Not satisfied (" + notSat + ")";
          });

          renderKpis(ar, res, registerHash);
          renderFindings();
          metaEl.textContent = "Sample run " + (res.start || "") + " · UUID " + String(ar.uuid || "").slice(0, 8);
          rawEl.textContent = JSON.stringify(payload, null, 2);
        })
        .catch((err) => {
          metaEl.textContent = "OSCAL sample unavailable (" + err.message + ").";
          rawEl.textContent = "Could not load " + sampleHref + ".";
        });
    })();
