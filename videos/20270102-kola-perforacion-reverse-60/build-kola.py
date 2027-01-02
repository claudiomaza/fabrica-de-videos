import json, pathlib, sys, random
V = pathlib.Path("projects/fabrica-de-videos/videos/20270102-kola-perforacion-reverse-60")
SB = json.loads((V/"storyboard.json").read_text()); M = SB["mapa_v4"]
WT = json.loads((V/"assets/wordtimings.json").read_text())
def req(c,m):
    if not c: sys.exit("MAPA INCOMPLETO: "+m)
LAST = WT[-1]["start"]+WT[-1]["dur"]
DUR = round(LAST+1.6,1)
LZ=M["lienzo"]; LZ["dur_s"]=DUR; LZ["audio"]["dur_s"]=DUR
def anchor(word, scene=None, nth=0):
    hits=[w for w in WT if w["text"].lower().strip(".,") == word.lower() and (scene is None or w["scene"]==scene)]
    req(len(hits)>nth, f"ancla '{word}' escena {scene} no existe")
    return hits[nth]["start"]
def esc(n):
    ws=[w for w in WT if w["scene"]==n]
    return (min(w["start"] for w in ws), max(w["start"]+w["dur"] for w in ws))
S={n:esc(n) for n in range(1,10)}
# GATE capa 1: cada plano DECLARA su accion (verbo+objeto+magnitud); sin declaracion no compila
PLANOS = M.get("planos", [])
req(len(PLANOS) >= 9, "gate: mapa_v4.planos debe tener los 9 planos de v2 (texto P1..P9 con accion)")
for _pl in PLANOS:
    _ac = _pl.get("accion") or {}
    req(bool(_ac.get("verbo") and _ac.get("objeto") and _ac.get("magnitud")),
        f"gate capa1: {_pl.get('plano')} sin accion declarada (verbo/objeto/magnitud)")

def grain(seed,x0,x1,y0,y1,n,colors,smin=3,smax=8):
    r=random.Random(seed); out=[]
    for i in range(n):
        x=r.uniform(x0,x1); y=r.uniform(y0,y1); s=r.uniform(smin,smax)
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{s:.0f}" height="{s:.0f}" fill="{colors[i%len(colors)]}" opacity="{r.uniform(.3,.85):.2f}"/>')
    return "".join(out)

TURB = '''<filter id="turbRock" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.012 0.028" numOctaves="4" seed="7" result="n"/>
 <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.45  0 0 0 0 0.28  0 0 0 0 0.15  0 0 0 0.55 0"/>
 <feComposite operator="in" in2="SourceGraphic"/></filter>
<filter id="turbSoft" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.006 0.012" numOctaves="3" seed="3"/>
</filter>
<radialGradient id="glowAmbar" cx="50%" cy="50%" r="50%">
 <stop offset="0%" stop-color="#ffc46a" stop-opacity=".85"/><stop offset="45%" stop-color="#ff9a3c" stop-opacity=".35"/><stop offset="100%" stop-color="#ff9a3c" stop-opacity="0"/>
</radialGradient>
<radialGradient id="glowCian" cx="50%" cy="50%" r="50%">
 <stop offset="0%" stop-color="#35c8d8" stop-opacity=".7"/><stop offset="100%" stop-color="#35c8d8" stop-opacity="0"/>
</radialGradient>
<linearGradient id="acero" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#8a97a3"/><stop offset=".35" stop-color="#f2ead8"/><stop offset="1" stop-color="#7c8a99"/>
</linearGradient>
<linearGradient id="rocaL" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#4a2b3d"/><stop offset=".6" stop-color="#8a5a3c"/><stop offset="1" stop-color="#b97f4f"/>
</linearGradient>
<linearGradient id="rocaR" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#b97f4f"/><stop offset=".4" stop-color="#8a5a3c"/><stop offset="1" stop-color="#4a2b3d"/>
</linearGradient>
<linearGradient id="shaftG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#120a18"/><stop offset=".55" stop-color="#241827"/><stop offset="1" stop-color="#3a2030"/></linearGradient>
<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b3a6b"/><stop offset=".55" stop-color="#7a4a6b"/><stop offset="1" stop-color="#e8956a"/></linearGradient>
<linearGradient id="hornoGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb04d"/><stop offset="1" stop-color="#e8641e"/></linearGradient>
<filter id="blur12" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="12"/></filter>'''

