import json, pathlib, sys
V = pathlib.Path("projects/fabrica-de-videos/videos/20270102-kola-perforacion-reverse-60")
SB = json.loads((V/"storyboard.json").read_text()); M = SB["mapa_v4"]
WT = json.loads((V/"assets/wordtimings.json").read_text())
def req(c,m):
    if not c: sys.exit("MAPA INCOMPLETO: "+m)
LZ=M["lienzo"]; DUR, W, H, FPS = LZ["dur_s"], LZ["w"], LZ["h"], LZ["fps"]
req(abs(DUR - (WT[-1]["start"]+WT[-1]["dur"])) < 3, "DUR del mapa no calza con la ultima palabra")
# --- helpers de ancla por palabra (desde wordtimings real) ---
def anchor(word, scene=None, nth=0):
    hits=[w for w in WT if w["text"].lower().strip(".,") == word.lower() and (scene is None or w["scene"]==scene)]
    req(len(hits)>nth, f"ancla '{word}' escena {scene} no existe en wordtimings")
    return hits[nth]["start"]
def esc_fin(scene): return max(w["start"]+w["dur"] for w in WT if w["scene"]==scene)
def esc_ini(scene): return min(w["start"] for w in WT if w["scene"]==scene)

# ---------- SVG helpers (geometria en coords de lienzo 720x1280) ----------
def grain(seed, x0,x1,y0,y1, n, colors, smin=3, smax=7):
    import random; r=random.Random(seed); out=[]
    for i in range(n):
        x=r.uniform(x0,x1); y=r.uniform(y0,y1); s=r.uniform(smin,smax)
        c=colors[i%len(colors)]
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{s:.0f}" height="{s:.0f}" fill="{c}" opacity="{r.uniform(.35,.8):.2f}"/>')
    return "".join(out)

def broca_svg():
    # varillaje + broca centrada cx360, cuelga desde arriba
    rings="".join(f'<rect x="338" y="{y}" width="44" height="10" rx="4" fill="#5b6a7a"/>' for y in range(440,760,36))
    stri="".join(f'<line x1="{x}" y1="768" x2="{x-14}" y2="856" stroke="#3d2c1c" stroke-width="5" opacity=".55"/>' for x in range(318,410,18))
    return f'''<svg class="art" viewBox="0 0 720 1280" preserveAspectRatio="none">
    <rect x="330" y="410" width="60" height="380" fill="#d8d2c4"/>
    <rect x="330" y="410" width="18" height="380" fill="#8a97a3"/>
    {rings}
    <path d="M318 780 Q360 748 402 780 L396 838 Q360 872 324 838 Z" fill="#c9a86a"/>
    <path d="M330 790 Q360 770 390 790 L386 832 Q360 856 334 832 Z" fill="#a8843f"/>
    {stri}
    <ellipse cx="360" cy="880" rx="120" ry="26" fill="#ff9a3c" opacity=".28"/>
    <ellipse cx="360" cy="874" rx="64" ry="13" fill="#ffc46a" opacity=".45"/>
  </svg>'''

def columnas_svg():
    left = grain(11, 0,240, 430,1280, 260, ["#b97f4f","#8a5a3c","#6d4450","#c98a5a"])
    right= grain(23, 480,720, 430,1280, 260, ["#b97f4f","#8a5a3c","#6d4450","#c98a5a"])
    return f'''<svg class="art" viewBox="0 0 720 1280" preserveAspectRatio="none">
    <path d="M0 430 L238 430 L262 700 L238 1280 L0 1280 Z" fill="#7a4a3a"/>
    <path d="M720 430 L482 430 L458 700 L482 1280 L720 1280 Z" fill="#7a4a3a"/>
    <rect x="0" y="300" width="720" height="980" fill="none"/>
    {left}{right}
    <path d="M238 430 L262 700 L238 1280" fill="none" stroke="#d9a05f" stroke-width="5" stroke-linejoin="round" opacity=".5"/>
    <path d="M482 430 L458 700 L482 1280" fill="none" stroke="#d9a05f" stroke-width="5" stroke-linejoin="round" opacity=".5"/>
  </svg>'''

