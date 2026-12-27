// temblar.js — pasa un dibujo del kit (cadena SVG) a trazos con el temblor de la tinta de los vídeos, ya calculado en la geometría.
// En los vídeos el temblor es un filtro (feTurbulence + feDisplacementMap); en la web un filtro por dibujo pesa y en Safari se ve borroso.
(() => {
  const NS = 'http://www.w3.org/2000/svg';
  // ruido de gradiente, dos octavas, como el filtro «rough» (frecuencia 0,013)
  const P = []; { let s = 4 * 9301 + 49297; const r = () => (s = (s * 9301 + 49297) % 233280) / 233280; const a = [...Array(256).keys()]; for (let i = 255; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } for (let i = 0; i < 512; i++) P[i] = a[i & 255]; }
  const fade = t => t * t * t * (t * (t * 6 - 15) + 10), mz = (a, b, t) => a + (b - a) * t;
  const gr = (h, x, y) => { const a = h / 256 * Math.PI * 2; return Math.cos(a) * x + Math.sin(a) * y; };
  const n1 = (x, y) => { const X = Math.floor(x) & 255, Y = Math.floor(y) & 255, u = x - Math.floor(x), v = y - Math.floor(y), A = P[X] + Y, B = P[X + 1] + Y; return mz(mz(gr(P[A], u, v), gr(P[B], u - 1, v), fade(u)), mz(gr(P[A + 1], u, v - 1), gr(P[B + 1], u - 1, v - 1), fade(u)), fade(v)); };
  const ruido = (x, y, k) => n1(x + k * 37.3, y + k * 91.7) + 0.5 * n1(x * 2 + k * 11.1, y * 2 + k * 5.3);
  const ident = [1, 0, 0, 1, 0, 0], mul = (a, b) => [a[0] * b[0] + a[2] * b[1], a[1] * b[0] + a[3] * b[1], a[0] * b[2] + a[2] * b[3], a[1] * b[2] + a[3] * b[3], a[0] * b[4] + a[2] * b[5] + a[4], a[1] * b[4] + a[3] * b[5] + a[5]];
  // trocea un path en subtrazos de puntos (conserva las esquinas)
  function puntos(d, paso) {
    const tk = d.match(/[a-zA-Z]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?/g) || [], subs = []; let i = 0, c = '', x = 0, y = 0, sx = 0, sy = 0, cur = null, px = 0, py = 0, pc = '';
    const num = () => parseFloat(tk[i++]), add = (X, Y) => cur.p.push([X, Y]);
    const recta = (X, Y) => { const L = Math.hypot(X - x, Y - y), n = Math.max(1, Math.round(L / paso)); for (let k = 1; k <= n; k++) add(x + (X - x) * k / n, y + (Y - y) * k / n); x = X; y = Y; };
    const curva = (f, L, mn = 4) => { const n = Math.max(mn, Math.round(L / (paso * 0.6))); for (let k = 1; k <= n; k++) { const q = f(k / n); add(q[0], q[1]); } };
    while (i < tk.length) {
      if (/[a-zA-Z]/.test(tk[i])) c = tk[i++]; const r = c === c.toLowerCase(), C = c.toUpperCase(), ox = r ? x : 0, oy = r ? y : 0;
      if (C === 'M') { x = ox + num(); y = oy + num(); sx = x; sy = y; cur = { p: [[x, y]], z: false }; subs.push(cur); c = r ? 'l' : 'L'; }
      else if (C === 'Z') { recta(sx, sy); cur.z = true; cur.p.pop(); if (!cur.p.length) cur.p.push([sx, sy]); const nx = sx, ny = sy; if (i < tk.length && !/[mM]/.test(tk[i])) { cur = { p: [[nx, ny]], z: false }; subs.push(cur); } }
      else if (C === 'L') recta(ox + num(), oy + num());
      else if (C === 'H') recta(ox + num(), y);
      else if (C === 'V') recta(x, oy + num());
      else if (C === 'C' || C === 'S') { let x1, y1; if (C === 'C') { x1 = ox + num(); y1 = oy + num(); } else { x1 = /[cs]/i.test(pc) ? 2 * x - px : x; y1 = /[cs]/i.test(pc) ? 2 * y - py : y; } const x2 = ox + num(), y2 = oy + num(), X = ox + num(), Y = oy + num(), x0 = x, y0 = y; curva(t => { const u = 1 - t; return [u * u * u * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t * t * t * X, u * u * u * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t * t * t * Y]; }, Math.hypot(x1 - x0, y1 - y0) + Math.hypot(x2 - x1, y2 - y1) + Math.hypot(X - x2, Y - y2)); px = x2; py = y2; x = X; y = Y; }
      else if (C === 'Q' || C === 'T') { let x1, y1; if (C === 'Q') { x1 = ox + num(); y1 = oy + num(); } else { x1 = /[qt]/i.test(pc) ? 2 * x - px : x; y1 = /[qt]/i.test(pc) ? 2 * y - py : y; } const X = ox + num(), Y = oy + num(), x0 = x, y0 = y; curva(t => { const u = 1 - t; return [u * u * x0 + 2 * u * t * x1 + t * t * X, u * u * y0 + 2 * u * t * y1 + t * t * Y]; }, Math.hypot(x1 - x0, y1 - y0) + Math.hypot(X - x1, Y - y1)); px = x1; py = y1; x = X; y = Y; }
      else if (C === 'A') { let rx = Math.abs(num()), ry = Math.abs(num()); const ph = num() * Math.PI / 180; let fa, fs; { const t = tk[i]; if (t.length > 1 && /^[01][01]/.test(t)) { fa = +t[0]; fs = +t[1]; const rest = t.slice(2); if (rest) tk[i] = rest; else i++; } else { fa = num(); const u = tk[i]; if (u.length > 1 && /^[01](?=[\d.-])/.test(u) && !/^[01]\./.test(u)) { fs = +u[0]; tk[i] = u.slice(1); } else fs = num(); } } const X = ox + num(), Y = oy + num(), x0 = x, y0 = y;
        const co = Math.cos(ph), se = Math.sin(ph), dx = (x0 - X) / 2, dy = (y0 - Y) / 2, x1 = co * dx + se * dy, y1 = -se * dx + co * dy; const la = x1 * x1 / (rx * rx) + y1 * y1 / (ry * ry); if (la > 1) { rx *= Math.sqrt(la); ry *= Math.sqrt(la); }
        const q = Math.max(0, (rx * rx * ry * ry - rx * rx * y1 * y1 - ry * ry * x1 * x1) / (rx * rx * y1 * y1 + ry * ry * x1 * x1)), s = (fa === fs ? -1 : 1) * Math.sqrt(q), cx1 = s * rx * y1 / ry, cy1 = -s * ry * x1 / rx, cx = co * cx1 - se * cy1 + (x0 + X) / 2, cy = se * cx1 + co * cy1 + (y0 + Y) / 2, a0 = Math.atan2((y1 - cy1) / ry, (x1 - cx1) / rx); let da = Math.atan2((-y1 - cy1) / ry, (-x1 - cx1) / rx) - a0; if (fs && da < 0) da += 2 * Math.PI; if (!fs && da > 0) da -= 2 * Math.PI;
        curva(t => { const a = a0 + da * t; return [cx + rx * Math.cos(a) * co - ry * Math.sin(a) * se, cy + rx * Math.cos(a) * se + ry * Math.sin(a) * co]; }, Math.abs(da) * (rx + ry) / 2 + 2, Math.max(3, Math.ceil(Math.abs(da) / 0.42))); x = X; y = Y; }
      pc = c;
    }
    return subs;
  }
  const n = (el, a, d = 0) => { const v = el.getAttribute(a); return v == null || v === '' ? d : parseFloat(v); };
  function dDe(el) {
    const t = el.tagName;
    if (t === 'path') return el.getAttribute('d') || '';
    if (t === 'rect') { const x = n(el, 'x'), y = n(el, 'y'), w = n(el, 'width'), h = n(el, 'height'), r = Math.min(n(el, 'rx'), w / 2, h / 2); return r > 0.3 ? `M${x + r},${y} H${x + w - r} A${r},${r} 0 0 1 ${x + w},${y + r} V${y + h - r} A${r},${r} 0 0 1 ${x + w - r},${y + h} H${x + r} A${r},${r} 0 0 1 ${x},${y + h - r} V${y + r} A${r},${r} 0 0 1 ${x + r},${y} Z` : `M${x},${y} H${x + w} V${y + h} H${x} Z`; }
    if (t === 'circle' || t === 'ellipse') { const x = n(el, 'cx'), y = n(el, 'cy'), a = t === 'circle' ? n(el, 'r') : n(el, 'rx'), b = t === 'circle' ? n(el, 'r') : n(el, 'ry'); return `M${x - a},${y} A${a},${b} 0 0 1 ${x + a},${y} A${a},${b} 0 0 1 ${x - a},${y} Z`; }
    if (t === 'line') return `M${n(el, 'x1')},${n(el, 'y1')} L${n(el, 'x2')},${n(el, 'y2')}`;
    return '';
  }
  const r1 = v => { const s = (Math.round(v * 10) / 10).toString(); return s.replace(/^(-?)0\./, '$1.'); };
  const par = (a, b) => { const A = r1(a), B = r1(b); return A + (B[0] === '-' ? '' : ' ') + B; };
  window.temblar = (svg, o = {}) => {
    const { amp = 3.4, frec = 0.013, paso = 11, pref = 'd' } = o;
    const host = document.createElementNS(NS, 'svg'); host.innerHTML = svg; document.body.appendChild(host);
    const mv = (x, y) => [x + amp * 0.62 * ruido(x * frec, y * frec, 1), y + amp * 0.62 * ruido(x * frec, y * frec, 2)];
    const trazo = (d, m) => { let s = ''; for (const sub of puntos(d, paso / Math.max(0.2, Math.sqrt(Math.abs(m[0] * m[3] - m[1] * m[2]))))) { let ux = 0, uy = 0, pri = true; sub.p.forEach((q, i) => { const X = m[0] * q[0] + m[2] * q[1] + m[4], Y = m[1] * q[0] + m[3] * q[1] + m[5], [a, b] = mv(X, Y), A = Math.round(a * 10) / 10, B = Math.round(b * 10) / 10; if (!i) s += 'M' + par(A, B); else { const dx = A - ux, dy = B - uy; if (Math.abs(dx) < 0.05 && Math.abs(dy) < 0.05) return; s += (pri ? 'l' : (r1(dx)[0] === '-' ? '' : ' ')) + par(dx, dy); pri = false; } ux = A; uy = B; }); if (sub.z) s += 'z'; } return s; };
    const mat = el => { const b = el.transform && el.transform.baseVal.consolidate(); return b ? [b.matrix.a, b.matrix.b, b.matrix.c, b.matrix.d, b.matrix.e, b.matrix.f] : ident; };
    let defs = ''; const HER = ['fill', 'stroke', 'stroke-width', 'opacity', 'fill-opacity', 'stroke-dasharray', 'stroke-dashoffset', 'stroke-linecap', 'stroke-linejoin', 'fill-rule'];
    function lee(el, her) { const a = Object.assign({}, her); HER.forEach(k => { const v = el.getAttribute(k); if (v != null && k !== 'opacity') a[k] = v; }); return a; }
    function anda(el, m, her) {
      let out = '', lista = [];
      const suelta = () => { lista.forEach(l => { out += `<path d="${l.d}"${l.at}/>`; }); lista = []; };
      const mete = (d, at) => { const u = lista[lista.length - 1]; if (u && u.at === at && /fill="none"/.test(at) && !/opacity/.test(at)) u.d += d; else lista.push({ d, at }); };
      let gotas = {};
      const sueltaGotas = () => { for (const k in gotas) { const [w, col, op] = k.split('|'); lista.push({ d: gotas[k], at: ` fill="none" stroke="${col}" stroke-width="${w}" stroke-linecap="round"${op !== '1' ? ` opacity="${op}"` : ''}` }); } gotas = {}; };
      for (const h of [...el.children]) {
        const t = h.tagName; if (t === 'defs' || t === 'filter' || t === 'pattern') continue;
        const mm = mul(m, mat(h)), op = h.getAttribute('opacity'), esc = Math.sqrt(Math.abs(mm[0] * mm[3] - mm[1] * mm[2]));
        if (t === 'clipPath') { let d = ''; for (const q of h.children) d += trazo(dDe(q), mul(mm, mat(q))); defs += `<clipPath id="${pref}${h.id}"><path d="${d}"/></clipPath>`; continue; }
        if (t === 'g' || t === 'svg') {
          const cl = h.getAttribute('clip-path'), cla = h.getAttribute('class'), id = h.getAttribute('id'), dt = [...h.attributes].filter(a => a.name.startsWith('data-') || a.name === 'style').map(a => ` ${a.name}="${a.value}"`).join('');
          sueltaGotas(); const dentro = anda(h, mm, lee(h, her)); if (!dentro) continue;
          const ab = (op ? ` opacity="${op}"` : '') + (cl ? ` clip-path="${cl.replace(/#([^)"']+)/, (_, x) => '#' + pref + x)}"` : '') + (cla ? ` class="${cla}"` : '') + (id ? ` id="${id}"` : '') + dt;
          suelta(); out += ab ? `<g${ab}>${dentro}</g>` : dentro; continue;
        }
        const a = lee(h, her);
        if (t === 'text') { sueltaGotas(); suelta(); const c = h.cloneNode(true); if (mm !== ident) c.setAttribute('transform', `matrix(${mm.map(v => Math.round(v * 1000) / 1000).join(' ')})`); c.removeAttribute('xmlns'); out += c.outerHTML.replace(` xmlns="${NS}"`, ''); continue; }
        // punteado: círculos diminutos sin contorno → un solo trazo de puntos
        if (t === 'circle' && !a.stroke && n(h, 'r') * esc < 3.4) { const r = Math.max(0.8, Math.round(n(h, 'r') * esc * 2.5) / 2.5 * 2), k = [Math.round(r * 10) / 10, a.fill || '#000', op || 1].join('|'), x = n(h, 'cx'), y = n(h, 'cy'); gotas[k] = (gotas[k] || '') + 'M' + par(mm[0] * x + mm[2] * y + mm[4], mm[1] * x + mm[3] * y + mm[5]) + 'h0'; continue; }
        sueltaGotas();
        const d = trazo(dDe(h), mm); if (!d) continue; let at = '';
        const cla = h.getAttribute('class'); if (cla) at += ` class="${cla}"`;
        const id = h.getAttribute('id'); if (id) at += ` id="${id}"`;
        at += ` fill="${a.fill == null ? '#000' : a.fill}"`; if (a.stroke && a.stroke !== 'none') { at += ` stroke="${a.stroke}" stroke-width="${r1((parseFloat(a['stroke-width']) || 1) * esc)}"`; if (a['stroke-dasharray'] && a['stroke-dasharray'] !== 'none') at += ` stroke-dasharray="${a['stroke-dasharray'].split(/[ ,]+/).map(v => r1(v * esc)).join(' ')}"`; }
        if (a['fill-opacity']) at += ` fill-opacity="${a['fill-opacity']}"`; if (a['fill-rule']) at += ` fill-rule="${a['fill-rule']}"`; if (op) at += ` opacity="${op}"`;
        mete(d, at);
      }
      sueltaGotas(); suelta(); return out;
    }
    const cuerpo = anda(host, ident, {}); host.remove();
    return (defs ? `<defs>${defs}</defs>` : '') + `<g stroke-linecap="round" stroke-linejoin="round">${cuerpo}</g>`;
  };
  window.ruidoT = ruido;
})();
