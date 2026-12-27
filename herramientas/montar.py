"""Monta la web del libro con la estética de los vídeos.

Parte del HTML de antes (la versión de git que diga BASE), conserva los textos tal cual y cambia lo de alrededor:
cabeceras de capítulo, vídeos incrustados, escenarios por capas, gráficos y pestañas.

    python3 herramientas/montar.py            escribe index.html, en/, cat/ y evaluacionambiental/

Los gráficos salen de herramientas/graficos.json, que genera herramientas/dibujos/e_graficos.py con data/*.js.
"""
import json, re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BASE = '6b3f3e4'
V = '20261227a'
GRAF = json.loads((RAIZ / 'herramientas/graficos.json').read_text())

VIVIENDA, BAJAR, GENERACIONAL = '3EFo6QWpW3s', 'Zut7uP7TAdM', 'PrlxasjtlrQ'

T = {
 'es': dict(
    video='vídeo', ver='Ver el vídeo', dur=':',
    calle=('465.000 viviendas terminadas', '1,2 millones de hogares nuevos, 2021–2025', '1 casa = 100.000. Galindo y Raya, EsadeEcPol, abril de 2026.'),
    cine='Por qué congelar el alquiler no arregla la vivienda, y qué sí podría arreglarlo (spoiler: construir)',
    caps=['El triple que los sueldos', 'La receta de moda: congelarlo todo', 'La raíz: más hogares que casas', 'La fila que no avanza', 'Los que se cuelan',
          'Qué pasa cuando congelas el alquiler', 'Por qué no se construye: el muro', 'Cómo abrirlo', 'Y mientras tanto, ¿qué hacemos con el alquiler?', 'Lo que nos toca pedir'],
    muro='Por qué no se construye: el muro', raiz='La raíz: más hogares que casas', inquilinos='Una generación de inquilinos', abrirlo='Cómo abrir el muro',
    congelar='Qué pasa cuando congelas el alquiler', alquiler='Lo que SÍ funcionaría para acabar con la escasez de vivienda en alquiler',
    foto='Fotograma del vídeo', mapa_carga='Mapa de España y de Madrid con los casos que se cuentan al lado', eje='años'),
 'en': dict(
    video='video in Spanish', ver='Watch the video', dur=':',
    calle=('465,000 homes completed', '1.2 million new households, 2021–2025', '1 house = 100,000. Galindo and Raya, EsadeEcPol, April 2026.'),
    cine='Why freezing rents won’t fix housing, and what could (spoiler: building)',
    caps=['Three times as much as wages', 'The fashionable recipe: freeze everything', 'The root: more households than homes', 'The queue that doesn’t move', 'The ones who jump the queue',
          'What happens when you freeze rents', 'Why nothing gets built: the wall', 'How to open it up', 'And in the meantime, what do we do about rents?', 'What we should be asking for'],
    muro='Why nothing gets built: the wall', raiz='The root: more households than homes', inquilinos='A generation of tenants', abrirlo='How to open up the wall',
    congelar='What happens when you freeze rents', alquiler='What WOULD work to end the shortage of homes to rent',
    foto='Still from the video', mapa_carga='Map of Spain and Madrid with the cases told alongside', eje='years'),
 'ca': dict(
    video='vídeo en castellà', ver='Veure el vídeo', dur=':',
    calle=('465.000 habitatges acabats', '1,2 milions de llars noves, 2021–2025', '1 casa = 100.000. Galindo i Raya, EsadeEcPol, abril de 2026.'),
    cine='Per què congelar el lloguer no arregla l’habitatge, i què sí que ho podria arreglar (spoiler: construir)',
    caps=['El triple que els sous', 'La recepta de moda: congelar-ho tot', 'L’arrel: més llars que cases', 'La cua que no avança', 'Els que es colen',
          'Què passa quan congeles el lloguer', 'Per què no es construeix: el mur', 'Com obrir-lo', 'I mentrestant, què fem amb el lloguer?', 'El que ens toca demanar'],
    muro='Per què no es construeix: el mur', raiz='L’arrel: més llars que cases', inquilinos='Una generació de llogaters', abrirlo='Com obrir el mur',
    congelar='Què passa quan congeles el lloguer', alquiler='El que SÍ que funcionaria per acabar amb l’escassetat d’habitatge de lloguer',
    foto='Fotograma del vídeo', mapa_carga='Mapa d’Espanya i de Madrid amb els casos que s’expliquen al costat', eje='anys'),
}
CAPS = (0, 18, 45, 98, 151, 183, 245, 324, 381, 436)
mmss = lambda s: f'{s // 60}:{s % 60:02d}'


