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
    g.append(f'<rect x="0" y="0" width="720" height="4200" fill="#2a1c33"/>')
    # capas geologicas (gestor desplazado continuo)
    layers=[(0,430,"#3a2438"),(430,900,"#5b3a52"),(900,1400,"#6d4450"),(1400,2000,"#8a5a3c"),(2000,2700,"#7a4a3a"),(2700,3400,"#6d4450"),(3400,4200,"#5b3a52")]
    for i,(y0,y1,c) in enumerate(layers):
        g.append(f'<path d="M0 {y0} Q180 {y0+26} 360 {y0+8} T720 {y0+22} L720 {y1} L0 {y1} Z" fill="{c}"/>')
    # grano de roca pesado (1 variable por capa, no 10 rects sueltos)
    g.append(f'<g filter="url(#turbRock)" opacity=".5"><rect x="0" y="430" width="720" height="3770"/></g>')
    g.append(grain(51,0,720,430,4200,900,["#b97f4f","#8a5a3c","#c98a5a","#4a2b3d"]))
    # columnas laterales de roca (paredes del pozo)
    g.append(f'<path d="M0 430 L205 430 L238 1100 L212 1900 L232 2700 L214 4200 L0 4200 Z" fill="url(#rocaL)"/>')
    g.append(f'<path d="M720 430 L515 430 L482 1100 L508 1900 L488 2700 L506 4200 L720 4200 Z" fill="url(#rocaR)"/>')
    g.append(grain(61,0,240,430,4200,700,["#c98a5a","#b97f4f","#6d4450"]))
    g.append(grain(71,480,720,430,4200,700,["#c98a5a","#b97f4f","#6d4450"]))
    # varillaje continuo (tubo) con anillos periodicos
    rings="".join(f'<rect x="322" y="{y}" width="76" height="14" rx="5" fill="#5b6a7a"/>' for y in range(560,4100,150))
    g.append(f'<rect x="334" y="430" width="52" height="3770" fill="url(#acero)"/>')
    g.append(f'<rect x="334" y="430" width="14" height="3770" fill="#ffffff" opacity=".18"/>')
    g.append(rings)
    # luz calida bajo la zona de broca inicial
    g.append(f'<circle cx="360" cy="760" r="300" fill="url(#glowAmbar)"/>')
    # broca inicial grande (S1): corona dentada + cono, en la zona visible de apertura
    teeth="".join(f'<path d="M{x} 1060 L{x+20} 1140 L{x+40} 1060 Z" fill="#e8c87a"/>' for x in range(270,440,40))
    g.append(f'<g id="brocaIni"><path d="M280 980 L440 980 L428 1064 L292 1064 Z" fill="#c9a86a"/><path d="M296 990 L424 990 L416 1052 L304 1052 Z" fill="#8a6a30"/>{teeth}<circle cx="360" cy="1130" r="190" fill="url(#glowAmbar)"/></g>')
    # grieta luminosa con agua (S4): polilinea + glow + relleno
    g.append(f'<g id="grietaG" opacity="0"><polyline points="24,1660 150,1600 250,1700 360,1630 470,1710 580,1640 696,540" fill="none" stroke="#0b3b42" stroke-width="20" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<polyline id="grietaCyan" points="24,1660 150,1600 250,1700 360,1630 470,1710 580,1640 696,540" fill="none" stroke="#35c8d8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<path d="M40 1620 L700 1620 L700 1685 L40 1685 Z" fill="url(#glowCian)" opacity=".6"/></g>')
    # sensor inclinado (S4 entra, queda visible en zona de grieta)
    stri="".join(f'<line x1="{x}" y1="1380" x2="{x}" y2="1500" stroke="#3d2c1c" stroke-width="6"/>' for x in range(430,600,26))
    g.append(f'<g id="sensorG"><g transform="rotate(-18 520 1440)"><rect x="420" y="1370" width="200" height="130" rx="20" fill="url(#acero)"/><rect x="420" y="1370" width="200" height="32" rx="16" fill="#8a97a3"/>{stri}<circle cx="520" cy="1566" r="30" fill="#e8641e"/></g></g>')
    # horno-analogia (S5): caja con ventana, serpentina, display
    coil="M120 3240 q40 -34 80 0 t80 0 t80 0 t80 0 t80 0 t80 0"
    g.append(f'<g id="hornoG"><rect x="110" y="2960" width="500" height="430" rx="26" fill="#2e2033" stroke="#ffb04d" stroke-width="6"/>'
             f'<rect x="150" y="3000" width="420" height="240" rx="16" fill="#e8641e"/><rect x="150" y="3000" width="420" height="240" rx="16" fill="#ffb04d" opacity=".35"/>'
             f'<line x1="170" y1="3050" x2="550" y2="3050" stroke="#7a2d08" stroke-width="7" opacity=".8"/><line x1="170" y1="3100" x2="550" y2="3100" stroke="#7a2d08" stroke-width="7" opacity=".8"/><line x1="170" y1="3150" x2="550" y2="3150" stroke="#7a2d08" stroke-width="7" opacity=".8"/>'
             f'<path id="serpentina" d="{coil}" fill="none" stroke="#fff3d6" stroke-width="9" stroke-linecap="round"/>'
             f'<circle cx="540" cy="3315" r="10" fill="#ffb04d"/><circle cx="572" cy="3315" r="10" fill="#e8641e"/>'
             f'<rect x="150" y="3380" width="26" height="40" fill="#120a18"/><rect x="544" y="3380" width="26" height="40" fill="#120a18"/></g>')
    # broca final (S6) a gran escala en la zona de llegada
    stri2="".join(f'<line x1="{x}" y1="3520" x2="{x-16}" y2="3620" stroke="#3d2c1c" stroke-width="6" opacity=".55"/>' for x in range(310,420,20))
    g.append(f'<g id="brocaFinal"><path d="M280 3560 Q360 3510 440 3560 L430 3640 Q360 3690 290 3640 Z" fill="#c9a86a"/><path d="M310 3574 Q360 3548 410 3574 L404 3628 Q360 3660 316 3628 Z" fill="#a8843f"/>{stri2}<circle cx="360" cy="3680" r="220" fill="url(#glowAmbar)"/></g>')
    # torre en superficie (visible en S2-S3 al inicio del descenso)
    lat="".join(f'<line x1="{x}" y1="430" x2="{720-x}" y2="470" stroke="#c8ccd4" stroke-width="4" opacity=".8"/>' for x in range(260,470,42))
    lat2="".join(f'<line x1="{x}" y1="470" x2="{168-x}" y2="430" stroke="#c8ccd4" stroke-width="4" opacity=".8"/>' for x in range(24,140,24))
    win="".join(f'<rect x="{x}" y="674" width="26" height="20" fill="#ffd23c"/>' for x in (92,128,164))
    g.append(f'<g id="torreG"><path d="M24 1880 L62 1700 L106 1700 L144 1880 Z" fill="none" stroke="#e8ecf2" stroke-width="7"/>'
             f'<path d="M46 1880 L72 1740 M122 1880 L96 1740" stroke="#c8ccd4" stroke-width="5"/>{lat2}'
             f'<path d="M54 1740 L114 1740 L84 1678 Z" fill="#e8641e"/>'
             f'<rect x="70" y="1650" width="150" height="88" rx="6" fill="#241a33" stroke="#8fa8d8" stroke-width="3"/>{win}'
             f'<path d="M84 1650 L128 1662 L84 1674 Z" fill="#f2f2f2"/><path d="M84 1658 L114 1666 L84 1674 Z" fill="#35b6ff"/></g>')
    # Everest invertido (S7)
    g.append(f'<g id="everestG" opacity="0"><path d="M470 4020 L600 3760 L700 4020 Z" fill="#cfe8ff"/><path d="M520 3980 L610 3780 L660 3890 L610 3870 L575 3910 Z" fill="#ffffff" opacity=".9"/></g>')
    # geonauta (S8-S9) grande, de pie sobre el manto
    gg='''<g id="geoFig" opacity="0">
      <circle cx="360" cy="3560" r="62" fill="#f2f2f2"/>
      <path d="M314 3566 Q360 3528 406 3566 L402 3600 Q360 3622 318 3600 Z" fill="#14507a"/>
      <rect x="304" y="3620" width="112" height="140" rx="30" fill="#f2f2f2"/>
      <rect x="326" y="3640" width="68" height="60" rx="12" fill="#e8641e"/>
      <path d="M306 3642 L258 3720 L286 3744 L318 3690 Z" fill="#f2f2f2"/>
      <path d="M414 3642 L462 3716 L434 3740 L404 3690 Z" fill="#f2f2f2"/>
      <rect x="320" y="3756" width="34" height="96" rx="13" fill="#f2f2f2"/>
      <rect x="366" y="3756" width="34" height="96" rx="13" fill="#f2f2f2"/>
      <path d="M458 3712 L548 3622" stroke="#8a97a3" stroke-width="11" stroke-linecap="round"/>
      <path d="M534 3608 L570 3640 L538 3650 L520 3622 Z" fill="#5b6a7a"/>
      <rect x="412" y="3646" width="28" height="78" rx="10" fill="#8fa8d8"/>
    </g>'''
    g.append(gg)
    # gotas de agua (S4): caen como funcion de t dentro de la camara (y absoluta)
    drops="".join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#9fe8f5" opacity=".85"/>' for x,y in [(250,1640),(360,1660),(470,1620),(180,1690),(540,1680)])
    g.append(f'<g id="gotasG" opacity="0">{drops}</g>')
    return f'<svg class="mundo" viewBox="0 0 720 4200" preserveAspectRatio="none"><defs>{TURB}</defs>{"".join(g)}</svg>'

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
<div class="rotuloDato" id="rotCorteza" style="left:60px;top:640px;opacity:0">CORTEZA</div>
<div class="rotuloDato" id="rotManto" style="left:60px;top:960px;opacity:0">MANTO</div>
<div class="rotuloDato" id="rotEverest" style="left:360px;top:1150px;text-align:center;opacity:0">EVEREST</div>
'''

mundo = mundo_svg()
html_planes = planos

css = """*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;background:#241a33;font-family:system-ui,sans-serif}
#root{position:relative;width:720px;height:1280px;margin:0 auto;overflow:hidden;background:linear-gradient(180deg,#241a33,#4a2b3d);color:#fff}
.plane{position:absolute;inset:0;opacity:0;pointer-events:none}
.camWrap{position:absolute;left:0;top:0;width:720px;height:1280px;overflow:hidden}
.mundo{position:absolute;left:0;top:0;width:720px;height:4200px}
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
CAMY = {1:(400,440), 2:(320,400), 3:(1000,1080), 4:(1020,1080), 5:(2520,2600), 6:(3220,3300), 7:(3300,3380), 8:(3180,3300), 9:(3180,3300)}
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
# grieta: se dibuja con "agua" y se llena; gotas caen
t_agua=anchor("agua",4)
js.append(f'tl.fromTo("#grietaG",{{opacity:0}},{{opacity:1,duration:0.4,ease:"power2.out"}},{t_agua:.3f});')
js.append(f'tl.fromTo("#grietaCyan",{{strokeDashoffset:900}},{{strokeDashoffset:0,duration:1.4,ease:"power2.inOut"}},{t_agua:.3f});')
js.append(f'tl.fromTo("#gotasG",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:1.2,ease:"power1.out"}},{t_agua+0.5:.3f});')
# horno: serpentina con "horno", 200 con "doscientos"
t_horno=anchor("horno",5); t_200=anchor("doscientos",5)
js.append('document.querySelectorAll("#serpentina").forEach(function(p){var L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;});')
js.append(f'tl.fromTo("#serpentina",{{strokeDashoffset:(i,el)=>el.getTotalLength()}},{{strokeDashoffset:0,duration:1.6,ease:"none"}},{t_horno:.3f});')
js.append(f'tl.fromTo("#dato200",{{opacity:0,scale:0.75}},{{opacity:1,scale:1,duration:0.5,ease:"back.out(1.8)"}},{t_200:.3f});')
# 12 262 con "metros" (S6); everest con "Everest" (S7)
t_met=anchor("metros",6); t_ev=anchor("Everest",7)
js.append(f'tl.fromTo("#rot12262",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.5,ease:"power2.out"}},{t_met:.3f});')
js.append(f'tl.set("#dato200",{{opacity:0}},{S[6][0]:.3f});')
js.append(f'tl.set("#rot12262",{{opacity:0}},{S[8][0]:.3f});')
js.append(f'tl.fromTo("#everestG",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.8,ease:"power2.out"}},{t_ev:.3f});')
js.append(f'tl.fromTo("#rotEverest",{{opacity:0}},{{opacity:1,duration:0.5,ease:"power2.out"}},{t_ev+0.4:.3f});')
# rotulos corteza/manto en S7 (con "manto" de S7? no esta; usar "camino")
t_cam=anchor("camino",7)
js.append(f'tl.fromTo("#rotCorteza,#rotManto",{{opacity:0}},{{opacity:1,duration:0.5,ease:"power2.out"}},{t_cam:.3f});')
# cierre S9: marca + geonauta
t_geo=anchor("Geonauta",9)
js.append(f'tl.fromTo("#geoFig",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.7,ease:"back.out(1.4)"}},{t_geo:.3f});')
js.append(f'tl.set("#rotEverest",{{opacity:0}},{S[8][0]:.3f});')
js.append('window.__timelines["main"]=tl;')
js = ['const tl=gsap.timeline({paused:true});'] + js

cover = f'''<div id="mundoWrap" data-layout-allow-overflow="true" style="position:absolute;left:0;top:0;width:720px;height:4200px">{mundo}</div>'''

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
SB["sync_voz"]={"fuente":"assets/wordtimings.json (v2: JorgeNeural una sola voz, escenas cortas 8-15 palabras)",
 "escenas_s":{str(n):[round(S[n][0],3),round(S[n][1],3)] for n in range(1,10)}}
M["lienzo"]["dur_s"]=DUR; M["lienzo"]["audio"]["dur_s"]=DUR
(V/"storyboard.json").write_text(json.dumps(SB,ensure_ascii=False,indent=1))
print("built kola v2 | bytes", len(html.encode()), "| DUR", DUR, "| ultima palabra", round(LAST,2))
