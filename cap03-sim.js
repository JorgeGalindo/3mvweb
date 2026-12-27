/* Cap. 03.a · simulador del cuánto.
   Modelo:
     - año 0 = 2026 (punto de partida del simulador)
     - déficit pasado básico = 739.000 (brief EsadeEcPol, abr 2026)
     - demanda nueva D(t) decae linealmente desde 250.000/año en t=0 hasta 0 en t = 26 años. En vez del corte abrupto
       en 2039, un descenso suave hasta plana. La demanda acumulada total sigue siendo ~3,25M (= 250.000 · 26 / 2).
     - oferta = X viv/año (slider, X ∈ [60.000, 450.000])
     - necesidad acumulada N(t) = 739 + 250·t − (250/52)·t² para t ≤ 26; N(t) = 739 + 3.250 = 3.989 para t ≥ 26.
     - "brecha cerrada" cuando construido ≥ necesidad
     - objetivo simbólico del libro: 3 M de viviendas terminadas. */
const DEFICIT0 = 739000, DEMANDA0 = 250000, T_DECAY = 26, BETA = DEMANDA0 / (2 * T_DECAY);
const NEED_MAX = DEFICIT0 + DEMANDA0 * T_DECAY / 2;   // 3.989.000
const RITMO_ACTUAL = 95000, OBJETIVO_LIBRO = 3_000_000, ANYO0 = 2026, T_MAX = 44, VIV_MAX = 5_000_000;

const necesidadEn = t => t <= 0 ? DEFICIT0 : t >= T_DECAY ? NEED_MAX : DEFICIT0 + DEMANDA0 * t - BETA * t * t;
/* año en el que lo construido alcanza a la necesidad: en el tramo curvo, la raíz positiva; en el plano, 3.989/X */
function aniosCierre(X) {
  if (X <= 0) return Infinity;
  const t = (DEMANDA0 - X + Math.sqrt((DEMANDA0 - X) ** 2 + 4 * BETA * DEFICIT0)) / (2 * BETA);
  return t > 0 && t <= T_DECAY ? t : NEED_MAX / X;
}
const aniosTres = X => X > 0 ? OBJETIVO_LIBRO / X : Infinity;

const TEXTOS = {
  es: { num: 'es-ES', fuera: 'fuera de rango', cierre: (t, a) => `cierre en ${t} a · ${a}` },
  en: { num: 'en-US', fuera: 'out of range', cierre: (t, a) => `closes in ${t} y · ${a}` },
  ca: { num: 'ca-ES', fuera: 'fora de rang', cierre: (t, a) => `tancament en ${t} a · ${a}` },
};

