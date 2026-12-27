"""e_capas.py — las capas de los tres escenarios del capítulo 1: edificio, tiempo y coste. Todas las de un escenario comparten lienzo"""
from base3 import *
async def main():
    async with Dib() as t:
        await t.abre('vivienda'); k=t.k; g=t.guarda
        # ── EDIFICIO · 12 px por metro. Suelo en y=600; 45 m = 540 px; 18,75 m = 225 px. Lienzo 560 × 640
        E=(0,-76,560,716); X,Y,w,d=150,600,190,86; H45,H6=540,225
        await g('edif-suelo',[(lav(96,300,392,300),16),(await k(f'W.suelo(-20,600,{Y},4)+Q.hierba(74,{Y+1},.8,3)+Q.hierba(470,{Y+1},.7,8)'),2)],E)
        await g('edif-alto',[(await k(f'Q.pisos({X},{Y},{w},{H45},{d},13,{{seed:6}})'),3)],E)
        await g('edif-hueco',[(await k(f'Q.pisosF({X},{Y-H6},{w},{H45-H6},{d},7)'),2.4)],E)
        await g('edif-bajo',[(await k(f'Q.pisos({X},{Y},{w},{H6},{d},6,{{seed:11,acc:C.red}})'),3)],E)
        await g('edif-techo',[(await k(f'ln([[8,{Y-H45}],[552,{Y-H45}]],4,C.red,`stroke-dasharray="15 12"`)+Q.avion(430,2,.8,3.6)+ln([[262,-8],[318,-4]],2.6,"#9AA0A6",`stroke-dasharray="2 11"`)+ln([[250,10],[322,10]],2.6,"#9AA0A6",`stroke-dasharray="2 11"`)'),1.8)],E)
        dx,dy=d*.8,-d*.46; T=Y-H6
        await g('edif-cte',[(await k('''const [X,Y,w,d,T,dx,dy]=arg; const e=13; let s='';
            // capa de aislante alrededor: franja amarilla rayada, con su canto
            const F=[[X-e,Y],[X-e,T-e],[X+w+e,T-e],[X+w+e,Y],[X+w,Y],[X+w,T],[X,T],[X,Y]]; s+=pg([[X-e,T-e],[X-e+dx,T-e+dy],[X+w+e+dx,T-e+dy],[X+w+e,T-e]],mix(C.yellow,.45),4)+pg([[X+w+e,Y],[X+w+e+dx,Y+dy],[X+w+e+dx,T-e+dy],[X+w+e,T-e]],mix(C.yellow,-.14),4)+stip([[X+w+e,Y],[X+w+e+dx,Y+dy],[X+w+e+dx,T-e+dy],[X+w+e,T-e]],{n:40,seed:4,dir:[.3,1],r:1.7,op:.4})+pg(F,C.yellow,4);
            for(let y=T+6;y<Y-4;y+=13) s+=ln([[X-e+2,y+9],[X-2,y]],1.6,mix(C.yellow,-.45))+ln([[X+w+2,y+9],[X+w+e-2,y]],1.6,mix(C.yellow,-.45)); for(let x=X+4;x<X+w-6;x+=13) s+=ln([[x,T-2],[x+9,T-e+2]],1.6,mix(C.yellow,-.45));
            s+=Q.placa(X+6,T-e-6,46,40)+Q.placa(X+62,T-e-6,46,40)+Q.placa(X+118,T-e-6,46,40)+Q.aerotermia(X+w+6,T-e-20,3); return s''',[X,Y,w,d,T,dx,dy]),2.6)],E)
        await g('edif-red',[(await k(f'''Q.toma(470,{Y},1.02)+Q.trazo('M{X+w+dx-6},{Y-34} C{X+w+dx+30},{Y-34} {X+w+dx+8},{Y-104} {X+w+dx+34},{Y-112}',6)'''),2.6),(await k(f'Q.enchufe({X+w+dx+46},{Y-134},1.05,4,22)'),2),(await k(f'ln([[424,{Y-116}],[520,{Y-6}]],11,C.red)+ln([[520,{Y-116}],[424,{Y-6}]],11,C.red)'),3)],E)
        # ── TIEMPO · 20 px por año. Suelo en 470; 20 años = 400 px. Lienzo 560 × 510
        Tt=(0,-14,560,524); Ti=(84,-14,560,524); X,Y,w,d,u=170,470,210,74,20
        await g('tiempo-suelo',[(lav(132,130,470,340),16),(await k(f'W.suelo(60,690,{Y},4)'),1.8)],Ti)
        reg=await k(f'Q.regla({X-8},{Y},{u},20)'); num=''.join(letras(str(n),X-40,Y-n*u+(6 if n else 0),17,'end') for n in(0,5,10,15,20))
        await g('tiempo-regla',[(reg,1.8),(num,0)],Ti)
        capa=lambda y,a,col,extra='':k(f'Q.capa({X},{y},{w},{a*u},{d},{col},{{st:20}}){extra}')
        await g('tiempo-A',[(await k(f'W.sombra({X+w/2+20},{Y+4},{w*.62},8)')+await capa(Y,12,'C.blue',f'+Q.hojas({X+9},{Y-158},{w-18},152,10,8)'),2.6)],Ti)
        await g('tiempo-B',[(await capa(Y-240,5,'C.yellow'),2.6)],Ti)
        await g('tiempo-C',[(await capa(Y-340,1,'C.red'),2.2)],Ti)
        await g('tiempo-D',[(await k(f'Q.capa({X},{Y-360},{w},{2*u},{d},mix(C.orange,.55),{{st:16,rayas:mix(C.orange,-.05)}})'),2.4)],Ti)
        await g('tiempo-llave',[(await k(f'A.llave({X+78},{Y-446},.95,4,-14)'),2)],Ti)
        # ── COSTE · la torre son 192 partes = 384 px (2 px por parte). Suelo en 470. Lienzo 560 × 510
        X,w,d=300,170,70
        await g('coste-suelo',[(lav(210,70,320,400),16),(await k(f'W.suelo(-20,600,{Y},4)'),1.8)],Tt)
        await g('coste-0',[(await k(f'W.sombra({X+w/2+20},{Y+4},{w*.64},8)+Q.capa({X},{Y},{w},192,{d},C.blue,{{st:22}})+Q.hojas({X+9},{Y-122},{w-18},116,8,6)'),2.6)],Tt)
        await g('coste-A',[(await k(f'Q.capa({X},{Y-192},{w},48,{d},mix(C.green,.1))+Q.monedas({X+w-34},{Y-197},4,17,8,2.4)'),2.4)],Tt)
        await g('coste-B',[(await k(f'Q.capa({X},{Y-240},{w},48,{d},C.orange)+Q.casco({X+w-33},{Y-250},17,2.8)'),2.4)],Tt)
        await g('coste-C',[(await k(f'Q.capa({X},{Y-288},{w},48,{d},C.red)+Q.ladrillos({X},{Y-288},{w},48,4,2)'),2.2)],Tt)
        await g('coste-D',[(await k(f'Q.capa({X},{Y-336},{w},48,{d},C.grey)+rc({X+w-41},{Y-376},34,26,"#fff",2.8,2)+ln([[{X+w-36},{Y-370}],[{X+w-27},{Y-363}],[{X+w-21},{Y-366}],[{X+w-11},{Y-355}]],3,C.red)'),2.2)],Tt)
        # escaleras: hogar joven medio, 112/192 = 224 px; familia trabajadora, 54/192 = 108 px
        await g('coste-mercado',[(await k(f'ln([[14,{Y-384}],[552,{Y-384}]],4,C.ink,`stroke-dasharray="15 12"`)+Q.precio(60,{Y-340},.8,0,3.6)'),1.6)],Tt)
        await g('coste-joven',[(await k(f'Q.escalera(166,{Y},224,14)+ln([[250,{Y-224}],[{X-6},{Y-224}]],3.4,C.ink,`stroke-dasharray="10 9"`)'),2.4)],Tt)
        await g('coste-trabajadora',[(await k(f'Q.escalera(58,{Y},108,14)+ln([[118,{Y-108}],[{X-6},{Y-108}]],3.4,C.ink,`stroke-dasharray="10 9"`)'),2.4)],Tt)
asyncio.run(asyncio.wait_for(main(),58))