def cambia(t, viejo, nuevo, veces=1):
    n = t.count(viejo)
    if n != veces: raise SystemExit(f'«{viejo[:90]}»: esperaba {veces} y hay {n}')
    return t.replace(viejo, nuevo)


def cambia_re(t, patron, nuevo, veces=1):
    t, n = re.subn(patron, nuevo, t, flags=re.S)
    if veces and n != veces: raise SystemExit(f'/{patron[:90]}/: esperaba {veces} y hay {n}')
    return t


def marco(r, l, vid, foto, titulo, ini=0, fin=None, grande=False):
    """el fotograma con su botón; al pulsarlo, videos.js pone el reproductor en su sitio"""
    x = T[l]
    url = f'https://www.youtube.com/watch?v={vid}' + (f'&amp;t={ini}s' if ini else '')
    d = f' data-start="{ini}"' + (f' data-end="{fin}"' if fin else '')
    tam = '(max-width: 1151px) 94vw, 1104px' if grande else '(max-width: 900px) 94vw, 720px'
    return (f'<a class="video__frame" href="{url}" data-video="{vid}"{d} rel="noopener" aria-label="{x["ver"]}: {titulo}">'
            f'<img class="video__thumb" src="{r}assets/videos/{foto}.webp" srcset="{r}assets/videos/{foto}-800.webp 800w, {r}assets/videos/{foto}.webp 1600w" sizes="{tam}" width="1600" height="900" alt="{x["foto"]}" loading="lazy" />'
            f'<span class="video__play" aria-hidden="true"></span></a>')


def corte(r, l, clave, vid, ini, fin, dur=None, sangria='          '):
    x = T[l]
    return (f'<figure class="corte entra" data-corte="{clave}">\n{sangria}  <figcaption class="corte__pie"><span class="corte__tag">{x["video"]} · {mmss(dur or fin - ini)}</span> <span class="corte__titulo">{x[clave]}</span></figcaption>\n'
            f'{sangria}  {marco(r, l, vid, clave, x[clave], ini, fin)}\n{sangria}</figure>')


def cine(r, l):
    x = T[l]
    li = '\n'.join(f'            <li><a href="https://www.youtube.com/watch?v={VIVIENDA}&amp;t={s}s" data-start="{s}" rel="noopener"><span class="cine__seg">{mmss(s)}</span> <span>{c}</span></a></li>' for s, c in zip(CAPS, x['caps']))
    return f'''
    <section id="video" class="cine entra" aria-label="{x["video"]}">
      <div class="container">
        <div class="cine__marco">{marco(r, l, VIVIENDA, 'vivienda', x['cine'], grande=True)}</div>
        <div class="cine__pie">
          <div class="cine__rotulo">
            <p class="cine__tag">{x["video"]} · 7:35</p>
            <h2 class="cine__titulo">{x["cine"]}</h2>
          </div>
          <ol class="cine__caps">
{li}
          </ol>
        </div>
      </div>
    </section>
'''


def capas(r, pref, vb, lista):
    w, h = vb
    return ''.join(f'\n          <img class="capa" src="{r}assets/tinta/{pref}-{n}.svg" width="{w}" height="{h}" alt="" loading="lazy"' + (f' data-en="{en}"' if en else '') + ' />' for n, en in lista)


def rot(cls, en, *partes):
    return f'\n          <span class="rot rot--{cls}" data-en="{en}">' + ''.join(partes) + '</span>'


def txt(svg, cls):
    m = re.search(rf'<text\b[^>]*class="[^"]*\b{re.escape(cls)}"[^>]*>(.*?)</text>', svg, flags=re.S)
    if not m: raise SystemExit(f'no encuentro el rótulo {cls}')
    s = re.sub(r'<tspan[^>]*>(.*?)</tspan>', r'\1 ', m.group(1), flags=re.S)
    return ' '.join(s.split())


def escenario(t, cls, dato, cierre, dentro, aria):
    """cambia el SVG de un escenario por sus capas; el HTML lleva el dibujo entero y pasos.js lo desmonta al empezar"""
    pat = rf'<div class="cap01-{cls}__stage" data-{dato}-stage data-step="0">\s*<svg\b.*?</svg>\s*</div>'
    return cambia_re(t, pat, lambda m: f'<div class="escena escena--{cls}" data-escena data-step="{cierre}" role="img" aria-label="{aria}">{dentro}\n        </div>')


