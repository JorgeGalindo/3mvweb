/* Capítulo 1: el edificio, el tiempo y el coste. Cada dibujo es una pila de capas; el paso decide cuáles están puestas (styles.css). */
import { sigue } from './pasos.js';

document.querySelectorAll('[data-escena]').forEach(escena => {
  const bloque = escena.closest('.cap01-edif, .cap01-tiempo, .cap01-coste');
  sigue([...bloque.querySelectorAll('article[data-step]')], paso => { escena.dataset.step = paso; });
});
