/* El vídeo se carga al pulsarlo: hasta entonces solo hay un fotograma y YouTube no recibe nada.
   Sin JavaScript, el fotograma lleva a YouTube. */
document.querySelectorAll('a.video__frame').forEach(enlace => enlace.addEventListener('click', e => {
  if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  e.preventDefault();
  const q = new URLSearchParams({ autoplay: 1, rel: 0, playsinline: 1, hl: document.documentElement.lang });
  const caja = document.createElement('div'), marco = document.createElement('iframe');
  caja.className = 'video__frame';
  Object.assign(marco, { src: `https://www.youtube-nocookie.com/embed/${enlace.dataset.video}?${q}`, title: enlace.getAttribute('aria-label'), allow: 'autoplay; encrypted-media; picture-in-picture; fullscreen', allowFullscreen: true, referrerPolicy: 'strict-origin-when-cross-origin' });
  caja.append(marco);
  enlace.replaceWith(caja);
  marco.focus({ preventScroll: true });
}));