def monta(l, ruta, r):
    t = subprocess.run(['git', '-C', str(RAIZ), 'show', f'{BASE}:{ruta}'], capture_output=True, text=True, check=True).stdout
    x = T[l]; svgs = re.findall(r'<svg\b[^>]*>.*?</svg>', t, flags=re.S); edif, tiempo, coste, sim = svgs
    aria = lambda s: re.search(r'aria-label="([^"]*)"', s).group(1)

    # ── cabeza
    t = cabeza(t, r)
    t = cambia_re(t, r'[ \t]*<link rel="stylesheet" href="https://unpkg\.com/maplibre[^>]*>\n', '')
    t = cambia_re(t, r'[ \t]*<script src="https://unpkg\.com/maplibre.*?(?=</body>)', ''.join(f'  <script type="module" src="{r}{s}.js?v={V}"></script>\n' for s in ('app', 'videos', 'cap01-pasos', 'cap01-mapa', 'cap03-sim', 'cap03-tabs')))

    # ── portada
    t = cambia(t, ' data-typing-title', ''); t = cambia(t, ' data-cover', ''); t = cambia_re(t, r'\s*<span data-hero-end aria-hidden="true"></span>', '')
    hechas, hogares, fuente = x['calle']
    calle = f'''
      <div class="container calle" role="img" aria-label="{hechas}. {hogares}. {fuente}">
        <span class="calle__dibujo"></span>
        <span class="calle__tramo calle__tramo--hechas"><b>{hechas}</b></span>
        <span class="calle__tramo calle__tramo--hogares"><b>{hogares}</b></span>
        <span class="calle__fuente">{fuente}</span>
      </div>
    </section>
'''
    i = t.index('class="hero"'); j = t.index('</section>', i)
    t = t[:j].rstrip() + '\n' + calle + cine(r, l) + t[j + len('</section>'):]

    # ── las portadas del libro
    t = cambia_re(t, r'<img src="[^"]*libro\.png" alt="([^"]*)" class="(hero__cover-img|book-close__cover-img)"([^>]*?) ?/>', rf'<img src="{r}assets/libro.webp" width="720" height="1136" alt="\1" class="\2"\3 />', 2)

    # ── cabeceras de capítulo, etiquetas, escenas
    t = cabeceras(t, 4)
    t = t.replace('class="chapter chapter--red reveal is-in"', 'class="chapter chapter--red"').replace(' reveal"', '"')
    t = limpia_barras(t)

    # ── capítulo 1: el vídeo contesta a la pregunta del primer párrafo
    i = t.index('id="porque-no"'); j = t.index('</p>', t.index('<div class="chapter__body">', i)) + 4
    t = t[:j] + '\n          ' + corte(r, l, 'muro', VIVIENDA, 245, 324) + t[j:]
    t = cambia_re(t, r'(<article class="cap01-(?:pair|mech)__card">)', r'\1<span class="dibujo" aria-hidden="true"></span>', 4)
    t = cambia_re(t, r'<div class="cap01-(pair|mech|procedure[^"]*)">', r'<div class="cap01-\1 entra">', 4)
    t = cambia_re(t, r'(<div class="cap01-mapa__map" id="cap01-map" aria-label=")[^"]*"', lambda m: m.group(1) + x['mapa_carga'] + '" role="region"')

    r1 = capas(r, 'edif', (560, 716), [('suelo', ''), ('alto', '0'), ('hueco', 'A B C'), ('bajo', 'A B C'), ('cte', 'B'), ('red', 'C'), ('techo', '0 A')])
    r1 += rot('techo', '0 A', txt(edif, 'cap01-edif-label--ink').replace('45 m', '45&nbsp;m')) + rot('paus', 'A', txt(edif, 'cap01-edif-label--red'))
    t = escenario(t, 'edif', 'edif', 'C', r1, aria(edif))

    q = lambda k: (txt(tiempo, f'cap01-tiempo-label--{k}'), txt(tiempo, f'cap01-tiempo-years--{k}'))
    r2 = capas(r, 'tiempo', (560, 524), [('suelo', ''), ('regla', ''), ('A', 'A B C D cierre'), ('B', 'B C D cierre'), ('C', 'C D cierre'), ('D', 'D cierre'), ('llave', 'cierre')])
    for k, en in zip('ABCD', ('A B C D cierre', 'B C D cierre', 'C D cierre', 'D cierre')):
        a, b = q(k); r2 += rot(f'fase rot--{k}', en, f'<b>{a}</b> ', f'<i>{b}</i>')
    r2 += f'\n          <span class="rot rot--eje">{txt(tiempo, "cap01-tiempo-axis-title")}</span>'
    r2 += rot('total', 'cierre', f'<b>{txt(tiempo, "cap01-tiempo-total")}</b> ', f'<i>{txt(tiempo, "cap01-tiempo-total-sub")}</i>')
    t = escenario(t, 'tiempo', 'tiempo', 'cierre', r2, aria(tiempo))

    r3 = capas(r, 'coste', (560, 524), [('suelo', ''), ('mercado', 'D cierre'), ('0', '0 A B C D cierre'), ('A', 'A B C D cierre'), ('B', 'B C D cierre'), ('C', 'C D cierre'), ('D', 'D cierre'), ('joven', 'cierre'), ('trabajadora', 'cierre')])
    for k, c, en in (('0', 'A', '0 A B C D cierre'), ('A', 'B', 'A B C D cierre'), ('B', 'C', 'B C D cierre'), ('C', 'D', 'C D cierre'), ('D', 'E', 'D cierre')):
        r3 += rot(f'piso rot--p{k}', en, f"<span>{txt(coste, f'cap01-coste-seg-label--{c}')}</span>")
    r3 += rot('mercado', 'D cierre', txt(coste, 'cap01-coste-cap-label--mercado')) + rot('joven', 'cierre', txt(coste, 'cap01-coste-cap-label--joven')) + rot('trabajadora', 'cierre', txt(coste, 'cap01-coste-cap-label--trabajadora'))
    r3 += f'\n          <span class="rot rot--pie">{txt(coste, "cap01-coste-tower-foot")}</span>' + rot('salen', 'cierre', f'<b>{txt(coste, "cap01-coste-total")}</b>')
    t = escenario(t, 'coste', 'coste', 'cierre', r3, aria(coste))

    # ── capítulo 2
    t = cambia_re(t, r'(<h3 class="chart__title"[^>]*>)(.*?)(</h3>)', r'\1<span>\2</span>\3', 3)
    t = t.replace('<figure class="chart"', '<figure class="chart entra"')
    for k in ('ratio', 'tenencia', 'emancipacion'): t = cambia(t, f'<div class="chart__plot" data-plot="{k}"></div>', f'<div class="chart__plot" data-grafico="{k}">{GRAF[k][l]}</div><!-- /{k} -->')
    t = cambia_re(t, r'<span class="chart__legend-swatch" style="background: var\(--green\)"></span>', '<span class="chart__legend-swatch chart__legend-swatch--antes"></span>')
    t = cambia_re(t, r'<span class="chart__legend-swatch" style="background: var\(--red\)"></span>', '<span class="chart__legend-swatch chart__legend-swatch--hoy"></span>')
    i = t.index('data-chart="ratio"'); j = t.index('</p>', t.index('<div class="chapter__body">', i)) + 4
    t = t[:j] + '\n          ' + corte(r, l, 'raiz', VIVIENDA, 45, 151) + t[j:]
    i = t.index('data-chart="tenencia"'); j = t.index('</p>', t.index('<div class="chapter__body">', i)) + 4
    t = t[:j] + '\n          ' + corte(r, l, 'inquilinos', GENERACIONAL, 142, 196) + t[j:]

    # ── capítulo 3: el simulador y las palancas
    ejes = dict(anio=re.findall(r'cap03-sim__axis-label"[^>]*>([^<]*)<', sim)[1], mill=re.findall(r'cap03-sim__axis-y"[^>]*>([^<]*)<', sim)[1], tres=re.search(r'>\s*(3 M ·[^<]*)<', sim).group(1).strip(),
                need=[s for s in re.findall(r'<text\b[^>]*>([^<]*)</text>', sim)][-2].strip(), build=[s for s in re.findall(r'<text\b[^>]*>([^<]*)</text>', sim)][-1].strip())
    t = cambia(t, sim, f'<svg data-sim-svg role="img" aria-label="{aria(sim)}" ' + ' '.join(f'data-{k}="{v.replace(chr(34), "&quot;")}"' for k, v in ejes.items()) + '></svg>')
    t = cambia_re(t, r'<span class="cap03-sim__slider-marks">(.*?)</span>\s*</label>', lambda m: '<span class="cap03-sim__slider-marks">' + ' '.join(f'<span style="--p:{p}">{s}</span>' for p, s in zip(('.0897', '.4872', '.7', '1'), re.findall(r'<span>(.*?)</span>', m.group(1)))) + '</span>\n            </label>')
    t = cambia(t, '<div class="cap03-sim" data-cap03-sim>', '<div class="cap03-sim entra" data-cap03-sim>')
    subs = [m.start() for m in re.finditer(r'<h3 class="cap03__sub">', t)]
    j = t.index('</h3>', subs[1]) + 5
    t = t[:j] + '\n        ' + corte(r, l, 'abrirlo', VIVIENDA, 324, 381, sangria='        ') + t[j:]
    t = cambia_re(t, r' style="--tone:#[0-9A-Fa-f]{6}"', '', 11)
    t = cambia_re(t, r'(<h4 class="cap03-ficha__titulo">)', r'<span class="cap03-ficha__dibujo" aria-hidden="true"></span>\1', 11)
    t = t.replace('<div class="cap03-tabs" data-cap03-tabs>', '<div class="cap03-tabs entra" data-cap03-tabs>')

    # ── capítulo 4
    i = t.index('id="regular"'); j = t.index('<div class="chapter__body">', i)
    t = t[:j] + corte(r, l, 'congelar', VIVIENDA, 183, 245, sangria='        ') + '\n        ' + t[j:]
    i = t.index('id="regular"'); j = t.index('<div class="cap03-tabs', i)
    t = t[:j] + corte(r, l, 'alquiler', BAJAR, 0, None, 571, sangria='        ') + '\n        ' + t[j:]
    t = cambia(t, '<article class="cap04-paper">', '<article class="cap04-paper entra">')
    t = cambia(t, '<div class="container container--wide book-close__inner">', '<div class="container container--wide book-close__inner entra">')
    return junta(t)