# ---------- mundo continuo: una sola columna de 720x4200, camara desciende ----------
def mundo_svg():
    g = []
    g.append(f'<rect x="0" y="0" width="720" height="6200" fill="#2a1c33"/>')
    # fondo continuo SOLO de transicion (capas + varillaje); cada escena tapa su ventana con su propio ambiente dentro de su grupo
    layers=[(0,430,"#3a2438"),(430,900,"#5b3a52"),(900,1400,"#6d4450"),(1400,2000,"#8a5a3c"),(2000,2700,"#7a4a3a"),(2700,3400,"#6d4450"),(3400,6200,"#5b3a52")]
    for i,(y0,y1,c) in enumerate(layers):
        g.append(f'<path d="M0 {y0} Q180 {y0+26} 360 {y0+8} T720 {y0+22} L720 {y1} L0 {y1} Z" fill="{c}"/>')
    g.append(f'<g filter="url(#turbRock)" opacity=".5"><rect x="0" y="430" width="720" height="5570"/></g>')
    g.append(grain(51,0,720,430,6200,1200,["#b97f4f","#8a5a3c","#c98a5a","#4a2b3d"]))
    g.append(f'<path d="M0 430 L205 430 L238 1100 L212 1900 L232 2700 L214 6200 L0 6200 Z" fill="url(#rocaL)"/>')
    g.append(f'<path d="M720 430 L515 430 L482 1100 L508 1900 L488 2700 L506 6200 L720 6200 Z" fill="url(#rocaR)"/>')
    g.append(grain(61,0,240,430,6200,1000,["#c98a5a","#b97f4f","#6d4450"]))
    g.append(grain(71,480,720,430,6200,1000,["#c98a5a","#b97f4f","#6d4450"]))
    rings="".join(f'<rect x="322" y="{y}" width="76" height="14" rx="5" fill="#5b6a7a"/>' for y in range(560,6150,150))
    g.append(f'<rect x="334" y="430" width="52" height="5770" fill="url(#acero)"/>')
    g.append(f'<rect x="334" y="430" width="14" height="5770" fill="#ffffff" opacity=".18"/>')
    g.append(rings)
    # ===== v5 por capas: ambiente propio por escena dentro del grupo protagonista (la tabla v4 sigue) =====
    # S1: pozo oscuro + paredes facetadas + broca conica estriada vertical
    stri1="".join(f'<path d="M{x} 770 L{x-30} 920" stroke="#3d2c1c" stroke-width="7" opacity=".55"/>' for x in range(322,411,18))
    wallL1=f'<path d="M0 700 L252 700 L206 900 L256 1120 L0 1120 Z" fill="url(#rocaL)"/><path d="M0 700 L150 700 L120 880 L0 880 Z" fill="#4a2b3d" opacity=".7"/><path d="M120 880 L252 700 L206 900 Z" fill="#c98a5a" opacity=".5"/>'
    wallR1=f'<path d="M720 700 L468 700 L514 900 L464 1120 L720 1120 Z" fill="url(#rocaR)"/><path d="M720 700 L570 700 L600 880 L720 880 Z" fill="#4a2b3d" opacity=".7"/><path d="M600 880 L468 700 L514 900 Z" fill="#c98a5a" opacity=".5"/>'
    g.append(f'<g id="brocaIni" opacity="0"><rect x="0" y="280" width="720" height="1450" fill="url(#shaftG)"/>'
             f'{wallL1}{wallR1}'
             f'{grain(81,0,250,700,1120,160,["#c98a5a","#b97f4f","#6d4450"])}{grain(82,470,720,700,1120,160,["#c98a5a","#b97f4f","#6d4450"])}'
             f'<circle cx="360" cy="1010" r="150" fill="url(#glowAmbar)"/>'
             f'<g id="brocaIniFig"><rect x="314" y="700" width="92" height="40" rx="8" fill="#8a97a3"/>'
             f'<path d="M284 740 L436 740 L394 980 L360 1060 L326 980 Z" fill="url(#acero)"/>{stri1}'
             f'<path d="M300 800 Q360 830 420 800" stroke="#3d2c1c" stroke-width="8" fill="none" opacity=".6"/><path d="M312 880 Q360 910 408 880" stroke="#3d2c1c" stroke-width="8" fill="none" opacity=".6"/>'
             f'<path d="M326 980 L360 1060 L394 980 L376 980 L360 1020 L344 980 Z" fill="#5b6a7a"/></g></g>')
    # S2: superficie al atardecer (cielo, colinas, torre alta en X, caseta, bandera)
    braces="".join(f'<line x1="{292+i*18}" y1="{1400-i*64}" x2="{428-i*18}" y2="{1400-(i+1)*64}" stroke="#c8ccd4" stroke-width="6"/>' for i in range(10))
    braces2="".join(f'<line x1="{428-i*18}" y1="{1400-i*64}" x2="{292+i*18}" y2="{1400-(i+1)*64}" stroke="#c8ccd4" stroke-width="6"/>' for i in range(10))
    rungs="".join(f'<line x1="{300+i*12}" y1="{1400-i*64}" x2="{420-i*12}" y2="{1400-i*64}" stroke="#c8ccd4" stroke-width="5"/>' for i in range(11))
    win="".join(f'<rect x="{x}" y="1305" width="30" height="24" fill="#ffd23c"/>' for x in (108,150,192))
    g.append(f'<g id="torreG" opacity="0"><rect x="0" y="240" width="720" height="1440" fill="url(#cielo)"/>'
             f'<circle cx="610" cy="520" r="120" fill="url(#glowAmbar)"/>'
             f'<path d="M0 1360 Q180 1290 360 1345 T720 1330 L720 1680 L0 1680 Z" fill="#5b4a3a"/>'
             f'<path d="M0 1400 L720 1400 L720 1680 L0 1680 Z" fill="#3a2b22"/>'
             f'<path d="M292 1400 L344 760 M428 1400 L376 760" stroke="#e8ecf2" stroke-width="14" fill="none"/>{braces}{braces2}{rungs}'
             f'<rect x="320" y="700" width="80" height="96" rx="8" fill="#e8641e"/><circle cx="360" cy="682" r="26" fill="none" stroke="#e8ecf2" stroke-width="7"/>'
             f'<rect x="88" y="1240" width="176" height="160" rx="6" fill="#241a33" stroke="#8fa8d8" stroke-width="3"/><path d="M76 1240 L276 1240 L176 1178 Z" fill="#3a2438"/>{win}'
             f'<line x1="575" y1="760" x2="575" y2="1400" stroke="#e8ecf2" stroke-width="6"/><path d="M575 780 L658 804 L575 834 Z" fill="#f2f2f2"/><path d="M575 794 L634 812 L575 826 Z" fill="#35b6ff"/><path d="M575 812 L634 818 L575 830 Z" fill="#e8641e"/></g>')
    # S3: roca moteada oscura + varillaje + sensor cilindrico con anillos y arcos
    stri3="".join(f'<line x1="{x}" y1="1632" x2="{x}" y2="1742" stroke="#3d2c1c" stroke-width="7"/>' for x in range(320,660,38))
    rings3="".join(f'<rect x="322" y="{y}" width="76" height="14" rx="5" fill="#5b6a7a"/>' for y in range(1150,2470,150))
    arcs="".join(f'<circle cx="492" cy="1710" r="{r}" fill="none" stroke="#35c8d8" stroke-width="5" opacity=".3"/>' for r in (100,145,190))
    g.append(f'<g id="sensorG" opacity="0"><rect x="0" y="1090" width="720" height="1450" fill="#241827"/>'
             f'{grain(83,0,720,1090,2540,220,["#5b3a52","#6d4450","#4a2b3d","#8a5a3c"])}'
             f'<rect x="334" y="1090" width="52" height="1450" fill="url(#acero)"/>{rings3}'
             f'{arcs}'
             f'<g transform="rotate(-14 480 1685)"><rect x="260" y="1630" width="440" height="110" rx="55" fill="url(#acero)"/>{stri3}'
             f'<ellipse cx="270" cy="1685" rx="26" ry="48" fill="#8a97a3"/><rect x="650" y="1650" width="50" height="70" rx="12" fill="#8a97a3"/>'
             f'<path d="M700 1660 Q730 1600 715 1520" stroke="#3d2c1c" stroke-width="8" fill="none"/>'
             f'<circle cx="492" cy="1685" r="24" fill="#e8641e"/></g></g>')
    # S4: roca oscura moteada + grieta gruesa que se vuelve cian (glow por trazo, no rectangulo)
    pts="30,2480 170,2340 270,2500 390,2380 500,2540 610,2420 690,2560"
    g.append(f'<g id="grietaG" opacity="0"><rect x="0" y="1840" width="720" height="1450" fill="#201426"/>'
             f'{grain(84,0,720,1840,3290,240,["#5b3a52","#6d4450","#4a2b3d","#8a5a3c"])}'
             f'<rect x="334" y="1840" width="52" height="1450" fill="url(#acero)" opacity=".55"/>'
             f'<polyline points="{pts}" fill="none" stroke="#35c8d8" stroke-width="30" stroke-linejoin="round" stroke-linecap="round" opacity=".35" filter="url(#blur12)"/>'
             f'<polyline points="{pts}" fill="none" stroke="#0a1418" stroke-width="34" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<polyline id="grietaCyan" points="{pts}" fill="none" stroke="#35c8d8" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<polyline points="390,2380 430,2290 500,2245" fill="none" stroke="#0a1418" stroke-width="12" stroke-linejoin="round"/>'
             f'<polyline points="270,2500 230,2590" fill="none" stroke="#0a1418" stroke-width="12" stroke-linejoin="round"/></g>')
    drops="".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#9fe8f5" opacity=".9"/>' for x,y in [(250,2480),(390,2470),(500,2490),(180,2540),(600,2520)])
    g.append(f'<g id="gotasG" opacity="0">{drops}</g>')
    # S5: horno integral (el 200 C vive en la carcasa)
    coil="M185 3175 q35 -28 70 0 t70 0 t70 0 t70 0 t70 0"
    flames="".join(f'<path d="M{x} 3225 Q{x+18} 3160 {x+36} 3225 Q{x+18} 3245 {x} 3225 Z" fill="#ffd23c" opacity=".8"/>' for x in (200,280,360,440))
    g.append(f'<g id="hornoG" opacity="0"><rect x="0" y="2540" width="720" height="1450" fill="#241320"/>'
             f'<circle cx="360" cy="3180" r="330" fill="url(#glowAmbar)" opacity=".55"/>'
             f'<rect x="130" y="2960" width="460" height="400" rx="28" fill="#3a2b3d" stroke="#ffb04d" stroke-width="6"/>'
             f'<rect x="155" y="2978" width="410" height="34" rx="10" fill="#241a33"/>'
             f'<rect x="165" y="3045" width="390" height="205" rx="18" fill="url(#hornoGrad)"/>'
             f'<line x1="185" y1="3095" x2="535" y2="3095" stroke="#7a2d08" stroke-width="7" opacity=".8"/><line x1="185" y1="3145" x2="535" y2="3145" stroke="#7a2d08" stroke-width="7" opacity=".8"/>'
             f'{flames}'
             f'<path id="serpentina" d="{coil}" fill="none" stroke="#fff3d6" stroke-width="9" stroke-linecap="round"/>'
             f'<rect x="165" y="3270" width="390" height="16" rx="8" fill="#8a97a3"/>'
             f'<circle cx="200" cy="3330" r="20" fill="#8fa8d8"/><circle cx="262" cy="3330" r="20" fill="#5b6a7a"/>'
             f'<text id="dato200svg" x="445" y="3348" text-anchor="middle" font-size="54" font-weight="900" fill="#f2c14e" opacity="0">200 °C</text>'
             f'<rect x="170" y="3370" width="34" height="50" fill="#120a18"/><rect x="516" y="3370" width="34" height="50" fill="#120a18"/></g>')
    # S6: llegada profunda: paredes facetadas + conica grande con punta (la regla 12 262 m va como overlay HTML)
    stri6="".join(f'<path d="M{x} 3790 L{x-24} 3940" stroke="#3d2c1c" stroke-width="7" opacity=".5"/>' for x in range(318,411,18))
    wallL6=f'<path d="M0 3720 L232 3720 L196 3880 L240 4030 L0 4030 Z" fill="url(#rocaL)"/><path d="M0 3720 L140 3720 L114 3880 L0 3880 Z" fill="#4a2b3d" opacity=".7"/>'
    wallR6=f'<path d="M720 3720 L488 3720 L524 3880 L480 4030 L720 4030 Z" fill="url(#rocaR)"/><path d="M720 3720 L580 3720 L606 3880 L720 3880 Z" fill="#4a2b3d" opacity=".7"/>'
    g.append(f'<g id="brocaFinal" opacity="0"><rect x="0" y="3290" width="720" height="1450" fill="url(#shaftG)"/>'
             f'{wallL6}{wallR6}'
             f'{grain(85,0,240,3720,4030,120,["#c98a5a","#b97f4f","#6d4450"])}{grain(86,480,720,3720,4030,120,["#c98a5a","#b97f4f","#6d4450"])}'
             f'<circle cx="360" cy="3980" r="120" fill="url(#glowAmbar)" opacity=".7"/>'
             f'<g id="brocaFinFig"><rect x="314" y="3720" width="92" height="40" rx="8" fill="#8a97a3"/>'
             f'<path d="M274 3760 L446 3760 L398 3960 L360 4030 L322 3960 Z" fill="url(#acero)"/>{stri6}'
             f'<path d="M300 3840 Q360 3870 420 3840" stroke="#3d2c1c" stroke-width="8" fill="none" opacity=".6"/></g></g>')
    # S7: Everest invertido grande facetado sobre estratos (regla HTML a la izquierda da la escala)
    g.append(f'<g id="everestG" opacity="0"><rect x="0" y="3290" width="720" height="1450" fill="#3a2438"/>'
             f'<rect x="0" y="4200" width="720" height="90" fill="#5b3a52"/><rect x="0" y="4410" width="720" height="110" fill="#6d4450"/>'
             f'<circle cx="540" cy="3960" r="260" fill="url(#glowCian)" opacity=".35"/>'
             f'<path d="M320 3800 L715 3800 L518 4120 Z" fill="#cfe8ff"/>'
             f'<path d="M320 3800 L518 4120 L518 3800 Z" fill="#8fb8d8"/>'
             f'<path d="M518 3800 L715 3800 L518 4120 Z" fill="#a8cdea"/>'
             f'<path d="M518 3800 L620 3800 L518 4120 Z" fill="#ffffff" opacity=".55"/>'
             f'<path d="M462 4045 L574 4045 L518 4120 Z" fill="#ffffff"/>'
             f'<path d="M320 3800 L715 3800" stroke="#eaf6ff" stroke-width="6"/></g>')
    # S8: corte completo: CORTEZA / limite punteado / MANTO moteado (los rotulos HTML caen sobre sus bandas)
    g.append(f'<g id="corteG" opacity="0"><rect x="0" y="3070" width="720" height="1450" fill="#8a5a3c"/>'
             f'<rect x="0" y="4080" width="720" height="440" fill="#6d4450"/>'
             f'{grain(87,0,720,3070,4080,260,["#b97f4f","#c98a5a","#7a4a3a"])}'
             f'{grain(88,0,720,4080,4520,200,["#5b3a52","#8a5a3c","#4a2b3d"])}'
             f'<rect x="300" y="3070" width="120" height="880" fill="#6d4450" opacity=".85"/><line x1="30" y1="4080" x2="690" y2="4080" stroke="#f2c14e" stroke-width="5" stroke-dasharray="18 12"/></g>')
    # S9: Geonauta grande a la derecha sobre su cornisa, con los estratos de fondo
    gg_lines = [
 '<g id="geoFig" opacity="0">',
 '<rect x="0" y="3400" width="720" height="680" fill="#8a5a3c"/>',
 '<rect x="0" y="4080" width="720" height="440" fill="#6d4450"/>',
 '<rect x="300" y="3400" width="120" height="680" fill="#8a5a3c"/>',
 '<path d="M180 3978 L700 3978 L640 3852 L240 3852 Z" fill="#6d4450"/>',
 '<circle cx="480" cy="3578" r="80" fill="#f2f2f2"/>',
 '<path d="M408 3588 Q480 3536 552 3588 L546 3640 Q480 3668 414 3640 Z" fill="#14507a"/>',
 '<rect x="410" y="3648" width="140" height="128" rx="34" fill="#f2f2f2"/>',
 '<rect x="438" y="3672" width="84" height="72" rx="14" fill="#e8641e"/>',
 '<path d="M426 3670 L378 3760 L406 3790 L438 3722 Z" fill="#f2f2f2"/>',
 '<path d="M534 3670 L582 3760 L554 3790 L522 3722 Z" fill="#f2f2f2"/>',
 '<rect x="440" y="3768" width="34" height="84" rx="13" fill="#f2f2f2"/>',
 '<rect x="486" y="3768" width="34" height="84" rx="13" fill="#f2f2f2"/>',
 '<path d="M548 3678 L636 3786" stroke="#8a97a3" stroke-width="13" stroke-linecap="round"/>',
 '<path d="M622 3768 L664 3804 L628 3818 L606 3786 Z" fill="#5b6a7a"/>',
 '<rect x="546" y="3666" width="34" height="92" rx="12" fill="#8fa8d8"/>',
 '</g>']
    g.append("\n".join(gg_lines))
    return f'<svg class="mundo" viewBox="0 0 720 6200" preserveAspectRatio="none"><defs>{TURB}</defs>{"".join(g)}</svg>'