def torre_svg():
    lat="".join(f'<line x1="{x}" y1="430" x2="{720-x}" y2="470" stroke="#c8ccd4" stroke-width="4" opacity=".8"/>' for x in range(260,470,42))
    lat2="".join(f'<line x1="{x}" y1="470" x2="{720-x}" y2="430" stroke="#c8ccd4" stroke-width="4" opacity=".8"/>' for x in range(260,470,42))
    win="".join(f'<rect x="{x}" y="486" width="26" height="20" fill="#ffd23c"/>' for x in (92,128,164))
    ground = grain(5, 0,720, 760,1280, 200, ["#6d4450","#8a5a3c","#5b3a52"])
    ondas = "".join(f'<circle cx="560" cy="700" r="{r}" fill="none" stroke="#ffb04d" stroke-width="3" opacity="{.75-r/400:.2f}"/>' for r in (30,60,90,120))
    return f'''<svg class="art" viewBox="0 0 720 1280" preserveAspectRatio="none">
    <path d="M0 760 L720 760 L720 1280 L0 1280 Z" fill="#5b3a52"/>
    {ground}
    <path d="M300 760 L338 430 L382 430 L420 760 Z" fill="none" stroke="#e8ecf2" stroke-width="7"/>
    <path d="M322 760 L348 470 M398 760 L372 470" stroke="#c8ccd4" stroke-width="5"/>
    {lat}{lat2}
    <path d="M330 470 L390 470 L360 408 Z" fill="#e8641e"/>
    <path d="M360 408 L360 380" stroke="#e8ecf2" stroke-width="5"/>
    <path d="M360 380 L404 392 L360 404 Z" fill="#f2f2f2"/>
    <path d="M360 388 L390 396 L360 404 Z" fill="#35b6ff"/>
    <rect x="70" y="452" width="150" height="88" rx="6" fill="#241a33" stroke="#8fa8d8" stroke-width="3"/>
    {win}
    <rect x="348" y="760" width="24" height="520" fill="#d8d2c4"/>
    <rect x="348" y="760" width="8" height="520" fill="#8a97a3"/>
    <g class="ondaArcos" opacity="0">{ondas}</g>
  </svg>'''

def sensor_svg():
    stri="".join(f'<line x1="{x}" y1="520" x2="{x}" y2="620" stroke="#3d2c1c" stroke-width="5"/>' for x in range(286,440,22))
    cracks = grain(31, 0,720, 800,1280, 140, ["#6d4450","#8a5a3c"])
    return f'''<svg class="art" viewBox="0 0 720 1280" preserveAspectRatio="none">
    <path d="M0 800 L720 760 L720 1280 L0 1280 Z" fill="#5b3a52"/>
    <path d="M0 430 L720 430 L720 760 L0 800 Z" fill="#6d4450" opacity=".55"/>
    {cracks}
    <polyline id="grieta" points="0,980 110,940 210,1010 330,960 450,1020 560,970 720,1010" fill="none" stroke="#35c8d8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>
    <g transform="rotate(-14 360 570)">
      <rect x="268" y="510" width="184" height="120" rx="18" fill="#d8d2c4"/>
      <rect x="268" y="510" width="184" height="30" rx="14" fill="#8a97a3"/>
      {stri}
      <circle cx="360" cy="700" r="26" fill="#e8641e"/>
    </g>
    <rect x="352" y="300" width="16" height="230" fill="#d8d2c4"/>
  </svg>'''