def cabeza(t, r):
    t = cambia_re(t, r'[ \t]*<link rel="preconnect"[^>]*>\n[ \t]*<link rel="preconnect"[^>]*>\n[ \t]*<link href="https://fonts\.googleapis[^>]*>\n',
                  f'  <link rel="icon" type="image/svg+xml" href="{r}assets/favicon.svg" />\n' + ''.join(f'  <link rel="preload" href="{r}assets/fuentes/dm-mono-{p}.woff2" as="font" type="font/woff2" crossorigin />\n' for p in (400, 500)))
    t = cambia_re(t, r'href="(?:\.\./)?styles\.css\?v=[^"]*"', f'href="{r}styles.css?v={V}"')
    t = cambia(t, '</head>', "  <script>document.documentElement.classList.add('con-js')</script>\n</head>")
    lang = re.search(r'<html lang="(\w+)"', t).group(1)
    return cambia_re(t, r'(<meta property="og:locale"[^>]*>\n)', rf'\1  <meta property="og:image" content="https://tresmillonesdeviviendas.es/assets/tarjeta-{lang}.png" />' + '\n  <meta property="og:image:width" content="1200" />\n  <meta property="og:image:height" content="630" />\n  <meta name="twitter:card" content="summary_large_image" />\n')


def junta(t):
    """que ni el signo de porcentaje ni la raya que cierra un inciso se queden solos en el renglón siguiente"""
    t = re.sub(r'(?<=\w)—(?=[\s,.;:])', '&#8288;—', re.sub(r'(?<=\d) %', '&nbsp;%', t))
    return re.sub(r'(?<=[\s(>])—(?=\w)', '—&#8288;', t)