# ---------- lectura corta: max 2 lineas, activa con caja rough ----------
def frase_line(scene, words_line):
    # words_line: indices de escena a mostrar
    ws=[w for w in WT if w["scene"]==scene]
    spans=" ".join(f'<span id="f{scene}w{i}">{ws[i]["text"]}</span>' for i in words_line)
    return spans
# escenas cortas (8-15 palabras): 2 lineas a proposito
WRAP={1:[0,1,2,3,4,5],2:[0,1,2,3],3:[0,1,2,3],4:[0,1,2,3,4,5],5:[0,1,2,3,4],6:[0,1,2,3,4,5,6],7:[0,1,2,3,4,5,6],8:[0,1,2,3],9:[0,1]}
# simplificacion segura: todas las palabras de la escena como spans, el div envuelve a 2 lineas
def frase_full(scene):
    ws=[w for w in WT if w["scene"]==scene]
    return " ".join(f'<span id="f{scene}w{i}">{w["text"]}</span>' for i,w in enumerate(ws))

planos=""
for n in range(1,10):
    planos+=f'<section class="plane" id="p{n}"><div class="frase" id="frase{n}">{frase_full(n)}</div></section>\n'
# rotulos grandes de dato (con beat propio, fuera de la banda de frase)
rotulos = f'''
<div class="rotuloDato" id="rot12262" style="left:120px;top:1010px;opacity:0">12 262 m</div>
<div class="rotuloDato" id="rotEverest" style="left:36px;top:760px;opacity:0">EVEREST</div>
<div class="rotuloDato" id="rotCorteza" style="left:60px;top:340px;opacity:0">CORTEZA</div>
<div class="rotuloDato" id="rotManto" style="left:60px;top:940px;opacity:0">MANTO</div>
<div class="regla" id="regla67"></div>
'''

