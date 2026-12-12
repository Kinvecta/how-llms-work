/* Kinvecta playground kit: shared chrome, controls, missions, math panel and drawing helpers.
   Kept in tools/playground-kit/ and copied into every playground by tools/sync_playground_kit.py.
   Everything runs in the browser; nothing is sent anywhere. */
'use strict';
const PG = (() => {
  const C = { navy: '#0A1A2F', gold: '#FFC400', flame: '#FF4D3D', steel: '#8FB4E8', mint: '#43E0A8', violet: '#B69CFF',
    mut: '#a9b8cf', txt: '#ffffff', grid: 'rgba(255,255,255,.07)', grid2: 'rgba(255,255,255,.16)', axis: 'rgba(255,255,255,.35)' };
  const RM = window.matchMedia ? matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  const LOGO = '__LOGO_SVG__';
  const nf = new Intl.NumberFormat('en-US');

  /* ---------- small helpers ---------- */
  function fmt(v, d = 4) {
    if (v === null || v === undefined) return '–';
    if (typeof v === 'string') return v;
    if (v === 0 || Object.is(v, -0)) return '0';
    if (!isFinite(v)) return v > 0 ? '∞' : v < 0 ? '−∞' : '?';
    const a = Math.abs(v);
    let s;
    if (a >= 1e7 || a < 1e-4) s = v.toExponential(2).replace('e+', 'e');
    else s = String(Number(v.toPrecision(d)));
    return s.replace(/^-/, '−');
  }
  const fint = n => nf.format(n);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  const ease = t => t * t * (3 - 2 * t);
  function el(tag, attrs, kids) {
    const e = document.createElement(tag);
    if (attrs) for (const k in attrs) {
      const v = attrs[k];
      if (v === undefined || v === null || v === false) continue;
      if (k === 'class') e.className = v; else if (k === 'html') e.innerHTML = v; else if (k === 'text') e.textContent = v;
      else if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v === true ? '' : v);
    }
    (kids || []).forEach(c => c != null && e.append(c));
    return e;
  }
  /* coloured value for the math panel: v(3.2,'gold') */
  const v = (x, c = 'gold', d) => `<span class="v ${c}">${typeof x === 'number' ? fmt(x, d) : x}</span>`;
  const store = {
    get(k, d) { try { const s = localStorage.getItem(k); return s ? JSON.parse(s) : d; } catch (e) { return d; } },
    set(k, val) { try { localStorage.setItem(k, JSON.stringify(val)); } catch (e) { /* storage off: fine */ } }
  };

  /* ---------- drawing ---------- */
  function view(box, x0, x1, y0, y1) {
    const V = { box, x0, x1, y0, y1 };
    V.X = x => box.x + (x - x0) / (x1 - x0) * box.w;
    V.Y = y => box.y + box.h - (y - y0) / (y1 - y0) * box.h;
    V.ix = px => x0 + (px - box.x) / box.w * (x1 - x0);
    V.iy = py => y0 + (box.y + box.h - py) / box.h * (y1 - y0);
    V.inside = (px, py) => px >= box.x && px <= box.x + box.w && py >= box.y && py <= box.y + box.h;
    return V;
  }
  function niceStep(span, target) {
    const raw = span / Math.max(1, target), p = Math.pow(10, Math.floor(Math.log10(raw))), m = raw / p;
    return (m < 1.5 ? 1 : m < 3.5 ? 2 : m < 7.5 ? 5 : 10) * p;
  }
  function grid(g, V, o = {}) {
    const b = V.box, fs = o.size || 12;
    const xs = o.xstep || niceStep(V.x1 - V.x0, b.w / 80), ys = o.ystep || niceStep(V.y1 - V.y0, b.h / 55);
    g.save(); g.lineWidth = 1;
    for (let x = Math.ceil(V.x0 / xs) * xs; x <= V.x1 + 1e-9; x += xs) {
      g.strokeStyle = Math.abs(x) < 1e-9 ? C.axis : C.grid; g.beginPath(); g.moveTo(Math.round(V.X(x)) + .5, b.y); g.lineTo(Math.round(V.X(x)) + .5, b.y + b.h); g.stroke();
      if (o.labels !== false) text(g, o.xfmt ? o.xfmt(x) : fmt(+x.toFixed(10)), V.X(x), b.y + b.h + fs + 4, { color: C.mut, size: fs, align: 'center' });
    }
    for (let y = Math.ceil(V.y0 / ys) * ys; y <= V.y1 + 1e-9; y += ys) {
      g.strokeStyle = Math.abs(y) < 1e-9 ? C.axis : C.grid; g.beginPath(); g.moveTo(b.x, Math.round(V.Y(y)) + .5); g.lineTo(b.x + b.w, Math.round(V.Y(y)) + .5); g.stroke();
      if (o.labels !== false) text(g, o.yfmt ? o.yfmt(y) : fmt(+y.toFixed(10)), b.x - 6, V.Y(y) + fs * .35, { color: C.mut, size: fs, align: 'right' });
    }
    if (o.xlabel) text(g, o.xlabel, b.x + b.w, b.y + b.h + fs * 2 + 10, { color: C.mut, size: fs, align: 'right' });
    if (o.ylabel) text(g, o.ylabel, b.x + 4, b.y + fs + 2, { color: C.mut, size: fs, align: 'left' });
    g.restore();
  }
  function path(g, pts, o = {}) {
    if (pts.length < 2) return;
    g.save(); g.lineJoin = 'round'; g.lineCap = 'round';
    if (o.fill) { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.fillStyle = o.fill; g.fill(); }
    if (o.glow) { g.shadowColor = o.color || C.steel; g.shadowBlur = o.glow; }
    g.strokeStyle = o.color || C.steel; g.lineWidth = o.width || 2.5; g.setLineDash(o.dash || []); g.globalAlpha = o.alpha == null ? 1 : o.alpha;
    g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.stroke();
    g.restore();
  }
  function curve(g, V, f, o = {}) {
    const b = V.box, n = o.n || Math.max(80, Math.round(b.w)), pts = [];
    for (let i = 0; i <= n; i++) { const x = lerp(o.from ?? V.x0, o.to ?? V.x1, i / n), y = f(x); if (isFinite(y)) pts.push([V.X(x), V.Y(clamp(y, V.y0 - (V.y1 - V.y0), V.y1 + (V.y1 - V.y0)))]); }
    if (o.area) { const base = V.Y(o.areaBase ?? V.y0); const a = [[pts[0][0], base], ...pts, [pts[pts.length - 1][0], base]]; const gr = g.createLinearGradient(0, V.box.y, 0, V.box.y + V.box.h); gr.addColorStop(0, o.area); gr.addColorStop(1, 'rgba(0,0,0,0)'); path(g, a, { fill: gr, width: 0, color: 'rgba(0,0,0,0)' }); }
    path(g, pts, o);
  }
  function dot(g, x, y, r, color, o = {}) {
    g.save();
    if (o.glow !== false) { g.shadowColor = color; g.shadowBlur = o.glow || r * 1.6; }
    g.fillStyle = color; g.beginPath();
    if (o.square) g.rect(x - r * .88, y - r * .88, r * 1.76, r * 1.76); else g.arc(x, y, r, 0, Math.PI * 2);
    g.fill(); g.shadowBlur = 0;
    if (o.ring !== false) { g.strokeStyle = o.ring || 'rgba(10,26,47,.95)'; g.lineWidth = 2; g.stroke(); }
    if (o.hi !== false && !o.square) { g.fillStyle = 'rgba(255,255,255,.45)'; g.beginPath(); g.arc(x - r * .3, y - r * .35, r * .32, 0, Math.PI * 2); g.fill(); }
    g.restore();
  }
  function text(g, s, x, y, o = {}) {
    g.save(); g.font = `${o.weight || 500} ${o.size || 13}px ${o.mono ? 'ui-monospace,SFMono-Regular,Menlo,Consolas,monospace' : 'Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif'}`;
    g.textAlign = o.align || 'left'; g.textBaseline = o.base || 'alphabetic';
    if (o.bg) {
      const m = g.measureText(s), w = m.width, h = (o.size || 13) * 1.25, px = 6;
      const lx = o.align === 'center' ? x - w / 2 : o.align === 'right' ? x - w : x;
      g.fillStyle = o.bg; roundRect(g, lx - px, y - h * .8, w + px * 2, h + 4, 7); g.fill();
    }
    g.fillStyle = o.color || C.txt; g.fillText(s, x, y); g.restore();
  }
  function roundRect(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }
  function arrow(g, x1, y1, x2, y2, o = {}) {
    const c = o.color || C.gold, w = o.width || 3, hd = o.head || Math.max(9, w * 3.4), a = Math.atan2(y2 - y1, x2 - x1), L = Math.hypot(x2 - x1, y2 - y1);
    if (L < 1) return;
    g.save(); g.strokeStyle = c; g.fillStyle = c; g.lineWidth = w; g.lineCap = 'round';
    if (o.glow) { g.shadowColor = c; g.shadowBlur = o.glow; }
    g.setLineDash(o.dash || []);
    const hx = x2 - Math.cos(a) * hd * .8, hy = y2 - Math.sin(a) * hd * .8;
    g.beginPath(); g.moveTo(x1, y1); g.lineTo(hx, hy); g.stroke(); g.setLineDash([]);
    g.beginPath(); g.moveTo(x2, y2); g.lineTo(x2 - Math.cos(a - .42) * hd, y2 - Math.sin(a - .42) * hd); g.lineTo(x2 - Math.cos(a + .42) * hd, y2 - Math.sin(a + .42) * hd); g.closePath(); g.fill();
    g.restore();
  }
  /* height colour ramp: deep navy -> steel -> mint -> gold -> flame */
  const RAMP = [[0, [16, 40, 78]], [.28, [52, 104, 170]], [.5, [80, 180, 190]], [.72, [255, 196, 0]], [1, [255, 77, 61]]];
  function ramp(t, a = 1) {
    t = clamp(t, 0, 1); let i = 0; while (i < RAMP.length - 2 && t > RAMP[i + 1][0]) i++;
    const [t0, c0] = RAMP[i], [t1, c1] = RAMP[i + 1], u = (t - t0) / (t1 - t0);
    return `rgba(${Math.round(lerp(c0[0], c1[0], u))},${Math.round(lerp(c0[1], c1[1], u))},${Math.round(lerp(c0[2], c1[2], u))},${a})`;
  }
  /* filled contour-style heat map of f over a view (coarse cells, smooth enough) */
  function heat(g, V, f, o = {}) {
    const b = V.box, cell = o.cell || 6, zmax = o.zmax || 1, zmin = o.zmin || 0, tf = o.t || (z => (z - zmin) / (zmax - zmin));
    for (let py = b.y; py < b.y + b.h; py += cell) for (let px = b.x; px < b.x + b.w; px += cell) {
      const z = f(V.ix(px + cell / 2), V.iy(py + cell / 2)); g.fillStyle = ramp(Math.sqrt(clamp(tf(z), 0, 1)), o.alpha || .55); g.fillRect(px, py, cell + .5, cell + .5);
    }
    if (o.levels) {
      g.save(); g.strokeStyle = 'rgba(255,255,255,.18)'; g.lineWidth = 1;
      o.levels.forEach(L => { marching(g, V, f, L, cell); });
      g.restore();
    }
  }
  function marching(g, V, f, L, cell) {
    const b = V.box; g.beginPath();
    for (let py = b.y; py < b.y + b.h; py += cell) for (let px = b.x; px < b.x + b.w; px += cell) {
      const x0 = V.ix(px), x1 = V.ix(px + cell), y0 = V.iy(py), y1 = V.iy(py + cell);
      const a = f(x0, y0) - L, bb = f(x1, y0) - L, c = f(x1, y1) - L, d = f(x0, y1) - L, pts = [];
      const e = (p, q, P, Q) => { if ((p < 0) !== (q < 0)) { const t = p / (p - q); pts.push([lerp(P[0], Q[0], t), lerp(P[1], Q[1], t)]); } };
      e(a, bb, [px, py], [px + cell, py]); e(bb, c, [px + cell, py], [px + cell, py + cell]); e(c, d, [px + cell, py + cell], [px, py + cell]); e(d, a, [px, py + cell], [px, py]);
      if (pts.length >= 2) { g.moveTo(pts[0][0], pts[0][1]); g.lineTo(pts[1][0], pts[1][1]); if (pts.length === 4) { g.moveTo(pts[2][0], pts[2][1]); g.lineTo(pts[3][0], pts[3][1]); } }
    }
    g.stroke();
  }

  /* ---------- 3D surface (orbit by dragging empty space) ---------- */
  function surface(o) {
    const S = { yaw: o.yaw ?? -0.75, pitch: o.pitch ?? 0.95, f: o.f, xr: o.x, yr: o.y, zr: o.z, n: o.n || 42, zscale: o.zscale || 1 };
    S.project = (x, y, z, w, h) => {
      const sx = (x - (S.xr[0] + S.xr[1]) / 2) / (S.xr[1] - S.xr[0]), sy = (y - (S.yr[0] + S.yr[1]) / 2) / (S.yr[1] - S.yr[0]);
      const sz = (clamp(z, S.zr[0], S.zr[1] * 1.6) - S.zr[0]) / (S.zr[1] - S.zr[0]) * 0.55 * S.zscale;
      const cy = Math.cos(S.yaw), syw = Math.sin(S.yaw), X = sx * cy - sy * syw, Y = sx * syw + sy * cy;
      const cp = Math.cos(S.pitch), sp = Math.sin(S.pitch), Yr = Y * cp - sz * sp, Zr = Y * sp + sz * cp;
      const s = Math.min(w, h * 1.45) * 0.78;
      return [w / 2 + X * s, h * 0.56 - Zr * s, Yr];
    };
    S.draw = (g, w, h, extra = {}) => {
      const n = S.n, P = [], quads = [];
      for (let j = 0; j <= n; j++) { P[j] = []; for (let i = 0; i <= n; i++) { const x = lerp(S.xr[0], S.xr[1], i / n), y = lerp(S.yr[0], S.yr[1], j / n), z = S.f(x, y); P[j][i] = { p: S.project(x, y, z, w, h), z }; } }
      for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
        const a = P[j][i], b = P[j][i + 1], c = P[j + 1][i + 1], d = P[j + 1][i];
        quads.push({ pts: [a.p, b.p, c.p, d.p], depth: (a.p[2] + b.p[2] + c.p[2] + d.p[2]) / 4, z: (a.z + b.z + c.z + d.z) / 4, sh: (b.z - a.z) - (d.z - a.z) });
      }
      quads.sort((q1, q2) => q2.depth - q1.depth);
      const zspan = S.zr[1] - S.zr[0];
      for (const q of quads) {
        const t = (q.z - S.zr[0]) / zspan, lit = clamp(.78 + q.sh / zspan * 3, .45, 1.15);
        g.beginPath(); q.pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath();
        g.fillStyle = ramp(Math.sqrt(clamp(t, 0, 1)) * lit, .92); g.fill();
        g.strokeStyle = 'rgba(255,255,255,.06)'; g.lineWidth = 1; g.stroke();
      }
      (extra.paths || []).forEach(pp => {
        const pts = pp.pts.map(([x, y]) => S.project(x, y, S.f(x, y) + zspan * .01, w, h));
        path(g, pts, { color: pp.color, width: pp.width || 2.5, glow: 8 });
        if (pp.dots !== false) pts.forEach(p => { g.fillStyle = pp.color; g.beginPath(); g.arc(p[0], p[1], 2.4, 0, 7); g.fill(); });
      });
      (extra.balls || []).forEach(bl => { const p = S.project(bl.x, bl.y, S.f(bl.x, bl.y) + zspan * .02, w, h); dot(g, p[0], p[1], bl.r || 9, bl.color, { square: bl.square }); });
    };
    S.orbit = (dx, dy) => { S.yaw += dx * 0.008; S.pitch = clamp(S.pitch + dy * 0.006, 0.25, 1.45); };
    return S;
  }

  /* ---------- confetti ---------- */
  function confetti() {
    if (RM.matches) return;
    const c = el('canvas', { class: 'pg-confetti', 'aria-hidden': 'true' }); document.body.append(c);
    const d = devicePixelRatio || 1; c.width = innerWidth * d; c.height = innerHeight * d; const g = c.getContext('2d'); g.scale(d, d);
    const cols = [C.gold, C.flame, C.mint, C.steel, '#fff'], ps = [];
    for (let i = 0; i < 90; i++) ps.push({ x: innerWidth * (.3 + Math.random() * .4), y: innerHeight * .35, vx: (Math.random() - .5) * 9, vy: -Math.random() * 9 - 3, r: Math.random() * 6 + 3, c: cols[i % 5], a: Math.random() * 6 });
    let t0 = performance.now();
    (function f(t) { const dt = (t - t0) / 16; t0 = t; g.clearRect(0, 0, innerWidth, innerHeight); let alive = 0;
      ps.forEach(p => { p.vy += .32 * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.a += .2 * dt; if (p.y < innerHeight + 20) alive++; g.save(); g.translate(p.x, p.y); g.rotate(p.a); g.fillStyle = p.c; g.fillRect(-p.r / 2, -p.r / 4, p.r, p.r / 2); g.restore(); });
      if (alive) requestAnimationFrame(f); else c.remove(); })(t0);
  }

  /* Read a typed answer: '1,009', '−0.5', '1/3', '2 / 15' and '35%' (read as 35) all work. */
  function num(v) {
    const t = String(v ?? '').replace(/[−–]/g, '-').replace(/[,\s]/g, '').replace(/%$/, '');
    const f = t.match(/^(-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?)\/(-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?)$/i);
    if (f) { const q = parseFloat(f[1]) / parseFloat(f[2]); return isFinite(q) ? q : NaN; }
    return /^-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?$/i.test(t) ? parseFloat(t) : NaN;
  }

  /* ---------- page chrome ---------- */
  let CFG = null, ROOT = null, scenes = [], active = null;
  function start(cfg) {
    CFG = cfg;
    document.body.innerHTML = '';
    const pageHref = cfg.page, logo = LOGO;
    ROOT = el('div', { class: 'pg' });
    const links = el('nav', { class: 'pg-links', 'aria-label': 'Episode links' }, [
      cfg.page && el('a', { class: 'pg-chip', href: cfg.page, html: '← Episode ' + cfg.episode + ' page' }),
      cfg.video && el('a', { class: 'pg-chip', href: cfg.video, target: '_blank', rel: 'noopener', html: '▶ Watch the episode' }),
      cfg.notebook && el('a', { class: 'pg-chip', href: cfg.notebook, target: '_blank', rel: 'noopener', html: '◧ Colab notebook' }),
      cfg.hub && el('a', { class: 'pg-chip', href: cfg.hub, html: 'All playgrounds' })
    ]);
    ROOT.append(el('header', { class: 'pg-top' }, [
      el('a', { class: 'pg-logo', href: cfg.home || 'https://github.com/Kinvecta/how-llms-work', html: logo, 'aria-label': 'How Large Language Models Work, by Kinvecta' }),
      el('span', { class: 'pg-crumb', html: `<b>Playground</b> Episode ${cfg.episode} · ${cfg.episodeTitle || ''}` }), links]));
    ROOT.append(el('div', { class: 'pg-hero' }, [el('h1', { html: cfg.title }), el('p', { html: cfg.lead || '' })]));
    const tabs = el('div', { class: 'pg-tabs', role: 'tablist', 'aria-label': 'Scenes' });
    if (cfg.scenes.length > 1) ROOT.append(tabs);
    const host = el('div'); ROOT.append(host);
    ROOT.append(el('footer', { class: 'pg-foot' }, [
      el('span', { html: 'Part of <em>How Large Language Models Work: From Math to Transformers</em> by <a href="https://kinvecta.ai">Kinvecta</a>. Everything runs in your browser; nothing is sent anywhere.' }),
      pageHref && el('a', { href: pageHref, text: 'Back to the episode page' })]));
    document.body.append(ROOT);
    scenes = cfg.scenes.map((sc, i) => {
      const t = el('button', { class: 'pg-tab', role: 'tab', type: 'button', id: 'tab-' + sc.id, 'aria-selected': 'false', text: sc.label, onclick: () => show(i, true) });
      tabs.append(t);
      return { cfg: sc, tab: t, node: null, api: null };
    });
    const want = (location.hash || '').slice(1), idx = Math.max(0, scenes.findIndex(s => s.cfg.id === want));
    show(idx, false);
    window.addEventListener('hashchange', () => { const i = scenes.findIndex(s => s.cfg.id === location.hash.slice(1)); if (i >= 0 && scenes[i] !== active) show(i, false); });
    function show(i, push) {
      scenes.forEach((s, j) => { s.tab.setAttribute('aria-selected', String(i === j)); if (s.node) s.node.hidden = i !== j; if (i !== j && s.api) s.api._pause(); });
      const s = scenes[i]; active = s;
      if (!s.node) { s.node = el('div', { role: 'tabpanel', 'aria-labelledby': 'tab-' + s.cfg.id }); host.append(s.node); s.api = sceneApi(s.node, s.cfg); s.cfg.build(s.api); s.api._ready(); }
      s.node.hidden = false; s.api._redraw();
      if (push && scenes.length > 1) history.replaceState(null, '', '#' + s.cfg.id);
    }
  }

  /* ---------- one scene ---------- */
  function sceneApi(node, sc) {
    const grid = el('div', { class: 'pg-grid' }), main = el('div'), side = el('div', { class: 'pg-side' });
    grid.append(main, side); node.append(grid);
    if (sc.intro) main.append(el('p', { class: 'pg-hero', style: 'margin:0 0 10px;color:#d5dfee', html: sc.intro }));
    const stageCard = el('section', { class: 'pg-card pg-stage', 'aria-label': 'Figure' }); main.append(stageCard);
    const missionSlot = el('div'), ctlCard = el('section', { class: 'pg-card', 'aria-label': 'Controls' }, [el('h2', { text: 'Controls' })]);
    const mathCard = el('section', { class: 'pg-card', 'aria-label': 'The math, live' }, [el('h2', { text: 'The math, live' })]);
    const mathBox = el('div', { class: 'pg-math', 'aria-live': 'off' }); mathCard.append(mathBox);
    side.append(missionSlot, ctlCard, mathCard);
    let mathFn = null, hudFn = null, drawFns = [], descFn = null, raf = 0, dirty = false, changeFns = [], pauseFns = [], readyFns = [];
    const A = { node, state: {}, C, fmt, v, el };
    A.redraw = () => { if (dirty) return; dirty = true; raf = requestAnimationFrame(() => { dirty = false; drawAll(); }); };
    function drawAll() {
      drawFns.forEach(f => f());
      if (mathFn) { const lines = mathFn() || []; mathBox.innerHTML = lines.map(l => typeof l === 'string' ? `<div class="ln">${l}</div>` : `<div class="ln ${l.c || ''}">${l.t}</div>`).join(''); }
      if (hudFn && A._hud) A._hud.innerHTML = (hudFn() || []).map(h => typeof h === 'string' ? `<span>${h}</span>` : `<span class="${h.c || ''}">${h.t}</span>`).join('');
      changeFns.forEach(f => f());
    }
    A._redraw = () => drawAll();
    A._pause = () => pauseFns.forEach(f => f());
    A._ready = () => readyFns.forEach(f => f());
    A.onChange = f => changeFns.push(f);
    A.math = f => { mathFn = f; };
    A.hud = f => { hudFn = f; };
    A.describe = f => { descFn = f; };
    A.side = side; A.main = main;
    A.note = html => ctlCard.append(el('p', { class: 'pg-ctl', style: 'color:var(--mut);font-size:.85rem', html }));

    /* stage with a responsive, HiDPI canvas */
    A.stage = (o = {}) => {
      const wrap = el('div', { class: 'pg-canvas-wrap' }), cv = el('canvas', { role: 'img', 'aria-label': o.label || 'Interactive figure' });
      const hud = el('div', { class: 'pg-hud', 'aria-hidden': 'true' }); A._hud = A._hud || hud;
      wrap.append(cv);
      if (o.hint) wrap.append(el('div', { class: 'pg-hint', text: o.hint }));
      stageCard.append(hud, wrap);
      if (o.legend) stageCard.append(el('div', { class: 'pg-legend', html: o.legend.map(l => `<span><i class="${l.square ? 'sq' : ''}" style="background:${l.color}"></i>${l.label}</span>`).join('') }));
      const St = { canvas: cv, wrap, w: 0, h: 0, g: cv.getContext('2d'), handles: [], onOrbit: null };
      const aspect = () => (innerWidth < 600 ? (o.aspectMobile || o.aspect || 1.25) : (o.aspect || 1.6));
      function size() {
        const r = wrap.getBoundingClientRect(), w = Math.max(50, r.width), h = Math.round(Math.min(w / aspect(), innerHeight * (innerWidth < 600 ? .62 : .78)));
        wrap.style.height = h + 'px'; const d = devicePixelRatio || 1;
        if (cv.width !== Math.round(w * d) || cv.height !== Math.round(h * d)) { cv.width = Math.round(w * d); cv.height = Math.round(h * d); }
        St.w = w; St.h = h; St.g.setTransform(d, 0, 0, d, 0, 0);
      }
      St.draw = fn => drawFns.push(() => { size(); St.g.clearRect(0, 0, St.w, St.h); fn(St.g, St.w, St.h); if (descFn) cv.setAttribute('aria-label', descFn()); });
      if (window.ResizeObserver) new ResizeObserver(() => A.redraw()).observe(wrap); else addEventListener('resize', A.redraw);
      /* dragging: St.drag({hit(x,y)->id|null, move(id,x,y), end(id)}) ; empty-space drags go to onOrbit(dx,dy) */
      let act = null, last = null;
      const pos = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
      St.drag = h => { St.handles.push(h); wrap.classList.add('drag'); };
      const hitAny = (x, y) => { for (const h of St.handles) { const id = h.hit(x, y); if (id !== null && id !== undefined && id !== false) return { h, id }; } return null; };
      cv.addEventListener('touchstart', e => { const t = e.touches[0], r = cv.getBoundingClientRect(); if (hitAny(t.clientX - r.left, t.clientY - r.top) || (St.onOrbit && e.touches.length === 1 && o.orbitTouch)) e.preventDefault(); }, { passive: false });
      cv.addEventListener('pointerdown', e => {
        const [x, y] = pos(e), hh = hitAny(x, y);
        if (hh) { act = hh; const hb = A._hud || hud; hb.style.minHeight = hb.offsetHeight + 'px'; cv.setPointerCapture(e.pointerId); wrap.classList.add('dragging'); hh.h.move(hh.id, x, y, true); A.redraw(); }
        else if (St.onOrbit && (e.pointerType === 'mouse' || o.orbitTouch)) { act = { orbit: true }; last = [x, y]; cv.setPointerCapture(e.pointerId); wrap.classList.add('dragging'); }
      });
      cv.addEventListener('pointermove', e => {
        const [x, y] = pos(e);
        if (!act) { cv.style.cursor = hitAny(x, y) ? 'pointer' : (St.onOrbit ? 'grab' : ''); return; }
        if (act.orbit) { St.onOrbit(x - last[0], y - last[1]); last = [x, y]; A.redraw(); return; }
        act.h.move(act.id, x, y, false); A.redraw();
      });
      const up = () => { if (act && !act.orbit && act.h.end) act.h.end(act.id); act = null; wrap.classList.remove('dragging'); A.redraw(); };
      cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
      return St;
    };

    /* controls */
    A.slider = o => {
      const id = 'c-' + Math.random().toString(36).slice(2, 8), out = el('output', { for: id });
      const inp = el('input', { type: 'range', id, min: o.min, max: o.max, step: o.step || 'any', value: o.value });
      const box = el('div', { class: 'pg-ctl ' + (o.color ? 'c-' + o.color : '') }, [el('label', { for: id }, [el('span', { html: o.label }), out]), inp]);
      if (o.help) box.append(el('small', { html: o.help }));
      (o.into || ctlCard).append(box);
      const col = { gold: C.gold, steel: C.steel, mint: C.mint, flame: C.flame, violet: C.violet }[o.color || 'gold'];
      inp.style.setProperty('--c', col);
      const S = { el: inp, box, value: +o.value, def: +o.value };
      const paint = () => { const f = (S.value - o.min) / (o.max - o.min) * 100; inp.style.setProperty('--fill', f + '%'); out.textContent = o.fmt ? o.fmt(S.value) : fmt(S.value); inp.setAttribute('aria-valuetext', out.textContent); };
      S.set = (val, quiet) => { S.value = clamp(+val, o.min, o.max); inp.value = S.value; paint(); if (!quiet && o.onInput) o.onInput(S.value); A.redraw(); };
      inp.addEventListener('input', () => { S.value = +inp.value; paint(); o.onInput && o.onInput(S.value); A.redraw(); });
      paint(); return S;
    };
    A.presets = (label, list, onPick, isOn) => {
      const box = el('div', { class: 'pg-presets', role: 'group', 'aria-label': label });
      if (label) ctlCard.append(el('div', { style: 'font-size:.85rem;color:var(--mut);margin:-4px 0 6px', text: label }));
      const bs = list.map(p => { const b = el('button', { class: 'pg-btn', type: 'button', 'aria-pressed': 'false', text: p.label, onclick: () => { onPick(p); A.redraw(); } }); box.append(b); return [b, p]; });
      ctlCard.append(box);
      if (isOn) A.onChange(() => bs.forEach(([b, p]) => b.setAttribute('aria-pressed', String(!!isOn(p)))));
      return box;
    };
    A.toggle = o => {
      const inp = el('input', { type: 'checkbox' }); inp.checked = !!o.value;
      const lab = el('label', { class: 'pg-toggle' }, [inp, el('span', { html: o.label })]); (o.into || ctlCard).append(lab);
      const T = { el: inp, get value() { return inp.checked; }, set: (b) => { inp.checked = b; o.onInput && o.onInput(b); A.redraw(); } };
      inp.addEventListener('change', () => { o.onInput && o.onInput(inp.checked); A.redraw(); });
      return T;
    };
    A.button = (label, fn, o = {}) => { const b = el('button', { class: 'pg-btn ' + (o.cls || ''), type: 'button', html: label, onclick: () => { fn(); A.redraw(); } }); (o.into || ctlCard).append(b); return b; };
    A.buttons = list => { const row = el('div', { class: 'pg-player', style: 'margin:0 0 12px' }); list.forEach(([l, f, c]) => row.append(el('button', { class: 'pg-btn sm ' + (c || ''), type: 'button', html: l, onclick: () => { f(); A.redraw(); } }))); ctlCard.append(row); return row; };

    /* step player under the figure */
    A.player = o => {
      const P = { k: 0, running: false, doneFns: [], acc: 0 };
      const bStep = el('button', { class: 'pg-btn', type: 'button', html: 'Step' }), bRun = el('button', { class: 'pg-btn pri', type: 'button', html: '▶ Run' });
      const bSkip = el('button', { class: 'pg-btn', type: 'button', html: 'Skip to end' }), bReset = el('button', { class: 'pg-btn ghost', type: 'button', html: '↺ Reset' });
      const lab = el('span', { class: 'pg-step' });
      stageCard.append(el('div', { class: 'pg-player' }, [bStep, bRun, bSkip, bReset, lab]));
      const N = () => Math.max(0, o.n());
      P.set = k => { const n = N(); P.k = clamp(Math.round(k), 0, n); lab.textContent = (o.label ? o.label(P.k, n) : `step ${fint(P.k)} / ${fint(n)}`); o.onStep && o.onStep(P.k); A.redraw(); if (P.k >= n && n > 0) { P.stop(); P.doneFns.forEach(f => f()); } };
      P.stop = () => { P.running = false; bRun.innerHTML = '▶ Run'; bRun.setAttribute('aria-pressed', 'false'); };
      let lastT = 0;
      function tick(t) {
        if (!P.running) return;
        const dt = Math.min(100, t - lastT); lastT = t; const n = N();
        const rate = o.rate ? o.rate(n) : clamp(n / 4, 2.5, 60);
        P.acc += dt / 1000 * (RM.matches ? Math.min(rate, 3) : rate);
        const s = Math.floor(P.acc); if (s > 0) { P.acc -= s; P.set(P.k + s); }
        if (P.running) requestAnimationFrame(tick);
      }
      P.run = () => { if (P.k >= N()) P.set(0); P.running = true; P.acc = 0.99; lastT = performance.now(); bRun.innerHTML = '❚❚ Pause'; bRun.setAttribute('aria-pressed', 'true'); requestAnimationFrame(tick); };
      P.reset = () => { P.stop(); P.set(0); };
      P.onDone = f => P.doneFns.push(f);
      bStep.onclick = () => { P.stop(); P.set(P.k + 1); };
      bRun.onclick = () => (P.running ? P.stop() : P.run());
      bSkip.onclick = () => { P.stop(); P.set(N()); };
      bReset.onclick = () => P.reset();
      pauseFns.push(P.stop); readyFns.push(() => P.set(0));
      document.addEventListener('visibilitychange', () => { if (document.hidden) P.stop(); });
      A.player_ = P; return P;
    };

    /* missions: predict (number or choice) or goal (reach a state) */
    A.missions = (list, o = {}) => {
      const key = 'pg:' + (CFG.id || location.pathname) + ':' + sc.id;
      const won = store.get(key, {});
      const card = el('section', { class: 'pg-card pg-mission', 'aria-label': 'Missions' }); missionSlot.append(card);
      let i = 0, phase = 'ask', guess = null, goalT = 0;
      const head = el('div', { class: 'pg-mhead' }, [el('h2', { text: 'Missions' })]), stars = el('span', { class: 'pg-stars' }); head.append(stars);
      const dots = el('div', { class: 'pg-dots', role: 'group', 'aria-label': 'Choose a mission' });
      const body = el('div', { 'aria-live': 'polite' }); card.append(head, dots, body);
      function paintDots() {
        dots.innerHTML = ''; list.forEach((m, j) => dots.append(el('button', { type: 'button', class: (j === i ? 'on ' : '') + (won[j] ? 'won' : ''), 'aria-label': `Mission ${j + 1}${won[j] ? ', done' : ''}`, text: won[j] ? '★' : String(j + 1), onclick: () => go(j) })));
        const n = Object.keys(won).filter(k => won[k]).length; stars.textContent = `★ ${n} / ${list.length}`;
      }
      function win() { if (!won[i]) { won[i] = true; store.set(key, won); confetti(); } paintDots(); }
      function go(j) {
        i = clamp(j, 0, list.length); phase = 'ask'; guess = null; goalT = 0;
        if (i >= list.length) { body.innerHTML = ''; body.append(el('p', { class: 'pg-mtitle', text: 'Free play' }), el('p', { class: 'pg-mtext', html: o.freeText || 'All missions tried. Change anything you like and watch what happens.' }), el('div', { class: 'pg-mnav' }, [el('button', { class: 'pg-btn sm', type: 'button', text: '↺ Start missions again', onclick: () => go(0) })])); paintDots(); return; }
        const m = list[i]; if (m.setup) m.setup(A); render(); paintDots(); A.redraw();
      }
      function render(fb) {
        const m = list[i]; body.innerHTML = '';
        body.append(el('p', { class: 'pg-mtitle', html: `${i + 1}. ${m.title}` }), el('p', { class: 'pg-mtext', html: m.text }));
        if (m.goal) {
          const bar = el('div', { class: 'pg-goal' }, [el('div', { class: 'bar' }, [el('i')]), el('span', { class: 'gv' })]); body.append(bar);
          A._goalBar = bar;
        } else if (m.choices) {
          const box = el('div', { class: 'pg-choices' });
          m.choices.forEach((c, j) => { const b = el('button', { type: 'button', 'aria-pressed': String(guess === j), html: c, onclick: () => { if (phase !== 'ask') return; guess = j; render(); } }); if (phase === 'done') { if (j === m.answer) b.classList.add('right'); else if (j === guess) b.classList.add('wrong'); } box.append(b); });
          body.append(box);
        } else if (m.number) {
          const inp = el('input', { type: 'text', inputmode: 'decimal', 'aria-label': 'Your guess', placeholder: m.number.placeholder || 'your guess', value: guess ?? '' });
          inp.addEventListener('input', () => { guess = inp.value; }); if (phase !== 'ask') inp.disabled = true;
          inp.addEventListener('keydown', e => { if (e.key === 'Enter') lock(); });
          body.append(el('div', { class: 'pg-answer' }, [inp, m.number.unit ? el('span', { style: 'color:var(--mut)', text: m.number.unit }) : null]));
        }
        const nav = el('div', { class: 'pg-mnav' });
        if (!m.goal && phase === 'ask') nav.append(el('button', { class: 'pg-btn pri', type: 'button', text: m.run ? 'Lock in & run' : 'Lock in my answer', onclick: lock }));
        if (phase === 'running') nav.append(el('span', { style: 'color:var(--mut);align-self:center', text: 'Watch the figure…' }));
        if (phase === 'done' || (m.goal && won[i])) nav.append(el('button', { class: 'pg-btn pri', type: 'button', text: i + 1 < list.length ? 'Next mission →' : 'Finish', onclick: () => go(i + 1) }));
        else nav.append(el('button', { class: 'pg-btn ghost sm', type: 'button', text: 'Skip', onclick: () => go(i + 1) }));
        if (m.hint && phase === 'ask') nav.append(el('details', { style: 'width:100%;margin-top:4px;color:var(--mut);font-size:.9rem', html: `<summary style="cursor:pointer;min-height:32px">Hint</summary>${m.hint}` }));
        const f = el('div', { class: 'pg-feedback' + (fb ? ' show ' + fb.cls : '') }); if (fb) f.innerHTML = `<strong>${fb.title}</strong>${fb.msg || ''}${m.explain ? `<div class="pg-explain">${m.explain}</div>` : ''}`;
        body.append(f, nav);
      }
      function lock() {
        const m = list[i];
        if (m.choices && guess === null) { render({ cls: 'info', title: 'Pick one first.' }); return; }
        if (m.number && (guess === null || String(guess).trim() === '' || isNaN(parseFloat(String(guess).replace('−', '-'))))) { render({ cls: 'info', title: 'Type a number first.' }); return; }
        if (m.run && A.player_) { phase = 'running'; render(); const P = A.player_; const once = () => { P.doneFns = P.doneFns.filter(x => x !== once); reveal(); }; P.onDone(once); P.reset(); P.run(); }
        else reveal();
      }
      function reveal() {
        const m = list[i]; phase = 'done'; let ok, msg = '';
        if (m.choices) { ok = guess === m.answer; msg = m.choiceMsg ? m.choiceMsg(guess) : ''; }
        else { const g = parseFloat(String(guess).replace('−', '-')), a = typeof m.number.answer === 'function' ? m.number.answer(A) : m.number.answer, tol = m.number.tol ?? Math.max(Math.abs(a) * 0.05, 1e-9); ok = Math.abs(g - a) <= tol; msg = `You said ${fmt(g)}. The answer is ${fmt(a, 6)}${m.number.unit ? ' ' + m.number.unit : ''}.`; }
        if (ok) win();
        render(ok ? { cls: 'ok', title: m.okTitle || 'Spot on! ★', msg } : { cls: 'no', title: m.noTitle || 'Not quite.', msg });
      }
      A.onChange(() => {
        const m = list[i]; if (!m || !m.goal) return;
        const r = m.goal(A); const p = typeof r === 'object' ? r : { done: !!r, progress: r ? 1 : 0 };
        if (A._goalBar) { A._goalBar.querySelector('i').style.width = Math.round(clamp(p.progress ?? (p.done ? 1 : 0), 0, 1) * 100) + '%'; A._goalBar.querySelector('.gv').textContent = p.label || ''; }
        if (p.done && phase !== 'done') { phase = 'done'; win(); render({ cls: 'ok', title: m.okTitle || 'You did it! ★', msg: p.msg || '' }); A._goalBar = null; }
      });
      readyFns.push(() => go(0));
      A.reveal = reveal;
      return { go };
    };
    return A;
  }

  return { start, num, C, fmt, fint, clamp, lerp, ease, el, v, view, grid, path, curve, dot, text, arrow, ramp, heat, surface, confetti, roundRect, store, RM };
})();
