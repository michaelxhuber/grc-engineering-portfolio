(function () {
  "use strict";

  const NODES = [
    { id: "isms", label: "ISMS", x: 0.43, y: 0.47, tier: 0 },
    { id: "governance", label: "Governance", x: 0.25, y: 0.23, tier: 1 },
    { id: "risk", label: "Risk", x: 0.52, y: 0.20, tier: 1 },
    { id: "controls", label: "Controls", x: 0.35, y: 0.60, tier: 1 },
    { id: "evidence", label: "Evidence", x: 0.47, y: 0.62, tier: 1 },
    { id: "policy", label: "Policy", x: 0.15, y: 0.36, tier: 2 },
    { id: "scope", label: "Scope", x: 0.30, y: 0.10, tier: 2 },
    { id: "assessment", label: "Assessment", x: 0.65, y: 0.31, tier: 2 },
    { id: "workflows", label: "Workflows", x: 0.27, y: 0.56, tier: 2 },
    { id: "monitoring", label: "Monitoring", x: 0.62, y: 0.75, tier: 2 },
    { id: "audit", label: "Audit", x: 0.48, y: 0.87, tier: 2 },
    { id: "decisions", label: "Decisions", x: 0.72, y: 0.50, tier: 2 },
    { id: "bcms", label: "BCMS", x: 0.20, y: 0.50, tier: 2 },
    { id: "iso", label: "ISO 27001", x: 0.43, y: 0.08, tier: 2 },
    { id: "improve", label: "Improvement", x: 0.75, y: 0.78, tier: 2 }
  ];

  const EDGES = [
    ["isms", "governance"], ["isms", "risk"], ["isms", "controls"],
    ["isms", "evidence"], ["isms", "iso"], ["governance", "policy"],
    ["governance", "scope"], ["governance", "risk"], ["risk", "assessment"],
    ["risk", "controls"], ["controls", "workflows"], ["controls", "bcms"],
    ["controls", "evidence"], ["evidence", "monitoring"], ["evidence", "audit"],
    ["evidence", "decisions"], ["monitoring", "audit"], ["audit", "decisions"],
    ["decisions", "improve"], ["improve", "governance"], ["bcms", "workflows"]
  ];

  // Palette per site theme (html[data-theme]); Auto follows the OS preference.
  // A canvas cannot read var(), so these values repeat tokens.css: --d1 for the
  // accent, --ink-2 for steel and minor labels, --ink for major labels, --surface and --bg for bg.
  // The accent is a data colour, so it stays solid: gradients use steel or ink only.
  const THEMES = {
    dark: {
      accent: { r: 54, g: 193, b: 221 },
      ink: { r: 237, g: 239, b: 242 },
      steel: { r: 153, g: 158, b: 165 },
      bg: ["#16181b", "#0e0f12", "#0e0f12"],
      grid: "rgba(124,152,190,0.045)",
      core: "rgba(239,247,255,0.92)",
      labelMajor: "rgba(237,239,242,1)",
      labelMinor: "rgba(153,158,165,1)",
      blend: "lighter",
      fade: "14,15,18",
      scanMax: 0.28,
      scanWidth: 0.5,
      scanBoost: 1,
      packetAlpha: 0.72,
      radarSteel: 0.1,
      radarSweep: 0.08,
      edgeSteel: 0.42
    },
    light: {
      accent: { r: 2, g: 144, b: 168 },
      ink: { r: 22, g: 26, b: 31 },
      steel: { r: 97, g: 102, b: 110 },
      bg: ["#ffffff", "#f4f6f8", "#f4f6f8"],
      grid: "rgba(23,27,34,0.09)",
      core: "rgba(252,251,248,0.95)",
      labelMajor: "rgba(22,26,31,1)",
      labelMinor: "rgba(97,102,110,1)",
      blend: "source-over",
      fade: "244,246,248",
      scanMax: 0.5,
      scanWidth: 0.85,
      scanBoost: 1.85,
      packetAlpha: 0.95,
      radarSteel: 0.18,
      radarSweep: 0.14,
      edgeSteel: 0.55
    }
  };

  const lightPreference = window.matchMedia("(prefers-color-scheme: light)");

  // Label font per node tier. The family stacks repeat tokens.css, because a canvas cannot read var().
  const LABEL_FONTS = [
    "600 17px 'Geist', system-ui, sans-serif",
    "600 13px 'Geist', system-ui, sans-serif",
    "500 12px 'Geist Mono', ui-monospace, monospace"
  ];

  function activeTheme() {
    const chosen = document.documentElement.getAttribute("data-theme");
    return THEMES[chosen === "light" || (chosen === "auto" && lightPreference.matches) ? "light" : "dark"];
  }

  function mount(canvas) {
    if (!canvas) return null;

    const ctx = canvas.getContext("2d");
    const motionPreference = window.matchMedia("(prefers-reduced-motion: reduce)");
    const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)");
    let reduced = motionPreference.matches;
    let theme = activeTheme();
    const pointer = { x: -10000, y: -10000, active: false };
    let width = 0;
    let height = 0;
    let dpr = 1;
    let frame = 0;
    let time = 0;
    let lastTimestamp = null;
    let inView = true;
    let pageVisible = !document.hidden;

    const nodes = NODES.map((node, index) => ({
      ...node,
      phase: index * 0.71,
      px: 0,
      py: 0
    }));
    const byId = new Map(nodes.map(node => [node.id, node]));
    let scanLines = [];

    function rgba(color, alpha) {
      return "rgba(" + color.r + "," + color.g + "," + color.b + "," + alpha + ")";
    }

    function resize() {
      const rect = canvas.getBoundingClientRect();
      width = Math.max(1, rect.width);
      height = Math.max(1, rect.height);
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.round(width * dpr);
      canvas.height = Math.round(height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      seedScanLines();
    }

    function seedScanLines() {
      const count = width < 700 ? 16 : 32;
      scanLines = [];
      for (let i = 0; i < count; i++) {
        scanLines.push({
          x: ((i + 0.5) / count) * width + (i % 3 - 1) * 6,
          y0: (i * 47) % Math.max(1, height),
          baseLength: 16 + (i * 13) % 38,
          speed: 10 + (i * 7) % 16,
          baseOpacity: 0.035 + (i % 5) * 0.012
        });
      }
    }

    function nodePosition(node) {
      const drift = reduced ? 0 : 1;
      let x = node.x * width + Math.cos(time * 0.37 + node.phase) * 7 * drift;
      let y = node.y * height + Math.sin(time * 0.31 + node.phase) * 5 * drift;
      if (pointer.active) {
        const dx = x - pointer.x;
        const dy = y - pointer.y;
        const distance = Math.sqrt(dx * dx + dy * dy) || 1;
        if (distance < 130) {
          const force = (130 - distance) * 0.2;
          x += dx / distance * force;
          y += dy / distance * force;
        }
      }
      node.px = x;
      node.py = y;
    }

    function drawBackground() {
      const gradient = ctx.createRadialGradient(width * 0.43, height * 0.42, 0, width * 0.43, height * 0.45, width * 0.78);
      gradient.addColorStop(0, theme.bg[0]);
      gradient.addColorStop(0.5, theme.bg[1]);
      gradient.addColorStop(1, theme.bg[2]);
      ctx.fillStyle = gradient;
      ctx.fillRect(0, 0, width, height);

      ctx.strokeStyle = theme.grid;
      ctx.lineWidth = 1;
      for (let x = 20.5; x < width; x += 44) {
        ctx.beginPath();
        ctx.moveTo(x, 0);
        ctx.lineTo(x, height);
        ctx.stroke();
      }
      for (let y = 20.5; y < height; y += 44) {
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(width, y);
        ctx.stroke();
      }
    }

    function drawDefenseLines() {
      const core = byId.get("isms");
      const reach = Math.min(width, height) * 0.58;
      ctx.save();
      ctx.lineCap = "butt";
      ctx.lineJoin = "miter";
      ctx.lineWidth = theme.scanWidth;
      scanLines.forEach(line => {
        const travel = reduced ? 0 : line.speed * time;
        const wrap = height + line.baseLength * 3;
        const y = ((line.y0 - travel) % wrap + wrap) % wrap - line.baseLength;
        const proximity = Math.max(0, 1 - Math.hypot(line.x - core.px, y - core.py) / reach);
        const length = line.baseLength * (1 + proximity * 2.1);
        const alpha = Math.min(theme.scanMax, (line.baseOpacity + proximity * 0.16) * theme.scanBoost);
        const mid = rgba(theme.steel, alpha);
        const edge = rgba(theme.steel, 0);
        const gradient = ctx.createLinearGradient(line.x, y, line.x, y + length);
        gradient.addColorStop(0, edge);
        gradient.addColorStop(0.5, mid);
        gradient.addColorStop(1, edge);
        ctx.strokeStyle = gradient;
        ctx.beginPath();
        ctx.moveTo(line.x, y);
        ctx.lineTo(line.x, y + length);
        ctx.stroke();
      });
      ctx.restore();
    }

    function drawRadar() {
      const core = byId.get("isms");
      const maxRadius = Math.min(width * 0.35, height * 0.72);
      ctx.save();
      ctx.strokeStyle = rgba(theme.steel, theme.radarSteel);
      ctx.lineWidth = 1;
      [0.28, 0.52, 0.76, 1].forEach((part, index) => {
        ctx.globalAlpha = 0.75 - index * 0.12;
        ctx.beginPath();
        ctx.arc(core.px, core.py, maxRadius * part, -1.02, 1.02);
        ctx.stroke();
      });
      ctx.globalAlpha = 1;
      ctx.beginPath();
      ctx.moveTo(core.px - maxRadius, core.py);
      ctx.lineTo(core.px + maxRadius, core.py);
      ctx.stroke();

      const sweep = reduced ? -0.55 : -1.1 + (time * 0.08 % 1.25);
      const sweepGradient = ctx.createRadialGradient(core.px, core.py, 0, core.px, core.py, maxRadius);
      sweepGradient.addColorStop(0, rgba(theme.steel, 0));
      sweepGradient.addColorStop(0.72, rgba(theme.steel, theme.radarSweep * 0.22));
      sweepGradient.addColorStop(1, rgba(theme.steel, theme.radarSweep));
      ctx.fillStyle = sweepGradient;
      ctx.beginPath();
      ctx.moveTo(core.px, core.py);
      ctx.arc(core.px, core.py, maxRadius, sweep, sweep + 0.34);
      ctx.closePath();
      ctx.fill();
      ctx.restore();
    }

    function drawGraph() {
      nodes.forEach(nodePosition);

      ctx.save();
      ctx.globalCompositeOperation = theme.blend;
      ctx.lineCap = "butt";
      ctx.lineJoin = "miter";
      EDGES.forEach(([from, to]) => {
        const a = byId.get(from);
        const b = byId.get(to);
        const major = a.tier < 2 && b.tier < 2;
        ctx.strokeStyle = rgba(theme.steel, major ? theme.edgeSteel : theme.edgeSteel * 0.55);
        ctx.lineWidth = major ? 1.4 : 0.8;
        ctx.beginPath();
        ctx.moveTo(a.px, a.py);
        ctx.lineTo(b.px, b.py);
        ctx.stroke();
      });
      EDGES.forEach(([from, to], index) => {
        const a = byId.get(from);
        const b = byId.get(to);
        const major = a.tier < 2 && b.tier < 2;
        if (!major) return;
        const progress = reduced ? 0.42 : ((time * 0.11 + index * 0.17) % 1);
        const x = a.px + (b.px - a.px) * progress;
        const y = a.py + (b.py - a.py) * progress;
        const dx = b.px - a.px;
        const dy = b.py - a.py;
        const span = Math.hypot(dx, dy) || 1;
        const ux = dx / span;
        const uy = dy / span;
        const tick = major ? 11 : 7;
        const packet = ctx.createLinearGradient(
          x - ux * tick, y - uy * tick,
          x + ux * tick * 0.4, y + uy * tick * 0.4
        );
        packet.addColorStop(0, rgba(theme.ink, 0));
        packet.addColorStop(0.55, rgba(theme.ink, theme.packetAlpha));
        packet.addColorStop(1, rgba(theme.steel, 0));
        ctx.strokeStyle = packet;
        ctx.lineWidth = major ? 1.6 : 1;
        ctx.beginPath();
        ctx.moveTo(x - ux * tick, y - uy * tick);
        ctx.lineTo(x + ux * tick * 0.35, y + uy * tick * 0.35);
        ctx.stroke();
      });
      ctx.restore();

      nodes.forEach(node => {
        const radius = node.tier === 0 ? 11 : node.tier === 1 ? 7 : 3.5;
        const color = node.tier < 2 ? theme.accent : theme.steel;
        const halo = ctx.createRadialGradient(node.px, node.py, 0, node.px, node.py, radius * 4);
        halo.addColorStop(0, rgba(theme.steel, node.tier < 2 ? 0.3 : 0.16));
        halo.addColorStop(1, rgba(theme.steel, 0));
        ctx.fillStyle = halo;
        ctx.beginPath();
        ctx.arc(node.px, node.py, radius * 4, 0, Math.PI * 2);
        ctx.fill();

        if (node.tier < 2) {
          ctx.strokeStyle = rgba(color, 0.38);
          ctx.lineWidth = 1;
          ctx.beginPath();
          ctx.arc(node.px, node.py, radius + 4, 0, Math.PI * 2);
          ctx.stroke();
        }
        ctx.fillStyle = rgba(color, 0.92);
        ctx.beginPath();
        ctx.arc(node.px, node.py, radius, 0, Math.PI * 2);
        ctx.fill();
        if (node.tier === 0) {
          ctx.save();
          ctx.translate(node.px, node.py);
          ctx.rotate(Math.PI / 4);
          const mark = 4.2;
          ctx.beginPath();
          ctx.rect(-mark, -mark, mark * 2, mark * 2);
          ctx.strokeStyle = theme.core;
          ctx.lineWidth = 1;
          ctx.stroke();
          ctx.restore();
        } else {
          ctx.fillStyle = theme.core;
          ctx.beginPath();
          ctx.arc(node.px, node.py, Math.max(1.2, radius * 0.32), 0, Math.PI * 2);
          ctx.fill();
        }

        // Labels in the bottom band sit under the hero metrics. A label that
        // touches the hero text sits under it. Keep the node, drop the text.
        const underMetrics = node.py > height * 0.66;
        ctx.font = LABEL_FONTS[Math.min(node.tier, 2)];
        const labelLeft = node.px + radius + 8;
        const labelRight = labelLeft + ctx.measureText(node.label).width;
        const underCopy = node.px > width * 0.55 || copyBoxes.some(box =>
          labelRight > box.left && labelLeft < box.right && node.py + 10 > box.top && node.py - 10 < box.bottom);
        if ((width > 640 || node.tier < 2) && !underMetrics && !underCopy) {
          ctx.fillStyle = node.tier < 2 ? theme.labelMajor : theme.labelMinor;
          ctx.textBaseline = "middle";
          ctx.fillText(node.label, node.px + radius + 8, node.py);
        }
      });
    }

    function drawFades() {
      const rightFade = ctx.createLinearGradient(width * 0.52, 0, width, 0);
      rightFade.addColorStop(0, "rgba(" + theme.fade + ",0)");
      rightFade.addColorStop(0.45, "rgba(" + theme.fade + ",0.58)");
      rightFade.addColorStop(1, "rgba(" + theme.fade + ",0.97)");
      ctx.fillStyle = rightFade;
      ctx.fillRect(width * 0.52, 0, width * 0.48, height);

      const leftFade = ctx.createLinearGradient(0, 0, width * 0.18, 0);
      leftFade.addColorStop(0, "rgba(" + theme.fade + ",0.75)");
      leftFade.addColorStop(1, "rgba(" + theme.fade + ",0)");
      ctx.fillStyle = leftFade;
      ctx.fillRect(0, 0, width * 0.18, height);
    }

    // The hero text boxes, in canvas coordinates. Read on each frame, because a
    // late web font or a resize can move the text without a canvas resize.
    let copyBoxes = [];
    function measureCopy() {
      const origin = canvas.getBoundingClientRect();
      const hero = canvas.closest(".command-hero");
      const range = document.createRange();
      // One box per rendered text line: a block box would also cover empty space.
      copyBoxes = hero ? [...hero.querySelectorAll(".hero-copy > *, .hero-id")].flatMap(element => {
        range.selectNodeContents(element);
        return [...range.getClientRects()].map(box => ({
          left: box.left - origin.left - 8, right: box.right - origin.left + 8,
          top: box.top - origin.top - 4, bottom: box.bottom - origin.top + 4
        }));
      }) : [];
    }

    function draw() {
      if (!width || !height) resize();
      measureCopy();
      drawBackground();
      nodes.forEach(nodePosition);
      drawDefenseLines();
      drawRadar();
      drawGraph();
      drawFades();
    }

    function animate(timestamp) {
      if (reduced || !inView || !pageVisible) {
        frame = 0;
        lastTimestamp = null;
        draw();
        return;
      }
      if (lastTimestamp !== null) {
        time += Math.min((timestamp - lastTimestamp) / 1000, 0.05);
      }
      lastTimestamp = timestamp;
      draw();
      frame = requestAnimationFrame(animate);
    }

    function restart() {
      if (frame) cancelAnimationFrame(frame);
      frame = 0;
      lastTimestamp = null;
      if (reduced || !inView || !pageVisible) draw();
      else frame = requestAnimationFrame(animate);
    }

    function updatePointer(event) {
      const rect = canvas.getBoundingClientRect();
      pointer.x = event.clientX - rect.left;
      pointer.y = event.clientY - rect.top;
      pointer.active = true;
    }

    function clearPointer() {
      pointer.active = false;
    }
    if (finePointer.matches) {
      canvas.addEventListener("pointermove", updatePointer);
      canvas.addEventListener("pointerleave", clearPointer);
    }
    const observer = new ResizeObserver(() => {
      resize();
      if (reduced || !frame) draw();
    });
    observer.observe(canvas);
    function applyTheme() {
      theme = activeTheme();
      draw();
    }
    const themeObserver = new MutationObserver(applyTheme);
    lightPreference.addEventListener("change", applyTheme);
    themeObserver.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
    // A canvas does not repaint when a web font arrives.
    Promise.all(LABEL_FONTS.map(font => document.fonts.load(font))).then(draw, () => {});
    const intersectionObserver = new IntersectionObserver(entries => {
      inView = entries[0]?.isIntersecting ?? true;
      restart();
    });
    intersectionObserver.observe(canvas);
    function handleVisibility() {
      pageVisible = !document.hidden;
      restart();
    }
    function handleMotionPreference(event) {
      reduced = event.matches;
      restart();
    }
    document.addEventListener("visibilitychange", handleVisibility);
    motionPreference.addEventListener("change", handleMotionPreference);
    resize();
    restart();

    return {
      stats: { nodes: NODES.length, links: EDGES.length },
      destroy() {
        cancelAnimationFrame(frame);
        observer.disconnect();
        themeObserver.disconnect();
        lightPreference.removeEventListener("change", applyTheme);
        intersectionObserver.disconnect();
        document.removeEventListener("visibilitychange", handleVisibility);
        motionPreference.removeEventListener("change", handleMotionPreference);
        canvas.removeEventListener("pointermove", updatePointer);
        canvas.removeEventListener("pointerleave", clearPointer);
      }
    };
  }

  window.GRCCommandGraph = { mount };
})();
