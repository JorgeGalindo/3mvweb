"""dib.py — pide piezas al kit de los vídeos (página del motor, sin tocar el repositorio) y las guarda como SVG con temblor.
El kit no se copia aquí: se lee de su repositorio, que es privado. Hace falta su entorno: <explainers>/.venv/bin/python e_capas.py"""
import asyncio, sys, json, os
from pathlib import Path
from playwright.async_api import async_playwright
AQUI=Path(__file__).resolve().parent
# el repositorio de los vídeos: hermano de este, o donde diga la variable EXPLAINERS
EXP=Path(os.environ.get('EXPLAINERS', AQUI.parents[2]/'explainers')).resolve()
GPU=['--use-angle=metal','--mute-audio']
class Taller:
    """async with Taller() as t: await t.js('permisos', 'return PZ.grua(...)')"""
    async def __aenter__(s):
        s.pw=await async_playwright().start(); s.b=await s.pw.chromium.launch(args=GPU); s.p={}; return s
    async def __aexit__(s,*a):
        await s.b.close(); await s.pw.stop()
    async def pagina(s,v):
        if v not in s.p:
            pg=await s.b.new_page(viewport={'width':1920,'height':1080}); pg.on('pageerror',lambda e:print('  ERROR',v,str(e)[:200]))
            await pg.goto((EXP/'motor/peli.html').as_uri()+f'?p=videos/{v}&fmt=h&capture=1&b=ninguno'); await pg.wait_for_function('window.READY===true',timeout=60000)
            await pg.add_script_tag(path=str(AQUI/'temblar.js')); s.p[v]=pg
        return s.p[v]
    async def js(s,v,code,arg=None):
        pg=await s.pagina(v); return await pg.evaluate('([c,a])=>(new Function("arg",c))(a)',[code,arg])
    async def tiembla(s,svg,**o):
        pg=await s.pagina('vivienda'); return await pg.evaluate('([s,o])=>temblar(s,o)',[svg,o])
def svg(cuerpo,x,y,w,h,extra=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}"{extra}>{cuerpo}</svg>'