const raiz = document.querySelector('[data-cap03-sim]');
if (raiz) {
  const T = TEXTOS[document.documentElement.lang] || TEXTOS.es, fmt = new Intl.NumberFormat(T.num);
  const $ = s => raiz.querySelector(s);
  const svg = $('[data-sim-svg]'), D = svg.dataset, control = $('[data-slider]');
  const TINTA = '#161616', bandera = new URL('assets/tinta/bandera.svg', import.meta.url).href;
  const anyos = t => !isFinite(t) ? '∞' : t < 1 ? t.toFixed(1) : String(Math.round(t));
  /* un poco de pulso en las líneas, siempre el mismo */
  const pulso = (i, s) => Math.sin(i * 1.7 + s) * .8 + Math.sin(i * .73 + s * 2.1) * .7;
  const linea = (f, a, b, paso, s) => { const n = Math.max(2, Math.ceil((b - a) / paso)); return 'M' + Array.from({ length: n + 1 }, (_, i) => { const x = a + (b - a) * i / n; return `${x.toFixed(1)},${(f(x) + pulso(i, s)).toFixed(1)}`; }).join('L'); };
  const rotulo = (s, x, y, fondo, color = '#fff', ancla = 'start', c = 15) => {
    const w = s.length * c * .6 + c * 1.1, h = c * 1.75, X = ancla === 'end' ? x - w : x;
    return `<path d="M${X},${y - h * .7}l${w},${-h * .04}l-1,${h}l${1 - w},${h * .03}z" fill="${fondo}"/><text x="${X + c * .55}" y="${y}" font-size="${c}" fill="${color}">${s}</text>`;
  };

  function dibuja() {
    const W = svg.clientWidth || 1104, ch = W < 620, H = ch ? 356 : 470, X = +control.value;
    const y0 = H - 34, alto = y0 - (ch ? 88 : 34), k = ch ? 12 : 15;
    const x = t => t / T_MAX * W, y = v => y0 - v / VIV_MAX * alto, tx = p => p / W * T_MAX;
    const tc = aniosCierre(X), llega = isFinite(tc) && tc <= T_MAX, tFin = Math.min(T_MAX, VIV_MAX / X), corte = Math.min(tFin, llega ? tc : T_MAX);
    const need = p => y(necesidadEn(tx(p))), build = p => y(X * tx(p));
    let s = '';
    for (const m of [1, 2, 3, 4, 5]) s += m === 3 ? '' : `<path d="M0,${y(m * 1e6)}H${W}" stroke="#B4CBE0" stroke-width="2" fill="none"/>`;
    /* la brecha */
    s += `<path d="${linea(need, 0, x(corte), 12, 1)}L${linea(p => build(x(corte) - p), 0, x(corte), 12, 2).slice(1).split('L').map(q => { const [a, b] = q.split(','); return `${(x(corte) - a).toFixed(1)},${b}`; }).join('L')}z" fill="#CCDFF0" opacity=".85"/>`;
    s += `<path d="M0,${y(3e6)}H${W}" stroke="${TINTA}" stroke-width="3" stroke-dasharray="11 8" fill="none"/>`;
    for (const m of [2, 3, 4, 5]) s += `<text class="eje" x="0" y="${y(m * 1e6) - 6}">${m} M${m === 5 ? ` · ${D.mill}` : ''}</text>`;
    const banda = (d, color) => `<path d="${d}" fill="none" stroke="${TINTA}" stroke-width="${ch ? 12 : 15}" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${color}" stroke-width="${ch ? 7 : 9}" stroke-linejoin="round"/>`;
    s += `<g clip-path="url(#sim-caja)">${banda(linea(need, -8, W + 8, 14, 1), '#3A77E6')}`;
    if (corte < tFin) s += `<path d="${linea(build, x(corte), x(tFin), 14, 2)}" fill="none" stroke="${TINTA}" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round"/>`;
    s += `${banda(linea(build, -8, x(corte), 14, 2), '#3CBF8C')}</g>`;
    s += `<path d="${linea(() => y0, 0, W, 20, 3)}" stroke="${TINTA}" stroke-width="3.4" fill="none"/>`;
    for (const a of ch ? [2026, 2040, 2055, 2070] : [2026, 2030, 2040, 2050, 2060, 2070]) { const p = x(a - ANYO0); s += `<path d="M${a === 2026 ? 1.5 : a === 2070 ? W - 1.5 : p},${y0}v9" stroke="${TINTA}" stroke-width="3"/><text x="${p}" y="${y0 + 27}" font-size="${ch ? 12.5 : 14}" text-anchor="${a === 2026 ? 'start' : a === 2070 ? 'end' : 'middle'}">${a}</text>`; }
    if (llega) s += `<path d="M${x(tc)},${y(necesidadEn(tc)) + 9}V${y0 - (ch ? 73 : 95)}" stroke="${TINTA}" stroke-width="2.6" stroke-dasharray="7 7" fill="none"/>`;
    /* rótulos: en el móvil, arriba, como leyenda; en ancho, junto a cada línea */
    if (ch) s += rotulo(D.need, 0, 15, '#3A77E6', '#fff', 'start', 11.5) + rotulo(D.build, 0, 41, '#2A8662', '#fff', 'start', 11.5) + rotulo('3 M', W, y(3e6) + 19, TINTA, '#fff', 'end', 12);
    else {
      const largo = D.build.length * k * .6 + 20, px = Math.min(x(1.2e6 / X) + 22, W - largo);
      s += rotulo(D.need, x(6), y(NEED_MAX) - 22, '#3A77E6') + rotulo(D.build, px, y(1.2e6) + 22, '#2A8662') + rotulo(D.tres, W, y(3e6) + 25, TINTA, '#fff', 'end', 13);
    }
    /* la meta: el año en que se cierra la brecha */
    if (llega) {
      const cx = x(tc), t = T.cierre(anyos(tc), ANYO0 + Math.round(tc)), c = ch ? 13 : 17, izq = cx + t.length * c * .6 + 70 > W, b = ch ? 52 : 68;
      s += `<rect x="${cx - 6}" y="${y(necesidadEn(tc)) - 6}" width="12" height="12" fill="#EFB43F" stroke="${TINTA}" stroke-width="3"/>`;
      const gira = cx + b * .84 > W ? ` transform="matrix(-1 0 0 1 ${2 * cx} 0)"` : '';
      s += `<image href="${bandera}" width="${b}" height="${b * 1.5}" x="${cx - b * .165}" y="${y0 - b * 1.45}"${gira}/>` + rotulo(t, izq ? cx - 12 : cx + (ch ? 12 : 16), y0 - 13, '#EFB43F', TINTA, izq ? 'end' : 'start', c);
    }
    svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    svg.style.height = `${H}px`;
    svg.innerHTML = `<defs><clipPath id="sim-caja"><path d="M0,0H${W}V${y0}H0z"/></clipPath></defs>${s}`;
  }

  function pon() {
    const X = +control.value, tc = aniosCierre(X);
    $('[data-value]').textContent = fmt.format(X);
    const f = (X / RITMO_ACTUAL).toFixed(1);
    $('[data-factor]').textContent = '×' + (T.num === 'en-US' ? f : f.replace('.', ','));
    $('[data-out-cierre]').textContent = anyos(tc);
    $('[data-out-tres]').textContent = anyos(aniosTres(X));
    $('[data-out-anyo]').textContent = isFinite(tc) && tc <= T_MAX ? String(ANYO0 + Math.round(tc)) : T.fuera;
    control.style.setProperty('--pos', `calc(28px + (100% - 56px) * ${(X - control.min) / (control.max - control.min)})`);
    dibuja();
  }
  control.addEventListener('input', pon);
  let ancho = 0;
  new ResizeObserver(() => { if (svg.clientWidth !== ancho) { ancho = svg.clientWidth; dibuja(); } }).observe(raiz);
  pon();
}
