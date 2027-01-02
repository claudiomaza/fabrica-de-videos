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
</linearGradient>'''

# ---------- mundo continuo: una sola columna de 720x4200, camara desciende ----------
def mundo_svg():
    g = []
    g.append(f'<rect x="0" y="0" width="720" height="6200" fill="#2a1c33"/>')
    # capas geologicas (gestor desplazado continuo)
    layers=[(0,430,"#3a2438"),(430,900,"#5b3a52"),(900,1400,"#6d4450"),(1400,2000,"#8a5a3c"),(2000,2700,"#7a4a3a"),(2700,3400,"#6d4450"),(3400,6200,"#5b3a52")]
    for i,(y0,y1,c) in enumerate(layers):
        g.append(f'<path d="M0 {y0} Q180 {y0+26} 360 {y0+8} T720 {y0+22} L720 {y1} L0 {y1} Z" fill="{c}"/>')
    # grano de roca pesado (1 variable por capa, no 10 rects sueltos)
    g.append(f'<g filter="url(#turbRock)" opacity=".5"><rect x="0" y="430" width="720" height="5570"/></g>')
    g.append(grain(51,0,720,430,6200,1200,["#b97f4f","#8a5a3c","#c98a5a","#4a2b3d"]))
    # columnas laterales de roca (paredes del pozo)
    g.append(f'<path d="M0 430 L205 430 L238 1100 L212 1900 L232 2700 L214 6200 L0 6200 Z" fill="url(#rocaL)"/>')
    g.append(f'<path d="M720 430 L515 430 L482 1100 L508 1900 L488 2700 L506 6200 L720 6200 Z" fill="url(#rocaR)"/>')
    g.append(grain(61,0,240,430,6200,1000,["#c98a5a","#b97f4f","#6d4450"]))
    g.append(grain(71,480,720,430,6200,1000,["#c98a5a","#b97f4f","#6d4450"]))
    # varillaje continuo (tubo) con anillos periodicos
    rings="".join(f'<rect x="322" y="{y}" width="76" height="14" rx="5" fill="#5b6a7a"/>' for y in range(560,6150,150))
    g.append(f'<rect x="334" y="430" width="52" height="5770" fill="url(#acero)"/>')
    g.append(f'<rect x="334" y="430" width="14" height="5770" fill="#ffffff" opacity=".18"/>')
    g.append(rings)
    # luz calida bajo la zona de broca inicial
    g.append(f'<circle cx="360" cy="760" r="300" fill="url(#glowAmbar)"/>')
    # TABLA v4: un protagonista por escena; todo grupo arranca opacity=0
    teeth="".join(f'<path d="M{x} 1010 L{x+20} 1090 L{x+40} 1010 Z" fill="#e8c87a"/>' for x in range(270,440,40))
    g.append(f'<g id="brocaIni" opacity="0"><path d="M280 740 L440 740 L428 824 L292 824 Z" fill="#c9a86a"/><path d="M296 750 L424 750 L416 812 L304 812 Z" fill="#8a6a30"/>{teeth}<circle cx="360" cy="890" r="190" fill="url(#glowAmbar)"/><path d="M330 740 L330 700 L390 700 L390 740 Z" fill="#8a97a3"/></g>')
    g.append(f'<g id="grietaG" opacity="0"><polyline points="24,2430 150,2340 250,2460 360,2390 470,2480 580,2410 696,2510" fill="none" stroke="#0b3b42" stroke-width="20" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<polyline id="grietaCyan" points="24,2430 150,2340 250,2460 360,2390 470,2480 580,2410 696,2510" fill="none" stroke="#35c8d8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<path d="M40 2350 L700 2350 L700 2590 L40 2590 Z" fill="url(#glowCian)" opacity=".6"/></g>')
    drops="".join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#9fe8f5" opacity=".85"/>' for x,y in [(250,2380),(360,2410),(470,2360),(180,2450),(540,2430)])
    g.append(f'<g id="gotasG" opacity="0">{drops}</g>')
    stri="".join(f'<line x1="{x}" y1="1632" x2="{x}" y2="1752" stroke="#3d2c1c" stroke-width="6"/>' for x in range(430,600,26))
    arcs="".join(f'<circle cx="520" cy="1690" r="{r}" fill="none" stroke="#35c8d8" stroke-width="4" opacity=".4"/>' for r in (110,150,190))
    g.append(f'<g id="sensorG" opacity="0">{arcs}<g transform="rotate(-18 520 1690)"><rect x="420" y="1620" width="200" height="130" rx="20" fill="url(#acero)"/><rect x="420" y="1620" width="200" height="32" rx="16" fill="#8a97a3"/>{stri}<circle cx="520" cy="1816" r="30" fill="#e8641e"/></g></g>')
    coil="M120 3220 q40 -34 80 0 t80 0 t80 0 t80 0 t80 0 t80 0"
    g.append(f'<g id="hornoG" opacity="0"><rect x="110" y="2960" width="500" height="430" rx="26" fill="#2e2033" stroke="#ffb04d" stroke-width="6"/>'
             f'<rect x="150" y="3000" width="420" height="240" rx="16" fill="#e8641e"/><rect x="150" y="3000" width="420" height="240" rx="16" fill="#ffb04d" opacity=".35"/>'
             f'<line x1="170" y1="3040" x2="550" y2="3040" stroke="#7a2d08" stroke-width="7" opacity=".8"/><line x1="170" y1="3090" x2="550" y2="3090" stroke="#7a2d08" stroke-width="7" opacity=".8"/><line x1="170" y1="3140" x2="550" y2="3140" stroke="#7a2d08" stroke-width="7" opacity=".8"/>'
             f'<path id="serpentina" d="{coil}" fill="none" stroke="#fff3d6" stroke-width="9" stroke-linecap="round"/>'
             f'<circle cx="540" cy="3315" r="10" fill="#ffb04d"/><circle cx="572" cy="3315" r="10" fill="#e8641e"/>'
             f'<rect x="150" y="3380" width="26" height="40" fill="#120a18"/><rect x="544" y="3380" width="26" height="40" fill="#120a18"/></g>')
    stri2="".join(f'<line x1="{x}" y1="3760" x2="{x-16}" y2="3880" stroke="#3d2c1c" stroke-width="6" opacity=".55"/>' for x in range(290,440,20))
    g.append(f'<g id="brocaFinal" opacity="0"><path d="M240 3800 Q360 3720 480 3800 L464 3940 Q360 4030 256 3940 Z" fill="#5b4a2a"/><path d="M282 3826 Q360 3768 438 3826 L430 3922 Q360 3984 290 3922 Z" fill="#a8843f"/>{stri2}</g>')
    braces="".join(f'<line x1="{300+i*16}" y1="{1320-i*64}" x2="{420-i*16}" y2="{1320-(i+1)*64}" stroke="#c8ccd4" stroke-width="5"/>' for i in range(9))
    braces2="".join(f'<line x1="{420-i*16}" y1="{1320-i*64}" x2="{300+i*16}" y2="{1320-(i+1)*64}" stroke="#c8ccd4" stroke-width="5"/>' for i in range(9))
    win="".join(f'<rect x="{x}" y="1170" width="26" height="20" fill="#ffd23c"/>' for x in (112,148,184))
    g.append(f'<g id="torreG" opacity="0"><line x1="60" y1="1320" x2="660" y2="1320" stroke="#5b4a3a" stroke-width="8"/>'
             f'<path d="M300 1320 L344 760 M420 1320 L376 760" stroke="#e8ecf2" stroke-width="13" fill="none"/>{braces}{braces2}'
             f'<rect x="322" y="700" width="76" height="92" rx="8" fill="#e8641e"/><circle cx="360" cy="682" r="26" fill="none" stroke="#e8ecf2" stroke-width="7"/>'
             f'<rect x="90" y="1120" width="170" height="140" rx="6" fill="#241a33" stroke="#8fa8d8" stroke-width="3"/><path d="M80 1120 L255 1120 L172 1060 Z" fill="#3a2438"/>{win}'
             f'<line x1="575" y1="760" x2="575" y2="1320" stroke="#e8ecf2" stroke-width="6"/><path d="M575 780 L655 802 L575 832 Z" fill="#f2f2f2"/><path d="M575 794 L632 810 L575 824 Z" fill="#35b6ff"/></g>')
    g.append(f'<g id="everestG" opacity="0"><path d="M150 4030 L360 3710 L570 4030 Z" fill="#cfe8ff"/><path d="M300 3940 L360 3730 L420 3940 L382 3906 L360 3946 L334 3916 Z" fill="#ffffff" opacity=".95"/></g>')
    g.append(f'<g id="corteG" opacity="0"><line x1="30" y1="3978" x2="690" y2="3978" stroke="#f2c14e" stroke-width="5" stroke-dasharray="18 12"/></g>')
    gg = '<g id="geoFig" opacity="0">\n<path d="M180 3978 L540 3978 L500 3852 L220 3852 Z" fill="#6d4450"/>\n<circle cx="360" cy="3560" r="62" fill="#f2f2f2"/>\n<path d="M314 3566 Q360 3528 406 3566 L402 3600 Q360 3622 318 3600 Z" fill="#14507a"/>\n<rect x="304" y="3620" width="112" height="140" rx="30" fill="#f2f2f2"/>\n<rect x="326" y="3640" width="68" height="60" rx="12" fill="#e8641e"/>\n<path d="M306 3642 L258 3720 L286 3744 L318 3690 Z" fill="#f2f2f2"/>\n<path d="M414 3642 L462 3716 L434 3740 L404 3690 Z" fill="#f2f2f2"/>\n<rect x="320" y="3756" width="34" height="96" rx="13" fill="#f2f2f2"/>\n<rect x="366" y="3756" width="34" height="96" rx="13" fill="#f2f2f2"/>\n<path d="M458 3712 L548 3622" stroke="#8a97a3" stroke-width="11" stroke-linecap="round"/>\n<path d="M534 3608 L570 3640 L538 3650 L520 3622 Z" fill="#5b6a7a"/>\n<rect x="412" y="3646" width="28" height="78" rx="10" fill="#8fa8d8"/>\n</g>'
    g.append(gg)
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
<div class="datoBig" id="dato200" style="left:0;right:0;top:1150px;text-align:center;opacity:0">200 °C</div>
<div class="rotuloDato" id="rot12262" style="left:0;right:0;top:1010px;text-align:center;opacity:0">12 262 m</div>
<div class="rotuloDato" id="rotCorteza" style="left:60px;top:800px;opacity:0">CORTEZA</div>
<div class="rotuloDato" id="rotManto" style="left:60px;top:1150px;opacity:0">MANTO</div>
<div class="rotuloDato" id="rotEverest" style="left:360px;top:1150px;text-align:center;opacity:0">EVEREST</div>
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
.geoMark{position:absolute;left:40px;right:40px;top:300px;text-align:center;font-size:84px;font-weight:900;color:#fff;letter-spacing:.10em;text-shadow:0 0 38px rgba(242,193,78,.4);z-index:7}
.cierreSub{position:absolute;left:90px;right:90px;top:430px;text-align:center;font-size:32px;color:#cfe0ff;z-index:7}
#grietaCyan{stroke-dasharray:900;stroke-dashoffset:900}
.gotas{fill:#9fe8f5}"""

js=[]
# camara: desciende por el mundo segun la escena (y del viewport en coords de mundo)
CAMY = {1:(380,430), 2:(300,340), 3:(1150,1200), 4:(1900,1950), 5:(2600,2650), 6:(3350,3400), 7:(3350,3400), 8:(3130,3180), 9:(3130,3180)}
BANDAS = {1:("#brocaIni",740,1060),2:("#torreG",656,1320),3:("#sensorG",1500,1880),4:("#grietaG",2260,2590),5:("#hornoG",2960,3420),6:("#brocaFinal",3720,4030),7:("#everestG",3710,4030),8:("#corteG",3940,4020),9:("#geoFig",3498,3978)}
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
onoff("#torreG", S[2][0], 3)
onoff("#sensorG", anchor("saber",3), 4)
onoff("#grietaG", t_agua, 5)
js.append(f'tl.fromTo("#grietaCyan",{{strokeDashoffset:900}},{{strokeDashoffset:0,duration:1.4,ease:"power2.inOut"}},{t_agua:.3f});')
onoff("#gotasG", t_agua+0.5, 5)
js.append(f'tl.fromTo("#gotasG",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:1.2,ease:"power1.out"}},{t_agua+0.5:.3f});')
t_horno=anchor("horno",5); t_200=anchor("doscientos",5)
onoff("#hornoG", t_horno, 6)
js.append('document.querySelectorAll("#serpentina").forEach(function(p){var L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;});')
js.append(f'tl.fromTo("#serpentina",{{strokeDashoffset:(i,el)=>el.getTotalLength()}},{{strokeDashoffset:0,duration:1.6,ease:"none"}},{t_horno:.3f});')
js.append(f'tl.fromTo("#dato200",{{opacity:0,scale:0.75}},{{opacity:1,scale:1,duration:0.5,ease:"back.out(1.8)"}},{t_200:.3f});')
js.append(f'tl.set("#dato200",{{opacity:0}},{S[6][0]:.3f});')
onoff("#brocaFinal", S[6][0], 7)
t_met=anchor("metros",6); t_ev=anchor("Everest",7)
js.append(f'tl.fromTo("#rot12262",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.5,ease:"power2.out"}},{t_met:.3f});')
js.append(f'tl.set("#rot12262",{{opacity:0}},{S[7][0]:.3f});')
onoff("#everestG", t_ev, 8)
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
SB["tabla_escena_objeto_v4"]={"fuente":"build-kola.py BANDAS+CAMY verificados en build (pantalla peor-caso dentro de 300..1120)","filas":TABLA,"regla":"un protagonista por escena; todo grupo arranca opacity=0 y el JS lo enciende/apaga en sus beats; fondo continuo = capas+varillaje"}
M["planos"]=[{"plano":f"P{n}","protagonista":TABLA[str(n)]["protagonista"],"guion":" ".join(w["text"] for w in WT if w["scene"]==n)} for n in range(1,10)]
SB["sync_voz"]={"fuente":"assets/wordtimings.json (v2: JorgeNeural una sola voz, escenas cortas 8-15 palabras)",
 "escenas_s":{str(n):[round(S[n][0],3),round(S[n][1],3)] for n in range(1,10)}}
M["lienzo"]["dur_s"]=DUR; M["lienzo"]["audio"]["dur_s"]=DUR
(V/"storyboard.json").write_text(json.dumps(SB,ensure_ascii=False,indent=1))
print("built kola v2 | bytes", len(html.encode()), "| DUR", DUR, "| ultima palabra", round(LAST,2))
