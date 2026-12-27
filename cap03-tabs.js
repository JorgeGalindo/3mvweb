/* Las palancas: una carpeta con pestañas. Con el teclado, flechas, inicio y fin. */
document.querySelectorAll('[data-cap03-tabs]').forEach(raiz => {
  const pestanas = [...raiz.querySelectorAll('[data-tab]')], fichas = [...raiz.querySelectorAll('[data-panel]')];
  const elige = (t, foco) => {
    pestanas.forEach(p => { const si = p === t; p.classList.toggle('is-active', si); p.setAttribute('aria-selected', si); p.tabIndex = si ? 0 : -1; });
    fichas.forEach(f => f.classList.toggle('is-active', f.dataset.panel === t.dataset.tab));
    if (foco) t.focus();
  };
  pestanas.forEach((t, i) => {
    t.tabIndex = t.classList.contains('is-active') ? 0 : -1;
    t.addEventListener('click', () => elige(t));
    t.addEventListener('keydown', e => {
      const n = pestanas.length, a = { ArrowRight: (i + 1) % n, ArrowLeft: (i - 1 + n) % n, Home: 0, End: n - 1 }[e.key];
      if (a === undefined) return;
      e.preventDefault();
      elige(pestanas[a], true);
    });
  });
});
