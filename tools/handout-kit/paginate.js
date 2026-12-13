/* Lay the handout's blocks out on Letter pages (used by tools/handout_render.py before printing).

   #flow holds the blocks in reading order. Each block goes on the current page; when it does not fit:
   - blocks marked data-keep (section heads) move with it, so no heading is left alone at a page foot;
   - the page's last card takes the leftover height, so a page ends in writing space, not in a blank gap:
     a designated box (data-grow="yes") takes it all; otherwise the card's last dot grid; a card with only
     ruled lines grows its last ruled block by at most its own height (60px at least) and puts the rest in a
     "work" dot grid at the card's end; data-grow="no" never grows;
   - a markdown table (table.md) wider than its column is set tighter, step by step, until it fits;
   - the block starts the next page. data-break="page" always starts a new page (the Answers).
   - a worksheet page left with no writing box and a gap over 1.2in gets a ruled notes box.
   After layout it fills the cross-references (answers page, "answer p. N", "problem on p. N") and checks
   that every figure label prints at 7pt or more.
   A block taller than an empty page is reported in errors (the build fails); nothing is cut silently.
   Returns {pages, errors, answers_page}. */
window.paginate = async function () {
  await document.fonts.ready;
  const flow = document.getElementById('flow');
  const tpl = document.getElementById('page-tpl');
  const blocks = [...flow.children];
  const pages = [], errors = [];
  let col = null;
  const used = c => { const l = c.lastElementChild; return l ? l.getBoundingClientRect().bottom - c.getBoundingClientRect().top : 0; };
  const over = c => used(c) > c.clientHeight + 0.5 || c.scrollWidth > c.clientWidth + 0.5;
  const newPage = () => {
    const pg = tpl.content.firstElementChild.cloneNode(true);
    if (!pages.length && blocks[0] && blocks[0].dataset.block === 'band') pg.querySelector('.run').remove();
    document.body.appendChild(pg); pages.push(pg); col = pg.querySelector('.col');
  };
  const left = c => Math.floor(c.clientHeight - used(c) - 2);
  const grow = c => {
    // the box that takes the page's leftover height: from the last card's own boxes (else the page's),
    // a designated one first; else the last dot grid, then the last ruled block; a box beside a table
    // (in a .wrow) only when the card has none outside a row
    const all = [...c.querySelectorAll('[data-grow]')];
    const lastCard = c.lastElementChild;
    const own = all.filter(e => lastCard && lastCard.contains(e));
    const pool = (own.length ? own : all).filter(e => e.dataset.grow !== 'no');
    const desig = pool.filter(e => e.dataset.grow === 'yes');
    const flat = pool.filter(e => !e.closest('.wrow'));
    const pick = xs => xs.filter(e => e.classList.contains('ws')).pop() || xs.pop();
    const ws = desig.pop() || pick(flat) || pick(pool);
    if (!ws) return;
    let extra = left(c);
    if (extra <= 0) return;
    const h0 = ws.getBoundingClientRect().height;
    if (ws.classList.contains('ruled') && ws.dataset.grow !== 'yes') {
      // ruled lines grow by at most their own height (2 lines at least), in whole lines; the rest of the
      // page becomes a dot grid for working at the end of the card
      const add = Math.min(extra, Math.max(60, h0));
      ws.style.height = (h0 + Math.floor(add / 30) * 30) + 'px';
      const rest = left(c) - 10;
      const host = ws.closest('.work');
      if (rest >= 48 && host) {
        const box = document.createElement('div');
        box.className = 'ws'; box.dataset.label = window.REF_LABELS.work; box.style.height = rest + 'px';
        host.appendChild(box);
        if (over(c)) host.removeChild(box);
      }
      return;
    }
    ws.style.height = (h0 + extra) + 'px';
  };
  // a markdown table wider than its box: tighter padding, then smaller type, then wrapping inside cells
  const fitTables = b => b.querySelectorAll('table.md').forEach(t => {
    const box = t.parentElement;
    for (let k = 1; k <= 3 && t.getBoundingClientRect().width > box.clientWidth + 0.5; k++) t.dataset.fit = k;
  });
  const label = b => (b.id || b.querySelector('h2,h3,b')?.textContent || b.className).slice(0, 60);
  // a worksheet page with no writing box of its own (page 1 when the first problem does not fit under the
  // worked example) ends in a ruled notes box instead of a blank gap, when the gap is worth it (> 1.2in)
  const notes = c => {
    if (!document.body.classList.contains('worksheet') || c.querySelector('[data-grow],[data-answers],[data-ans]')) return;
    if (c.clientHeight - used(c) < 115) return;
    const box = document.createElement('div');
    box.className = 'notes-box';
    box.innerHTML = `<div class="work-lead">${window.REF_LABELS.notes}</div><div class="ruled" data-grow="yes" style="height:60px"></div>`;
    c.appendChild(box);
    if (over(c)) c.removeChild(box);
  };
  const close = c => { notes(c); grow(c); };
  newPage();
  for (const b of blocks) {
    if (b.dataset.break === 'page' && col.children.length) { close(col); newPage(); }
    col.appendChild(b);
    fitTables(b);
    if (!over(col)) continue;
    const carry = [b];
    col.removeChild(b);
    while (col.lastElementChild && col.lastElementChild.dataset.keep !== undefined) carry.unshift(col.removeChild(col.lastElementChild));
    if (col.children.length) { close(col); newPage(); }
    carry.forEach(x => { col.appendChild(x); fitTables(x); });
    if (over(col)) errors.push('too tall for one page: ' + label(b));
  }
  grow(col);
  flow.remove();
  // writing grids as real vector marks (CSS gradient or image backgrounds print as low-resolution tiles)
  const NS = 'http://www.w3.org/2000/svg';
  document.querySelectorAll('.ws, .ruled').forEach(box => {
    const w = box.clientWidth, h = box.clientHeight, d = [];
    if (box.classList.contains('ws')) {           // dot grid, 20px pitch, centred in the box
      const ox = (w % 20) / 2 + 10, oy = (h % 20) / 2 + 10;
      for (let y = oy; y < h - 4; y += 20) for (let x = ox; x < w - 4; x += 20) d.push(`M${x} ${y}h0`);
    } else {                                       // ruled lines every 30px
      for (let y = 29.5; y <= h; y += 30) d.push(`M0 ${y}H${w}`);
    }
    const svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('class', 'grid'); svg.setAttribute('viewBox', `0 0 ${w} ${h}`); svg.setAttribute('aria-hidden', 'true');
    const path = document.createElementNS(NS, 'path');
    path.setAttribute('d', d.join(''));
    if (box.classList.contains('ws')) { path.setAttribute('stroke', '#9DA9B8'); path.setAttribute('stroke-width', '1.7'); path.setAttribute('stroke-linecap', 'round'); }
    else { path.setAttribute('stroke', '#B3BECB'); path.setAttribute('stroke-width', '0.9'); }
    svg.appendChild(path); box.prepend(svg);
  });
  pages.forEach((pg, i) => { pg.querySelector('.pno').textContent = window.PAGE_LABEL.replace('{p}', i + 1).replace('{n}', pages.length); });
  const pageOf = el => el ? pages.findIndex(p => p.contains(el)) + 1 : 0;
  const ansPage = pageOf(document.querySelector('[data-answers]'));
  document.querySelectorAll('[data-answers-page]').forEach(e => { e.textContent = ansPage; });
  // cross-references: each problem names its answer's page, each answer its problem's page
  document.querySelectorAll('[data-ref-ans]').forEach(e => {
    const p = pageOf(document.querySelector(`[data-ans="${e.dataset.refAns}"]`));
    if (p) e.textContent = window.REF_LABELS.ans.replace('{p}', p); else e.remove();
  });
  // a problem that shares a figure printed with an earlier problem ("problem:N-M"): name that page
  document.querySelectorAll('[data-ref-fig]').forEach(e => {
    const p = pageOf(document.getElementById('p' + e.dataset.refFig));
    e.textContent = window.REF_LABELS.fig.replace('{n}', e.dataset.refFig).replace('{p}', p || '?');
  });
  document.querySelectorAll('[data-ref-prob]').forEach(e => {
    const p = pageOf(document.getElementById('p' + e.dataset.refProb));
    if (p) e.textContent = window.REF_LABELS.prob.replace('{p}', p); else e.remove();
  });
  // figure labels must print at 7pt or more: font size x (printed width / viewBox width), in pt
  pages.forEach((pg, i) => pg.querySelectorAll('svg.fig-svg').forEach(svg => {
    const vb = svg.viewBox && svg.viewBox.baseVal;
    if (!vb || !vb.width) return;
    const r = svg.getBoundingClientRect();
    const k = Math.min(r.width / vb.width, vb.height ? r.height / vb.height : Infinity);   // the scale that prints (meet)
    let min = Infinity, what = '';
    svg.querySelectorAll('text').forEach(t => {
      const pt = parseFloat(getComputedStyle(t).fontSize) * k * 0.75;
      if (pt < min) { min = pt; what = t.textContent; }
    });
    if (min < 6.95) errors.push(`page ${i + 1}: a figure label prints at ${min.toFixed(1)}pt (under 7pt): "${what.slice(0, 30)}" in ${svg.getAttribute('aria-label').slice(0, 50)}`);
  }));
  // anything wider than its column, anywhere
  pages.forEach((pg, i) => pg.querySelectorAll('.col *').forEach(e => {
    const r = e.getBoundingClientRect(), c = e.closest('.col').getBoundingClientRect();
    if (r.width && (r.right > c.right + 1 || r.left < c.left - 1)) errors.push(`page ${i + 1}: ${e.tagName.toLowerCase()}.${e.className} is wider than the column`);
  }));
  return { pages: pages.length, errors: [...new Set(errors)], answers_page: ansPage };
};