def horno_svg():
    coil="M120 830 q40 -34 80 0 t80 0 t80 0 t80 0 t80 0 t80 0"
    return f'''<svg class="art" viewBox="0 0 720 1280" preserveAspectRatio="none">
    <rect x="110" y="560" width="500" height="430" rx="26" fill="#2e2033" stroke="#ffb04d" stroke-width="6"/>
    <rect x="150" y="600" width="420" height="240" rx="16" fill="#e8641e"/>
    <rect x="150" y="600" width="420" height="240" rx="16" fill="#ffb04d" opacity=".35"/>
    <line x1="170" y1="650" x2="550" y2="650" stroke="#7a2d08" stroke-width="7" opacity=".8"/>
    <line x1="170" y1="700" x2="550" y2="700" stroke="#7a2d08" stroke-width="7" opacity=".8"/>
    <line x1="170" y1="750" x2="550" y2="750" stroke="#7a2d08" stroke-width="7" opacity=".8"/>
    <path id="serpentina" d="{coil}" fill="none" stroke="#fff3d6" stroke-width="9" stroke-linecap="round"/>
    <circle cx="540" cy="915" r="10" fill="#ffb04d"/><circle cx="572" cy="915" r="10" fill="#e8641e"/>
    <rect x="150" y="990" width="26" height="40" fill="#120a18"/><rect x="544" y="990" width="26" height="40" fill="#120a18"/>
    <rect x="230" y="880" width="260" height="70" rx="12" fill="#120a18"/>
    <path d="M230 880 L490 880 L490 950 L230 950 Z" fill="none" stroke="#ffb04d" stroke-width="3"/>
    <ellipse cx="360" cy="1040" rx="230" ry="30" fill="#ff9a3c" opacity=".16"/>
  </svg>'''

def corte_svg():
    mot = grain(41, 0,720, 360,1280, 300, ["#8a5a3c","#6d4450","#5b3a52","#a86a4a"])
    return f'''<svg class="art" viewBox="0 0 720 1280" preserveAspectRatio="none">
    <path d="M0 360 L720 360 L720 560 Q540 600 360 560 Q180 520 0 560 Z" fill="#8a5a3c"/>
    <path d="M0 560 Q180 520 360 560 Q540 600 720 560 L720 760 Q540 720 360 760 Q180 800 0 760 Z" fill="#6d4450"/>
    <path d="M0 760 Q180 800 360 760 Q540 720 720 760 L720 960 Q540 1000 360 960 Q180 920 0 960 Z" fill="#5b3a52"/>
    <path d="M0 960 Q180 920 360 960 Q540 1000 720 960 L720 1280 L0 1280 Z" fill="#7a4a3a"/>
    {mot}
    <g id="everestSvg" opacity="0">
      <path d="M520 1120 L610 920 L700 1120 Z" fill="#cfe8ff"/>
      <path d="M520 1120 L610 920 L660 1030 L610 1010 L575 1050 Z" fill="#ffffff" opacity=".9"/>
    </g>
    <rect id="reglaSvg" x="86" y="360" width="14" height="640" fill="#f2c14e" opacity="0"/>
  </svg>'''

def geonauta_svg():
    return f'''<svg class="art" viewBox="0 0 720 1280" preserveAspectRatio="none">
    <g id="geoFig">
      <circle cx="360" cy="880" r="52" fill="#f2f2f2"/>
      <path d="M320 884 Q360 850 400 884 L396 920 Q360 938 324 920 Z" fill="#14507a"/>
      <rect x="312" y="930" width="96" height="120" rx="26" fill="#f2f2f2"/>
      <rect x="330" y="948" width="60" height="52" rx="10" fill="#e8641e"/>
      <path d="M312 950 L268 1020 L292 1042 L322 990 Z" fill="#f2f2f2"/>
      <path d="M408 950 L452 1014 L428 1036 L398 990 Z" fill="#f2f2f2"/>
      <rect x="326" y="1046" width="30" height="86" rx="12" fill="#f2f2f2"/>
      <rect x="364" y="1046" width="30" height="86" rx="12" fill="#f2f2f2"/>
      <path d="M450 1010 L530 930" stroke="#8a97a3" stroke-width="10" stroke-linecap="round"/>
      <path d="M516 916 L548 944 L520 952 L504 928 Z" fill="#5b6a7a"/>
      <rect x="402" y="934" width="26" height="70" rx="9" fill="#8fa8d8"/>
    </g>
  </svg>'''