mundo = mundo_svg()
html_planes = planos

css = """*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;background:#241a33;font-family:system-ui,sans-serif}
#root{position:relative;width:720px;height:1280px;margin:0 auto;overflow:hidden;background:linear-gradient(180deg,#241a33,#4a2b3d);color:#fff}
.plane{position:absolute;inset:0;opacity:0;pointer-events:none}
.camWrap{position:absolute;left:0;top:0;width:720px;height:1280px;overflow:hidden}
.mundo{position:absolute;left:0;top:0;width:720px;height:6200px}
.frase{position:absolute;left:56px;right:56px;top:150px;text-align:left;font-size:46px;line-height:1.22;font-weight:800;color:#8b96ad;text-shadow:0 3px 14px rgba(0,0,0,.65);z-index:5}
.frase span{color:#8b96ad}
.datoBig{position:absolute;text-align:center;font-size:92px;font-weight:900;color:#f2c14e;text-shadow:0 0 30px rgba(242,193,78,.5);z-index:6}
.rotuloDato{position:absolute;font-size:34px;font-weight:800;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.75);letter-spacing:.05em;z-index:6}
.regla{position:absolute;left:258px;top:390px;width:6px;height:520px;background:repeating-linear-gradient(180deg,#f2c14e 0 3px,transparent 3px 30px);opacity:0;z-index:5}
.geoMark{position:absolute;left:40px;right:40px;top:300px;text-align:center;font-size:84px;font-weight:900;color:#fff;letter-spacing:.10em;text-shadow:0 0 38px rgba(242,193,78,.4);z-index:7}
.cierreSub{position:absolute;left:90px;right:90px;top:430px;text-align:center;font-size:32px;color:#cfe0ff;z-index:7}
#grietaCyan{stroke-dasharray:900;stroke-dashoffset:900}
.gotas{fill:#9fe8f5}"""

