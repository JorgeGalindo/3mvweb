"""e_libro.py — el volumen del libro: las hojas y el marco que rodean la portada. Salida: assets/tinta/libro-hojas.svg y libro-marco.svg"""
import asyncio,sys; sys.path.insert(0,sys.path[0]); from dib import *
OUT=AQUI.parents[1]/'assets/tinta'
async def main():
    async with Taller() as t:
        V=lambda c,a=None:t.js('vivienda',c,a)
        async def guarda(nom,capas,vb):
            s=''.join([await t.tiembla(c,amp=amp,pref=f'{nom}{i}') for i,(c,amp) in enumerate(capas)]); (OUT/f'{nom}.svg').write_text(svg(s,*vb)); print(nom)
        # ── el libro como objeto: cubierta 288 × 454, lomo de hojas de 40 de fondo
        w,h,dx,dy=288,454,38,22
        hojas=await V('''const [w,h,dx,dy]=arg,{C,pg,ln,stip,mix}=K; const x=6,y=dy+8; let s=`<ellipse cx="${x+w/2+26}" cy="${y+h+5}" rx="${w/2+26}" ry="8" fill="#000" opacity=".13"/>`;
          const L=[[x+w,y],[x+w+dx,y-dy],[x+w+dx,y+h-dy],[x+w,y+h]],T=[[x,y],[x+w,y],[x+w+dx,y-dy],[x+dx,y-dy]];
          s+=pg(L,'#fff',4)+stip(L,{n:70,seed:3,dir:[.3,1],r:1.5,op:.42}); for(let i=1;i<7;i++) s+=ln([[x+w+dx*i/7,y-dy*i/7+4],[x+w+dx*i/7,y+h-dy*i/7-4]],1.5,'#9AA0A6'); s+=pg(T,'#fff',4); for(let i=1;i<4;i++) s+=ln([[x+dx*i/4+4,y-dy*i/4],[x+w+dx*i/4-4,y-dy*i/4]],1.5,'#9AA0A6'); return s''',[w,h,dx,dy])
        await guarda('libro-hojas',[(hojas,3)],(0,0,w+dx+12,h+dy+26))
        await guarda('libro-marco',[(f'<rect x="6" y="{dy+8}" width="{w}" height="{h}" fill="none" stroke="#161616" stroke-width="4"/>',3)],(0,0,w+dx+12,h+dy+26))
asyncio.run(main())