# ---------- planos HTML ----------
S = {}
for n in range(1,9): S[n]=(esc_ini(n), esc_fin(n))
planes=[]
planes.append(f'''<section class="plane" id="p1">
  <div class="camWrap" id="cam1">{columnas_svg()}{broca_svg()}</div>
  <div class="frase" id="frase1"></div>
</section>''')
planes.append(f'''<section class="plane" id="p2">
  <div class="camWrap" id="cam2">{torre_svg()}</div>
  <div class="frase" id="frase2"></div>
  <div class="frase" id="frase3" style="opacity:0"></div>
</section>''')
planes.append(f'''<section class="plane" id="p3">
  <div class="camWrap" id="cam3">{sensor_svg()}</div>
  <div class="frase" id="frase3"></div>
</section>''')
planes.append(f'''<section class="plane" id="p4">
  <div class="camWrap" id="cam4">{horno_svg()}
    <div class="datoBig" id="dato200" style="left:230px;top:880px;width:260px">200 °C</div>
  </div>
  <div class="frase" id="frase4"></div>
</section>''')
planes.append(f'''<section class="plane" id="p5">
  <div class="camWrap" id="cam5">{broca_svg()}<div class="rotulo" id="rot12262" style="left:360px;top:1030px">12 262 m</div></div>
  <div class="frase" id="frase5"></div>
</section>''')
planes.append(f'''<section class="plane" id="p6">
  <div class="camWrap" id="cam6">{corte_svg()}
    <div class="rotulo" id="rotEverest" style="left:610px;top:1150px">EVEREST</div>
    <div class="rotulo" id="rotCorteza" style="left:120px;top:500px">CORTEZA</div>
    <div class="rotulo" id="rotManto" style="left:120px;top:1080px">MANTO</div>
  </div>
  <div class="frase" id="frase6"></div>
</section>''')
planes.append(f'''<section class="plane" id="p7">
  <div class="camWrap" id="cam7">
    <svg class="art" viewBox="0 0 720 1280" preserveAspectRatio="none">
      <path d="M0 430 L720 430 L720 640 Q540 680 360 640 Q180 600 0 640 Z" fill="#8a5a3c"/>
      <path d="M0 640 Q180 600 360 640 Q540 680 720 640 L720 1280 L0 1280 Z" fill="#6d4450"/>
      <rect x="336" y="0" width="48" height="430" fill="#d8d2c4"/>
      <ellipse cx="360" cy="452" rx="70" ry="18" fill="#120a18"/>
    </svg>
    {geonauta_svg()}
    <div class="rotulo" id="rotCorteza" style="left:120px;top:500px">CORTEZA</div>
    <div class="rotulo" id="rotManto" style="left:120px;top:1080px">MANTO</div>
  </div>
  <div class="frase" id="frase7"></div>
</section>''')
planes.append(f'''<section class="plane" id="p8">
  <div class="camWrap" id="cam8">{corte_svg()}
    {geonauta_svg()}
    <div class="rotulo" id="rotCorteza8" style="left:120px;top:500px;opacity:0">CORTEZA</div>
    <div class="rotulo" id="rotManto8" style="left:140px;top:1080px;opacity:0">MANTO</div>
  </div>
  <div class="geoMark" id="geoMark">GEONAUTA</div>
  <div class="cierreSub" id="cierreSub">continuará en la próxima entrega</div>
</section>''')

