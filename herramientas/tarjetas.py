"""Las imágenes que salen al compartir un enlace (1200 × 630), sacadas de la portada de cada página: su mismo texto, con la pregunta
subrayada y sin la respuesta. Se ejecuta después de montar.py. Necesita playwright y Pillow."""
import asyncio, io, pathlib
from PIL import Image
from playwright.async_api import async_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PAGINAS = {'es': '', 'en': 'en/', 'ca': 'cat/', 'ev': 'evaluacionambiental/'}
CSS = """
  .nav, .footer, main > *:not(.hero):not(.ev-hero), body > *:not(main):not(script), .hero__line + .hero__line, .ev-hero__sub { display: none !important; }
  * { animation: none !important; transition: none !important; }
  html { background: var(--papel) !important; } body { overflow: hidden; min-height: 630px; padding: 0 !important; background-position: 24px 0, 0 18px; }
  .hero, .ev-hero { padding: 30px 56px 0 !important; } .container { width: auto !important; max-width: none !important; padding: 0 !important; margin: 0 !important; }
  .hero__inner { display: grid !important; grid-template-columns: minmax(0, 1fr) 232px !important; gap: 0 56px !important; align-items: center !important; }
  .hero__cover { width: auto !important; margin: 0 !important; }
  .hero__title { font-size: 42px !important; line-height: 1.4 !important; } .hero .num { background: none !important; padding: 0 !important; margin: 0 !important; }
  .pregunta { padding: 0 .12em .06em; margin-inline: -.12em; background: var(--hl-amarillo) 0 50% / 100% 92% no-repeat; -webkit-box-decoration-break: clone; box-decoration-break: clone; }
  .calle { margin-top: 16px !important; } .calle__fuente { font-size: 15px !important; } .calle__tramo b { font-size: 17px !important; }
  .ev-hero__inner { display: grid !important; grid-template-columns: minmax(0, 1fr) 450px !important; grid-template-rows: auto 1fr !important; gap: 0 40px !important; height: 540px; align-items: start !important; }
  .ev-hero__title { font-size: 50px !important; line-height: 1.4 !important; margin-top: 26px !important; } .ev-hero__kicker { font-size: 17px !important; }
  .ev-hero__dibujo { height: 420px !important; background-size: contain !important; background-position: 100% 100% !important; align-self: end; }
"""
PREGUNTA = """() => {
  const l = document.querySelector('.hero__line'), r = l && l.querySelector('.num--red'); if (!r) return;
  r.nextSibling.remove();
  const t = r.previousSibling, [, antes, pregunta] = t.data.match(/^(.*?\\.\\s)(.*\\?)\\s*$/s), s = document.createElement('span');
  s.className = 'pregunta'; s.textContent = pregunta; r.replaceWith(s); t.data = antes;
}"""


async def main():
    async def sirve(r):
        f = RAIZ / r.request.url.split('?')[0].removeprefix('http://web.local/')
        f = f / 'index.html' if f.is_dir() else f
        await (r.fulfill(path=f) if f.is_file() else r.abort())
    async with async_playwright() as p:
        b = await p.chromium.launch()

        async def una(clave, ruta):
            pg = await b.new_page(viewport={'width': 1200, 'height': 630}, reduced_motion='reduce')
            await pg.route('http://web.local/**', sirve); await pg.goto(f'http://web.local/{ruta}')
            await pg.add_style_tag(content=CSS); await pg.evaluate(PREGUNTA)
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(3000)
            im = Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').quantize(200, dither=Image.Dither.NONE)
            f = RAIZ / f'assets/tarjeta-{clave}.png'; im.save(f, optimize=True); print(f.name, im.size, f'{f.stat().st_size / 1024:.0f} KB')
        await asyncio.gather(*(una(*x) for x in PAGINAS.items()))
        await b.close()

asyncio.run(main())
