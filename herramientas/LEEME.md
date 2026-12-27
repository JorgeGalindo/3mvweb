# Cómo está hecha la web

Las cuatro páginas (`index.html`, `en/`, `cat/`, `evaluacionambiental/`), `styles.css` y los `.js` se editan a mano. Lo de esta carpeta solo hace falta para rehacer dibujos, gráficos o imágenes de compartir.

| Qué | Con qué | Qué toca |
|---|---|---|
| Los tres gráficos del capítulo 2 | `dibujos/e_graficos.py` | lee `data/*.js` y cambia lo de dentro de cada `data-grafico` en los tres idiomas |
| Los dibujos | `dibujos/e_cabeceras.py`, `e_capas.py`, `e_objetos.py` | `assets/tinta/*.svg` |
| Los rótulos del mapa | `dibujos/letras_mapa.py` | `assets/fuentes/mapa/` |
| Las imágenes que salen al compartir | `tarjetas.py` | `assets/tarjeta-*.png` |

Los dibujos usan las piezas de los vídeos, que viven en su propio repositorio, `explainers`: tiene que estar al lado de este, o su ruta en la variable `EXPLAINERS`. Se ejecutan con su Python: `../explainers/.venv/bin/python herramientas/dibujos/e_capas.py`.

Las formas de tinta de `styles.css` (etiquetas, marcos, subrayados), `signos.woff2` y el volumen del libro son los mismos que en jorgegalindo.eu; sus guiones están en aquel repositorio, en `herramientas/dibujos/`.

`montar.py` hizo el cambio de diseño: toma los textos de la versión anterior (`6b3f3e4`) y monta las páginas nuevas. **No se vuelve a ejecutar una vez publicadas**, porque borraría lo que se haya escrito después.

## Reglas del diseño

- La estética es la de los vídeos: papel cuadriculado, tinta que tiembla un poco, DM Mono, titulares en subrayador amarillo y etiquetas en caja negra.
- Los personajes de los vídeos solo salen dentro de los vídeos, no en el diseño de la página.
- Los datos van a escala, desde cero, con su unidad y su fuente. Si no cabe un rótulo, se mueve el rótulo.
- Los vídeos se cargan al pulsarlos. Hasta entonces hay un fotograma y YouTube no recibe nada.