# frase central por escena (texto propio ATADO a la voz; activa = palabra hablada actual)
FRASES = {
 1: "¿La broca detuvo el pozo en 12 km?",  # respaldo: si no calza, se usa la voz
}
# construimos frases desde las palabras de cada escena agrupadas en 2 lineas via spans
def frase_html(scene):
    ws=[w for w in WT if w["scene"]==scene]
    spans=" ".join(f'<span id="f{scene}w{i}">{w["text"]}</span>' for i,w in enumerate(ws))
    return spans, ws
frase_defs=[]
for n in range(1,9):
    spans,ws = frase_html(n); frase_defs.append((n,spans,ws))

# inyectar frases en los divs placeholder (reemplazo simple, sin f-string anidado)
html_planes="\n".join(planes)
for n,spans,ws in frase_defs:
    html_planes = html_planes.replace(f'<div class="frase" id="frase{n}"></div>', f'<div class="frase" id="frase{n}">{spans}</div>', 1)

# ---------- JS ----------
js=[]
# ventanas de plano: desde inicio de su primera escena hasta inicio de la siguiente
win = {1:(0.0,S[2][0]), 2:(S[2][0],S[4][0]), 3:(S[4][0],S[5][0]), 4:(S[5][0],S[6][0]),
       5:(S[6][0],S[7][0]), 6:(S[7][0],S[8][0]), 8:(S[8][0],DUR)}
# P2 cubre escenas 2+3 (torre sigue visible); P7 es puente corto antes del cierre P8
win[2]=(S[2][0],S[4][0])
for pid,(a,b) in win.items():
    js.append(f'tl.set("#p{pid}",{{opacity:1}},{a:.3f});')
    if b < DUR: js.append(f'tl.set("#p{pid}",{{opacity:0}},{b:.3f});')
# camaras: descenso continuo dentro del plano (y: 0 -> -90 en la ventana, ease none)
for cid,(a,b) in [("cam1",win[1]),("cam2",win[2]),("cam3",win[3]),("cam5",win[5])]:
    d=max(b-a,0.01)
    js.append(f'tl.fromTo("#{cid}",{{y:30}},{{y:-30,duration:{d:.3f},ease:"none"}},{a:.3f});')
# duraciones de frase por escena (karaoke por palabra)
js.append(f'tl.set("#frase2",{{opacity:1}},{S[3][0]:.3f});')
js.append(f'tl.set("#frase2",{{opacity:0}},{S[3][0]:.3f});')
js.append(f'tl.set("#frase3",{{opacity:1}},{S[3][0]:.3f});')
for n,spans,ws in frase_defs:
    if n == 8: continue
    for i,w in enumerate(ws):
        js.append(f'tl.set("#f{n}w{i}",{{color:"#ffffff",opacity:1,fontWeight:800}},{w["start"]:.3f});')
        if i>0: js.append(f'tl.set("#f{n}w{i-1}",{{color:"#aab4c8",opacity:0.82,fontWeight:600}},{w["start"]:.3f});')
