"""formas.py — las formas de tinta de la hoja de estilos (subrayador, etiqueta, marco, lavado, suelo) como variables CSS. Salida: formas.css, que se pega en styles.css"""
import asyncio,sys,json,urllib.parse; sys.path.insert(0,sys.path[0]); from dib import *
C=dict(tinta='#161616',papel='#F6F6F3',amarillo='#EFB43F',rojo='#E05656',azul='#3A77E6',celeste='#A9CFF0',verde='#3CBF8C',lavado='#CCDFF0',linea='#B4CBE0',blanco='#FFFFFF',gris='#CBCBC5',carbon='#242425')
uri=lambda s:"url(\"data:image/svg+xml,"+s.replace('"',"'").replace('#','%23').replace('<','%3C').replace('>','%3E')+"\")"
def lienzo(w,h,c,par=True): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"'+(' preserveAspectRatio="none"' if par else f' width="{w}" height="{h}"')+f'>{c}</svg>'
async def main():
    v={}
    async with Taller() as t:
        T=lambda s,**o:t.tiembla(s,**o)
        limpia=lambda s:s.replace('<g stroke-linecap="round" stroke-linejoin="round">','').replace('</g>','')
        # subrayador: rectángulo girado -1,1°, como hl() del kit
        import math
        def giro(w,h,a,m=0):
            c=(w/2,h/2); a=math.radians(a); P=[(m,m),(w-m,m),(w-m,h-m),(m,h-m)]
            return 'M'+' L'.join(f'{c[0]+(x-c[0])*math.cos(a)-(y-c[1])*math.sin(a):.1f},{c[1]+(x-c[0])*math.sin(a)+(y-c[1])*math.cos(a):.1f}' for x,y in P)+' Z'
        for nom,col in dict(amarillo=C['amarillo'],celeste=C['celeste']).items():
            v['hl-'+nom]=lienzo(300,64,limpia(await T(f'<path d="{giro(296,54,-1.1).replace("M","M",1)}" fill="{col}" transform="translate(2,5)"/>',amp=3.2,frec=.02,paso=9)))
        for nom,col in dict(negra=C['tinta'],azul=C['azul'],roja=C['rojo'],verde=C['verde'],blanca=C['blanco'],amarilla=C['amarillo'],gris=C['gris']).items():
            v['tag-'+nom]=lienzo(200,34,limpia(await T(f'<rect x="1" y="1.4" width="198" height="31" fill="{col}"/>',amp=2.4,frec=.024,paso=9)))
        # marcos de tinta (border-image, corte de 10): hueco y relleno
        for nom,(w,h,sw) in dict(marco=(640,420,3.6),marcop=(240,120,3)).items():
            for rel,fill in (('', 'none'),('-blanco',C['blanco']),('-amarillo',C['amarillo']),('-tinta',C['tinta'])):
                if nom=='marco' and rel in('-amarillo','-tinta'): continue
                v[nom+rel]=lienzo(w,h,limpia(await T(f'<rect x="5" y="5" width="{w-10}" height="{h-10}" fill="{fill}" stroke="{C["tinta"]}" stroke-width="{sw}"/>',amp=3.2,frec=.014,paso=12)).replace('/>',' stroke-linejoin="round"/>'),False)
        v['marcop-carbon']=lienzo(240,120,limpia(await T(f'<rect x="5" y="5" width="230" height="110" fill="none" stroke="{C["papel"]}" stroke-width="3"/>',amp=3.2,frec=.014,paso=12)).replace('/>',' stroke-linejoin="round"/>'),False)
        # lavado de borde roto (corte de 34)
        v['lavado']=lienzo(720,480,limpia(await T(f'<rect x="12" y="12" width="696" height="456" fill="{C["lavado"]}"/>',amp=15,frec=.021,paso=6)),False)
        # suelo y raya: pieza de 480 que empalma consigo misma
        pg=await t.pagina('vivienda')
        async def raya(col,sw,amp,W=480):
            d=await pg.evaluate('''([W,amp])=>{let p=[];for(let x=0;x<=W;x+=12){const e=Math.min(1,x/70,(W-x)/70);p.push([x,(6+amp*ruidoT(x*.016,3.3,1)*e).toFixed(1)])}return 'M'+p.map(q=>q.join(' ')).join('L')}''',[W,amp])
            return lienzo(W,12,f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}"/>',False)
        v['suelo']=await raya(C['linea'],3,1.6); v['raya']=await raya('#C9D6E2',1.6,1.3); v['raya-tinta']=await raya(C['tinta'],3,1.8); v['raya-carbon']=await raya('#4A4A4E',1.6,1.3)
        # borde de papel roto para entrar en el carbón
        d=await pg.evaluate('''()=>{let p=[];const W=960;for(let x=0;x<=W;x+=6){const e=Math.min(1,x/60,(W-x)/60);p.push([x,(15+11*ruidoT(x*.021,8.1,1)*e+3*ruidoT(x*.09,2.2,2)*e).toFixed(1)])}return 'M0 0H960V'+p[p.length-1][1]+'L'+p.reverse().map(q=>q.join(' ')).join('L')+'Z' }''')
        v['roto']=lienzo(960,32,f'<path d="{d}" fill="{C["papel"]}"/>',False)
        # reproducir: triángulo
        v['play']=lienzo(40,40,limpia(await T('<path d="M12,8 L32,20 L12,32 Z" fill="#fff" stroke="#fff" stroke-width="2"/>',amp=1.6,paso=6)),False)
        # celo
        v['celo']=lienzo(110,34,limpia(await T('<path d="M4,6 L106,3 L104,30 L6,31 Z" fill="#F2DDA4" fill-opacity=".88"/>',amp=4,frec=.05,paso=5)))
    out=':root{\n'+'\n'.join(f'  --{k}: {uri(s)};' for k,s in v.items())+'\n}\n'
    open(AQUI/'formas.css','w').write(out); print(len(out),'bytes'); [print(f'{k:16s}{len(s)}') for k,s in v.items()]
asyncio.run(main())