def cabeceras(t, n):
    pat = r'<span class="chapter__bignum" aria-hidden="true">\d+</span>\s*(<p class="chapter__head">.*?</p>)\s*(<h2 class="chapter__title">.*?</h2>)(\s*<p class="chapter__lede">.*?</p>)?'
    return cambia_re(t, pat, lambda m: f'<div class="chapter__cab entra">\n          <div class="chapter__rotulo">\n            {m.group(1)}\n            {m.group(2)}' + (f'\n            {m.group(3).strip()}' if m.group(3) else '') + '\n          </div>\n          <span class="chapter__escena" aria-hidden="true"></span>\n        </div>', n)


def limpia_barras(t):
    """las etiquetas van en su caja negra, como en los vídeos: sin las dos barras del diseño anterior"""
    return re.sub(r'(<p class="(?:cap01|cap03|cap04|chapter|book-close|biblio|footer|ev)[\w-]*">)// ', r'\1', t)


FILAS = [('Madrid sureste · Berrocales, Valdecarros, Cerros, Ahijones', 1997, 2025, 2012, 'STS 2012 · anulados', '28 años · 100.000 viv'),
         ('Madrid Nuevo Norte · Chamartín', 1997, 2023, 2023, 'STSJ Madrid 14/2/2023 · validado', '26 años · 10.500 viv'),
         ('Torremolinos · PGOU 2020', 2012, 2024, 2024, 'STS 17/1/2024 · anulado', '12 años'),
         ('Marbella · PGOU 2010', 2010, 2015, 2015, 'STS 27-28/10/2015 · anulado', '5 años · 16.500 viv ilegales'),
         ('Chiclana de la Frontera · PGOU', 2010, 2020, 2020, 'STS 15/5/2020 · confirma anulación', '10 años · 86.000 hab'),
         ('ZAL · puerto de Valencia', 2018, 2024, 2024, 'STS 2024 · anulado', '772.961 m² reclasificados')]