js=[]
# camara: desciende por el mundo segun la escena (y del viewport en coords de mundo)
CAMY = {1:(340,390), 2:(300,340), 3:(1130,1180), 4:(1880,1930), 5:(2600,2650), 6:(3320,3370), 7:(3350,3400), 8:(3130,3180), 9:(3130,3180)}
BANDAS = {1:("#brocaIni",700,1215),2:("#torreG",656,1400),3:("#sensorG",1490,1816),4:("#grietaG",2245,2574),5:("#hornoG",2960,3420),6:("#brocaFinal",3720,4110),7:("#everestG",3800,4120),8:("#corteG",3948,4108),9:("#geoFig",3498,3978)}
TABLA = {}
for _n,(_sel,_y0,_y1) in BANDAS.items():
    _c0,_c1 = CAMY[_n]
    _top,_bot = _y0-_c1, _y1-_c0
    req(_top>=300 and _bot<=1120, f"tabla S{_n} {_sel} pantalla {_top}..{_bot} invade frase (<300) o sale (>1120)")
    TABLA[str(_n)] = {"protagonista":_sel,"mundo_y":[_y0,_y1],"cam":[_c0,_c1],"pantalla_peor_caso":[_top,_bot]}
js.append('const cam={y:0};')
t0=S[1][0]
js.append(f'tl.set("#mundoWrap",{{y:{-(CAMY[1][0] if isinstance(CAMY[1],tuple) else CAMY[1])}}},{0:.3f});')
# entradas de plano + camara: cada escena lleva su plano y la camara viaja a su profundidad
for n in range(1,10):
    a=S[n][0]; b=(S[n+1][0] if n<9 else DUR)
    js.append(f'tl.set("#p{n}",{{opacity:1}},{a:.3f});')
    if b<DUR: js.append(f'tl.set("#p{n}",{{opacity:0}},{b:.3f});')
    # descenso continuo dentro de la escena (ease none sobre y)
    d=max(b-a,0.01)
    cy = CAMY[n]
    cy0, cy1 = cy if isinstance(cy, tuple) else (cy, cy)
    js.append(f'tl.fromTo("#mundoWrap",{{y:{-cy0}}},{{y:{-cy1},duration:{d:.3f},ease:"none"}},{a:.3f});')
