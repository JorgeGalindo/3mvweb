/* Capítulo 1: el mapa de los casos. MapLibre GL JS sobre OpenFreeMap, con el dibujo y la letra de los vídeos.
   La librería se carga al acercarse. La atribución va en el pie; la pide la licencia ODbL. */
import { sigue } from './pasos.js';

const VISTAS = {
  B: { center: [-3.771, 40.403], zoom: 13.55, pitch: 30, bearing: -10 },
  C: { center: [-3.7035, 40.4485], zoom: 15.5, pitch: 35, bearing: 15 },
  D: { center: [-3.700, 40.420], zoom: 9.4 },
  E: { center: [-3.5176, 40.3565], zoom: 13.2, pitch: 25, bearing: -8 },
  F: { center: [-3.8714, 40.4732], zoom: 13.0, pitch: 25, bearing: 10 },
};
/* en una pantalla estrecha, un poco más lejos para que quepa lo mismo */
const LEJOS = { B: .9, C: .4, D: .75, E: .5, F: .5 };
/* y estas tres se encuadran por lo que tiene que caber */
const ENCUADRES = { 0: [[-3.855, 40.31], [-3.465, 40.535]], A: [[-3.805, 40.335], [-3.515, 40.51]], cierre: [[-9.4, 36.0], [3.6, 43.9]] };

const NOMBRES = {
  es: { B: 'Operación Campamento', C: 'Cocheras Cuatro Caminos', E: 'Rivas-Vaciamadrid', F: 'Majadahonda', G: 'A Coruña', H: 'Zaragoza', I: 'Sevilla', J: 'Valencia', K: 'Tiana', L: 'Calvià' },
  en: { B: 'Operación Campamento', C: 'Cuatro Caminos depots', E: 'Rivas-Vaciamadrid', F: 'Majadahonda', G: 'A Coruña', H: 'Zaragoza', I: 'Sevilla', J: 'Valencia', K: 'Tiana', L: 'Calvià' },
  ca: { B: 'Operació Campament', C: 'Cotxeres de Cuatro Caminos', E: 'Rivas-Vaciamadrid', F: 'Majadahonda', G: 'A Corunya', H: 'Saragossa', I: 'Sevilla', J: 'València', K: 'Tiana', L: 'Calvià' },
};
const PINES = { B: [-3.771, 40.403], C: [-3.7035, 40.4485], E: [-3.5176, 40.3565], F: [-3.8714, 40.4732], G: [-8.395, 43.371], H: [-0.887, 41.649], I: [-5.984, 37.388], J: [-0.376, 39.470], K: [2.270, 41.474], L: [2.502, 39.564] };
/* en cada paso, solo los casos de los que se habla */
const A_LA_VISTA = { B: 'B', C: 'C', D: 'EF', E: 'E', F: 'F', cierre: 'GHIJKL' };
const ROTULADOS = ['Majadahonda', 'Rivas-Vaciamadrid', 'A Coruña', 'Zaragoza', 'Sevilla', 'València', 'Valencia', 'Tiana', 'Calvià'];

const TINTA = '#161616', ROJO = '#E05656', tramo = (...p) => ['interpolate', ['linear'], ['zoom'], ...p];
const capa = (id, sl, type, paint, extra = {}) => ({ id, source: 'openfreemap', 'source-layer': sl, type, paint, ...extra });
const vias = (id, clases, borde, relleno, minzoom = 0) => [
  capa(`${id}-borde`, 'transportation', 'line', { 'line-color': borde[0], 'line-width': tramo(...borde[1]) }, { filter: ['in', 'class', ...clases], minzoom, layout: { 'line-join': 'round', 'line-cap': 'round' } }),
  capa(id, 'transportation', 'line', { 'line-color': relleno[0], 'line-width': tramo(...relleno[1]) }, { filter: ['in', 'class', ...clases], minzoom, layout: { 'line-join': 'round', 'line-cap': 'round' } }),
];
const letras = (id, clases, size, color, extra = {}) => capa(id, 'place', 'symbol', { 'text-color': color, 'text-halo-color': '#F6F6F3', 'text-halo-width': 2 }, {
  filter: ['all', ['in', 'class', ...clases], ['!in', 'name', ...ROTULADOS]], ...extra, layout: { 'text-field': ['coalesce', ['get', 'name:latin'], ['get', 'name']], 'text-font': ['DM Mono'], 'text-size': size, 'text-letter-spacing': -.02, 'text-max-width': 9, 'text-padding': 6 },
});
const estilo = {
  version: 8,
  glyphs: `${new URL('assets/fuentes/mapa/', import.meta.url).href}{fontstack}/{range}.pbf`,
  sources: { openfreemap: { type: 'vector', url: 'https://tiles.openfreemap.org/planet' } },
  layers: [
    { id: 'papel', type: 'background', paint: { 'background-color': '#F6F6F3' } },
    capa('verde', 'landcover', 'fill', { 'fill-color': '#D3EBDF', 'fill-opacity': tramo(6, .5, 11, .9) }, { filter: ['in', 'class', 'wood', 'grass', 'park'] }),
    capa('parques', 'park', 'fill', { 'fill-color': '#D3EBDF', 'fill-opacity': .55 }, { minzoom: 8 }),
    capa('agua', 'water', 'fill', { 'fill-color': '#A9CFF0', 'fill-outline-color': '#3A77E6' }),
    capa('rios', 'waterway', 'line', { 'line-color': '#A9CFF0', 'line-width': tramo(8, .8, 15, 4) }),
    capa('fronteras', 'boundary', 'line', { 'line-color': '#5E6368', 'line-width': tramo(5, 1.1, 11, 1.6), 'line-dasharray': [4, 3] }, { filter: ['all', ['<=', 'admin_level', 4], ['!=', 'maritime', 1]] }),
    ...vias('calles', ['minor', 'service', 'track'], ['#C9CDD0', [12, .7, 16, 6]], ['#FFFFFF', [12, .3, 16, 3.6]], 12),
    ...vias('avenidas', ['secondary', 'tertiary'], ['#9A9EA2', [9, .7, 16, 9]], ['#FFFFFF', [9, .2, 16, 6]], 9),
    ...vias('autovias', ['primary', 'trunk', 'motorway'], [TINTA, [6, .6, 10, 2.6, 16, 13]], ['#FBE3AE', [6, .1, 10, 1, 16, 9]], 6),
    capa('edificios', 'building', 'fill', { 'fill-color': '#FFFFFF', 'fill-outline-color': TINTA, 'fill-opacity': tramo(13, 0, 14, 1) }, { minzoom: 13 }),
    letras('barrios', ['suburb', 'neighbourhood', 'village'], 12, '#45484C', { minzoom: 11.5 }),
    letras('ciudades', ['city', 'town'], tramo(5, 12, 9, 13, 14, 17), TINTA),
  ],
};