# P3 sensor: entra con "inesperado" (S4); arcos con "grietas"; grieta se dibuja tras entra
t_sensor = anchor("inesperado",4); t_grietas = anchor("grietas",4)
js.append(f'tl.fromTo("#p3 .art",{{opacity:1}},{{opacity:1,duration:0.01}},{win[3][0]:.3f});')
js.append(f'tl.fromTo("#grieta",{{strokeDashoffset:400}},{{strokeDashoffset:0,duration:1.6,ease:"power2.out"}},{t_grietas:.3f});')
# P4 horno: serpentina se dibuja con "horno"; 200 entra con "doscientos"
t_horno = anchor("horno",5); t_200 = anchor("doscientos",5)
js.append('document.querySelectorAll("#serpentina").forEach(function(p){var L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;window.__serpLen=L;});')
js.append(f'tl.fromTo("#serpentina",{{strokeDashoffset:(i,el)=>el.getTotalLength()}},{{strokeDashoffset:0,duration:1.8,ease:"none"}},{t_horno:.3f});')
js.append(f'tl.fromTo("#dato200",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.5,ease:"back.out(1.8)"}},{t_200:.3f});')
# P5 rotulo 12 262 con "doce mil" (S6)
t_12262 = anchor("doce",6)
js.append(f'tl.fromTo("#rot12262",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.5,ease:"power2.out"}},{t_12262:.3f});')
# P6 regla + everest con "Everest"? no esta en la voz; entra con "manto" de S6 ya; usamos fin P6 con "tercio"
t_tercio = anchor("tercio",6)
js.append(f'tl.fromTo("#everestSvg",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.8,ease:"power2.out"}},{t_tercio:.3f});')
js.append(f'tl.fromTo("#reglaSvg",{{opacity:0}},{{opacity:1,duration:0.6,ease:"power2.out"}},{t_tercio:.3f});')
js.append(f'tl.fromTo("#rotEverest",{{opacity:0}},{{opacity:1,duration:0.5,ease:"power2.out"}},{t_tercio+0.4:.3f});')
# P8 cierre: Geonauta grande con su palabra "Geonauta" (S8)
t_geo = anchor("Geonauta",8)
js.append(f'tl.fromTo("#geoMark",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.7,ease:"power3.out"}},{t_geo:.3f});')
# cam7 en P8: dibuja el geonauta entrando con "explorador" (S8)
t_expl = anchor("explorador",8)
js.append(f'tl.fromTo("#geoFig",{{opacity:0,y:50}},{{opacity:1,y:0,duration:0.8,ease:"back.out(1.5)"}},{t_expl:.3f});')
js.append(f'tl.fromTo("#cierreSub",{{opacity:0}},{{opacity:1,duration:0.6,ease:"power2.out"}},{anchor("próxima",8):.3f});')
js.append(f'tl.fromTo("#rotCorteza8,#rotManto8",{{opacity:0}},{{opacity:1,duration:0.5,ease:"power2.out"}},{t_geo:.3f});')
js.append('window.__timelines["main"]=tl;')
js = ['const tl=gsap.timeline({paused:true});'] + js

css = """*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;background:#241a33;font-family:system-ui,sans-serif}
#root{position:relative;width:720px;height:1280px;margin:0 auto;overflow:hidden;background:linear-gradient(180deg,#241a33,#4a2b3d);color:#fff}
.plane{position:absolute;inset:0;opacity:0}
.camWrap{position:absolute;inset:0}
.art{position:absolute;left:0;top:0;width:720px;height:1280px}
.frase{position:absolute;left:60px;right:60px;top:64px;text-align:left;font-size:46px;line-height:1.22;font-weight:800;color:#aab4c8;text-shadow:0 2px 10px rgba(0,0,0,.55)}
.frase span{opacity:1}
.rotulo{position:absolute;transform:translateX(-50%);font-size:26px;font-weight:800;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.7);letter-spacing:.06em}
.datoBig{position:absolute;text-align:center;font-size:44px;font-weight:900;color:#f2c14e;text-shadow:0 0 18px rgba(242,193,78,.45)}
.cierreBg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 38%,#4a2b3d,#241a33 75%)}
.geoMark{position:absolute;left:60px;right:60px;top:430px;text-align:center;font-size:72px;font-weight:900;color:#fff;letter-spacing:.12em;text-shadow:0 0 34px rgba(242,193,78,.35)}
.cierreSub{position:absolute;left:90px;right:90px;top:560px;text-align:center;font-size:30px;color:#cfe0ff}
#grieta{stroke-dasharray:400;stroke-dashoffset:400}"""

html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{css}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="720" data-height="1280" data-fps="30">
{html_planes}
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
print("built kola | bytes", len(html.encode()), "| divs", html.count("<div"), html.count("</div>"), "| DUR", DUR)
print("anclas: inesperado",round(t_sensor,2),"grietas",round(t_grietas,2),"horno",round(t_horno,2),"200",round(t_200,2),"12262",round(t_12262,2),"geo",round(t_geo,2))
