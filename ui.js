// Small shared helpers: responsive SVG charts, tooltips and number formats.
const $ = s => document.querySelector(s), D = window.D, charts = [];
const r1 = v => Math.round(v * 10) / 10, nf = v => Math.round(v).toLocaleString('en-US');
const scale = (a, b, c, d) => v => c + (v - a) / (b - a) * (d - c);
const css = n => getComputedStyle(document.documentElement).getPropertyValue('--' + n).trim();
const [A, B, INK, MID, LINE, CARD] = ['a', 'b', 'ink', 'mid', 'line', 'card'].map(css);
function chart(sel, draw, label) {            // draw(width, height) returns SVG markup; redrawn on resize
  const box = $(sel), svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('role', 'img'); svg.setAttribute('aria-label', label || ''); box.append(svg);
  const go = () => { const w = box.clientWidth, h = box.clientHeight; if (w && h) { svg.setAttribute('viewBox', `0 0 ${w} ${h}`); svg.innerHTML = draw(w, h) } };
  new ResizeObserver(go).observe(box); charts.push(go); return go;
}
const redraw = () => charts.forEach(f => f());
const T = (x, y, t, o = '') => `<text x="${x}" y="${y}" ${o}>${t}</text>`;
const tip = document.createElement('div'); tip.id = 'tip'; document.body.append(tip);
addEventListener('pointermove', e => {
  const t = e.target.closest?.('[data-t]'); if (!t) return void (tip.style.opacity = 0);
  tip.textContent = t.dataset.t; tip.style.opacity = 1;
  tip.style.left = Math.min(e.clientX + 14, innerWidth - tip.offsetWidth - 8) + 'px';
  tip.style.top = (e.clientY + tip.offsetHeight + 24 > innerHeight ? e.clientY - tip.offsetHeight - 10 : e.clientY + 16) + 'px';
});
function pills(sel, items, on, start = 0) {   // a row of toggle buttons
  const box = $(sel); box.innerHTML = items.map((t, i) => `<button class="pill" type="button" aria-pressed="${i === start}">${t}</button>`).join('');
  [...box.children].forEach((b, i) => b.onclick = () => { [...box.children].forEach(c => c.setAttribute('aria-pressed', c === b)); on(i) });
}
