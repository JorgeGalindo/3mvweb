"""e_objetos.py — los dibujos sueltos: las fichas de medidas, el antes y el después, las casas del gráfico, el mando del simulador"""
from base3 import *
async def main():
    async with Dib() as t:
        await t.abre('vivienda','permisos'); k=t.k; P=lambda c,a=None:t.k(c,a,'permisos'); V=(0,0,288,192); Y=170; g=t.guarda; S=lambda w=288:f'W.suelo(-20,{w+20},{Y},4)'
        nota=lambda c:f"const r={c}; return typeof r==='string'?r:r.svg"
        sel=lambda txt,x,y,a,col,w:f'<g transform="translate({x},{y}) rotate({a})"><rect x="{-w/2}" y="-21" width="{w}" height="42" fill="#fff" stroke="{col}" stroke-width="4.5"/>{letras(txt,0,10,29,"middle",col)}</g>'
        ok=lambda x,y,a:f'<g transform="translate({x},{y}) rotate({a})"><rect x="-26" y="-22" width="52" height="44" fill="#fff" stroke="#2A8662" stroke-width="4.5"/><path d="M-13,1 L-4,11 L14,-11" fill="none" stroke="#2A8662" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/></g>'
        # palancas para construir
        await g('pal-1',[(lav(34,24,220,120),13),(await k(f'{S()}+W.sombra(140,{Y+2},92)+Q.sobreNO(138,112,1.08,-4)'),2.6),(ok(196,132,8),1.6)],V)
        await g('pal-2',[(lav(28,26,232,118),13),(await k(f'{S()}+W.sombra(96,{Y+2},62)+Q.cal(92,104,1.08,-3,{{tacha:7,marca:[7]}})'),2.6),(await P('return PZ.crono(210,170,40)'),2.4)],V)
        await g('pal-3',[(lav(96,22,176,122),13),(await k(f'{S()}+casa({{x:206,y:{Y},w:78,h:48,d:32,roof:C.green,sw:3.6}})+Q.barrera(62,{Y},118,-58,1,4)'),2.6)],V)
        await g('pal-4',[(await k(S()),1.8),(await P(nota('PZ.planoBarrio(138,92,.98)')),2.6),(await P('return PZ.chincheta(196,96,.78,C.red)'),2)],V)
        await g('pal-5',[(lav(64,14,206,130),13),(await k(f'{S()}+Q.pisos(44,{Y},58,66,28,3,{{bays:3,seed:3,sw:3.4,acc:C.azul}})+Q.pisos(150,{Y},62,140,30,6,{{bays:3,seed:8,sw:3.4}})+Q.flecha(122,130,80,9,C.green)'),2.4)],V)
        await g('pal-6',[(lav(18,30,250,112),13),(await k(f'{S()}+Q.pisos(20,{Y},56,104,26,4,{{bays:3,seed:5,sw:3.4,acc:C.green}})+Q.pisos(106,{Y},56,126,26,5,{{bays:3,seed:15,sw:3.4,acc:C.green}})+A.llave(204,112,.92,3.8,38)'),2.4)],V)
        await g('pal-7',[(lav(40,18,214,122),13),(await k(f'{S()}+Q.camion(142,{Y},.82,3.8)'),2.4)],V)
        # palancas para regular
        await g('reg-1',[(lav(24,20,236,122),13),(await P(f"return W.suelo(-20,308,{Y},4)+PZ.palmera(212,{Y},.62)"),2.2),(await k(f'A.maleta(96,{Y},.92,4)+A.paja(98,{Y-138},34,3.8)'),2.4)],V)
        await g('reg-2',[(lav(26,46,238,98),13),(await k(f'{S()}+casa({{x:134,y:{Y},w:88,h:54,d:34,roof:C.red,sw:3.6}})+Q.paraguas(148,74,58,4)'),2.4)],V)
        jz=await P(nota(f'PZ.juzgado(102,{Y},.29)'))
        await g('reg-3',[(lav(28,24,232,120),13),(await k(S()),1.8),(jz,2),(await k(f'W.sombra(232,{Y+2},44)+Q.cal(228,122,.82,4,{{tacha:12}})'),2.4)],V)
        await g('reg-4',[(lav(30,22,226,122),13),(await k(f'{S()}+W.sombra(116,{Y+2},64)+Q.contrato(112,98,.92,-4)+A.llave(166,136,1,4,-22)'),2.4)],V)
        # antes y después de 2007; los dos amplificadores
        V2=(0,0,336,176); Y=158
        await g('antes',[(lav(150,26,172,108),13),(await k(f'W.suelo(-20,356,{Y},4)+casa({{x:184,y:{Y},w:62,h:40,d:26,roof:C.azul,sw:3.4}})+casa({{x:268,y:{Y},w:62,h:40,d:26,roof:C.red,sw:3.4}})+Q.barrera(56,{Y},106,-60,.98,3.8)'),2.4)],V2)
        await g('despues',[(lav(150,26,172,108),13),(await k(f'W.suelo(-20,356,{Y},4)+fantasma({{x:278,y:{Y},w:62,h:40,d:26,sw:3}})+A.papeles(196,{Y-2},.92,3.6,12)+Q.barrera(50,{Y},196,0,.98,3.8)'),2.4)],V2)
        await g('silencio',[(lav(48,20,240,112),13),(await k(f'W.suelo(-20,356,{Y},4)+W.sombra(168,{Y+2},96)+Q.sobreNO(164,98,1.1,-3)'),2.6),(sel('NO',214,122,9,'#D24646',74),1.6)],V2)
        dom=await k(f"const Y={Y},c=[C.red,C.azul,C.yellow,C.green,C.lila,C.orange]; let s=W.suelo(-20,356,Y,4)+W.sombra(180,Y+3,150,6); [[290,2],[250,8],[212,20],[176,34],[142,48],[104,64]].forEach(([x,a],i)=>{{s+=Q.carpeta(x,Y-Math.max(0,Math.sin(a*Math.PI/180)*30-3),a,c[i],96,3.6)}}); return s")
        await g('domino',[(lav(70,16,250,118),13),(dom,2.4),(await k('Q.sobreNO(50,52,.46,-16,3.4)+W.estela("M82,40 C98,36 108,40 116,46",3.4)'),1.8)],V2)
        # evaluación ambiental
        V3=(0,0,432,276); Y=252
        mo=await P(f'const s=r=>typeof r==="string"?r:r.svg; return s(PZ.montonCarpetas(150,{Y},11,{{w:150,h:17,lean:12}}))'); mo2=await P(f'const s=r=>typeof r==="string"?r:r.svg; return s(PZ.montonCarpetas(306,{Y},5,{{w:132,h:17,seed:7}}))')
        await t.escena('ev-cabeza',[(await k(f'W.suelo(-20,460,{Y},4)'),1.6,'f'),(lav(60,34,330,168),13,'l'),(mo,2.4,'o'),(mo2,2.4,'o'),(await P(f'return PZ.crono(306,{Y-88},38)'),2.2,'o')],V3)
        # iconos de los gráficos
        for n,o in (('casa-verde','{roof:C.green}'),('casa-roja','{roof:C.red}'),('casa-hueco','{ghost:true}')): await g(n,[(await k(f'mini.casa(24,41,34,Object.assign({{sw:2}},{o}))'),1.1)],(0,0,48,44))
        await g('mando',[(await k('mini.casa(28,49,40,{roof:C.red,sw:2.6})'),1.2)],(0,0,56,56))
        await g('bandera',[(await k('Q.bandera(10,92,84,1,3)'),1.2)],(0,0,64,96))
asyncio.run(asyncio.wait_for(main(),58))
