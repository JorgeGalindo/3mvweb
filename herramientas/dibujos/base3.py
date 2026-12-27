"""base3.py — lo común a los dibujos de tresmillonesdeviviendas.es"""
import asyncio,sys,re; sys.path.insert(0,sys.path[0]); from dib import *
WEB=AQUI.parents[1]; OUT=WEB/'assets/tinta'
_G=json.loads((AQUI/'glifos.json').read_text())
def letras(t,x,y,size,anchor='start',col='#161616'):
    """texto ya en curvas (dentro de una imagen no hay tipografías). DM Mono: 0,6 em por letra"""
    k=size/1000; x0=x-len(t)*600*k*{'start':0,'middle':.5,'end':1}[anchor]
    return f'<g transform="translate({x0:.1f},{y}) scale({k:.4f},{-k:.4f})" fill="{col}">'+''.join(f'<path transform="translate({i*600},0)" d="{_G[c]}"/>' for i,c in enumerate(t) if c!=' ')+'</g>'
EST='<style>.o{transform-box:fill-box;transform-origin:50% 100%;animation:s .55s cubic-bezier(.34,1.56,.64,1) backwards}.l{transform-box:fill-box;transform-origin:0 50%;animation:l .7s cubic-bezier(.16,1,.3,1) backwards}@keyframes s{from{transform:scale(.35,.2);opacity:0}25%{opacity:1}}@keyframes l{from{transform:scaleX(0)}}#quieta:target .o,#quieta:target .l{animation:none}@media(prefers-reduced-motion:reduce){.o,.l{animation:none}}</style>'
lav=lambda x,y,w,h,op=.8:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#CCDFF0" opacity="{op}"/>'
class Dib(Taller):
    async def __aenter__(s):
        await super().__aenter__(); return s
    async def abre(s,*vs):
        for v in vs:
            pg=await s.pagina(v); await pg.add_script_tag(path=str(AQUI/'piezas_web.js')); await pg.add_script_tag(path=str(AQUI/'piezas_3mv.js'))
    async def k(s,c,a=None,v='vivienda'):
        return await s.js(v,'const {C,A,casa,fantasma,bloque,mini,box,band,stip,pg,ln,rc,ci,el,mix}=K,W=PW,Q=P3;'+('' if 'return ' in c else 'return ')+c,a)
    async def tb(s,c,amp,pref): return await s.tiembla(c,amp=amp,pref=pref,**({'frec':.016,'paso':8} if amp>8 else {}))
    async def guarda(s,nom,capas,vb):
        x=''.join([await s.tb(c,amp,f'{nom}{i}') if amp else c for i,(c,amp) in enumerate(capas)]); x=svg(x,*vb); (OUT/f'{nom}.svg').write_text(x); print(f'{nom:16s}{len(x)/1024:6.1f} KB')
    async def escena(s,nom,obj,vb,t0=.15,cada=.11):
        q='';k=0
        for i,(c,amp,cl) in enumerate(obj):
            d=await s.tb(c,amp,f'{nom}{i}') if amp else c
            q+=f'<g class="{cl}"'+(f' style="animation-delay:{t0+k*cada:.2f}s"' if cl!='f' else '')+f'>{d}</g>'; k+=cl!='f'
        x=svg(EST+q,*vb,' id="quieta"'); (OUT/f'{nom}.svg').write_text(x); print(f'{nom:16s}{len(x)/1024:6.1f} KB')
def lamina(nombres,png,ancho=1800):
    async def f():
        async with async_playwright() as p:
            b=await p.chromium.launch(args=GPU); pg=await b.new_page(viewport={'width':ancho,'height':1000},reduced_motion='reduce')
            h='<body style="margin:0;background:#F6F6F3;font:13px monospace">'+''.join(f'<div style="display:inline-block;margin:5px;vertical-align:top;outline:1px solid #D3DDE6"><div>{n}</div>{(OUT/(n+".svg")).read_text()}</div>' for n in nombres)
            await pg.set_content(h); await pg.screenshot(path=str(AQUI/png),full_page=True); await b.close()
    return f()
