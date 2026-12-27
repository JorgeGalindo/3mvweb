"""Gráficos de la web del libro. Leen data/*.js (los mismos datos de siempre) y ponen el marcado, con las etiquetas en cada idioma, en las tres páginas"""
from base3 import *
def datos(f): 
    t=re.sub(r'/\*.*?\*/|//[^\n]*','',(WEB/'data'/f).read_text(),flags=re.S); t=t[t.index('['):t.index('];')+1]; t=re.sub(r'(\{|,)\s*([A-Za-z_]\w*)\s*:',r'\1"\2":',t); return json.loads(re.sub(r',\s*([\]}])',r'\1',t))
RA,TE,EM=datos('ratio-intercensal.js'),datos('tenencia-eff.js'),datos('emancipacion-tasa.js')
L=('es','en','ca'); num=lambda v,d,l:(f'{v:.{d}f}' if l=='en' else f'{v:.{d}f}'.replace('.',','))
T={'eq':dict(es='equilibrio (ratio&nbsp;=&nbsp;1)',en='balance (ratio&nbsp;=&nbsp;1)',ca='equilibri (ratio&nbsp;=&nbsp;1)'),
   'uni':dict(es='1 casa = 1 vivienda terminada por cada 10 hogares creados',en='1 house = 1 home completed per 10 new households',ca='1 casa = 1 habitatge acabat per cada 10 llars creades'),
   'jov':dict(es='menores de 35',en='under 35',ca='menors de 35'),'may':dict(es='65–74',en='65–74',ca='65–74'),
   'ar':dict(es='Viviendas terminadas por hogar creado: ',en='Homes completed per new household: ',ca='Habitatges acabats per llar creada: '),
   'at':dict(es='Hogares propietarios de su vivienda principal, por edad: los menores de 35 pasan del {a} % en 2002 al {b} % en 2022; los de 65 a 74, del {c} % al {d} %.',en='Households owning their main residence, by age: under 35s go from {a} % in 2002 to {b} % in 2022; those aged 65–74, from {c} % to {d} %.',ca='Llars propietàries del seu habitatge principal, per edat: els menors de 35 passen del {a} % el 2002 al {b} % el 2022; els de 65 a 74, del {c} % al {d} %.'),
   'ae':dict(es='Personas de 25 a 34 años que no viven con sus padres: {a} % en 2011, {b} % en 2025.',en='People aged 25–34 not living with their parents: {a} % in 2011, {b} % in 2025.',ca='Persones de 25 a 34 anys que no viuen amb els seus pares: {a} % el 2011, {b} % el 2025.')}
