    function renderProfile() {
      const profile = siteConfig.profile;
      const certifications = profile.certifications || [];
      const eyebrowEl = document.getElementById("hero-eyebrow");
      if (eyebrowEl) eyebrowEl.textContent = siteConfig.portfolio.eyebrow;
      document.getElementById("overview-title").textContent = siteConfig.portfolio.title;
      document.getElementById("hero-description").textContent = siteConfig.portfolio.description;
      document.getElementById("profile-line").innerHTML =
        '<span class="profile-name">' + escapeHtml(profile.name) + "</span>" +
        '<span class="profile-role">' + escapeHtml(profile.role) + "</span>" +
        '<span class="profile-credentials">' +
        certifications.map(item => '<span class="credential">' + escapeHtml(item.label) + "</span>").join("") +
        "</span>";
    }

    function renderCertifications() {
      const certifications = siteConfig.profile.certifications || [];
      const section = document.getElementById("overview-certifications");
      section.hidden = certifications.length === 0;
      document.getElementById("cert-list").innerHTML = certifications.map(item => {
        const year = escapeHtml(String(item.issued == null ? "" : item.issued).slice(0, 4));
        return '<li><a class="cert-link" href="' + escapeHtml(item.url) + '" target="_blank" rel="noreferrer noopener">' +
          "<h3>" + escapeHtml(item.name) + "</h3>" +
          '<p class="cert-meta">' + escapeHtml(item.issuer) + " · " + year + "</p>" +
          '<span class="cert-verify">Verify on Credly</span>' +
          '<span class="sr-only">(opens in a new tab)</span>' +
          "</a></li>";
      }).join("");
    }

    function renderMetrics() {
      const metrics = [
        [siteConfig.metrics.artefacts, "Documented artefacts", siteConfig.pages.library],
        [siteConfig.metrics.required, "Required artefacts", siteConfig.pages.library + "#requirement=required"],
        [siteConfig.metrics.processes, "Process flows", siteConfig.pages.processes],
        [siteConfig.metrics.frameworks, "Frameworks mapped", siteConfig.pages.library],
        [siteConfig.metrics.assuranceLabs, "Learning labs", siteConfig.pages.assurance]
      ];
      document.getElementById("metrics").innerHTML = metrics.map(([value, label, href]) =>
        '<a class="metric" href="' + escapeHtml(href) + '"><span class="metric-value">' + escapeHtml(value) +
        '</span><span class="metric-label">' + escapeHtml(label) + "</span></a>"
      ).join("");
    }

    function renderCapabilities() {
      document.getElementById("capability-grid").innerHTML = siteConfig.capabilities.map(item =>
        '<a class="capability-card tone-' + escapeHtml(item.tone || "cyan") + ' page-jump-target" id="tool-' + slugify(item.title) + '" href="' + escapeHtml(item.href) + '">' +
          '<div class="capability-label">' + escapeHtml(item.label) + "</div>" +
          "<h3>" + escapeHtml(item.title) + "</h3>" +
          "<p>" + escapeHtml(item.proof) + "</p>" +
          '<span class="capability-open">Open view <span aria-hidden="true">→</span></span>' +
        "</a>"
      ).join("");
    }
    function renderFeatured() {
      const featured = siteConfig.featured
        .map(config => byTitle.get(config.title))
        .filter(Boolean);
      document.getElementById("featured-grid").innerHTML = featured.map(item =>
        '<a class="featured-card page-jump-target ' + phaseClass(item.pdcaPhase) + '" id="featured-' + slugify(item.title) + '" href="' +
          escapeHtml(artefactHref(item.title)) +
          '" data-artifact-title="' + escapeHtml(item.title) + '">' +
          '<span class="featured-phase">' + escapeHtml(siteConfig.pdca[item.pdcaPhase].label) + "</span>" +
          '<span class="featured-content"><span class="featured-title">' + escapeHtml(item.title) + "</span>" +
          '<span class="featured-summary">' + escapeHtml(firstSentence(item.summary)) + "</span>" +
          '<span class="featured-meta">' +
          tag(typeLabels[item.type]) +
          tag(item.requirement === "required" ? "Required" : "Supporting", item.requirement === "required" ? "tag-required" : "") +
          item.standards.slice(0, 3).map(value => tag(value)).join("") +
          "</span></span></a>"
      ).join("");
    }

    renderProfile();
    renderMetrics();
    renderFeatured();
    renderCapabilities();
    renderCertifications();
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