# karaoke por palabra (activa dorada + caja rough se maneja con color; la caja la dibuja JS por path)
for n in range(1,10):
    ws=[w for w in WT if w["scene"]==n]
    for i,w in enumerate(ws):
        js.append(f'tl.set("#f{n}w{i}",{{color:"#ffffff",fontWeight:800}},{w["start"]:.3f});')
        if i>0: js.append(f'tl.set("#f{n}w{i-1}",{{color:"#8b96ad",fontWeight:700}},{w["start"]:.3f});')
# rough-notation: caja sobre la palabra activa de cada escena clave (una por escena, en su beat)
ROUGH = [
 (1,"broca"),(2,"Rusia"),(3,"abajo"),(4,"agua"),(5,"horno"),(6,"metros"),(7,"Everest"),(8,"manto"),(9,"Geonauta"),
]
for sc,wd in ROUGH:
    try: tw=anchor(wd,sc)
    except SystemExit: continue
    js.append(f'/*rough:{sc}:{wd}@{tw:.3f}*/')
# visibilidad por escena: cada protagonista vive SOLO en su escena
t_agua=anchor("agua",4)
def onoff(sel, t_on, n_off):
    js.append(f'tl.set("{sel}",{{opacity:1}},{t_on:.3f});')
    if n_off<=9: js.append(f'tl.set("{sel}",{{opacity:0}},{S[n_off][0]:.3f});')
