"""e_cabeceras.py — la calle de la portada y los cuatro dibujos que abren los capítulos (assets/tinta/)"""
from base3 import *
SUELO='#B4CBE0'
async def main():
    async with Dib() as t:
        await t.abre('vivienda','permisos'); k=t.k; P=lambda c,a=None:t.k(c,a,'permisos')
        # ── la calle: 12 parcelas (1 casa = 100.000 hogares nuevos); en pie, 4,65
        async def calle(nom,cel,w,d,filas,Y0,paso,vb,sw):
            h=w*.62; R=['C.red','C.azul','C.yellow','C.green']; obj=[]
            for r in range(filas): obj.append((await k(f'W.suelo(-60,{vb[2]+60},{Y0+r*paso},{sw})'),1.6,'f'))
            por=12//filas
            for i in range(12):
                r,c=divmod(i,por); x=c*cel+cel*.40+1; y=Y0+r*paso
                if i<4: s=await k(f'casa({{x:{x},y:{y},w:{w},h:{h},d:{d},sw:{sw},roof:{R[i]}}})')
                elif i==4:
                    s=await k(f'fantasma({{x:{x},y:{y},w:{w},h:{h},d:{d},sw:{sw*.85}}})')
                    # la quinta va por el 65 %: se corta a esa altura del total (muro + tejado)
                    alto=h+w*.4; cor=y-alto*.65; dx,dy=d*.8,-d*.46; L,RR=x-w/2,x+w/2
                    s+=await k('''const [L,R,y,c,dx,dy,w,h,sw]=arg; const t=y-c; let s=pg([[R,y],[R+dx,y+dy],[R+dx,c+dy],[R,c]],C.shade,sw)+rc(L,c,R-L,t,'#fff',sw)+pg([[L,c],[R,c],[R+dx,c+dy],[L+dx,c+dy]],mix(C.kraft,.35),sw); s+=rc(L+w*.17,y-h*.62,w*.24,h*.62,C.yellow,sw*.9)+rc(L+w*.55,y-h*.62,w*.3,h*.36,C.blue,sw*.9); return s''',[L,RR,y,cor,dx,dy,w,h,sw])
                else:
                    s=await k(f'fantasma({{x:{x},y:{y},w:{w},h:{h},d:{d},sw:{sw*.85}}})')
                    if i%2 and i>5: s+=await k(f'Q.hierba({x-w*.62},{y+1},{w/90:.2f},{i})')
                    if i in(6,9): s+=await k(f'Q.hierba({x+w*.2},{y+2},{w/110:.2f},{i+20})')
                obj.append((s,1.6 if w<50 else 2.6,'o'))
            await t.escena(nom,obj,vb,.25,.07)
        await calle('calle',92,59,26,1,104,0,(0,0,1104,116),3)
        await calle('calle-movil',57,36,15,2,64,78,(0,0,342,150),2.2)
        # ── cabeceras de capítulo, 432 × 276, suelo en 252
        Y=252
        await t.escena('cap01',[(await k(f'W.suelo(-20,460,{Y})'),1.6,'f'),(lav(196,34,230,190),13,'l'),
            (await k('Q.gruaF(338,196,150,120,3)'),2.4,'o'),
            (await k('''pg([[96,250],[330,250],[424,196],[190,196]],mix(C.kraft,.72),3.4)+stip([[96,250],[330,250],[424,196],[190,196]],{n:46,seed:7,dir:[.4,1],r:1.8,op:.45,col:mix(C.kraft,-.28)})+Q.valla(190,196,424,196,{h:46,seed:3,gap:34})+Q.valla(190,196,140,225,{h:44,seed:5,gap:26})'''),2.4,'o'),
            (await k('fantasma({x:212,y:240,w:86,h:52,d:34,sw:3})'),2.4,'o'),(await k('fantasma({x:318,y:236,w:80,h:48,d:32,sw:3})'),2.4,'o'),
            (await k('Q.hierba(122,250,.62,4)+Q.hierba(268,246,.5,9)+Q.hierba(388,220,.55,15)+Q.hierba(170,214,.42,22)'),1.6,'o'),
            (await k(f'W.sombra(62,{Y+3},50)+Q.cartel(62,{Y},.92)'),2.6,'o')],(0,0,432,276))
        await t.escena('cap02',[(await k(f'W.suelo(-20,460,{Y})'),1.6,'f'),(lav(214,30,212,170),13,'l'),
            (await k(f'Q.pisos(296,{Y},92,196,44,5,{{bays:3,seed:4,sw:3.4}})'),2.4,'o'),
            (await k(f'Q.mudanza(34,{Y},.62,{{planta:1,sw:3.4}})'),2.4,'o'),(await k(f'A.maleta(92,{Y},.5,3.4,C.azul)'),2.2,'o'),
            (await k(f'Q.mudanza(140,{Y},.6,{{dos:1,sw:3.4}})'),2.4,'o'),(await k(f'A.maleta(192,{Y},.46,3.4,C.lila)'),2.2,'o'),(await k(f'Q.mudanza(240,{Y},.62,{{planta:1,sw:3.4}})'),2.4,'o'),
            (await k(f'Q.postes([10,84,158,232,284],{Y+10},46,3)'),1.8,'o'),
            (await k('Q.precio(238,128,.86,-7,3.6)+Q.flecha(198,150,74,8)'),2.2,'o')],(0,0,432,276))
        gr=await P(f'const r=PZ.grua(96,{Y},.42,{{cable:.3}}); return JSON.stringify([r.svg||r,r.gancho||null])'); gr,gan=json.loads(gr); gx,gy=(gan if isinstance(gan,list) else (gan['x'],gan['y'])) if gan else (200,120); print('gancho',gx,gy)
        await t.escena('cap03',[(await k(f'W.suelo(-20,460,{Y})'),1.6,'f'),(lav(130,40,284,170),13,'l'),
            (gr,2.2,'o'),(await k(f'fantasma({{x:{gx},y:{Y},w:66,h:40,d:26,sw:3}})'),2.4,'o'),
            (await k(f'casa({{x:304,y:{Y},w:72,h:44,d:28,sw:3.2,roof:C.azul}})'),2.4,'o'),(await k(f'casa({{x:392,y:{Y},w:54,h:36,d:24,sw:3.2,roof:C.yellow}})'),2.4,'o'),
            (await k(f'ln([[{gx},{gy}],[{gx}-24,{gy}+24]],2.6)+ln([[{gx},{gy}],[{gx}+24,{gy}+24]],2.6)+casa({{x:{gx},y:{gy}+78,w:66,h:40,d:26,sw:3,roof:C.red,shadow:false}})'),2.2,'o')],(0,0,432,276))
        await t.escena('cap04',[(await k(f'W.suelo(-20,460,{Y})'),1.6,'f'),(lav(150,20,276,196),13,'l'),
            (await k(f'Q.pisos(262,{Y-8},84,164,38,4,{{bays:3,seed:9,sw:3.2,sombra:false}})'),2.2,'o'),
            (await k(f'HIELO.block(238,{Y},138,212,{{d:64,op:.5,sw:3.4}})'),2.4,'o'),
            (await k(f'Q.precio(98,176,1.16,0,4)'),2.4,'o'),(await k(f'HIELO.block(44,{Y},112,166,{{d:44,op:.5,sw:3.4}})'),2.4,'o'),
            (await k('HIELO.copo(204,56,15)+HIELO.copo(24,64,11,{sw:3})+HIELO.copo(410,118,10,{sw:3})'),1,'o')],(0,0,432,276))
asyncio.run(asyncio.wait_for(main(),58))
