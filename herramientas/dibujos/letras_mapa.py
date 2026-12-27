"""DM Mono para los rótulos del mapa: glifos SDF en el formato que pide MapLibre (un .pbf por cada 256 caracteres)."""
import sys, struct
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt as edt

TTF, SAL, NOMBRE = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
CUERPO, MARGEN, RADIO, CORTE, X = 24, 3, 8, .25, 16          # cuerpo 24 px, 3 px de margen; se dibuja a 16× y se reduce


def varint(n):
    s = b''
    while True:
        b = n & 127; n >>= 7
        s += bytes([b | (128 if n else 0)])
        if not n: return s


ent = lambda campo, v: varint(campo << 3) + varint(v)
sig = lambda campo, v: ent(campo, (v << 1) ^ (v >> 31))
dat = lambda campo, b: varint(campo << 3 | 2) + varint(len(b)) + b

f = ImageFont.truetype(str(TTF), CUERPO * X)
asc, _ = f.getmetrics()
from fontTools.ttLib import TTFont
cmap = TTFont(str(TTF)).getBestCmap()


def glifo(cp):
    ch = chr(cp); av = round(f.getlength(ch) / X)
    x0, y0, x1, y1 = f.getbbox(ch, anchor='ls')
    if x1 <= x0 or y1 <= y0: return ent(1, cp) + ent(3, 0) + ent(4, 0) + sig(5, 0) + sig(6, 0) + ent(7, av)
    izq, arr = int(np.floor(x0 / X)), int(np.floor(y0 / X)); w, h = int(np.ceil(x1 / X)) - izq, int(np.ceil(y1 / X)) - arr
    W, H = (w + 2 * MARGEN) * X, (h + 2 * MARGEN) * X
    im = Image.new('L', (W, H)); ImageDraw.Draw(im).text(((MARGEN - izq) * X, (MARGEN - arr) * X), ch, 255, font=f, anchor='ls')
    a = np.asarray(im) > 127
    d = (edt(~a) - edt(a)) / X                                  # distancia al borde, positiva fuera
    d = d.reshape(h + 2 * MARGEN, X, w + 2 * MARGEN, X)[:, X // 2 - 1:X // 2 + 1, :, X // 2 - 1:X // 2 + 1].mean(axis=(1, 3))
    b = np.clip(255 - 255 * (d / RADIO + CORTE), 0, 255).round().astype(np.uint8).tobytes()
    # top: del borde superior del glifo a la línea de base, contado como en fontnik (ascendente de 24 px menos el margen)
    return ent(1, cp) + dat(2, b) + ent(3, w) + ent(4, h) + sig(5, izq) + sig(6, -arr - CUERPO + 0) + ent(7, av)


SAL.mkdir(parents=True, exist_ok=True)
for ini in (0, 256, 512, 768, 7680, 8192):
    g = b''.join(dat(3, glifo(c)) for c in range(ini, ini + 256) if c in cmap and c >= 32)
    p = dat(1, dat(1, NOMBRE.encode()) + dat(2, f'{ini}-{ini+255}'.encode()) + g)
    (SAL / f'{ini}-{ini+255}.pbf').write_bytes(p); print(SAL.name, ini, len(p))
