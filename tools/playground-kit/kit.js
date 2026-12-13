/* Kinvecta playground kit v2: shared chrome, controls, missions, math panel and drawing helpers (copied into every playground by tools/sync_playground_kit.py).
   Store (localStorage "kinvecta.pg.v2", use PG.progress): {v:2, eps:{"<ep>":{stars:{scene:{missionIdx:1|0.5}}, counts:{scene:n}, allDone:ms,
     cards:{"scene:idx":{ep,scene,m,q,a,conf:"guess|think|sure|null",ok,revealed,hinted,n,t, box,due (review page owns these two: Leitner box, due ms)}}}},
   seen:{drag:1, how:1}, migrated:{"<old pg:epNN:scene key>":1}}.  Share links: #sceneId&key=value&...&m=<mission, 1-based>; "#sceneId" alone still works. */
'use strict';
const PG = (() => {
  const C = { navy: '#0A1A2F', gold: '#FFC400', flame: '#FF4D3D', steel: '#8FB4E8', mint: '#43E0A8', violet: '#B69CFF',
    mut: '#a9b8cf', txt: '#ffffff', grid: 'rgba(255,255,255,.07)', grid2: 'rgba(255,255,255,.16)', axis: 'rgba(255,255,255,.35)' };
  const RM = window.matchMedia ? matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  const LOGO = '__LOGO_SVG__';
  const nf = new Intl.NumberFormat('en-US');
  /* language switch, keyed on <html lang>: a page in another language carries window.PG_I18N = {es: {English: translation}}
     (tools/sync_playground_kit.py writes it from tools/i18n/<lang>.json). tr('Hint {n} of {m}', {n, m}) fills {placeholders};
     an English page, or a string with no entry, keeps the English text. */
  const LANG = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
  const I18N = (window.PG_I18N && window.PG_I18N[LANG]) || {};
  const tr = (s, o) => { let t = I18N[s] ?? s; if (o) for (const k in o) t = t.split('{' + k + '}').join(o[k]); return t; };
  const DPR = () => Math.min(2, window.devicePixelRatio || 1);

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
  /* PG.ease(t) is the smoothstep the pages already use; the others hang off it: PG.ease.cubicOut(t) ... */
  const ease = t => t * t * (3 - 2 * t);
  ease.smooth = ease;
  ease.cubicOut = t => 1 - Math.pow(1 - t, 3);
  ease.cubicInOut = t => (t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  ease.backOut = t => { const c = 1.70158; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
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
  const slug = s => String(s).replace(/<[^>]*>/g, '').replace(/[₀-₉]/g, c => c.charCodeAt(0) - 8320).toLowerCase().replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-+|-+$/g, '').slice(0, 24) || 'c';

  /* ---------- progress store (see the format at the top) ---------- */
  const NS = 'kinvecta.pg.v2';
  let mem = null;
  const progress = {
    key: NS,
    read() { const d = mem || store.get(NS, null); const r = d && d.v === 2 ? d : { v: 2, eps: {}, seen: {}, migrated: {} }; r.eps = r.eps || {}; r.seen = r.seen || {}; r.migrated = r.migrated || {}; return r; },
    write(fn) { const d = progress.read(); fn(d); mem = d; store.set(NS, d); return d; },
    ep(n, d) { const e = ((d || progress.read()).eps || {})[n] || {}; return { stars: e.stars || {}, counts: e.counts || {}, cards: e.cards || {}, allDone: e.allDone || 0 }; },
    stars(n) { const e = progress.ep(n); let full = 0, half = 0, total = 0; for (const s in e.counts) total += e.counts[s]; for (const s in e.stars) for (const k in e.stars[s]) { if (e.stars[s][k] >= 1) full++; else if (e.stars[s][k] > 0) half++; } return { full, half, total }; },
    cards(n) { const out = [], d = progress.read(); for (const e in d.eps) if (n == null || String(n) === e) for (const k in (d.eps[e].cards || {})) out.push(d.eps[e].cards[k]); return out; },
    saveCard(c) { return progress.write(d => { const e = epRec(d, c.ep), k = c.scene + ':' + c.m, old = e.cards[k]; const nc = e.cards[k] = Object.assign({ box: 0, due: c.t }, old && { box: old.box, due: old.due, rt: old.rt }, c, { n: ((old && old.n) || 0) + 1 }); if (!c.ok || c.revealed) { nc.box = 0; nc.due = c.t; delete nc.rt; } /* keep the review schedule on a clean re-answer; a miss sends the card back to box 0 */ }); },
    /* merge old per-page stars ("pg:ep06:gradient" = {0:true,...}) into the v2 store; the old keys are left in place */
    migrate(oneKey, ep, scene) {
      const found = [];
      if (oneKey) found.push([oneKey, ep, scene]);
      else try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i), m = /^pg:ep(\d+):(.+)$/.exec(k || ''); if (m) found.push([k, String(+m[1]), m[2]]); } } catch (e) { /* storage off */ }
      const todo = found.filter(f => !progress.read().migrated[f[0]]);
      if (!todo.length) return;
      progress.write(d => todo.forEach(([k, e, s]) => {
        const old = store.get(k, null); d.migrated[k] = 1; if (!old || typeof old !== 'object') return;
        const st = (epRec(d, e).stars[s] = epRec(d, e).stars[s] || {});
        for (const j in old) if (old[j] && !st[j]) st[j] = 1;
      }));
    }
  };
  function epRec(d, n) { const e = (d.eps[n] = d.eps[n] || {}); e.stars = e.stars || {}; e.counts = e.counts || {}; e.cards = e.cards || {}; return e; }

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
  /* PG.text(g, s, x, y, {size, color, weight, align, base, mono, bg, halo}); size is never below 11 CSS px.
     halo:true (or a colour) draws a navy outline first so the label reads over any background; it is on by default
     for labels without a bg box once PG.heat has drawn in the current frame. */
  let heatTouched = false;
  function text(g, s, x, y, o = {}) {
    const sz = Math.max(11, o.size || 13);
    g.save(); g.font = `${o.weight || 500} ${sz}px ${o.mono ? 'ui-monospace,SFMono-Regular,Menlo,Consolas,monospace' : 'Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif'}`;
    g.textAlign = o.align || 'left'; g.textBaseline = o.base || 'alphabetic';
    if (o.bg) {
      const m = g.measureText(s), w = m.width, h = sz * 1.25, px = 6;
      const lx = o.align === 'center' ? x - w / 2 : o.align === 'right' ? x - w : x;
      g.fillStyle = o.bg; roundRect(g, lx - px, y - h * .8, w + px * 2, h + 4, 7); g.fill();
    }
    const halo = o.halo ?? (!o.bg && heatTouched);
    if (halo) { g.lineJoin = 'round'; g.lineWidth = Math.max(3, sz * .3); g.strokeStyle = typeof halo === 'string' ? halo : 'rgba(10,26,47,.9)'; g.strokeText(s, x, y); }
    g.fillStyle = o.color || C.txt; g.fillText(s, x, y); g.restore();
  }
  function roundRect(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }
  /* PG.callout(g, x, y, label, {dx, dy, color, align}): dot on the target, 1 px elbow leader, haloed label kept inside the canvas */
  function callout(g, x, y, label, o = {}) {
    const col = o.color || C.gold, sc = g.getTransform().a || 1, W = g.canvas.width / sc, H = g.canvas.height / sc;
    let dx = o.dx ?? 30, dy = o.dy ?? -26; const sz = Math.max(11, o.size || 12);
    g.save(); g.font = `600 ${sz}px Inter,system-ui,sans-serif`; const tw = g.measureText(label).width; g.restore();
    let lx = x + dx, al = o.align || (dx >= 0 ? 'left' : 'right');
    const need = al === 'left' ? lx + 6 + tw : al === 'right' ? lx - 6 - tw : lx + tw / 2;
    if (!o.align && (need > W - 4 || (al === 'right' && lx - 6 - tw < 4))) { dx = -dx; lx = x + dx; al = dx >= 0 ? 'left' : 'right'; }
    { const left = al === 'left' ? lx + 7 : al === 'right' ? lx - 7 - tw : lx - tw / 2; if (left < 4) lx += 4 - left; else if (left + tw > W - 4) lx -= left + tw - (W - 4); } /* keep the label inside the canvas */
    const ly = clamp(y + dy, sz + 2, H - 6), ex = lx + (al === 'left' ? 4 : al === 'right' ? -4 : 0);
    g.save(); g.strokeStyle = col; g.lineWidth = 1; g.lineJoin = 'round'; g.beginPath(); g.moveTo(x, y); g.lineTo(x + dx * .55, ly); g.lineTo(lx, ly); g.stroke(); g.restore();
    dot(g, x, y, 3.5, col, { glow: 0, hi: false, ring: 'rgba(10,26,47,.9)' });
    text(g, label, ex + (al === 'left' ? 3 : al === 'right' ? -3 : 0), ly + sz * .36, { color: o.textColor || '#fff', size: sz, weight: 600, align: al, halo: true });
  }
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
  /* colour ramps. 'classic' = deep navy -> steel -> mint -> gold -> flame (PG.ramp, unchanged);
     'calm' = one family, navy -> violet -> steel -> pale mint (the default for PG.heat and PG.surface) */
  const RAMPS = {
    classic: [[0, [16, 40, 78]], [.28, [52, 104, 170]], [.5, [80, 180, 190]], [.72, [255, 196, 0]], [1, [255, 77, 61]]],
    calm: [[0, [12, 28, 52]], [.3, [58, 50, 124]], [.55, [132, 116, 214]], [.78, [143, 184, 232]], [1, [206, 246, 230]]]
  };
  function rampRGB(t, name) {
    const R = RAMPS[name || 'classic'] || RAMPS.classic; t = clamp(t, 0, 1); let i = 0; while (i < R.length - 2 && t > R[i + 1][0]) i++;
    const [t0, c0] = R[i], [t1, c1] = R[i + 1], u = (t - t0) / (t1 - t0);
    return [Math.round(lerp(c0[0], c1[0], u)), Math.round(lerp(c0[1], c1[1], u)), Math.round(lerp(c0[2], c1[2], u))];
  }
  function ramp(t, a = 1, name) { const c = rampRGB(t, name); return `rgba(${c[0]},${c[1]},${c[2]},${a})`; }
  /* marching squares on a node lattice: z[j*gw+i] at (i*cell, j*cell); returns segments [[x1,y1,x2,y2],...] for level L */
  function marching(z, gw, gh, cell, L) {
    const segs = [];
    for (let j = 0; j < gh - 1; j++) for (let i = 0; i < gw - 1; i++) {
      const a = z[j * gw + i] - L, b = z[j * gw + i + 1] - L, c = z[(j + 1) * gw + i + 1] - L, d = z[(j + 1) * gw + i] - L, x = i * cell, y = j * cell, pts = [];
      if (!(isFinite(a) && isFinite(b) && isFinite(c) && isFinite(d))) continue;
      const e = (p, q, P, Q) => { if ((p < 0) !== (q < 0)) { const t = p / (p - q); pts.push([lerp(P[0], Q[0], t), lerp(P[1], Q[1], t)]); } };
      e(a, b, [x, y], [x + cell, y]); e(b, c, [x + cell, y], [x + cell, y + cell]); e(c, d, [x + cell, y + cell], [x, y + cell]); e(d, a, [x, y + cell], [x, y]);
      if (pts.length >= 2) { segs.push([pts[0][0], pts[0][1], pts[1][0], pts[1][1]]); if (pts.length === 4) segs.push([pts[2][0], pts[2][1], pts[3][0], pts[3][1]]); }
    }
    return segs;
  }
  /* Heat map of f over a view: f is sampled on a coarse lattice (o.cell px, default 6) into ImageData and drawn upscaled with
     smoothing, so there are no blocky cells. Same signature as before: heat(g, V, f, {zmin, zmax, t, cell, alpha, levels}).
     New options: ramp ('calm' default | 'classic'), labels:true (label each contour with its level), key (cache key).
     The rendered image and the contours are cached and only recomputed when f (or key), the view or the options change. */
  const heatCache = new Map(), fids = new WeakMap(); let fidN = 0;
  const fid = f => { if (!f) return ''; if (!fids.has(f)) fids.set(f, ++fidN); return fids.get(f); };
  function heat(g, V, f, o = {}) {
    const b = V.box; if (!(b.w >= 2 && b.h >= 2)) return;
    const cell = Math.max(3, o.cell || 6), zmax = o.zmax || 1, zmin = o.zmin || 0, tf = o.t || (z => (z - zmin) / (zmax - zmin)), rn = o.ramp || 'calm', al = o.alpha ?? .74;
    const key = [o.key != null ? 'k' + o.key : 'f' + fid(f) + 't' + fid(o.t), b.w, b.h, V.x0, V.x1, V.y0, V.y1, zmin, zmax, cell, rn, al, (o.levels || []).join(), o.labels ? 1 : 0].join('|');
    let E = heatCache.get(key);
    if (!E) {
      const gw = Math.ceil(b.w / cell) + 1, gh = Math.ceil(b.h / cell) + 1, z = new Float32Array(gw * gh), cv = document.createElement('canvas'); cv.width = gw; cv.height = gh;
      const cg = cv.getContext('2d'), im = cg.createImageData(gw, gh), A8 = Math.round(clamp(al, 0, 1) * 255);
      for (let j = 0; j < gh; j++) for (let i = 0; i < gw; i++) {
        const zz = f(V.ix(b.x + i * cell), V.iy(b.y + j * cell)); z[j * gw + i] = zz; const k = (j * gw + i) * 4;
        if (!isFinite(zz)) continue;
        const c = rampRGB(Math.sqrt(clamp(tf(zz), 0, 1)), rn); im.data[k] = c[0]; im.data[k + 1] = c[1]; im.data[k + 2] = c[2]; im.data[k + 3] = A8;
      }
      cg.putImageData(im, 0, 0);
      E = { cv, gw, gh, cell, paths: [], labels: [] };
      (o.levels || []).forEach((L, li, all) => {
        const segs = marching(z, gw, gh, cell, L); if (!segs.length) return;
        const p = new Path2D(); segs.forEach(s => { p.moveTo(s[0], s[1]); p.lineTo(s[2], s[3]); }); E.paths.push(p);
        if (o.labels) {   /* label where the contour crosses the bottom-left to top-right diagonal, spread by level */
          const tx = b.w * (.18 + .64 * (li + .5) / all.length), ty = b.h - b.h * (.18 + .64 * (li + .5) / all.length); let best = null, bd = 1e9;
          segs.forEach(s => { const mx = (s[0] + s[2]) / 2, my = (s[1] + s[3]) / 2, d = Math.hypot(mx - tx, my - ty); if (d < bd && mx > 16 && mx < b.w - 16 && my > 12 && my < b.h - 12) { bd = d; best = [mx, my]; } });
          if (best) E.labels.push([best[0], best[1], o.labelFmt ? o.labelFmt(L) : fmt(L, 3)]);
        }
      });
      if (heatCache.size > 14) heatCache.delete(heatCache.keys().next().value);
      heatCache.set(key, E);
    }
    heatTouched = true;
    g.save(); g.beginPath(); g.rect(b.x, b.y, b.w, b.h); g.clip(); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high';
    g.drawImage(E.cv, b.x - cell / 2, b.y - cell / 2, E.gw * cell, E.gh * cell);
    if (E.paths.length) { g.translate(b.x, b.y); g.strokeStyle = 'rgba(255,255,255,.2)'; g.lineWidth = 1; E.paths.forEach(p => g.stroke(p)); }
    g.restore();
    E.labels.forEach(l => text(g, l[2], b.x + l[0], b.y + l[1] + 4, { size: 11, color: 'rgba(255,255,255,.85)', align: 'center', halo: true }));
  }

  /* ---------- 3D surface (orbit by dragging empty space) ----------
     surface({f, x:[a,b], y:[a,b], z:[lo,hi], n, zscale, yaw, pitch}) as before, plus options:
       fit:true     auto-scale and centre so the whole surface (and floor) stays inside the box at any orbit angle
       floor:true   contours of f projected on a plane under the surface (levels: o.levels or 8 even ones)
       ramp         'calm' (default) | 'classic';   wire: draw a faint grid line every `wire` lines (default 4, 0 = none)
     Shading is Lambert from a fixed light. Without fit, project() and the default size are exactly as before.
     draw(g, w, h, {paths, balls, drops}): a ball with drop:true gets a dashed line down to the floor. */
  function surface(o) {
    const S = { yaw: o.yaw ?? -0.75, pitch: o.pitch ?? 0.95, f: o.f, xr: o.x, yr: o.y, zr: o.z, n: o.n || 42, zscale: o.zscale || 1, fit: !!o.fit, floor: !!o.floor, ramp: o.ramp || 'calm', wire: o.wire ?? 4, levels: o.levels };
    const FLOOR = -0.17, LIGHT = (() => { const l = o.light || [-0.45, -0.4, 0.8], m = Math.hypot(...l); return l.map(q => q / m); })();
    const nz = z => (clamp(z, S.zr[0], S.zr[1] * 1.6) - S.zr[0]) / (S.zr[1] - S.zr[0]) * 0.55 * S.zscale;
    const rot = (sx, sy, sz) => { const cy = Math.cos(S.yaw), syw = Math.sin(S.yaw), X = sx * cy - sy * syw, Y = sx * syw + sy * cy, cp = Math.cos(S.pitch), sp = Math.sin(S.pitch); return [X, Y * sp + sz * cp, Y * cp - sz * sp]; };
    let zt = null, fa = null, fv = null;
    const ztop = () => { if (zt === null) { zt = 0; for (let j = 0; j <= 16; j++) for (let i = 0; i <= 16; i++) zt = Math.max(zt, nz(S.f(lerp(S.xr[0], S.xr[1], i / 16), lerp(S.yr[0], S.yr[1], j / 16)))); } return zt; };
    S.refresh = () => { zt = null; fa = null; };
    const fitFor = (w, h) => {
      if (fa && fa[0] === S.yaw && fa[1] === S.pitch && fa[2] === w && fa[3] === h && fa[4] === S.floor) return fv; fa = [S.yaw, S.pitch, w, h, S.floor];
      let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
      for (const sx of [-.5, .5]) for (const sy of [-.5, .5]) for (const sz of [S.floor ? FLOOR : 0, ztop() + .02]) { const r = rot(sx, sy, sz); x0 = Math.min(x0, r[0]); x1 = Math.max(x1, r[0]); y0 = Math.min(y0, -r[1]); y1 = Math.max(y1, -r[1]); }
      const m = 14, s = Math.max(1, Math.min((w - 2 * m) / (x1 - x0), (h - 2 * m) / (y1 - y0)));
      return (fv = { s, ox: w / 2 - s * (x0 + x1) / 2, oy: h / 2 - s * (y0 + y1) / 2 });
    };
    const proj = (sx, sy, sz, w, h) => {
      const r = rot(sx, sy, sz);
      if (S.fit) { const F = fitFor(w, h); return [F.ox + r[0] * F.s, F.oy - r[1] * F.s, r[2]]; }
      const s = Math.min(w, h * 1.45) * 0.78; return [w / 2 + r[0] * s, h * 0.56 - r[1] * s, r[2]];
    };
    S.project = (x, y, z, w, h) => proj((x - (S.xr[0] + S.xr[1]) / 2) / (S.xr[1] - S.xr[0]), (y - (S.yr[0] + S.yr[1]) / 2) / (S.yr[1] - S.yr[0]), nz(z), w, h);
    S.draw = (g, w, h, extra = {}) => {
      const n = S.n, P = [], quads = [], zs = [], rn = S.ramp;
      for (let j = 0; j <= n; j++) { P[j] = []; for (let i = 0; i <= n; i++) { const x = lerp(S.xr[0], S.xr[1], i / n), y = lerp(S.yr[0], S.yr[1], j / n), z = S.f(x, y), sx = i / n - .5, sy = j / n - .5, sz = nz(z); P[j][i] = { p: proj(sx, sy, sz, w, h), z, w: [sx, sy, sz] }; } }
      const zspan = S.zr[1] - S.zr[0];
      if (S.floor) {   /* footprint plate and contours of f on the floor plane */
        const c4 = [[-.5, -.5], [.5, -.5], [.5, .5], [-.5, .5]].map(q => proj(q[0], q[1], FLOOR, w, h));
        g.save(); g.beginPath(); c4.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); g.fillStyle = 'rgba(255,255,255,.035)'; g.fill(); g.strokeStyle = 'rgba(255,255,255,.14)'; g.lineWidth = 1; g.stroke();
        const Z = new Float32Array((n + 1) * (n + 1)); for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) Z[j * (n + 1) + i] = P[j][i].z;
        const lv = S.levels || Array.from({ length: 8 }, (_, k) => S.zr[0] + zspan * (k + 1) / 9);
        lv.forEach(L => { const segs = marching(Z, n + 1, n + 1, 1, L); if (!segs.length) return; g.strokeStyle = ramp(Math.sqrt(clamp((L - S.zr[0]) / zspan, 0, 1)), .9, rn); g.lineWidth = 1.1; g.beginPath();
          segs.forEach(s => { const a = proj(s[0] / n - .5, s[1] / n - .5, FLOOR, w, h), c = proj(s[2] / n - .5, s[3] / n - .5, FLOOR, w, h); g.moveTo(a[0], a[1]); g.lineTo(c[0], c[1]); }); g.stroke(); });
        g.restore();
      }
      for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
        const a = P[j][i], b = P[j][i + 1], c = P[j + 1][i + 1], d = P[j + 1][i];
        const ux = b.w[0] - a.w[0], uy = b.w[1] - a.w[1], uz = b.w[2] - a.w[2], vx = d.w[0] - a.w[0], vy = d.w[1] - a.w[1], vz = d.w[2] - a.w[2];
        let X = uy * vz - uz * vy, Y = uz * vx - ux * vz, Z = ux * vy - uy * vx; const L = Math.hypot(X, Y, Z) || 1; X /= L; Y /= L; Z /= L;
        const lam = Math.max(0, X * LIGHT[0] + Y * LIGHT[1] + Z * LIGHT[2]);
        quads.push({ pts: [a.p, b.p, c.p, d.p], depth: (a.p[2] + b.p[2] + c.p[2] + d.p[2]) / 4, z: (a.z + b.z + c.z + d.z) / 4, sh: .5 + .62 * lam, i, j });
      }
      quads.sort((q1, q2) => q2.depth - q1.depth);
      const wire = S.wire | 0;
      for (const q of quads) {
        const t = clamp((q.z - S.zr[0]) / zspan, 0, 1), c = rampRGB(Math.sqrt(t), rn), col = `rgb(${Math.min(255, c[0] * q.sh | 0)},${Math.min(255, c[1] * q.sh | 0)},${Math.min(255, c[2] * q.sh | 0)})`;
        g.beginPath(); q.pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath();
        g.fillStyle = col; g.fill(); g.strokeStyle = col; g.lineWidth = .8; g.lineJoin = 'round'; g.stroke();
        if (wire) {
          g.strokeStyle = 'rgba(255,255,255,.13)'; g.lineWidth = .8; g.beginPath();
          const e = (p, r) => { g.moveTo(p[0], p[1]); g.lineTo(r[0], r[1]); };
          if (q.i % wire === 0) e(q.pts[0], q.pts[3]); if (q.i === n - 1) e(q.pts[1], q.pts[2]);
          if (q.j % wire === 0) e(q.pts[0], q.pts[1]); if (q.j === n - 1) e(q.pts[3], q.pts[2]);
          g.stroke();
        }
      }
      (extra.paths || []).forEach(pp => {
        const pts = pp.pts.map(([x, y]) => S.project(x, y, S.f(x, y) + zspan * .01, w, h));
        path(g, pts, { color: pp.color, width: pp.width || 2.5, glow: 8 });
        if (pp.dots !== false) pts.forEach(p => { g.fillStyle = pp.color; g.beginPath(); g.arc(p[0], p[1], 2.4, 0, 7); g.fill(); });
      });
      const drop = (x, y, color) => {
        const top = S.project(x, y, S.f(x, y), w, h), nx = (x - (S.xr[0] + S.xr[1]) / 2) / (S.xr[1] - S.xr[0]), ny = (y - (S.yr[0] + S.yr[1]) / 2) / (S.yr[1] - S.yr[0]), fl = proj(nx, ny, S.floor ? FLOOR : 0, w, h);
        path(g, [top, fl], { color: 'rgba(255,255,255,.55)', width: 1, dash: [3, 3] });
        g.save(); g.strokeStyle = color || '#fff'; g.lineWidth = 1.5; g.beginPath(); g.ellipse(fl[0], fl[1], 6, 6 * Math.max(.25, Math.sin(S.pitch) * .7), 0, 0, 7); g.stroke(); g.restore();
      };
      (extra.drops || []).forEach(d => drop(d.x, d.y, d.color));
      (extra.balls || []).forEach(bl => { if (bl.drop) drop(bl.x, bl.y, bl.color); const p = S.project(bl.x, bl.y, S.f(bl.x, bl.y) + zspan * .02, w, h); const br = bl.r || 9; dot(g, p[0], p[1], br, bl.color, { square: bl.square }); g.save(); g.strokeStyle = 'rgba(255,255,255,.85)'; g.lineWidth = 1.5; g.beginPath(); if (bl.square) g.rect(p[0] - br * .88 - 2, p[1] - br * .88 - 2, br * 1.76 + 4, br * 1.76 + 4); else g.arc(p[0], p[1], br + 2, 0, 7); g.stroke(); g.restore(); }); /* outer light ring: balls stay visible on pale surface areas */
    };
    S.orbit = (dx, dy) => { S.yaw += dx * 0.008; S.pitch = clamp(S.pitch + dy * 0.006, 0.25, 1.45); };
    return S;
  }

  /* ---------- ghost trails: faint earlier runs, newest strongest ----------
     const gh = PG.ghostStore(3); gh.push(points, 'η = 0.1', color); ...; gh.draw(g, V);   points are data coordinates [[x, y], ...] */
  function ghostStore(max = 3) {
    const G = { runs: [] };
    G.push = (pts, label, color) => { G.runs.push({ pts: pts.map(p => [p[0], p[1]]), label: label || '', color: color || C.steel }); while (G.runs.length > max) G.runs.shift(); };
    G.clear = () => { G.runs = []; };
    G.draw = (g, V, o = {}) => {
      const n = G.runs.length, b = V.box;
      G.runs.forEach((r, k) => {
        const age = n - 1 - k, a = Math.max(.1, (o.alpha ?? .5) * Math.pow(.62, age)), q = r.pts.map(p => [V.X(p[0]), V.Y(p[1])]);
        if (q.length < 2) return;
        g.save(); g.beginPath(); g.rect(b.x - 4, b.y - 4, b.w + 8, b.h + 8); g.clip(); path(g, q, { color: r.color, width: o.width || 1.8, alpha: a, dash: o.dash || [] }); g.restore();
        if (r.label) { const e = q[q.length - 1]; g.save(); g.font = '600 11px ' + (getComputedStyle(document.body).fontFamily || 'sans-serif'); const lw = g.measureText(r.label).width; g.restore(); const lx = e[0] + 6 + lw > b.x + b.w - 2 ? e[0] - 6 - lw : e[0] + 6; text(g, r.label, clamp(lx, b.x + 2, Math.max(b.x + 2, b.x + b.w - lw - 2)), clamp(e[1] - 6, b.y + 12, b.y + b.h - 4), { size: 11, color: r.color, weight: 600, halo: true }); }
      });
    };
    return G;
  }

  /* ---------- confetti ---------- */
  function confetti(big) {
    if (RM.matches) return;
    const c = el('canvas', { class: 'pg-confetti', 'aria-hidden': 'true' }); document.body.append(c);
    const d = DPR(); c.width = innerWidth * d; c.height = innerHeight * d; const g = c.getContext('2d'); g.scale(d, d);
    const cols = [C.gold, C.flame, C.mint, C.steel, C.violet, '#fff'], ps = [], N = big ? 240 : 90;
    for (let i = 0; i < N; i++) ps.push({ x: innerWidth * (big ? .15 + Math.random() * .7 : .3 + Math.random() * .4), y: innerHeight * (big ? .25 : .35), vx: (Math.random() - .5) * (big ? 14 : 9), vy: -Math.random() * (big ? 13 : 9) - 3, r: Math.random() * 6 + 3, c: cols[i % cols.length], a: Math.random() * 6 });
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
  const readNum = s => { const n = num(s); return isNaN(n) ? parseFloat(String(s).replace('−', '-')) : n; };
  /* plain-words diagnosis of a wrong number (only when it helps) */
  function farOff(g, a, tol) {
    if (!isFinite(g) || !isFinite(a)) return '';
    if (a !== 0 && g !== 0) {
      if (Math.abs(g + a) <= Math.max(tol, Math.abs(a) * .02)) return tr('Right size, but the sign is flipped.');
      if (g * a > 0) {
        const r = Math.abs(g / a), nr = x => Math.abs(Math.log(r / x)) < Math.log(1.2);
        for (const [x, w] of [[10, '10×'], [100, '100×'], [1000, '1000×']]) { if (nr(x)) return tr('Your number is about {w} too big.', { w }); if (nr(1 / x)) return tr('Your number is about {w} too small.', { w }); }
        if (nr(2)) return tr('Your number is about {w} too big.', { w: '2×' }); if (nr(.5)) return tr('Your number is about {w} too small.', { w: '2×' });
        if (Math.abs(g - a) <= Math.max(3 * tol, Math.abs(a) * .12)) return tr('Close, but outside the tolerance') + (tol > 0 ? ' (±' + fmt(tol, 2) + ')' : tr(' (this one needs the exact number)')) + '.';
      }
    }
    if (Number.isInteger(a) && Math.abs(Math.abs(g - a) - 1) < 1e-9) return tr('Off by exactly one.');
    return '';
  }

  /* ---------- tween: A.tween(get, set, to, ms, ease) -> promise with .cancel(); instant under reduced motion ---------- */
  function tween(get, set, to, ms = 300, fn = ease.cubicOut) {
    const from = get(); let raf = 0, res; const p = new Promise(r => { res = r; });
    p.cancel = () => { cancelAnimationFrame(raf); res(); };
    if (RM.matches || ms <= 0 || from === to) { set(to); res(); return p; }
    const t0 = performance.now();
    (function step(now) { const u = clamp((now - t0) / ms, 0, 1); set(u < 1 ? lerp(from, to, fn(u)) : to); if (u < 1) raf = requestAnimationFrame(step); else res(); })(t0);
    return p;
  }
  const copyText = t => {
    const fb = () => { const a = el('textarea', { style: 'position:fixed;opacity:0;left:-999px;top:0', 'aria-hidden': 'true' }); a.value = t; document.body.append(a); a.select(); try { document.execCommand('copy'); } catch (e) { /* no clipboard */ } a.remove(); };
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(t).catch(fb);
    fb(); return Promise.resolve();
  };
  const parseVal = s => { if (s === 'true') return true; if (s === 'false') return false; const parts = s.split(','), ns = parts.map(Number); if (s !== '' && ns.every(x => isFinite(x) && x === x)) return parts.length > 1 ? ns : ns[0]; return s; };
  function parseHash() {
    const out = { id: '', kv: {} }; (location.hash || '').slice(1).split('&').forEach((p, j) => {
      if (!p) return; const e = p.indexOf('='), dec = x => { try { return decodeURIComponent(x); } catch (err) { return x; } };
      if (e < 0) { if (j === 0) out.id = dec(p); } else out.kv[dec(p.slice(0, e))] = parseVal(dec(p.slice(e + 1)));
    });
    return out;
  }
  const hashOf = (id, kv) => '#' + encodeURIComponent(id) + Object.keys(kv || {}).map(k => '&' + encodeURIComponent(k) + '=' + encodeURIComponent(Array.isArray(kv[k]) ? kv[k].join(',') : typeof kv[k] === 'boolean' ? String(kv[k]) : typeof kv[k] === 'number' ? +kv[k].toFixed(6) : kv[k])).join('');
  const ICON = {
    link: '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    flag: '<path d="M6 21V4"/><path d="M6 5h12l-2.5 4 2.5 4H6"/>',
    save: '<path d="M12 4v11"/><path d="M7.5 10.5 12 15l4.5-4.5"/><path d="M5 20h14"/>',
    pencil: '<path d="M4 20l1-4L16.5 4.5a2 2 0 0 1 3 3L8 19z"/><path d="M14 7l3 3"/>',
    knobs: '<path d="M4 8h16M4 16h16"/><circle cx="9" cy="8" r="2.2"/><circle cx="15" cy="16" r="2.2"/>',
    star: '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 16.9l-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/>',
    sigma: '<path d="M18 5H7l6 7-6 7h11"/>',
    chev: '<path d="M9 6l6 6-6 6"/>',
    down: '<path d="M6 9l6 6 6-6"/>',
    x: '<path d="M6 6l12 12M18 6L6 18"/>'
  };
  const HOW = [['pencil', 'Predict', 'Read the mission, guess first'], ['knobs', 'Drag or run', 'Move the knobs, press Run'], ['star', 'Lock in', 'Check your answer, earn a star'], ['sigma', 'Read the math', 'Every number, written out live']].map(([k, a, b]) => [k, tr(a), tr(b)]);
  const svg = k => `<svg viewBox="0 0 24 24" aria-hidden="true">${ICON[k]}</svg>`;

  /* ---------- page chrome ---------- */
  let CFG = null, ROOT = null, scenes = [], active = null, HOWN = null;
  function splitLead(h) { const m = /[.!?](?=\s+[A-ZÁÉÍÓÚÑ¿¡<“"'(])/.exec(h || ''); return m ? [h.slice(0, m.index + 1), h.slice(m.index + 1).trim()] : [h || '', '']; }
  function start(cfg) {
    CFG = cfg; progress.migrate();
    const ft = cfg.heroFig === false ? null : document.getElementById('pg-hero-fig'), figSvg = ft ? ft.innerHTML.trim() : '', figCap = ft ? ft.dataset.caption || '' : '';   /* sync writes it as a <template> after this script */
    document.body.innerHTML = '';
    const pageHref = cfg.page, logo = LOGO;
    ROOT = el('div', { class: 'pg' });
    const links = el('nav', { class: 'pg-links', 'aria-label': tr('Episode links') }, [
      cfg.page && el('a', { class: 'pg-chip', href: cfg.page, html: tr('← Episode {n} page', { n: cfg.episode }) }),
      cfg.video && el('a', { class: 'pg-chip', href: cfg.video, target: '_blank', rel: 'noopener', html: tr('▶ Watch the episode') }),
      cfg.notebook && el('a', { class: 'pg-chip', href: cfg.notebook, target: '_blank', rel: 'noopener', html: tr('◧ Colab notebook') }),
      cfg.hub && el('a', { class: 'pg-chip', href: cfg.hub, html: tr('All playgrounds') })
    ]);
    ROOT.append(el('header', { class: 'pg-top' }, [
      el('a', { class: 'pg-logo', href: cfg.home || 'https://github.com/Kinvecta/how-llms-work', html: logo, 'aria-label': tr('How Large Language Models Work, by Kinvecta') }),
      el('span', { class: 'pg-crumb', html: `<b>${tr('Playground')}</b> ${cfg.episodeLabel || tr('Episode') + ' ' + cfg.episode}<span class="pg-ept"> · ${cfg.episodeTitle || ''}</span>` }), links]));
    const lead = splitLead(cfg.lead), lp = el('p', { class: 'pg-lead', html: lead[1] ? `<span class="pg-l1">${lead[0]}</span><span class="pg-l2"> ${lead[1]}</span>` : lead[0] });
    const lm = el('button', { class: 'pg-lm', type: 'button', 'aria-expanded': 'false', text: tr('More'), onclick: () => { const on = ROOT.classList.toggle('more'); lm.textContent = on ? tr('Less') : tr('More'); lm.setAttribute('aria-expanded', String(on)); } });
    lp.append(lm);
    const heroT = el('div', { class: 'pg-hero-t' }, [el('h1', { html: cfg.title }), lp]), hero = el('div', { class: 'pg-hero' + (figSvg ? ' has-fig' : '') }, [heroT]);
    if (figSvg) hero.append(el('figure', { class: 'pg-hero-fig', style: ft.dataset.h ? `--hf-h:${+ft.dataset.h}px` : null }, [el('div', { class: 'pg-hf-art', html: figSvg }),
      el('figcaption', { html: `<span>${figCap}</span>${cfg.page ? ` <a href="${cfg.page.replace(/\/?$/, '/')}summary/">${tr('In the summary →')}</a>` : ''}` })]));
    ROOT.append(hero);
    if (cfg.how !== false) {   /* "how this playground works": a slim row of four steps; once dismissed (or a first mission is won) it shrinks to a small chip */
      const seen = !!progress.read().seen.how;
      const strip = el('div', { class: 'pg-how', role: 'group', 'aria-label': tr('How this playground works'), hidden: seen }), chip = el('button', { class: 'pg-howchip', type: 'button', 'aria-expanded': String(!seen), hidden: !seen, html: `${tr('How it works')} ${svg('down')}` });
      const x = el('button', { class: 'pg-hx', type: 'button', 'aria-label': tr('Hide this guide'), html: svg('x') });
      strip.append(el('div', { class: 'pg-howl', html: HOW.map(([ic, t, d], i) => `${i ? `<span class="pg-hc" aria-hidden="true">${svg('chev')}</span>` : ''}<span class="pg-hs"><span class="pg-hi">${svg(ic)}</span><span class="pg-ht"><b>${t}</b><small>${d}</small></span></span>`).join('') }), x);
      const setOpen = on => { strip.hidden = !on; chip.hidden = on; chip.setAttribute('aria-expanded', String(on)); };
      x.onclick = () => { progress.write(d => { d.seen.how = 1; }); setOpen(false); (chip.offsetParent ? chip : ROOT.querySelector('.pg-tab') || ROOT).focus(); };
      chip.onclick = () => { setOpen(true); x.focus(); };
      HOWN = () => { if (!progress.read().seen.how) progress.write(d => { d.seen.how = 1; }); };
      heroT.append(chip); ROOT.append(strip);
    }
    const tabs = el('div', { class: 'pg-tabs', role: 'tablist', 'aria-label': tr('Scenes') });
    if (cfg.scenes.length > 1) ROOT.append(tabs);
    const host = el('div'); ROOT.append(host);
    ROOT.append(el('footer', { class: 'pg-foot' }, [
      el('span', { html: tr('Part of <em>How Large Language Models Work: From Math to Transformers</em> by <a href="https://kinvecta.ai">Kinvecta</a>. Everything runs in your browser; nothing is sent anywhere.') }),
      pageHref && el('a', { href: pageHref, text: tr('Back to the episode page') })]));
    document.body.append(ROOT);
    const tabEnd = () => tabs.classList.toggle('pg-end', tabs.scrollWidth <= tabs.clientWidth + 2 || tabs.scrollLeft + tabs.clientWidth >= tabs.scrollWidth - 2);
    tabs.addEventListener('scroll', tabEnd, { passive: true }); addEventListener('resize', tabEnd);
    scenes = cfg.scenes.map((sc, i) => {
      const t = el('button', { class: 'pg-tab', role: 'tab', type: 'button', id: 'tab-' + sc.id, 'aria-selected': 'false', text: sc.label, onclick: () => show(i, true) });
      tabs.append(t);
      return { cfg: sc, tab: t, node: null, api: null };
    });
    tabEnd();
    const h0 = parseHash();
    show(Math.max(0, scenes.findIndex(s => s.cfg.id === h0.id)), false, h0.kv);
    window.addEventListener('hashchange', () => {
      const h = parseHash(), i = scenes.findIndex(s => s.cfg.id === h.id);
      if (i >= 0 && scenes[i] !== active) show(i, false, h.kv); else if (Object.keys(h.kv).length && active) active.api._apply(h.kv);
    });
    function show(i, push, kv) {
      scenes.forEach((s, j) => { s.tab.setAttribute('aria-selected', String(i === j)); if (s.node) s.node.hidden = i !== j; if (i !== j && s.api) s.api._pause(); });
      const s = scenes[i]; active = s;
      if (!s.node) { s.node = el('div', { role: 'tabpanel', 'aria-labelledby': 'tab-' + s.cfg.id }); host.append(s.node); s.api = sceneApi(s.node, s.cfg); s.cfg.build(s.api); s.api._ready(); s.api._layout(); }
      s.node.hidden = false; s.api._redraw(); s.tab.scrollIntoView && s.tab.scrollIntoView({ block: 'nearest', inline: 'nearest' });
      if (kv && Object.keys(kv).length) { s.api._apply(kv, true); setTimeout(() => s.api._apply(kv, false), 450); }
      if (push && scenes.length > 1) history.replaceState(null, '', '#' + s.cfg.id);
    }
  }

  /* ---------- one scene ---------- */
  function sceneApi(node, sc) {
    const grid = el('div', { class: 'pg-grid' }), main = el('div'), side = el('div', { class: 'pg-side' });
    grid.append(main, side); node.append(grid);
    let checkIntro = null, introW = null;
    if (sc.intro) {
      const p = el('p', { class: 'pg-intro', html: sc.intro }), w = el('div', { class: 'pg-introw' }, [p]);
      const b = el('button', { class: 'pg-more', type: 'button', 'aria-expanded': 'false', hidden: true, text: tr('more'), onclick: () => { const on = w.classList.toggle('open'); b.textContent = on ? tr('less') : tr('more'); b.setAttribute('aria-expanded', String(on)); if (!on) checkIntro(); } });
      w.append(b); main.append(w); introW = w;
      checkIntro = () => { if (!w.classList.contains('open')) b.hidden = !(p.scrollHeight > p.clientHeight + 2); else b.hidden = false; };
      if (window.ResizeObserver) new ResizeObserver(checkIntro).observe(w);
    }
    const stageCard = el('section', { class: 'pg-card pg-stage', 'aria-label': tr('Figure') }); main.append(stageCard);
    const missionSlot = el('div'), ctlCard = el('section', { class: 'pg-card pg-ctlcard', 'aria-label': tr('Controls') }, [el('h2', { text: tr('Controls') })]);
    const mathCard = el('section', { class: 'pg-card', 'aria-label': tr('The math, live') }, [el('h2', { text: tr('The math, live') })]);
    const mathBox = el('div', { class: 'pg-math', 'aria-live': 'off' }); mathCard.append(mathBox);
    side.append(missionSlot, ctlCard, mathCard);
    let mathFn = null, hudFn = null, drawFns = [], descFn = null, raf = 0, dirty = false, changeFns = [], pauseFns = [], readyFns = [], shareFn = null, stale = false;
    const ctls = {}, A = { node, state: {}, C, fmt, v, el, ctls };
    const ukey = k => { let u = k, n = 1; while (ctls[u]) u = k + '-' + (++n); return u; };
    A.redraw = () => { if (dirty) return; dirty = true; raf = requestAnimationFrame(() => { dirty = false; drawAll(); }); };
    function drawAll(force) {
      if (force || A._vis !== false) { stale = false; drawFns.forEach(f => f()); } else stale = true;   /* canvas painting pauses while the stage is off screen; the math, HUD and goals keep updating */
      if (mathFn) { const lines = mathFn() || []; mathBox.innerHTML = lines.map(l => typeof l === 'string' ? `<div class="ln">${l}</div>` : `<div class="ln ${l.c || ''}">${l.t}</div>`).join(''); }
      if (hudFn && A._hud) {
        const html = (hudFn() || []).map(h => typeof h === 'string' ? `<span>${h}</span>` : `<span class="${h.c || ''}">${h.t}</span>`).join('');
        if (A._hud._html !== html) { A._hud._html = html; A._hud.innerHTML = html; }
      }
      changeFns.forEach(f => f());
    }
    A._redraw = () => drawAll(true);
    A._pause = () => pauseFns.forEach(f => f());
    A._ready = () => readyFns.forEach(f => f());
    A.onChange = f => changeFns.push(f);
    A.math = f => { mathFn = f; };
    A.hud = f => { hudFn = f; };
    A.describe = f => { descFn = f; };
    A.side = side; A.main = main;
    A.note = html => ctlCard.append(el('p', { class: 'pg-note', html }));
    A.ctlCard = ctlCard;
    A.tween = tween;
    /* The Controls card always sits in the stage column, right under the canvas. The scene intro sits on top of the side column on desktop
       (so both columns share a top edge) and above the stage on phones: intro, figure, controls, missions, math.
       Creation order is [missions, controls, math] in the side column; call place() only after the page's build() has run. */
    const mq = window.matchMedia ? matchMedia('(min-width:980px)') : { matches: false };
    const place = () => {
      if (introW) { if (mq.matches) side.prepend(introW); else main.prepend(introW); }
      main.append(ctlCard);
      if (checkIntro) requestAnimationFrame(checkIntro);
    };
    /* the side column sticks only when it fits the viewport; otherwise its bottom (the math) could never be reached */
    const fit = () => { const h = side.offsetHeight, lim = innerHeight - 24, on = side.classList.contains('pg-fit'); if (h) side.classList.toggle('pg-fit', on ? h <= lim + 24 : h <= lim); };
    A._layout = () => {
      place(); if (mq.addEventListener) mq.addEventListener('change', place);
      ctlCard.classList.toggle('pg-empty', ctlCard.children.length < 2);   /* fallback for browsers without :has() */
      if (window.ResizeObserver) new ResizeObserver(fit).observe(side); addEventListener('resize', fit); fit();
    };

    /* share state: sliders and toggles are serialised by key; pages add their own with A.share({get: () => ({...}), set: obj => {...}}) */
    A.share = o => { shareFn = o; };
    A._state = () => { const s = {}; for (const k in ctls) s[k] = ctls[k].get(); if (shareFn) Object.assign(s, shareFn.get() || {}); if (A._mission && A._mission.n()) s.m = A._mission.get() + 1; return s; };
    A._apply = (kv, withMission) => {
      const rest = {};
      if (withMission && kv.m != null && A._mission) A._mission.go(clamp(Math.round(+kv.m) - 1, 0, A._mission.n()));
      for (const k in kv) { if (k === 'm') continue; if (ctls[k]) ctls[k].set(kv[k]); else rest[k] = kv[k]; }
      if (shareFn && Object.keys(rest).length) shareFn.set(rest);
      A.redraw();
    };
    A.link = (withState = true, mission) => {
      const kv = withState ? A._state() : {}; if (!withState) delete kv.m;
      if (mission != null && A._mission) kv.m = mission;
      return location.href.split('#')[0] + hashOf(sc.id, kv);
    };

    /* stage with a responsive, HiDPI canvas */
    A.stage = (o = {}) => {
      const wrap = el('div', { class: 'pg-canvas-wrap' }), cv = el('canvas', { role: 'img', 'aria-label': o.label || tr('Interactive figure') }), kb = el('div', { class: 'pg-kb' });
      const hud = el('div', { class: 'pg-hud', 'aria-hidden': 'true' });
      wrap.append(cv, kb);
      if (o.hint) wrap.append(el('div', { class: 'pg-hint', text: o.hint }));
      /* hud:false leaves out the readout row of a second stage in the same card (the first stage always has one: it carries the share tools) */
      const head = o.hud === false && A._stage ? null : el('div', { class: 'pg-stagehead' }, [hud]);
      if (head) { A._hud = A._hud || hud; stageCard.append(head, wrap); } else stageCard.append(wrap);
      if (o.legend) stageCard.append(el('div', { class: 'pg-legend', html: o.legend.map(l => `<span><i class="${l.square ? 'sq' : ''}" style="background:${l.color}"></i>${l.label}</span>`).join('') }));
      const St = { canvas: cv, wrap, w: 0, h: 0, g: cv.getContext('2d'), handles: [], onOrbit: null };
      const aspect = () => (innerWidth < 600 ? (o.aspectMobile || o.aspect || 1.25) : (o.aspect || 1.6));
      let cue = null, seenDrag = !!progress.read().seen.drag;
      function size() {
        const r = wrap.getBoundingClientRect(), w = Math.max(50, r.width), phone = innerWidth < 600;
        let cap = innerHeight * (phone ? .62 : .78);   /* phones, and cards with two canvases, keep the old rule */
        if (!phone && stageCard.querySelectorAll('.pg-canvas-wrap').length === 1 && stageCard.offsetHeight > 0) {
          if (stageCard.querySelector('.pg-player')) {
            /* one canvas and a Run row: leave room for everything else in the card (readouts, legend, player) and for the page above it, so Run stays on screen; never below 360 px */
            const chrome = stageCard.offsetHeight - wrap.offsetHeight, top = stageCard.getBoundingClientRect().top + scrollY;
            cap = Math.max(360, innerHeight - top - chrome - 16);
          } else cap = Math.max(360, Math.min(innerHeight * .85, innerHeight - 96));   /* no Run row to keep in view: the figure's own aspect ratio, within one screen */
        }
        const h = Math.round(Math.min(w / aspect(), cap));
        wrap.style.height = h + 'px'; const d = DPR();
        if (cv.width !== Math.round(w * d) || cv.height !== Math.round(h * d)) { cv.width = Math.round(w * d); cv.height = Math.round(h * d); }
        if (St.w !== w || St.h !== h) cue = null;
        St.w = w; St.h = h; St.g.setTransform(d, 0, 0, d, 0, 0);
      }
      /* keyboard handles: a handle object with ids() and pos(id) -> [x, y] (and optionally label(id)) gets a focusable overlay per handle */
      const kbs = new Map(), KD = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };
      function keyMove(h, id, e) {
        const d = KD[e.key]; if (!d) return; e.preventDefault();
        const p0 = h.pos(id); if (!p0) return; const base = (h.step || 4) * (e.shiftKey ? 10 : 1);
        h.move(id, p0[0], p0[1], true);
        for (let k = 1; k <= 12; k++) { h.move(id, p0[0] + d[0] * base * k, p0[1] + d[1] * base * k, false); const p1 = h.pos(id); if (p1 && Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) > .5) break; }
        if (h.end) h.end(id); markSeen(); A.redraw();
      }
      function syncKb() {
        const want = []; St.handles.forEach((h, hi) => { if (h.ids && h.pos) (h.ids() || []).forEach(id => want.push([h, hi, id])); });
        const keys = new Set(want.map(w => w[1] + ':' + w[2])); kbs.forEach((b, k) => { if (!keys.has(k)) { b.remove(); kbs.delete(k); } });
        want.forEach(([h, hi, id], n) => {
          const k = hi + ':' + id; let b = kbs.get(k);
          if (!b) { b = el('button', { class: 'pg-kbh', type: 'button', role: 'slider', 'aria-valuemin': 0, 'aria-valuemax': 100 }); b.addEventListener('keydown', e => keyMove(h, id, e)); b.addEventListener('focus', A.redraw); b.addEventListener('blur', A.redraw); kbs.set(k, b); kb.append(b); }
          const p = h.pos(id); b.hidden = !p; if (!p) return;
          b._p = p; b.style.transform = `translate(${p[0] - 16}px,${p[1] - 16}px)`;
          const lab = h.label ? h.label(id) : tr('handle') + ' ' + (n + 1); b.setAttribute('aria-label', lab); b.setAttribute('aria-valuetext', lab + tr(' at ') + Math.round(p[0]) + ', ' + Math.round(p[1])); b.setAttribute('aria-valuenow', Math.round(clamp(p[0] / (St.w || 1) * 100, 0, 100)));
        });
      }
      function overlays() {
        syncKb(); const g = St.g;
        kbs.forEach(b => { if (document.activeElement === b && !b.hidden) { g.save(); g.strokeStyle = C.gold; g.lineWidth = 2.5; g.shadowColor = C.gold; g.shadowBlur = 8; g.beginPath(); g.arc(b._p[0], b._p[1], 17.5, 0, 7); g.stroke(); g.restore(); } });
        if (seenDrag || !St.handles.length) return;
        const key = St.w + 'x' + St.h; if (cue && cue.key === key && !cueOk(cue)) cue = null; if (!cue || cue.key !== key) cue = findCue(key);
        if (cue.r) { const r = cue.r; g.save(); roundRect(g, r.x, r.y, r.w, r.h, 11); g.fillStyle = 'rgba(10,26,47,.94)'; g.fill(); g.strokeStyle = 'rgba(255,196,0,.7)'; g.lineWidth = 1; g.stroke(); g.restore(); text(g, tr('drag me'), r.x + r.w / 2, r.y + r.h / 2 + 4, { size: 11, weight: 700, color: C.gold, align: 'center', halo: false }); }
      }
      /* the cue follows its handle: drop it when the handle moved (slider, preset, mode) or is gone; re-probe an empty result at most once a second */
      function cueOk(c) {
        if (!c.hd || c.bad) return performance.now() - c.t < 1000;
        for (const h of St.handles) {
          if (h.ids && h.pos) { const id = (h.ids() || [])[0], p = id !== undefined && h.pos(id); if (p) return Math.hypot(p[0] - c.hd.x, p[1] - c.hd.y) < 2; continue; }
          const id = h.hit(c.hd.x, c.hd.y); if (id !== null && id !== undefined && id !== false) return true;
        }
        return false;
      }
      function findCue(key) {
        const out = { key, r: null, hd: null, t: performance.now() }; let hd = null;
        for (const h of St.handles) {
          if (h.ids && h.pos) { for (const id of (h.ids() || [])) { const p = h.pos(id); if (p) { hd = { x: p[0], y: p[1], r: 15 }; break; } } }
          else { const ps = []; for (let y = 4; y < St.h; y += 5) for (let x = 4; x < St.w; x += 5) { const id = h.hit(x, y); if (id !== null && id !== undefined && id !== false) ps.push([x, y]); }
            if (ps.length) { const f = ps[0], cl = ps.filter(p => Math.hypot(p[0] - f[0], p[1] - f[1]) < 40), cx = cl.reduce((s, p) => s + p[0], 0) / cl.length, cy = cl.reduce((s, p) => s + p[1], 0) / cl.length; hd = { x: cx, y: cy, r: clamp(Math.max(...cl.map(p => Math.hypot(p[0] - cx, p[1] - cy))) + 4, 12, 34) }; } }
          if (hd) break;
        }
        if (!hd) return out;
        out.hd = hd;
        const tw = 60, th = 22, R = hd.r + 6, d = DPR(), g = St.g, c = [[R, -th / 2], [-R - tw, -th / 2], [-tw / 2, -R - th], [-tw / 2, R], [R * .7, -R * .7 - th], [R * .7, R * .7], [-R * .7 - tw, -R * .7 - th], [-R * .7 - tw, R * .7]];
        const X0 = clamp(Math.floor(hd.x - R - tw), 0, St.w), Y0 = clamp(Math.floor(hd.y - R - th), 0, St.h), X1 = clamp(Math.ceil(hd.x + R + tw), 0, St.w), Y1 = clamp(Math.ceil(hd.y + R + th), 0, St.h);
        let best = null, bs = 1e18, im = null; try { const rw = Math.max(1, Math.round((X1 - X0) * d)), rh = Math.max(1, Math.round((Y1 - Y0) * d)), tc = document.createElement('canvas'); tc.width = rw; tc.height = rh; const tg = tc.getContext('2d', { willReadFrequently: true }); tg.drawImage(g.canvas, Math.round(X0 * d), Math.round(Y0 * d), rw, rh, 0, 0, rw, rh); im = tg.getImageData(0, 0, rw, rh); } catch (err) { /* unreadable */ }
        c.forEach(([dx, dy], k) => {
          const x = hd.x + dx, y = hd.y + dy; if (x < 3 || y < 3 || x + tw > St.w - 3 || y + th > St.h - 3) return;
          let e = 50;
          if (im) { e = 0; let n = 0; const W = im.width, D = im.data;   /* busyness under the tag: text and lines score high */
            for (let py = Math.round((y - Y0) * d); py < Math.round((y + th - Y0) * d); py += 2) for (let px = Math.round((x - X0) * d) + 1; px < Math.round((x + tw - X0) * d); px += 2) { const q = (py * W + px) * 4; if (q < 4 || q >= D.length) continue; e += Math.abs(D[q] - D[q - 4]) + Math.abs(D[q + 1] - D[q - 3]) + Math.abs(D[q + 2] - D[q - 2]); n++; }
            e = n ? e / n : 50; }
          e += k * .4; if (e < bs) { bs = e; best = { x, y, w: tw, h: th }; }
        });
        out.r = best || { x: clamp(hd.x + R, 3, Math.max(3, St.w - tw - 3)), y: clamp(hd.y - th / 2, 3, Math.max(3, St.h - th - 3)), w: tw, h: th };
        out.bad = !cueOk(out); return out;
      }
      function markSeen() { if (seenDrag) return; seenDrag = true; cue = null; progress.write(d => { d.seen.drag = 1; }); A.redraw(); }
      St.draw = fn => drawFns.push(() => { size(); heatTouched = false; St.g.clearRect(0, 0, St.w, St.h); fn(St.g, St.w, St.h); overlays(); if (descFn) cv.setAttribute('aria-label', descFn()); });
      if (window.ResizeObserver) new ResizeObserver(() => A.redraw()).observe(wrap); else addEventListener('resize', A.redraw);
      if (window.IntersectionObserver) new IntersectionObserver(es => { A._vis = es[es.length - 1].isIntersecting; if (A._vis && stale) A.redraw(); }, { rootMargin: '160px' }).observe(wrap);
      /* dragging: St.drag({hit(x,y)->id|null, move(id,x,y,first), end(id), ids(), pos(id), label(id)}) ; empty-space drags go to onOrbit(dx,dy) */
      let act = null, last = null;
      const pos = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
      St.drag = h => { St.handles.push(h); wrap.classList.add('drag'); };
      const hitAny = (x, y) => { for (const h of St.handles) { const id = h.hit(x, y); if (id !== null && id !== undefined && id !== false) return { h, id }; } return null; };
      cv.addEventListener('touchstart', e => { const t = e.touches[0], r = cv.getBoundingClientRect(); if (hitAny(t.clientX - r.left, t.clientY - r.top) || (St.onOrbit && e.touches.length === 1 && o.orbitTouch)) e.preventDefault(); }, { passive: false });
      cv.addEventListener('pointerdown', e => {
        const [x, y] = pos(e), hh = hitAny(x, y); markSeen();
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
      if (!A._stage) { A._stage = St; head.append(toolbar(St)); }
      return St;
    };
    /* stage toolbar: copy link, challenge a friend, save image */
    function toolbar(St) {
      const bar = el('div', { class: 'pg-tools', role: 'group', 'aria-label': tr('Share this figure') }), toast = el('span', { class: 'pg-toast', role: 'status' }); let tt = 0;
      const say = s => { toast.textContent = s; toast.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => toast.classList.remove('on'), 1800); };
      const tool = (ic, label, fn) => el('button', { class: 'pg-tool', type: 'button', title: label, 'aria-label': label, html: `<svg viewBox="0 0 24 24" aria-hidden="true">${ic}</svg>`, onclick: fn });
      bar.append(
        tool(ICON.link, tr('Copy link to this view'), () => copyText(A.link(true)).then(() => say(tr('Copied')))),
        tool(ICON.flag, tr('Challenge a friend'), () => { const mi = A._mission && A._mission.n() ? A._mission.get() + 1 : null; copyText(`${tr('Can you beat this?')} ${CFG.episodeLabel || tr('Episode') + ' ' + CFG.episode}: ${CFG.episodeTitle || CFG.title.replace(/<[^>]+>/g, '')}\n${A.link(false, mi)}`).then(() => say(tr('Challenge copied'))); }),
        tool(ICON.save, tr('Save image'), () => { saveImage(St); say(tr('Saved')); }), toast);
      return bar;
    }
    function saveImage(St) {
      const cv = St.canvas, d = cv.width / (St.w || cv.width), fh = Math.round(30 * d), out = document.createElement('canvas'); out.width = cv.width; out.height = cv.height + fh;
      const g = out.getContext('2d'); g.fillStyle = C.navy; g.fillRect(0, 0, out.width, out.height); g.drawImage(cv, 0, 0);
      g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(0, cv.height, out.width, Math.max(1, d)); g.fillStyle = C.steel; g.font = `600 ${Math.round(13 * d)}px Inter,system-ui,sans-serif`; g.textBaseline = 'middle';
      g.fillText(`Kinvecta · ${tr('How LLMs Work')} · ${CFG.episodeLabel || tr('Episode') + ' ' + CFG.episode}`, 12 * d, cv.height + fh / 2 + d);
      const name = `kinvecta-ep${CFG.episode}-${sc.id}.png`, dl = href => { const a = el('a', { href, download: name }); document.body.append(a); a.click(); a.remove(); };
      if (out.toBlob) out.toBlob(b => { if (!b) return dl(out.toDataURL('image/png')); const u = URL.createObjectURL(b); dl(u); setTimeout(() => URL.revokeObjectURL(u), 4000); }, 'image/png'); else dl(out.toDataURL('image/png'));
    }

    /* controls */
    A.slider = o => {
      const id = 'c-' + Math.random().toString(36).slice(2, 8), out = el('output', { for: id });
      const inp = el('input', { type: 'range', id, min: o.min, max: o.max, step: o.step || 'any', value: o.value }), ticks = el('div', { class: 'pg-ticks', 'aria-hidden': 'true' });
      const box = el('div', { class: 'pg-ctl ' + (o.color ? 'c-' + o.color : '') }, [el('label', { for: id }, [el('span', { html: o.label }), out]), el('div', { class: 'pg-rng' }, [inp, ticks])]);
      if (o.help) box.append(el('small', { html: o.help }));
      (o.into || ctlCard).append(box);
      const col = { gold: C.gold, steel: C.steel, mint: C.mint, flame: C.flame, violet: C.violet }[o.color || 'gold'];
      inp.style.setProperty('--c', col);
      const S = { el: inp, box, value: +o.value, def: +o.value, key: ukey(o.key || slug(o.label)), tw: [] };
      const frac = x => (x - o.min) / (o.max - o.min);
      const paint = () => { inp.style.setProperty('--f', clamp(frac(S.value), 0, 1)); out.textContent = o.fmt ? o.fmt(S.value) : fmt(S.value); inp.setAttribute('aria-valuetext', out.textContent); };
      const paintTicks = () => { ticks.innerHTML = ''; [[S.def, 'd']].concat(S.tw.map(t => [t, 'p'])).forEach(([val, c]) => { const f = frac(val); if (f > .004 && f < .996 && !(c === 'p' && Math.abs(val - S.def) < 1e-9)) ticks.append(el('i', { class: c, style: '--p:' + f })); }); };
      S.addTick = val => { if (!S.tw.some(t => Math.abs(t - val) < 1e-9)) { S.tw.push(val); paintTicks(); } };
      S.set = (val, quiet) => { S.value = clamp(+val, o.min, o.max); inp.value = S.value; paint(); if (!quiet && o.onInput) o.onInput(S.value); A.redraw(); };
      S.glide = (to, ms = 400) => { if (S._tw) S._tw.cancel(); const st = +o.step; S._tw = tween(() => S.value, x => S.set(st > 0 && x !== to ? +(o.min + Math.round((x - o.min) / st) * st).toFixed(10) : x), clamp(+to, o.min, o.max), ms, ease.cubicInOut); return S._tw; };
      inp.addEventListener('pointerdown', () => S._tw && S._tw.cancel());
      inp.addEventListener('input', () => { if (S._tw) S._tw.cancel(); S.value = +inp.value; paint(); o.onInput && o.onInput(S.value); A.redraw(); });
      ctls[S.key] = { get: () => S.value, set: x => S.set(x), S };
      (o.ticks || []).forEach(S.addTick); paint(); paintTicks(); return S;
    };
    /* A.animateSliders({key: value, ...}, ms): glide sliders (by key or label slug) to new values; snaps under reduced motion */
    A.animateSliders = (map, ms = 450) => Promise.all(Object.keys(map).map(k => { const c = ctls[k]; return c && c.S ? (ms > 0 ? c.S.glide(map[k], ms) : (c.S.set(map[k]), null)) : null; }));
    /* A.presets(label, list, onPick, isOn, {link:[slider, p => value]}): a preset may carry set:{sliderKey: value}, which glides the sliders (glide:false to snap) */
    A.presets = (label, list, onPick, isOn, po = {}) => {
      const box = el('div', { class: 'pg-presets', role: 'group', 'aria-label': label });
      const bs = list.map(p => { const b = el('button', { class: 'pg-btn', type: 'button', 'aria-pressed': 'false', text: p.label, onclick: () => { if (onPick) onPick(p); if (p.set) A.animateSliders(p.set, p.glide === false ? 0 : (p.ms || 450)); A.redraw(); } }); box.append(b); return [b, p]; });
      ctlCard.append(el('div', { class: 'pg-pgroup' }, [label ? el('span', { class: 'pg-plabel', text: label }) : null, box]));   /* label and buttons travel together */
      list.forEach(p => { if (p.set) { const ks = Object.keys(p.set); if (ks.length === 1 && ctls[ks[0]] && ctls[ks[0]].S) ctls[ks[0]].S.addTick(p.set[ks[0]]); } });
      if (po.link) list.forEach(p => po.link[0].addTick(po.link[1](p)));
      const on = isOn || (list.some(p => p.set) ? p => p.set && Object.keys(p.set).every(k => ctls[k] && Math.abs(ctls[k].get() - p.set[k]) < 1e-6 * (1 + Math.abs(p.set[k]))) : null);
      if (on) A.onChange(() => bs.forEach(([b, p]) => b.setAttribute('aria-pressed', String(!!on(p)))));
      return box;
    };
    A.toggle = o => {
      const inp = el('input', { type: 'checkbox' }); inp.checked = !!o.value;
      const lab = el('label', { class: 'pg-toggle' }, [inp, el('span', { html: o.label })]); (o.into || ctlCard).append(lab);
      const T = { el: inp, get value() { return inp.checked; }, set: (b) => { inp.checked = b; o.onInput && o.onInput(b); A.redraw(); } };
      inp.addEventListener('change', () => { o.onInput && o.onInput(inp.checked); A.redraw(); });
      ctls[ukey(o.key || slug(o.label))] = { get: () => inp.checked, set: x => T.set(x === true || x === 1 || x === 'true') };
      return T;
    };
    A.button = (label, fn, o = {}) => { const b = el('button', { class: 'pg-btn ' + (o.cls || ''), type: 'button', html: label, onclick: () => { fn(); A.redraw(); } }); (o.into || ctlCard).append(b); return b; };
    A.buttons = list => { const row = el('div', { class: 'pg-btnrow' }); list.forEach(([l, f, c]) => row.append(el('button', { class: 'pg-btn sm ' + (c || ''), type: 'button', html: l, onclick: () => { f(); A.redraw(); } }))); ctlCard.append(row); return row; };

    /* step player under the figure */
    A.player = o => {
      const P = { k: 0, running: false, doneFns: [], acc: 0 };
      const bStep = el('button', { class: 'pg-btn', type: 'button', html: tr('Step') }), bRun = el('button', { class: 'pg-btn pri', type: 'button', html: tr('▶ Run') });
      const bSkip = el('button', { class: 'pg-btn', type: 'button', html: tr('Skip to end') }), bReset = el('button', { class: 'pg-btn ghost', type: 'button', 'aria-label': tr('Reset'), html: '↺<span class="pg-btxt"> ' + tr('Reset') + '</span>' });
      const lab = el('span', { class: 'pg-step' });
      stageCard.append(el('div', { class: 'pg-player' }, [bStep, bRun, bSkip, bReset, lab]));
      const N = () => Math.max(0, o.n());
      P.set = k => { const n = N(); P.k = clamp(Math.round(k), 0, n); lab.textContent = (o.label ? o.label(P.k, n) : tr('step {k} / {n}', { k: fint(P.k), n: fint(n) })); o.onStep && o.onStep(P.k); A.redraw(); if (P.k >= n && n > 0) { P.stop(); P.doneFns.forEach(f => f()); } };
      P.stop = () => { P.running = false; bRun.innerHTML = tr('▶ Run'); bRun.setAttribute('aria-pressed', 'false'); };
      let lastT = 0;
      function tick(t) {
        if (!P.running) return;
        const dt = Math.min(100, t - lastT); lastT = t; const n = N();
        const rate = o.rate ? o.rate(n) : clamp(n / 4, 2.5, 60);
        P.acc += dt / 1000 * (RM.matches ? Math.min(rate, 3) : rate);
        const s = Math.floor(P.acc); if (s > 0) { P.acc -= s; P.set(P.k + s); }
        if (P.running) requestAnimationFrame(tick);
      }
      P.run = () => { if (P.k >= N()) P.set(0); P.running = true; P.acc = 0.99; lastT = performance.now(); bRun.innerHTML = tr('❚❚ Pause'); bRun.setAttribute('aria-pressed', 'true'); requestAnimationFrame(tick); };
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

    /* missions: predict (number or choice) or goal (reach a state).
       Optional per mission: variant(seed, A) -> {text, answer, tol, choices, correct, hint, explain, setup} for "Try a new one";
       choices[k] may be {t, why}; hint may be an array (a ladder); review: {q, a} saves a review card. */
    A.missions = (list, o = {}) => {
      const ep = String(CFG.episode ?? CFG.id ?? ''), sid = sc.id;
      progress.migrate('pg:' + (CFG.id || location.pathname) + ':' + sid, ep, sid);
      progress.write(d => { epRec(d, ep).counts[sid] = list.length; });
      const stars = Object.assign({}, progress.ep(ep).stars[sid]), R = list.map(() => ({ seed: 0, hints: 0, hinted: false, seen: false }));
      const card = el('section', { class: 'pg-card pg-mission', 'aria-label': tr('Missions') }); missionSlot.append(card);
      let i = 0, phase = 'ask', guess = null, conf = null, outcome = null;
      const head = el('div', { class: 'pg-mhead' }, [el('h2', { text: tr('Missions') })]), starsEl = el('span', { class: 'pg-stars' }); head.append(starsEl);
      const dots = el('div', { class: 'pg-dots', role: 'group', 'aria-label': tr('Choose a mission') });
      const body = el('div', { 'aria-live': 'polite' }); card.append(head, dots, body);
      const T = c => (typeof c === 'string' ? c : c.t), hintsOf = m => (Array.isArray(m.hint) ? m.hint : m.hint ? [m.hint] : []);
      function paintDots() {
        dots.innerHTML = '';
        list.forEach((m, j) => { const s = stars[j] || 0; dots.append(el('button', { type: 'button', class: (j === i ? 'on ' : '') + (s ? 'won' + (s < 1 ? ' half' : '') : ''), 'aria-label': tr('Mission {n}', { n: j + 1 }) + (s >= 1 ? tr(', done') : s ? tr(', done with a half star') : ''), text: s >= 1 ? '★' : s ? '☆' : String(j + 1), onclick: () => go(j) })); });
        let f = 0, h = 0; for (const k in stars) { if (stars[k] >= 1) f++; else if (stars[k] > 0) h++; }
        starsEl.textContent = `★ ${f}${h ? ' ☆ ' + h : ''} / ${list.length}`;
      }
      function eff() {
        const m = list[i], r = R[i]; if (!m.variant || !r.seed) return m;
        if (r.effSeed !== r.seed) {
          const ov = m.variant(r.seed, A) || {}, e = Object.assign({}, m); ['title', 'text', 'hint', 'explain', 'choices', 'choiceMsg', 'review', 'okTitle', 'noTitle', 'setup'].forEach(k => { if (ov[k] !== undefined) e[k] = ov[k]; });
          if (ov.correct !== undefined) e.answer = ov.correct; else if (m.choices && ov.answer !== undefined) e.answer = ov.answer;
          if (m.number && !m.choices && (ov.answer !== undefined || ov.tol !== undefined)) e.number = Object.assign({}, m.number, ov.answer !== undefined ? { answer: ov.answer } : {}, ov.tol !== undefined ? { tol: ov.tol } : {});
          r.eff = e; r.effSeed = r.seed;
        }
        return r.eff;
      }
      function win() {
        const r = R[i], val = r.hinted || r.seen ? .5 : 1, prev = stars[i] || 0, first = !Object.keys(stars).some(k => stars[k] > 0); let big = false;
        if (val > prev) {
          stars[i] = val; progress.write(d => { epRec(d, ep).stars[sid] = Object.assign({}, stars); });
          const e = progress.ep(ep);
          if (!e.allDone && CFG.scenes.every(s => e.counts[s.id] && Object.keys(e.stars[s.id] || {}).filter(k => e.stars[s.id][k] > 0).length >= e.counts[s.id])) { progress.write(d => { epRec(d, ep).allDone = Date.now(); }); big = true; }
          if (big) confetti(true); else if (first) confetti();
          if (HOWN) HOWN();   /* the how-it-works strip shrinks to a chip on the next visit */
        }
        paintDots(); return val;
      }
      function save(m, ok) {
        const rv = m.review || list[i].review; if (!rv) return; const r = R[i];
        progress.saveCard({ ep: +ep || ep, scene: sid, m: i, q: rv.q, a: rv.a, conf, ok: !!ok, revealed: r.seen, hinted: r.hinted, t: Date.now() });
      }
      function go(j) {
        i = clamp(j, 0, list.length); phase = 'ask'; guess = null; conf = null; outcome = null; A._goalBar = null;
        if (i >= list.length) { body.innerHTML = ''; body.append(el('p', { class: 'pg-mtitle', text: tr('Free play') }), el('p', { class: 'pg-mtext', html: o.freeText || tr('All missions tried. Change anything you like and watch what happens.') }), el('div', { class: 'pg-mnav' }, [el('button', { class: 'pg-btn sm', type: 'button', text: tr('↺ Start missions again'), onclick: () => go(0) })])); paintDots(); return; }
        R[i].seed = 0; R[i].hints = 0;
        const m = list[i]; if (m.setup) m.setup(A); render(); paintDots(); A.redraw();
      }
      function tryNew() {
        const r = R[i]; r.seed++; r.hints = 0; r.hinted = false; r.seen = false; phase = 'ask'; guess = null; conf = null; outcome = null;
        const m = eff(); if (list[i].setup) list[i].setup(A); if (m.setup && m.setup !== list[i].setup) m.setup(A);
        render(); paintDots(); A.redraw();
      }
      function render(fb) {
        const m = eff(), r = R[i], hs = hintsOf(m); body.innerHTML = '';
        body.append(el('p', { class: 'pg-mtitle', html: `${i + 1}. ${m.title}` }), el('p', { class: 'pg-mtext', html: m.text }));
        if (m.goal) {
          const bar = el('div', { class: 'pg-goal' }, [el('div', { class: 'bar' }, [el('i')]), el('span', { class: 'gv' })]); body.append(bar);
          A._goalBar = bar;
        } else if (m.choices) {
          const box = el('div', { class: 'pg-choices' });
          m.choices.forEach((c, j) => { const b = el('button', { type: 'button', 'aria-pressed': String(guess === j), html: T(c), onclick: () => { if (phase !== 'ask') return; guess = j; render(); } }); if (phase === 'done') { if (j === m.answer) b.classList.add('right'); else if (j === guess) b.classList.add('wrong'); } box.append(b); });
          body.append(box);
        } else if (m.number) {
          const inp = el('input', { type: 'text', inputmode: 'decimal', 'aria-label': tr('Your guess'), placeholder: m.number.placeholder || tr('your guess'), value: guess ?? '' });
          inp.addEventListener('input', () => { guess = inp.value; }); if (phase !== 'ask') inp.disabled = true;
          inp.addEventListener('keydown', e => { if (e.key === 'Enter') lock(); });
          body.append(el('div', { class: 'pg-answer' }, [inp, m.number.unit ? el('span', { style: 'color:var(--mut)', text: m.number.unit }) : null]));
        }
        if (!m.goal && phase === 'ask') {
          const row = el('div', { class: 'pg-conf', role: 'group', 'aria-label': tr('How sure are you? (optional)') }, [el('span', { text: tr('How sure?') })]);
          [['guess', tr('Guess')], ['think', tr('Think so')], ['sure', tr('Sure')]].forEach(([k, t]) => { const b = el('button', { type: 'button', class: 'pg-cf', 'aria-pressed': String(conf === k), text: t, onclick: () => { conf = conf === k ? null : k; row.querySelectorAll('.pg-cf').forEach(x => x.setAttribute('aria-pressed', String(x.dataset.k === conf))); } }); b.dataset.k = k; row.append(b); });
          body.append(row);
        }
        const f = el('div', { class: 'pg-feedback' + (fb ? ' show ' + fb.cls : '') }); if (fb) f.innerHTML = `<strong>${fb.title}</strong>${fb.msg || ''}${m.explain ? `<div class="pg-explain">${m.explain}</div>` : ''}`;
        const hbox = el('div', { class: 'pg-hints' }), nav = el('div', { class: 'pg-mnav' });
        const addHint = () => hbox.append(el('div', { class: 'pg-hint1', html: `<b>${hs.length > 1 ? tr('Hint {n} of {m}', { n: r.hints, m: hs.length }) : tr('Hint')}</b> ${hs[r.hints - 1]}` }));
        for (let k = 1; k <= r.hints; k++) { const keep = r.hints; r.hints = k; addHint(); r.hints = keep; }
        body.append(f, hbox);
        if (!m.goal && phase === 'ask') nav.append(el('button', { class: 'pg-btn pri', type: 'button', text: m.run ? tr('Lock in & run') : tr('Lock in my answer'), onclick: lock }));
        if (phase === 'running') nav.append(el('span', { style: 'color:var(--mut);align-self:center', text: tr('Watch the figure…') }));
        if (phase === 'done' || (m.goal && (stars[i] || r.seen))) nav.append(el('button', { class: 'pg-btn pri', type: 'button', text: i + 1 < list.length ? tr('Next mission →') : tr('Finish'), onclick: () => go(i + 1) }));
        if (phase === 'done' && list[i].variant && outcome !== 'ok') nav.append(el('button', { class: 'pg-btn sm', type: 'button', text: tr('Try a new one'), onclick: tryNew }));
        if (phase === 'ask' && !(m.goal && stars[i])) nav.append(el('button', { class: 'pg-btn ghost sm', type: 'button', text: tr('Show me the answer'), onclick: () => reveal(true) }));
        if (phase === 'ask' && r.hints < hs.length) { const hb = el('button', { class: 'pg-btn ghost sm', type: 'button', text: r.hints ? tr('Next hint') : tr('Hint') }); hb.onclick = () => { r.hints++; r.hinted = true; addHint(); if (r.hints >= hs.length) hb.remove(); else hb.textContent = tr('Next hint'); }; nav.append(hb); }
        body.append(nav);
      }
      function lock() {
        const m = eff();
        if (m.choices && guess === null) { render({ cls: 'info', title: tr('Pick one first.') }); return; }
        if (m.number && (guess === null || String(guess).trim() === '' || isNaN(readNum(guess)))) { render({ cls: 'info', title: tr('Type a number first.') }); return; }
        if (m.run && A.player_) { phase = 'running'; render(); const P = A.player_; const once = () => { P.doneFns = P.doneFns.filter(x => x !== once); reveal(); }; P.onDone(once); P.reset(); P.run(); }
        else reveal();
      }
      /* reveal(): check the locked answer. reveal(true): "Show me the answer" (counts as revealed, never as a win) */
      function reveal(shown) {
        const m = eff(), r = R[i]; let ok, msg = '';
        if (shown) {
          r.seen = true;
          if (m.goal) { save(m, false); render({ cls: 'info', title: tr('One way to do it.'), msg: '' }); return; }
          phase = 'done'; outcome = 'shown';
          if (m.choices) msg = `${tr('The answer:')} <b>${T(m.choices[m.answer])}</b>.`;
          else { const a = typeof m.number.answer === 'function' ? m.number.answer(A) : m.number.answer; msg = tr('The answer is {a}.', { a: fmt(a, 6) + (m.number.unit ? ' ' + m.number.unit : '') }); }
          save(m, false); render({ cls: 'info', title: tr('Here is the answer.'), msg }); return;
        }
        phase = 'done'; let extra = '';
        if (m.choices) { ok = guess === m.answer; msg = m.choiceMsg ? m.choiceMsg(guess) : ''; const c = m.choices[guess]; if (!ok && c && c.why) extra += `<div class="pg-why">${c.why}</div>`; }
        else { const g = readNum(guess), a = typeof m.number.answer === 'function' ? m.number.answer(A) : m.number.answer, tol = m.number.tol ?? Math.max(Math.abs(a) * 0.05, 1e-9); ok = Math.abs(g - a) <= tol; msg = tr('You said {g}.', { g: fmt(g) }) + ' ' + tr('The answer is {a}.', { a: fmt(a, 6) + (m.number.unit ? ' ' + m.number.unit : '') }); if (!ok) { const d = farOff(g, a, tol); if (d) extra += `<div class="pg-diag">${d}</div>`; } }
        outcome = ok ? 'ok' : 'no';
        if (!ok && conf === 'sure') extra += '<div class="pg-sure">' + tr('Sure and wrong: this is the one worth remembering.') + '</div>';
        let title = ok ? (m.okTitle || tr('Spot on! ★')) : (m.noTitle || tr('Not quite.'));
        if (ok) { const val = win(); if (val < 1) { title = title.includes('★') ? title.replace('★', '☆') : title + ' ☆'; extra += '<div class="pg-diag">' + tr('Half a star, because a hint or the answer came first. A new try earns the full one.') + '</div>'; } }
        save(m, ok); render({ cls: ok ? 'ok' : 'no', title, msg: msg + extra });
      }
      A.onChange(() => {
        if (i >= list.length) return; const m = eff(); if (!m || !m.goal) return;
        const r = m.goal(A), p = typeof r === 'object' ? r : { done: !!r, progress: r ? 1 : 0 };
        if (A._goalBar) { A._goalBar.querySelector('i').style.width = Math.round(clamp(p.progress ?? (p.done ? 1 : 0), 0, 1) * 100) + '%'; A._goalBar.querySelector('.gv').textContent = p.label || ''; }
        if (p.done && phase !== 'done') { phase = 'done'; outcome = 'ok'; const val = win(); save(m, true); let title = m.okTitle || tr('You did it! ★'); if (val < 1) title = title.includes('★') ? title.replace('★', '☆') : title + ' ☆'; render({ cls: 'ok', title, msg: (p.msg || '') + (val < 1 ? '<div class="pg-diag">' + tr('Half a star, because a hint or the answer came first.') + '</div>' : '') }); A._goalBar = null; }
      });
      readyFns.push(() => go(0));
      A.reveal = () => reveal();
      A._mission = { get: () => i, go, n: () => list.length };
      return { go };
    };
    return A;
  }

  return { start, tr, lang: LANG, num, C, fmt, fint, clamp, lerp, ease, el, v, view, grid, path, curve, dot, text, arrow, callout, ramp, rampRGB, heat, surface, ghostStore, tween, confetti, roundRect, store, progress, RM, version: 2 };
})();
