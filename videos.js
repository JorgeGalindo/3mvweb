/* Los vídeos se cargan al pulsarlos: hasta entonces solo hay un fotograma y YouTube no recibe nada.
   Sin JavaScript, el fotograma lleva a YouTube, al mismo segundo. */
let puesto = null;

function cierra() {
  if (!puesto) return;
  puesto.caja.replaceWith(puesto.enlace);
  puesto = null;
}

function pon(enlace, ini = +enlace.dataset.start || 0, fin = enlace.dataset.end) {
  const q = new URLSearchParams({ autoplay: 1, rel: 0, playsinline: 1, hl: document.documentElement.lang });
  if (ini) q.set('start', ini);
  if (fin) q.set('end', fin);
  const src = `https://www.youtube-nocookie.com/embed/${enlace.dataset.video}?${q}`;
  if (puesto?.enlace === enlace) { puesto.marco.src = src; return; }
  cierra();
  const caja = document.createElement('div'), marco = document.createElement('iframe');
  caja.className = 'video__frame';
  Object.assign(marco, { src, title: enlace.getAttribute('aria-label'), allow: 'autoplay; encrypted-media; picture-in-picture; fullscreen', allowFullscreen: true, referrerPolicy: 'strict-origin-when-cross-origin' });
  caja.append(marco);
  enlace.replaceWith(caja);
  puesto = { enlace, caja, marco };
  marco.focus({ preventScroll: true });
}

const normal = e => e.button === 0 && !(e.metaKey || e.ctrlKey || e.shiftKey || e.altKey);

document.querySelectorAll('a.video__frame').forEach(a => a.addEventListener('click', e => {
  if (!normal(e)) return;
  e.preventDefault();
  pon(a);
}));

/* los capítulos del vídeo grande */
const grande = document.querySelector('.cine a.video__frame');
const capitulos = [...document.querySelectorAll('.cine__caps a')];
capitulos.forEach(c => c.addEventListener('click', e => {
  if (!normal(e)) return;
  e.preventDefault();
  pon(grande, +c.dataset.start);
  capitulos.forEach(o => o.toggleAttribute('aria-current', o === c));
  document.querySelector('.cine__marco').scrollIntoView({ block: 'center' });
}));
