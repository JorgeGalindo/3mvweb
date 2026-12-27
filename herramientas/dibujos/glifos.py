"""glifos.py — las letras de DM Mono en curvas, para los rótulos que van dentro de una imagen (glifos.json). Necesita fontTools."""
import json
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
f=TTFont(Path(__file__).resolve().parents[2]/'assets/fuentes/dm-mono-500.woff2'); gs=f.getGlyphSet(); cm=f.getBestCmap(); o={}
for c in '0123456789%.,+-–×€NOMk/ abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLPQRSTUVWXYZáéíóúñ?¿!¡':
    if ord(c) in cm: p=SVGPathPen(gs,ntos=lambda v:str(round(v))); gs[cm[ord(c)]].draw(p); o[c]=p.getCommands()
json.dump(o,open(Path(__file__).with_name('glifos.json'),'w'),ensure_ascii=False); print(len(o),f['head'].unitsPerEm)