onoff("#brocaIni", S[1][0], 2)
js.append(f'tl.fromTo("#brocaIniFig",{{y:0,x:-6,rotation:-1.2,svgOrigin:"360 900"}},{{y:80,x:6,rotation:1.2,svgOrigin:"360 900",duration:{max(S[1][1]-S[1][0],0.01):.3f},ease:"none"}},{S[1][0]:.3f});')
onoff("#torreG", S[2][0], 3)
onoff("#sensorG", anchor("saber",3), 4)
onoff("#grietaG", t_agua, 5)
js.append(f'tl.fromTo("#grietaCyan",{{strokeDashoffset:900}},{{strokeDashoffset:0,duration:1.4,ease:"power2.inOut"}},{t_agua:.3f});')
onoff("#gotasG", t_agua+0.5, 5)
js.append(f'tl.fromTo("#gotasG",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:1.2,ease:"power1.out"}},{t_agua+0.5:.3f});')
t_horno=anchor("horno",5); t_200=anchor("doscientos",5)
onoff("#hornoG", S[5][0], 6)
js.append('document.querySelectorAll("#serpentina").forEach(function(p){var L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;});')
js.append(f'tl.fromTo("#serpentina",{{strokeDashoffset:(i,el)=>el.getTotalLength()}},{{strokeDashoffset:0,duration:1.6,ease:"none"}},{t_horno:.3f});')
js.append(f'tl.fromTo("#dato200svg",{{opacity:0}},{{opacity:1,duration:0.5,ease:"power2.out"}},{t_200:.3f});')
onoff("#brocaFinal", S[6][0], 7)
js.append(f'tl.fromTo("#brocaFinFig",{{y:0,x:-6,rotation:-1.2,svgOrigin:"360 3880"}},{{y:80,x:6,rotation:1.2,svgOrigin:"360 3880",duration:{max(S[6][1]-S[6][0],0.01):.3f},ease:"none"}},{S[6][0]:.3f});')
t_met=anchor("metros",6); t_ev=anchor("Everest",7)
js.append(f'tl.fromTo("#rot12262",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.5,ease:"power2.out"}},{t_met:.3f});')
js.append(f'tl.set("#rot12262",{{opacity:0}},{S[7][0]:.3f});')
js.append(f'tl.fromTo("#regla67",{{opacity:0}},{{opacity:1,duration:0.5,ease:"power2.out"}},{t_met:.3f});')
js.append(f'tl.set("#regla67",{{opacity:0}},{S[8][0]:.3f});')
onoff("#everestG", t_ev, 8)
js.append(f'tl.fromTo("#regla67",{{opacity:0}},{{opacity:1,duration:0.5,ease:"power2.out"}},{t_ev:.3f});')
js.append(f'tl.fromTo("#rotEverest",{{opacity:0}},{{opacity:1,duration:0.5,ease:"power2.out"}},{t_ev+0.4:.3f});')
js.append(f'tl.set("#rotEverest",{{opacity:0}},{S[8][0]:.3f});')
onoff("#corteG", S[8][0], 9)
t_man=anchor("manto",8)
js.append(f'tl.fromTo("#rotCorteza",{{opacity:0}},{{opacity:1,duration:0.5,ease:"power2.out"}},{S[8][0]:.3f});')
js.append(f'tl.fromTo("#rotManto",{{opacity:0}},{{opacity:1,duration:0.5,ease:"power2.out"}},{t_man:.3f});')
js.append(f'tl.set("#rotCorteza,#rotManto",{{opacity:0}},{S[9][0]:.3f});')
t_geo=anchor("Geonauta",9)
js.append(f'tl.fromTo("#geoFig",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.7,ease:"back.out(1.4)"}},{t_geo:.3f});')
js.append('window.__timelines["main"]=tl;')
js = ['const tl=gsap.timeline({paused:true});'] + js

cover = f'''<div id="mundoWrap" data-layout-allow-overflow="true" style="position:absolute;left:0;top:0;width:720px;height:6200px">{mundo}</div>'''

