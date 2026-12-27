/* El texto pasa y el dibujo se queda: avisa de cuál es el paso que se está leyendo.
   Es el último cuyo comienzo ha subido por encima de la línea de lectura. */
export function sigue(pasos, avisa) {
  if (!pasos.length) return;
  let actual = null, pendiente = false, cerca = !('IntersectionObserver' in window);
  const mira = () => {
    pendiente = false;
    const linea = innerHeight * (innerWidth <= 900 ? .82 : .6);
    let i = 0;
    pasos.forEach((p, k) => { if (p.getBoundingClientRect().top < linea) i = k; });
    if (pasos[i] === actual) return;
    actual = pasos[i];
    pasos.forEach(p => p.classList.toggle('is-active', p === actual));
    avisa(actual.dataset.step);
  };
  const pide = () => { if (cerca && !pendiente) { pendiente = true; requestAnimationFrame(mira); } };
  addEventListener('scroll', pide, { passive: true });
  addEventListener('resize', pide);
  if (!cerca) new IntersectionObserver(([e]) => { cerca = e.isIntersecting; pide(); }, { rootMargin: '50% 0px' }).observe(pasos[0].parentElement);
  mira();
}
