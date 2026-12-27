/* Lo común a todas las páginas: el año del pie, la sección en la que se está y la entrada de las cosas.
   Sin este archivo, o con movimiento reducido, todo está puesto desde el principio. */
document.querySelectorAll('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });

const hayIO = 'IntersectionObserver' in window;

/* navegación: la sección que se lee queda subrayada; en el móvil, la fila de enlaces la sigue */
const lista = document.querySelector('.nav__list');
const enlaces = [...document.querySelectorAll('.nav__list a[href^="#"]')];
if (hayIO && enlaces.length) {
  const io = new IntersectionObserver(entradas => {
    for (const { isIntersecting, target } of entradas) {
      const a = enlaces.find(e => e.hash === `#${target.id}`);
      if (!isIntersecting) { a.removeAttribute('aria-current'); continue; }
      a.setAttribute('aria-current', 'location');
      if (lista.scrollWidth > lista.clientWidth) lista.scrollTo({ left: a.parentElement.offsetLeft - 24, behavior: 'smooth' });
    }
  }, { rootMargin: '-40% 0px -59% 0px' });
  enlaces.map(a => document.querySelector(a.hash)).filter(Boolean).forEach(s => io.observe(s));
  /* de vuelta arriba, la fila empieza por el principio */
  const portada = document.querySelector('.hero, .ev-hero');
  if (portada) new IntersectionObserver(([e]) => { if (e.isIntersecting) lista.scrollTo({ left: 0, behavior: 'smooth' }); }).observe(portada);
}

/* las cosas entran al llegar a ellas: la etiqueta salta, el subrayador pasa, los gráficos se dibujan */
if (hayIO && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const io = new IntersectionObserver(entradas => {
    for (const { isIntersecting, target } of entradas) if (isIntersecting) { target.classList.add('is-in'); io.unobserve(target); }
  }, { rootMargin: '0px 0px -12% 0px' });
  document.querySelectorAll('.entra').forEach(el => io.observe(el));
  document.documentElement.classList.add('con-mov');
}
