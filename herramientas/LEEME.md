# Cómo está hecha la web

Las cuatro páginas (`index.html`, `en/`, `cat/`, `evaluacionambiental/`), `styles.css` y los `.js` se editan a mano. Lo de esta carpeta solo hace falta para rehacer dibujos, gráficos o imágenes de compartir.

| Qué | Con qué | Qué toca |
|---|---|---|
| Los tres gráficos del capítulo 2 | `dibujos/e_graficos.py` | lee `data/*.js` y cambia lo de dentro de cada `data-grafico` en los tres idiomas |
| Los dibujos | `dibujos/e_cabeceras.py`, `e_capas.py`, `e_objetos.py`, `e_libro.py` | `assets/tinta/*.svg` |
| Las formas de tinta (etiquetas, marcos, subrayados) | `dibujos/formas.py` | `dibujos/formas.css`, que se pega al principio de `styles.css` |
| Las flechas, que DM Mono no trae | `dibujos/signos.py` | `assets/fuentes/signos.woff2` |
| Los rótulos del mapa | `dibujos/letras_mapa.py` | `assets/fuentes/mapa/` |
| Las imágenes que salen al compartir | `tarjetas.py` | `assets/tarjeta-*.png` |

Los dibujos usan las piezas de los vídeos, que viven en su propio repositorio, `explainers`: tiene que estar al lado de este, o su ruta en la variable `EXPLAINERS`. Se ejecutan con su Python: `../explainers/.venv/bin/python herramientas/dibujos/e_capas.py`.

`signos.py` no usa el kit: `uv run --no-project --with fonttools --with brotli python herramientas/dibujos/signos.py`.

`montar.py` hizo el cambio de diseño: toma los textos de la versión anterior (`6b3f3e4`) y monta las páginas nuevas. **No se vuelve a ejecutar una vez publicadas**, porque borraría lo que se haya escrito después.

## Reglas del diseño

- La estética es la de los vídeos: papel cuadriculado, tinta que tiembla un poco, DM Mono, titulares en subrayador amarillo y etiquetas en caja negra.
- Los personajes de los vídeos solo salen dentro de los vídeos, no en el diseño de la página.
- Los datos van a escala, desde cero, con su unidad y su fuente. Si no cabe un rótulo, se mueve el rótulo.
- Un solo vídeo, el entero, justo después de la portada. Sin trozos por capítulos ni lista de capítulos.
- El vídeo se carga al pulsarlo. Hasta entonces hay un fotograma y YouTube no recibe nada.