def linea_ev(t):
    """el gráfico de los seis casos, a escala: 1997–2027. Los rótulos son los del dibujo anterior y se comprueba que siguen ahí"""
    svg = re.search(r'<svg viewBox="0 0 720 420".*?</svg>', t, flags=re.S).group(0)
    for f in FILAS:
        for s in (f[0], f[4], f[5]):
            if s not in svg: raise SystemExit('no está en el original: ' + s)
    aria = re.search(r'aria-label="([^"]*)"', svg).group(1); legal = re.search(r'ev-tl-legal-label">([^<]*)<', svg).group(1)
    p = lambda a: f'{(a - 1997) / 30:.4f}'
    h = f'<div class="tl" role="img" aria-label="{aria}">\n          <span class="tl__legal"><b>{legal}</b></span>\n'
    for i, (nom, a, b, m, sent, dur) in enumerate(FILAS):
        val = ' tl__fila--valida' if 'validado' in sent else ''
        n, d = f'<span class="tl__nom">{nom}</span>', f'<span class="tl__dur">{dur}</span>'
        corta = (b - a) * 29 < len(dur) * 7.4 + 24   # no cabe dentro de la barra: va arriba, junto al nombre
        cab = f'<span class="tl__cab">{n} {d}</span>' if corta else f'<span class="tl__cab">{n}</span> {d}'
        h += f'          <div class="tl__fila{val}" style="--i:{i};--a:{p(a)};--b:{p(b)};--m:{p(m)}">{cab} <span class="tl__barra"></span> <span class="tl__sello">{sent}</span></div>\n'
    h += '          <div class="tl__eje">' + ' '.join(f'<span style="--p:{p(a)}">{a}</span>' for a in range(1997, 2028, 5)) + '</div>\n        </div>'
    return t.replace(svg, h)


def monta_ev():
    r = '../'
    t = subprocess.run(['git', '-C', str(RAIZ), 'show', f'{BASE}:evaluacionambiental/index.html'], capture_output=True, text=True, check=True).stdout
    t = cabeza(t, r).replace('tarjeta-es.png', 'tarjeta-ev.png')
    t = cabeceras(t, 6); t = limpia_barras(t); t = linea_ev(t)
    t = cambia(t, '<div class="container container--wide ev-hero__inner">', '<div class="container container--wide ev-hero__inner">\n        <span class="ev-hero__dibujo" aria-hidden="true"></span>')
    t = cambia_re(t, r'<div class="ev-tres(?: ev-tres--two)?">', lambda m: m.group(0)[:-2] + ' entra">', 2)
    t = cambia(t, '<figure class="ev-timeline-fig">', '<figure class="ev-timeline-fig entra">')
    t = cambia_re(t, r'<article class="ev-caso">', '<article class="ev-caso entra">', 6)
    t = cambia(t, '<aside class="ev-quote">', '<aside class="ev-quote entra">')
    return cambia_re(junta(t), r'<script>\s*// Año del footer.*?</script>', f'<script type="module" src="../app.js?v={V}"></script>')


if __name__ == '__main__':
    for l, ruta, r in (('es', 'index.html', ''), ('en', 'en/index.html', '../'), ('ca', 'cat/index.html', '../')):
        s = monta(l, ruta, r); (RAIZ / ruta).write_text(s); print(ruta, len(s))
    s = monta_ev(); (RAIZ / 'evaluacionambiental/index.html').write_text(s); print('evaluacionambiental', len(s))