function carga() {
  const base = 'https://unpkg.com/maplibre-gl@4.7.1/dist/maplibre-gl';
  document.head.append(Object.assign(document.createElement('link'), { rel: 'stylesheet', href: `${base}.css` }));
  return new Promise((si, no) => document.head.append(Object.assign(document.createElement('script'), { src: `${base}.js`, onload: si, onerror: no })));
}

function monta(caja) {
  const nombres = NOMBRES[document.documentElement.lang] || NOMBRES.es, quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let paso = '0', listo = false;
  const map = new maplibregl.Map({ container: caja, style: estilo, bounds: ENCUADRES[0], minZoom: 3.6, maxZoom: 17, attributionControl: false, cooperativeGestures: true, fadeDuration: quieto ? 0 : 200 });
  const pines = Object.entries(PINES).map(([id, punto]) => {
    const element = document.createElement('div');
    element.className = 'cap01-pin is-hidden';
    element.innerHTML = '<b></b>';
    element.firstChild.textContent = nombres[id];
    new maplibregl.Marker({ element, anchor: id === 'L' ? 'top' : 'bottom' }).setLngLat(punto).addTo(map);
    return [id, element];
  });
  const ve = primera => {
    const vista = ENCUADRES[paso] ? map.cameraForBounds(ENCUADRES[paso], { padding: { top: 46, bottom: 26, left: caja.clientWidth < 520 ? 14 : 40, right: caja.clientWidth < 520 ? 14 : 40 } }) : VISTAS[paso];
    const destino = { pitch: 0, bearing: 0, ...vista };
    if (caja.clientWidth < 520) destino.zoom -= LEJOS[paso] || 0;
    if (primera || quieto) map.jumpTo(destino); else map.flyTo({ ...destino, duration: 1500, curve: 1.3, essential: true });
    pines.forEach(([id, el]) => {
      el.classList.toggle('is-hidden', !(A_LA_VISTA[paso] || '').includes(id));
      el.classList.toggle('is-active', id === paso);
    });
    if (!listo) return;
    const campamento = ['==', ['get', 'id'], 'campamento'], [f, l] = { A: [.62, 3], B: [['case', campamento, .55, .12], ['case', campamento, 4, 1.4]], C: [.1, 1.2], E: [.1, 1.2], F: [.1, 1.2] }[paso] || [.38, 2.2];
    map.setPaintProperty('sectores', 'fill-opacity', f);
    map.setPaintProperty('sectores-borde', 'line-width', l);
    map.setLayoutProperty('sectores-nombre', 'visibility', paso === 'A' ? 'visible' : 'none');
  };
  sigue([...document.querySelectorAll('.cap01-step')], p => { const primera = paso === p; paso = p; ve(primera); });
  map.on('load', () => {
    map.addSource('sectores', { type: 'geojson', data: new URL('data/madrid-sectores.geojson', import.meta.url).href });
    map.addLayer({ id: 'sectores', type: 'fill', source: 'sectores', paint: { 'fill-color': ROJO, 'fill-opacity': .38 } }, 'barrios');
    map.addLayer({ id: 'sectores-borde', type: 'line', source: 'sectores', paint: { 'line-color': TINTA, 'line-width': 2.2, 'line-dasharray': [2.4, 1.6] }, layout: { 'line-join': 'round' } }, 'barrios');
    map.addLayer({ id: 'sectores-nombre', type: 'symbol', source: 'sectores', paint: { 'text-color': TINTA, 'text-halo-color': '#FFFFFF', 'text-halo-width': 2.2 }, layout: { visibility: 'none', 'text-field': ['get', 'nombre'], 'text-font': ['DM Mono'], 'text-size': caja.clientWidth < 520 ? 11.5 : 13, 'text-letter-spacing': -.02, 'text-line-height': 1.05, 'text-max-width': caja.clientWidth < 520 ? 6.2 : 8, 'text-allow-overlap': true } });
    listo = true;
    ve(true);
  });
  new ResizeObserver(() => { map.resize(); ve(true); }).observe(caja);
}

const caja = document.getElementById('cap01-map');
if (caja) {
  const empieza = () => carga().then(() => monta(caja)).catch(e => console.warn('[mapa] no se pudo cargar', e));
  if (!('IntersectionObserver' in window)) empieza();
  else {
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { io.disconnect(); empieza(); } }, { rootMargin: '1400px 0px' });
    io.observe(caja);
  }
}