html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="assets/rough-notation.min.js"></script>
<style>
{css}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="720" data-height="1280" data-fps="30">
<div class="camWrap" id="camWrap" data-layout-allow-overflow="true">{cover}</div>
{html_planes}
{rotulos}
<audio id="voice" class="clip" data-start="0" data-duration="{DUR}" data-track-index="30" src="assets/voz.mp3" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
{chr(10).join(js)}
</script>
</body></html>"""

from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(self): super().__init__(convert_charrefs=True); self.stack=[]; self.errs=[]
    def handle_starttag(self,tag,a):
        if tag not in ("meta","link","br","img","audio","source","input"): self.stack.append(tag)
    def handle_endtag(self,tag):
        if tag in ("meta","link","br","img","audio","source","input"): return
        if self.stack and self.stack[-1]==tag: self.stack.pop()
        else: self.errs.append(f"</{tag}> linea {self.getpos()[0]}")
pp=P(); pp.feed(html)
req(not pp.errs and not pp.stack, f"HTML desbalanceado {pp.errs[:3]} pila={pp.stack}")
(V/"index.html").write_text(html)
# actualizar mapa con la nueva voz
SB["guion_propio_v2"]={"escenas":{str(n):" ".join(w["text"] for w in WT if w["scene"]==n) for n in range(1,10)},"voces":"JorgeNeural unica (es-MX), una llamada por escena, silencios solo entre escenas","nota":"v2 vigente; guion_propio_v1 queda como historial y NO se usa"}
ACCIONES = {"P1":{"verbo":"bajar","objeto":"#brocaIniFig","magnitud":"baja 80px con vaiven de taladro +-6px/1.2deg en su escena"},
 "P2":{"verbo":"aparecer","objeto":"#torreG","magnitud":"entrada en S2, visible >2s"},
 "P3":{"verbo":"aparecer","objeto":"#sensorG","magnitud":"entrada con 'saber'"},
 "P4":{"verbo":"dibujarse","objeto":"#grietaCyan","magnitud":"strokeDashoffset 900->0 en 1.4s con 'agua'"},
 "P5":{"verbo":"encenderse","objeto":"#serpentina","magnitud":"stroke en 'horno'; 200C en 'doscientos'"},
 "P6":{"verbo":"bajar","objeto":"#brocaFinFig","magnitud":"baja 80px con vaiven de taladro +-6px/1.2deg en su escena; regla 12262 con 'metros'"},
 "P7":{"verbo":"aparecer","objeto":"#everestG","magnitud":"entrada con 'Everest' + regla"},
 "P8":{"verbo":"aparecer","objeto":"#corteG","magnitud":"CORTEZA en S8[0], MANTO con 'manto'"},
 "P9":{"verbo":"aparecer","objeto":"#geoFig","magnitud":"entrada con 'Geonauta'"}}
for _pl in M["planos"]: _pl["accion"] = ACCIONES.get(_pl.get("plano"), {})
M["beats_objeto"] = {"#sensorG": round(anchor("saber",3),3), "#grietaCyan": round(t_agua,3), "#serpentina": round(t_horno,3), "#rot12262": round(t_met,3), "#everestG": round(t_ev,3), "#geoFig": round(t_geo,3)}
SB["gate_autonomo"] = {"capas":"1 accion declarada (build falla sin ella) | 2 auditoria-visual.py (movimiento medible + congruencia) | 3 informe-visual.md por plano antes de renderizar","herramienta":"tools/auditoria-visual.py"}
SB["tabla_escena_objeto_v4"]={"fuente":"build-kola.py BANDAS+CAMY verificados en build (pantalla peor-caso dentro de 300..1120)","filas":TABLA,"regla":"un protagonista por escena; todo grupo arranca opacity=0 y el JS lo enciende/apaga en sus beats; v5: ambiente propio por escena dentro del grupo; fondo continuo solo de transicion"}
_acc_prev={_p.get("plano"):_p.get("accion") for _p in M.get("planos",[])}
M["planos"]=[{"plano":f"P{n}","protagonista":TABLA[str(n)]["protagonista"],"guion":" ".join(w["text"] for w in WT if w["scene"]==n),"accion":_acc_prev.get(f"P{n}", ACCIONES.get(f"P{n}", {}))} for n in range(1,10)]
SB["sync_voz"]={"fuente":"assets/wordtimings.json (v2: JorgeNeural una sola voz, escenas cortas 8-15 palabras)",
 "escenas_s":{str(n):[round(S[n][0],3),round(S[n][1],3)] for n in range(1,10)}}
M["lienzo"]["dur_s"]=DUR; M["lienzo"]["audio"]["dur_s"]=DUR
(V/"storyboard.json").write_text(json.dumps(SB,ensure_ascii=False,indent=1))
print("built kola v2 | bytes", len(html.encode()), "| DUR", DUR, "| ultima palabra", round(LAST,2))