def ratio(l):
    """cinco columnas de casas: de cada 10 hogares nuevos, cuántas viviendas se terminaron. La raya va tras la décima casa."""
    q=f'<div class="ratio" role="img" aria-label="{T["ar"][l]}{"; ".join(d["periodo"]+", "+num(d["ratio"],2,l) for d in RA)}.">\n'
    for j,d in enumerate(RA):
        n=d['ratio']*10; n=round(n) if n%1<.15 else n; hoy=d['color']=='actual'; tot=max(10,int(-(-n//1))); q+=f'            <div class="ratio__col{" ratio__col--hoy" if hoy else ""}" style="--j:{j}"><span class="ratio__casas">'
        for i in range(tot):
            r=n-i; q+=f'<i style="--i:{i}"'+('' if r>=1 else ' class="hueco"' if r<=0 else f' class="{"parte hoy" if hoy else "parte"}" data-p')+(f'' if r>=1 or r<=0 else '')+'></i>'
            if 0<r<1: q=q.replace(' data-p>','>').replace(f'style="--i:{i}" class="{"parte hoy" if hoy else "parte"}"',f'style="--i:{i};--p:{r:.2f}" class="{"parte hoy" if hoy else "parte"}"')
        q+=f'</span><b class="ratio__n">{num(d["ratio"],2,l)}</b> <span class="ratio__per">{d["periodo"]}</span></div>\n'
    return q+f'            <span class="ratio__raya"><span>{T["eq"][l]}</span></span>\n          </div>\n          <p class="chart__unidad"><i></i>{T["uni"][l]}</p>'
def pega(sal):
    """cada gráfico va en su <div class="chart__plot" data-grafico="…">; se cambia lo de dentro y nada más"""
    (AQUI.parent/'graficos.json').write_text(json.dumps(sal,ensure_ascii=False))
    for l,f in (('es','index.html'),('en','en/index.html'),('ca','cat/index.html')):
        t=(WEB/f).read_text()
        for g in sal:
            t,n=re.subn(rf'(<div class="chart__plot" data-grafico="{g}">).*?(</div><!-- /{g} -->)',lambda m:m[1]+re.sub(r'(?<=\d) %','&nbsp;%',sal[g][l])+m[2],t,flags=re.S)
            if n!=1: raise SystemExit(f'{f}: el gráfico {g} está {n} veces')
        (WEB/f).write_text(t); print(f)
async def main():
    sal={'ratio':{l:ratio(l) for l in L},'tenencia':{},'emancipacion':{}}
    async with Dib() as t:
        await t.abre('vivienda'); k=t.k; n=[0]
        async def tb(c,amp=1.8): n[0]+=1; return await t.tiembla(c,amp=amp,pref=f'g{n[0]}')
        tx=lambda s,x,y,c='',a='':f'<text x="{x:g}" y="{y:g}"{f" class={chr(34)}{c}{chr(34)}" if c else ""}{f" text-anchor={chr(34)}{a}{chr(34)}" if a else ""}>{s}</text>'
        async def eti(s,x,y,size,col,fil='#fff',a='start'):
            w=len(s)*size*.6+size*1.1; h=size*1.72; X=x-(0 if a=='start' else w if a=='end' else w/2)
            return f'<g class="eti">{await tb(f"""<path d="M{X},{y-h*.72} L{X+w},{y-h*.76} L{X+w-1},{y+h*.28} L{X+1.5},{y+h*.3} Z" fill="{col}"/>""",1.6)}<text x="{X+size*.55:g}" y="{y:g}" fill="{fil}" font-size="{size}">{s}</text></g>'
        async def cifra(s,x,y,size,a='start'):
            w=len(s)*size*.6+size*.4; X=x-(0 if a=='start' else w if a=='end' else w/2)
            return f'<g class="eti">{await tb(f"""<path d="M{X},{y-size*.86} L{X+w},{y-size*.92} L{X+w-2},{y+size*.24} L{X+2},{y+size*.28} Z" fill="#EFB43F"/>""",1.8)}<text x="{X+size*.2:g}" y="{y:g}" font-size="{size}">{s}</text></g>'
        # ── tenencia: dos trazos gordos, desde cero
        caja=await k('Q.mudanza(0,0,.62,{planta:1,sw:3.4})'); casa=await k('casa({x:0,y:0,w:56,h:34,d:24,roof:C.azul,sw:3.2})')
        for l in L:
            z=''
            for f,W,H,x0,x1,yb,pp,fs,an in (('h',720,430,34,548,388,3.5,14,TE),('v',350,372,34,238,332,2.95,12.5,TE)):
                X=lambda y:x0+(y-2002)/20*(x1-x0); Y=lambda v:yb-v*pp; q=''
                for v in (0,25,50,75,100): q+=(await tb(f'<path d="M0,{Y(v)} H{W}" stroke="#B4CBE0" stroke-width="2.4" fill="none"/>',1.2) if v else '')+tx(f'{v} %',0,Y(v)-6,'eje')
                q+=await tb(f'<path d="M0,{yb} H{W}" stroke="#161616" stroke-width="3.4" fill="none"/>',1.4)
                for d in TE:
                    if f=='h' or d['year'] in(2002,2008,2014,2022): q+=tx(d['year'],X(d['year']),yb+fs*1.75,'ano','start' if d['year']==2002 else 'middle')
                for key,col in (('65-74','#3A77E6'),('<35','#E05656')):
                    p=await tb('<path d="M'+' L'.join(f'{X(d["year"]):.1f},{Y(d[key]):.1f}' for d in TE)+f'" stroke="{col}" stroke-width="{10 if f=="h" else 8}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',1.5); q+=p.replace('<path ','<path class="tz" pathLength="1" ',1)
                a,b,c,d_=TE[0]['<35'],TE[-1]['<35'],TE[0]['65-74'],TE[-1]['65-74']; s=.98 if f=='h' else .72
                q+=f'<g class="eti">{await tb(f"""<g transform="translate({x1+(34 if f=="h" else 27)},{Y(d_)+(18 if f=="h" else 13)}) scale({s})">{casa}</g>""")}</g>'
                q+=f'<g class="eti">{await tb(f"""<g transform="translate({x1+(36 if f=="h" else 21)},{Y(b)+(20 if f=="h" else 15)}) scale({s})">{caja}</g>""")}</g>'
                if f=='h':
                    q+=tx(f'{c} %',X(2002)-2,Y(c)-16,'val')+await eti(T['may'][l],X(2002)+56,Y(c)-17,14.5,'#3A77E6')+tx(f'{d_} %',W,Y(d_)+8,'val','end')
                    q+=tx(f'{a} %',X(2002)-2,Y(a)+36,'val')+await eti(T['jov'][l],X(2002)-2,Y(a)+66,14.5,'#D24646')+await cifra(f'{b} %',W,Y(b)+10,34,'end')
                else:
                    q+=tx(f'{c} %',X(2002)-3,Y(c)-12,'val')+await eti(T['may'][l],X(2002)+44,Y(c)-13,12,'#3A77E6')+tx(f'{d_} %',W,Y(d_)+4,'val','end')
                    q+=tx(f'{a} %',X(2002)-3,Y(a)+34,'val')+await eti(T['jov'][l],X(2002)-3,Y(a)+66,12,'#D24646')+await cifra(f'{b} %',W+6,Y(b)+4,23,'end')
                z+=f'<svg class="gr gr--{f}" viewBox="0 0 {W} {H}" role="img" aria-label="{T["at"][l].format(a=a,b=b,c=c,d=d_)}">{q}</svg>'
            sal['tenencia'][l]=z
        # ── emancipación: una escalera que baja, un peldaño por año, desde cero
        for l in L:
            z=''
            for f,W,H,x0,w,d,yb,pp,fs in (('h',720,400,8,43,24,352,4.7,14),('v',350,310,2,21.4,13,268,3.55,12.5)):
                q=await tb(f'<path d="M0,{yb} H{W}" stroke="#B4CBE0" stroke-width="4" fill="none"/>',1.4); top=lambda v:yb-v*pp; a,b=EM[0]['tasa'],EM[-1]['tasa']
                P=[(x0+w,top(a)),(x0+15*w,top(a))]+[(x0+(i+u)*w,top(EM[i]['tasa'])) for i in range(14,0,-1) for u in(1,0)]; q+='<g class="falta">'+await tb('<path d="M'+' L'.join(f'{x:.1f},{y-d*.46:.1f}' for x,y in [(x+d*.8,y) for x,y in P[:2]]+[(x+d*.8,y+d*.46) for x,y in P[2:]])+' Z" fill="#CCDFF0"/>',2)+'</g>'
                for i,e in enumerate(EM):
                    s=await k(f'box({x0+i*w},{yb},{w},{e["tasa"]*pp},{d},{{front:C.red,side:mix(C.red,-.2),top:mix(C.red,.5),st:4,seed:{i+1},sw:{3.4 if f=="h" else 2.4}}})'); q+=f'<g class="pel" style="--i:{i}">{await tb(s,1.5)}</g>'
                    if e['year'] in(2011,2015,2020,2025): q+=tx(e['year'],x0+((i+.5)*w if i else 1),yb+fs*1.8,'ano','middle' if i else 'start')
                xf=x0+14*w; q+=await tb(f'<path d="M{x0+w+d*.8+4},{top(a)-d*.46} H{x0+15*w+d*.8}" stroke="#161616" stroke-width="2.6" stroke-dasharray="10 9" fill="none"/>',1)
                bx=await tb(f'<g transform="translate({xf+w*.5+3},{top(b)-3}) scale({.8 if f=="h" else .46})">{caja}</g>',1.4); q+=f'<g class="eti">{bx}</g>'
                q+=tx(f'{num(a,1,l)} %',x0,top(a)-d*.46-12,'val val--g')+await cifra(f'{num(b,1,l)} %',x0+15*w+d*.8,top(a)-d*.46-(20 if f=='h' else 14),34 if f=='h' else 25,'end')
                z+=f'<svg class="gr gr--{f}" viewBox="0 0 {W} {H}" role="img" aria-label="{T["ae"][l].format(a=num(a,1,l),b=num(b,1,l))}">{q}</svg>'
            sal['emancipacion'][l]=z
    pega(sal)
asyncio.run(asyncio.wait_for(main(),58))
