    const learningInputCache = new Map();
    function learningBadge(axis, value) {
      return '<span class="learning-badge ' + axis + '-' + escapeHtml(value) + '">' +
        escapeHtml(humanize(value)) + '</span>';
    }
    function renderLearningInputs(lab) {
      const assets = lab.inputAssets || [];
      if (!assets.length) {
        return '<div class="learning-input-empty"><p>No sample file is published for this week.</p></div>';
      }
      const previewId = "learning-input-preview-" + lab.id;
      return '<section class="learning-inputs" aria-label="Sample files">' +
        '<div class="learning-input-workspace"><div class="learning-input-tabs" role="tablist" aria-label="Input files">' +
        assets.map((asset, index) =>
          '<button class="learning-input-tab" type="button" role="tab" id="' + previewId + '-tab-' + index +
          '" aria-selected="false" tabindex="' + (index === 0 ? "0" : "-1") + '" aria-controls="' + previewId + '"' +
          ' data-learning-input="' + escapeHtml(asset.href) + '" data-input-name="' + escapeHtml(asset.name) + '">' +
          escapeHtml(asset.name) + '<small>' + escapeHtml(asset.format) + ' · ' + asset.records +
          (asset.records === 1 ? ' entry' : ' entries') + ' · ' + escapeHtml(formatInputBytes(asset.bytes)) + '</small></button>'
        ).join("") + '</div>' +
        '<div class="learning-input-preview"><div class="learning-input-preview-head"><div class="learning-input-preview-file"><span class="learning-input-preview-name">Sample data only.</span>' +
        '<a class="learning-file-download learning-input-download" href="#" download hidden>Download</a></div></div>' +
        '<pre class="learning-input-code" id="' + previewId + '" role="tabpanel" tabindex="0" aria-live="polite">Open a file to read it.</pre></div></div></section>';
    }

    function renderLearningArtifactValue(lab, role, value) {
      const asset = lab.artifactAssets?.[role];
      if (!asset) return escapeHtml(value);
      const label = "Download " + asset.name;
      return '<span>' + escapeHtml(value) + '</span><a class="learning-file-download" href="' + escapeHtml(asset.href) +
        '" download="' + escapeHtml(asset.name) + '" aria-label="' + escapeHtml(label) + '">Download</a>';
    }

    function renderLearningLab(lab) {
      const facts = [
        ["Problem", lab.problem, "", true],
        ["Code", lab.implementation, "implementation", false],
        ["Output", lab.evidence, "evidence", false],
        ["Result", lab.result, "", false],
        ["Limit", lab.limitation, "", false],
        ["Next practice", lab.nextPractice, "", true]
      ];
      return '<details id="lab-' + escapeHtml(lab.id) + '" class="learning-lab' + (lab.featured ? ' featured' : '') + '">' +
        '<summary><span class="learning-week">' + escapeHtml(lab.week) + '</span>' +
        '<span class="learning-lab-title"><strong>' + escapeHtml(lab.title) + '</strong><small>' +
        escapeHtml(lab.mechanism) + '</small></span>' +
        '<span class="learning-lab-badges" aria-label="Implementation status">' + learningBadge('artifact', lab.artifactStatus) + '</span><span class="learning-open" aria-hidden="true">+</span></summary>' +
        '<div class="learning-lab-detail">' + facts.map(([label, value, role, wide]) =>
          '<div class="learning-fact' + (wide ? " learning-fact-wide" : "") + '"><span>' + escapeHtml(label) + '</span><p' + (role ? ' class="learning-artifact-value"' : '') + '>' +
          (role ? renderLearningArtifactValue(lab, role, value) : escapeHtml(value)) + '</p></div>'
        ).join("") + '<div class="learning-fact learning-fact-wide"><span>Personal learning progress</span><p>' + learningBadge('learning', lab.learningStatus) + '</p></div>' + (lab.id === 'policy-02' ? '<div class="learning-fact learning-fact-wide"><a class="eng-link" href="control-room.html">Try this policy in the Policy Simulator →</a></div>' : '') + renderLearningInputs(lab) + '</div></details>';
    }

    function renderAssurance() {
      const assurance = siteConfig.assurance;
      const labs = assurance.tracks.flatMap(track => track.labs);
      const learningCounts = Object.fromEntries(Object.keys(assurance.statusModels.learning).map(state =>
        [state, labs.filter(lab => lab.learningStatus === state).length]
      ));
      const artifactCounts = Object.fromEntries(Object.keys(assurance.statusModels.artifact).map(state =>
        [state, labs.filter(lab => lab.artifactStatus === state).length]
      ));

      document.getElementById("learning-disclosure").innerHTML =
        '<span>Note</span><p>' + escapeHtml(assurance.disclosure) + '</p>';

      const tracks = [...assurance.tracks].sort((a, b) => (b.id === "policy-as-code") - (a.id === "policy-as-code"));
      renderSectionIndex("learning-metrics", tracks.filter(track => track.labs.length).map(track =>
        '<a href="#track-' + escapeHtml(track.id) + '">' + escapeHtml(track.title) + '<span>' + track.labs.length + (track.labs.length === 1 ? ' lab' : ' labs') + '</span></a>'));

      document.getElementById("learning-tracks").innerHTML = tracks.map(track => {
        const featuredCount = track.labs.filter(lab => lab.featured).length;
        return '<section class="learning-track" data-track="' + escapeHtml(track.id) + '" aria-labelledby="track-' + escapeHtml(track.id) + '">' +
          '<header><div><h2 id="track-' + escapeHtml(track.id) + '">' +
          escapeHtml(track.title) + '</h2><p>' + escapeHtml(track.summary) + '</p></div>' +
          '<span>' + track.labs.length + ' ' + (track.labs.length === 1 ? 'lab' : 'labs') +
          (featuredCount ? ' / ' + featuredCount + ' showcased' : '') + '</span></header>' +
          '<div class="learning-labs">' + track.labs.map(renderLearningLab).join("") + '</div></section>';
      }).join("");
    }
    async function loadLearningInput(button) {
      const section = button.closest(".learning-inputs");
      if (!section) return;
      const preview = section.querySelector(".learning-input-preview");
      const code = section.querySelector(".learning-input-code");
      const name = section.querySelector(".learning-input-preview-name");
      const download = section.querySelector(".learning-input-download");
      const href = button.dataset.learningInput;
      const requestId = String((Number(preview.dataset.requestId) || 0) + 1);
      preview.dataset.requestId = requestId;
      // Roving tabindex: a tablist is one stop in the tab order, and the arrow
      // keys move between the tabs inside it.
      section.querySelectorAll(".learning-input-tab").forEach(tab => {
        const selected = tab === button;
        tab.setAttribute("aria-selected", selected ? "true" : "false");
        tab.tabIndex = selected ? 0 : -1;
      });
      if (button.id) code.setAttribute("aria-labelledby", button.id);
      preview.classList.add("is-switching");
      name.textContent = "Loading " + button.dataset.inputName + "...";
      try {
        let content = learningInputCache.get(href);
        if (content === undefined) {
          const response = await fetch(href, {cache: "default"});
          if (!response.ok) throw new Error("Sample input could not be loaded (HTTP " + response.status + ").");
          content = await response.text();
          learningInputCache.set(href, content);
        }
        if (preview.dataset.requestId !== requestId) return;
        code.textContent = content;
        name.textContent = button.dataset.inputName;
        download.href = href;
        download.download = button.dataset.inputName;
        download.setAttribute("aria-label", "Download " + button.dataset.inputName);
        download.hidden = false;
      } catch (error) {
        if (preview.dataset.requestId !== requestId) return;
        code.textContent = error.message;
        name.textContent = "Input unavailable";
        download.hidden = true;
      } finally {
        if (preview.dataset.requestId === requestId) {
          requestAnimationFrame(() => requestAnimationFrame(() => preview.classList.remove("is-switching")));
        }
      }
    }
    document.getElementById("learning-tracks").addEventListener("click", event => {
      const button = event.target.closest("[data-learning-input]");
      if (button) loadLearningInput(button);
    });
    document.getElementById("learning-tracks").addEventListener("keydown", event => {
      const tab = event.target.closest?.('.learning-input-tab[role="tab"]');
      if (!tab) return;
      const tabs = [...tab.closest(".learning-input-tabs").querySelectorAll('[role="tab"]')];
      const step = {ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1}[event.key];
      let next = null;
      if (step) next = tabs[(tabs.indexOf(tab) + step + tabs.length) % tabs.length];
      else if (event.key === "Home") next = tabs[0];
      else if (event.key === "End") next = tabs[tabs.length - 1];
      if (!next) return;
      event.preventDefault();
      next.focus();
      loadLearningInput(next);
    });
    document.getElementById("learning-tracks").addEventListener("toggle", event => {
      const lab = event.target.closest("details.learning-lab");
      if (!lab?.open || lab.querySelector('.learning-input-tab[aria-selected="true"]')) return;
      const firstInput = lab.querySelector(".learning-input-tab");
      if (firstInput) loadLearningInput(firstInput);
    }, true);

    renderAssurance();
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
