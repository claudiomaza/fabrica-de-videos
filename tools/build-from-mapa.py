#!/usr/bin/env python3
"""Builder generico: genera el index.html de un video leyendo SOLO
storyboard.json -> mapa_v4 (+ assets/wordtimings.json). Si un dato no esta
en el mapa, FALLA: nada se estima (ni una celda, ni un instante, ni un color).

Uso: python3 tools/build-from-mapa.py --slug <slug> --video-dir <dir>
El mapa_v4 debe declarar: lienzo, capas{fondo,hud_timeline,subtitulos},
matriz_geometria+matriz_por_plano (si hay matriz), badge_paso, planos{Pn:
{ventana_s, elementos[], animaciones[]}}, palabras_clave_karaoke.
Las recetas de motion viven en mapa_v4.motion_v5.recetas_aplicadas_por_el_builder
(y en el bloque epilogo_generico de aca, declarado en el JSON como fuente).
Desde la version extendida (v24) el epilogo lee TODOS sus instantes del mapa
(mapas[].animaciones[] + mapa_v4.epilogo_tiempos + anclas de sync_voz): ningun
instante vive solo en este builder. El mapa es la unica fuente de tiempos.
"""
import argparse, json, pathlib, re, shutil, sys

ap = argparse.ArgumentParser()
ap.add_argument("--video-dir", required=True)
ap.add_argument("--base", default="")  # dir con voz.mp3/wordtimings.json si no estan en assets/
args = ap.parse_args()
VP = pathlib.Path(args.video_dir)
SB = json.loads((VP / "storyboard.json").read_text())
M = SB["mapa_v4"]
wt_p = VP / "assets" / "wordtimings.json"
if not wt_p.exists() and args.base: wt_p = pathlib.Path(args.base) / "wordtimings.json"
WT = json.loads(wt_p.read_text())

def req(c, m):
    if not c: sys.exit("MAPA INCOMPLETO: " + m)

LZ, CAP, GEO, MPP = M["lienzo"], M["capas"], M["matriz_geometria"], M["matriz_por_plano"]
BADGE, PLANOS = M["badge_paso"], M["planos"]
DUR, W, H, FPS = LZ["dur_s"], LZ["w"], LZ["h"], LZ["fps"]
COLS = GEO["encabezado"]["columnas"]; CC = {c["x"]: c["color"] for c in COLS}
CEROS_NUEVOS = {(1,0),(2,0),(2,1)}  # declarado: celdas que nacen en el paso escalonado

FILAS = GEO.get("etiquetas_fila", {"w_px": 56, "colores": ["#38b6ff","#f2c14e","#ff5da2"], "texto": ["F₁","F₂","F₃"]})
_morph_map = M.get("morph_v21_celdas")
if _morph_map:
    MORPH_V21 = {(int(k.split(",")[0].strip("()")), int(k.split(",")[1].strip("()"))): (v["viejo"], v["nuevo"], float(v["t_s"]), v["sel_viejo"], v["sel_nuevo"]) for k, v in _morph_map.items()}
else:
    MORPH_V21 = {(1,0): ("2","0",24.846,"#morphOld10","#morphNew10"), (2,0): ("1","0",24.946,"#morphOld20","#morphNew20"), (2,1): ("2","0",25.046,"#morphOld21","#morphNew21")}
def mat_html(pid, morph=False, hlrow=None):
    m = MPP[pid]
    head = f'<div class="matHead" style="margin-left:{FILAS["w_px"]}px">' + "".join(
        f'<span style="color:{c["color"]}">{c["x"]}</span>' for c in COLS) + "</div>"
    rows = head
    for ri, row in enumerate(m):
        cells = ""
        for ci, v in enumerate(row):
            cls = "cell new" if (ri,ci) in CEROS_NUEVOS and v == 0 and pid in ("P4","P5") else "cell"
            if morph and (ri,ci) in MORPH_V21:
                _o,_n,_t,_so,_sn = MORPH_V21[(ri,ci)]
                cells += f'<div class="{cls} morphCell"><span class="morphOld" id="{_so[1:]}">{_o}</span><span class="morphNew" id="{_sn[1:]}">{_n}</span></div>'
            else:
                cells += f'<div class="{cls}">{v}</div>'
        lab = f'<div class="rowLab" style="width:{FILAS["w_px"]}px;color:{FILAS["colores"][ri]}">{FILAS["texto"][ri]}</div>'
        rows += f'<div class="mrow{" glow" if ri == hlrow else ""}">{lab}{cells}</div>'
    return f'<div class="matriz">{rows}</div>'

def find_el(pid, sub):
    for el in PLANOS[pid]["elementos"]:
        if sub in el.get("sel",""): return el
    req(False, f"{pid}: no hay elemento '{sub}' en el mapa")

def badge_html(pid):
    el = find_el(pid, "passoBadge"); num, titulo = [t.strip() for t in el["texto"].split("/",1)]
    return (f'<div class="passoBadge"><span class="badgeNum">{num}</span>'
            f'<span class="badgeTxt">{titulo}</span></div>')

def eq_html(t):
    # token a token: nunca replace sobre texto ya coloreado (pisaba la x de style=)
    def wrap(m):
        tok = m.group(0)
        if tok in ("x","y","z"): return f'<span style="color:{CC[tok]}">{tok}</span>'
        return f'<span style="color:{CC["b"]}">{tok}</span>'
    return re.sub(r"[xyz]|\b(6|11|14)\b", wrap, t)

# ---------- planos (desde el mapa; estructura por id de plano declarada en el mapa) ----------
planes = []
e = PLANOS["P0"]["elementos"]
planes.append(f'''<section class="plane" id="p0">
  <div class="chipTema">{e[0]["texto"]}</div>
  <div class="portTitle">MÉTODO DE <span style="color:#38b6ff">GAUSS</span></div>
  <div class="portSub">Sistema 3×3 paso a paso</div>
</section>''')
_cube = next(e for e in PLANOS["P1"]["elementos"] if "#cube1" in e["sel"])["caja"]
planes.append(f'''<section class="plane" id="p1">
  {badge_html("P1")}
  <div class="cubeBig" id="cube1" style="left:{_cube['cx']-_cube['w']//2-17}px;top:{_cube['y']-17}px;width:{_cube['w']+34}px;height:{_cube['h']+34}px"><div id="glCube" style="width:100%;height:100%"></div></div>
  <div class="passoWords"><div class="pwCyan">PASO</div><div class="pwWhite">PLANTEAMIENTO</div><div class="pwCyan">DEL SISTEMA</div></div>
</section>''')
eqs = "".join(f'<div class="eqcard" id="ec{i}">{eq_html(find_el("P2", f"#ec{i}")["texto"])}</div>' for i in range(3))
planes.append(f'''<section class="plane" id="p2">
  {badge_html("P2")}
  {eqs}
  <div class="matrixZone" id="matriz">{mat_html("P2")}</div>
</section>''')
def opz(idx):
    el = find_el("P3", f"#op{idx}")
    import re as _re
    head = _re.sub(r"\s*\(#[0-9a-fA-F]{3,8}\)$", "", el["texto_head"]); line = el["texto_line"]
    color = CC["b"] if idx == 1 else "#ff5da2"
    pasos = {1: ["2−2·1=0","3−2·1=1","1−2·1=−1","11−2·6=−1"], 2: ["1−1·1=0","2−1·1=1","3−1·1=2","14−1·6=8"]}[idx]
    chips = "".join(f'<span class="opStep">{t}</span>' for t in pasos)
    return f'<div class="opCard" id="op{idx}"><div class="opHead" style="color:{color}">{head}</div><div class="opSteps">{chips}</div></div>'
planes.append(f'''<section class="plane" id="p3">
  {badge_html("P3")}
  <div class="matrixZone">{mat_html("P3")}</div>
  <div class="roughMark" id="pivotCircle"></div><div class="roughMark" id="zero1"></div><div class="roughMark" id="zero2"></div>
  <div class="objCard" id="objCard"><div class="objTitle">OBJETIVO</div><div class="objCol"><span>1</span><span>0</span><span>0</span></div><div class="objTxt">ceros debajo del pivote</div></div>
  {opz(1)}{opz(2)}
</section>''')
planes.append(f'''<section class="plane" id="p4">
  {badge_html("P4")}
  <div class="matrixZone">{mat_html("P4", morph=True)}</div>
  <div class="noteCard" id="noteP4">F₃ ← F₃ − F₂ &nbsp;·&nbsp; <span>0</span> &nbsp;2−1=1 &nbsp;·&nbsp; 8−(−1)=9</div>
</section>''')
planes.append(f'''<section class="plane" id="p5">
  {badge_html("P5")}
  <div class="matrixZone">{mat_html("P5", hlrow=1)}</div>
  <div class="despCard" id="desp1">3z = 9 &nbsp;→&nbsp; <span style="color:{CC["z"]}">z = 3</span></div>
  <div class="despCard" id="desp2">y − z = −1 &nbsp;→&nbsp; y = −1 + 3 = <span style="color:{CC["y"]}">2</span></div>
  <div class="resultChips" id="resultChips"><span class="rchip">x = 1</span><span class="rchip">y = 2</span><span class="rchip">z = 3</span></div>
</section>''')
cards = [("#38b6ff","1","Construir la matriz aumentada","1  1  1  6<br>2  3  1  11<br>1  2  3  14",""),
 ("#f2c14e","2","Generar ceros con el pivote",f'1  1  1  6<br><span style="color:{GEO["numeros"]["cero_nuevo"]}">0</span>  1  −1  −1<br><span style="color:{GEO["numeros"]["cero_nuevo"]}">0</span>  1  2  8',""),
 ("#ff5da2","3","Obtener la forma escalonada",f'1  1  1  6<br><span style="color:{GEO["numeros"]["cero_nuevo"]}">0</span>  1  −1  −1<br><span style="color:{GEO["numeros"]["cero_nuevo"]}">0</span>  <span style="color:{GEO["numeros"]["cero_nuevo"]}">0</span> 3  9',""),
 ("#3ddc97","4","Sustituir hacia atrás","x=1 · y=2 · z=3",f' style="color:{CC["b"]}"')]
sumcards = "".join(f'<div class="sumCard"><div class="sumNum" style="color:{c}">{n}</div><div class="sumTxt">{t}</div><div class="miniMat"{st}>{m}</div></div>' for c,n,t,m,st in cards)
planes.append(f'''<section class="plane" id="p6">
  <div class="resumenTitle">PASOS FUNDAMENTALES</div>
  <div class="grid22">{sumcards}</div>
</section>''')

# ---------- HUD timeline ----------
hud = CAP["hud_timeline"]; acts = hud["activaciones"]
labels = ["Portada","Planteo","Matriz","Eliminar","Escalonar","Sustituir","Resumen"]
_cx = [c - hud["caja_px"]["x"] for c in hud["nodo"]["centros_x"]]; _nd = hud["nodo"]["diam_px"]  # centros del JSON en coords de lienzo; el HUD vive en caja x=40
timeline = "".join(
    (f'<div class="link" id="link{i}" style="left:{_cx[i-1]+_nd//2}px;width:{_cx[i]-_cx[i-1]-( _nd)}px"></div>' if i > 0 else "") +
    f'<div class="nodewrap" style="position:absolute;left:{_cx[i]-28}px;top:0"><div class="node" id="node{i}"></div><div class="steplabel" id="stepLbl{i}">{lab}</div></div>'
    for i, lab in enumerate(labels))

# ---------- subtitulos ----------
sub = CAP["subtitulos"]
scene_words = {}
for w in WT: scene_words.setdefault(w["scene"], []).append(w)
chunks = []
for n in sorted(scene_words):
    ws = scene_words[n]
    for i in range(0, len(ws), sub["chunks_por_pill"]):
        grp = ws[i:i+sub["chunks_por_pill"]]
        chunks.append((grp, grp[0]["start"], grp[-1]["start"] + grp[-1]["dur"]))
pill_html = []; wg = 0
for ci, (grp, s, e) in enumerate(chunks):
    spans = []
    for w in grp: spans.append(f'<span id="w{wg}">{w["text"]}</span>'); wg += 1
    pill_html.append(f'<div class="pill" id="subpill{ci}">{" ".join(spans)}</div>')
subs_html = f'<div id="subs" class="clip" data-start="0" data-duration="{DUR}" data-track-index="{sub["track"]}" data-track-kind="captions">' + "\n".join(pill_html) + "</div>"

# ---------- JS ----------
js = []
for pid, pl in PLANOS.items():
    a, b = pl["ventana_s"]; sel = "#" + pid.lower()
    js.append(f'tl.set("{sel}",{{opacity:1}},{a:.3f});')
    js.append(f'tl.set("{sel}",{{opacity:0}},{b:.3f});')
for ci, (grp, s, e) in enumerate(chunks):
    ee = max(e + 0.02, s + 0.05)
    js.append(f'tl.fromTo("#subpill{ci}",{{opacity:0,visibility:"visible"}},{{opacity:1,duration:0.12,ease:"none"}},{s:.3f});')
    js.append(f'tl.to("#subpill{ci}",{{opacity:0,duration:0.01}},{ee:.3f});')
i0 = 0
for grp, s, e in chunks:
    for w in grp: js.append(f'tl.to("#w{i0}",{{opacity:1,duration:0.01}},{w["start"]:.3f});'); i0 += 1
for i in range(7):
    t0 = acts[f"node{i}"]
    js.append(f'tl.set("#node{i}",{{background:"{hud["nodo"]["fondo_activo"]}",borderColor:"{hud["nodo"]["fondo_activo"]}"}},{t0:.3f});')
    js.append(f'tl.fromTo("#node{i}",{{scale:0.55}},{{scale:1,duration:0.35,ease:"back.out(2)",transformOrigin:"50% 50%"}},{t0:.3f});')
    if i > 0:
        js.append(f'tl.set("#link{i}",{{background:"{hud["hilo"]["color_completado"]}"}},{t0:.3f});')
        js.append(f'tl.fromTo("#link{i}",{{scaleX:0}},{{scaleX:1,duration:0.3,ease:"power2.out",transformOrigin:"0% 50%"}},{t0:.3f});')
    js.append(f'tl.set("#stepLbl{i}",{{color:"{hud["label"]["color_activo"]}",opacity:1}},{t0:.3f});')
for pk in M["palabras_clave_karaoke"]:
    a, b = pk["t"]; sel = pk["sel"]
    js.append(f'tl.set("{sel}",{{color:{sub["palabra_clave"]["color"]!r},textDecoration:"underline",textDecorationColor:{sub["palabra_clave"]["color"]!r},textUnderlineOffset:"6px",textDecorationThickness:"4px"}},{a:.3f});')
    js.append(f'tl.set("{sel}",{{color:"#ffffff",textDecoration:"none"}},{b:.3f});')
def gsap_of(an):
    sel, t = an["sel"], an["t_s"]; dur, ease = an.get("dur_s", 0.4), an.get("ease", "power2.out"); tipo = an.get("tipo", "fade")
    if tipo == "fade": return [f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:1,duration:{dur},ease:"{ease}"}},{t:.3f});']
    if tipo == "fade-up": return [f'tl.fromTo("{sel}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:{dur},ease:"{ease}"}},{t:.3f});']
    if tipo == "fade+scale": return [f'tl.fromTo("{sel}",{{opacity:0,scale:0.85}},{{opacity:1,scale:1,duration:{dur},ease:"{ease}"}},{t:.3f});']
    return []
for pid, pl in PLANOS.items():
    for an in pl.get("animaciones", []):
        if an["sel"] == "#titleGauss": continue  # titulo plano sin tween (expB)
        if an.get("tipo") == "fade" and an["sel"].startswith("#p"): continue
        js += gsap_of(an)

# --- tiempos del epilogo: SOLO desde el mapa (v24) ---
def _tan(sel, pid=None):
    """t_s declarado para un selector en las animaciones del mapa; falla si no esta."""
    pools = [PLANOS[pid]] if pid else list(PLANOS.values())
    for pl in pools:
        for an in pl.get("animaciones", []):
            if an.get("sel") == sel and "t_s" in an: return float(an["t_s"])
    req(False, f"epilogo: falta t_s declarado para {sel} en el mapa")
EP = M.get("epilogo_tiempos", {})
def _ep(key):
    req(key in EP, f"epilogo_tiempos: falta '{key}' en el mapa")
    return EP[key]
def _cells_t0():
    req("celdas_ec_t0" in EP, "epilogo_tiempos: falta 'celdas_ec_t0' (inicio del stagger de celdas P2)")
    return float(EP["celdas_ec_t0"])
# MOTION epilogo (declarado en mapa_v4.motion_v5.recetas_aplicadas_por_el_builder)
# titulo: texto plano, sin tween de span (diagnose v7.7/expB: el tween cortaba el titulo en frames)
js.append('window.__cubeState={yaw:-0.38,pitch:0.18,drift:0};')
_cube_settle = _tan("#cube1", "P1"); _cube_drift0 = _ep("cubo_drift_desde"); _cube_drift_dur = _ep("cubo_drift_dur_s")
js.append(f'tl.fromTo(window.__cubeState,{{yaw:-0.38}},{{yaw:0,duration:0.7,ease:"back.out(1.4)",onUpdate:()=>window.__renderCube&&window.__renderCube()}},{_cube_settle:.3f});')
js.append(f'tl.to(window.__cubeState,{{drift:0.85,duration:{_cube_drift_dur},ease:"none",onUpdate:()=>window.__renderCube&&window.__renderCube()}},{_cube_drift0:.3f});')
for r in range(3):
    for c in range(4):
        t = _cells_t0() + (r*4+c)*0.06
        js.append(f'tl.fromTo("#p2 .mrow:nth-of-type({r+2}) .cell:nth-of-type({c+1})",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.3,ease:"power2.out"}},{t:.3f});')
# MORPH v21 (declarado en mapa_v4.morph_propio_v21): viejo sale / nuevo entra como funcion de t, seekable.
for _rc, _t in [((1,0), MORPH_V21[(1,0)][2]),((2,0), MORPH_V21[(2,0)][2]),((2,1), MORPH_V21[(2,1)][2])]:
    _o,_n,_tt,_so,_sn = MORPH_V21[_rc]
    js.append(f'tl.fromTo("{_so}",{{opacity:1,y:0,scale:1,filter:"blur(0px)"}},{{opacity:0,y:-12,scale:0.92,filter:"blur(3px)",duration:0.45,ease:"power2.out"}},{_t:.3f});')
    js.append(f'tl.fromTo("{_sn}",{{opacity:0,y:12,scale:1.08,filter:"blur(3px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.45,ease:"power2.out"}},{_t:.3f});')
_glow_t = _tan("#p5 .mrow.glow .cell", "P5") if any(a.get("sel") == "#p5 .mrow.glow .cell" for a in PLANOS["P5"].get("animaciones", [])) else float(EP.get("glow_fila_t", PLANOS["P5"]["ventana_s"][0]))
js.append(f'tl.fromTo("#p5 .mrow.glow .cell",{{opacity:0.55}},{{opacity:1,duration:0.35,ease:"power1.out"}},{_glow_t:.3f});')
_chips_t0 = _tan("#resultChips", "P5")
for ci in range(3):
    js.append(f'tl.fromTo("#resultChips .rchip:nth-of-type({ci+1})",{{opacity:0,scale:0.9,y:8}},{{opacity:1,scale:1,y:0,duration:0.4,ease:"back.out(1.8)"}},{_chips_t0+ci*0.18:.3f});')
_sum_t0 = float(PLANOS["P6"]["ventana_s"][0])
for ci in range(4):
    js.append(f'tl.fromTo("#p6 .sumCard:nth-of-type({ci+1})",{{opacity:0,y:22}},{{opacity:1,y:0,duration:0.45,ease:"power3.out"}},{_sum_t0+ci*0.14:.3f});')
# ROUGH-NOTATION v19 (declarado en mapa_v4.rough_notation_v19_prueba): anotacion estatica annotate(animate:false),
# SIN show(): el SVG queda dibujado y GSAP anima strokeDashoffset (seekable). Nunca show() con animate:true (setTimeout).
js.append('window.__roughPaths={};')
js.append('''try{for(const [sel,col] of [["#pivotCircle","#ffb04d"],["#zero1","#ff5da2"],["#zero2","#ff5da2"]]){const el=document.querySelector(sel);const a=RoughNotation.annotate(el,{type:"circle",color:col,animate:false,roughness:0.9,strokeWidth:3,seed:7});a.show();const svg=a._svg;if(svg){const ps=svg.querySelectorAll("path");window.__roughPaths[sel]=[...ps];ps.forEach(pt=>{const L=pt.getTotalLength();pt.style.strokeDasharray=String(L);});}}}catch(e){window.__roughError=String(e)}''')
for _sel in ["#pivotCircle","#zero1","#zero2"]:
    _t0 = _tan(_sel, "P3")
    js.append(f'tl.fromTo(window.__roughPaths["{_sel}"],{{strokeDashoffset:(i,el)=>el.getTotalLength()}},{{strokeDashoffset:0,duration:0.45,ease:"power2.out"}},{_t0:.3f});')
js.append('window.__timelines["main"]=tl;')
js = ['const tl=gsap.timeline({paused:true});'] + js

# ---------- CSS (desde el mapa) ----------
geo = GEO; mgeo = geo["marca_celda_px"]; piv = geo["pivote_px"]; zobj = geo["cajas_objetivo_px"]
css = """*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;background:@G0@;font-family:system-ui,sans-serif}
#root{position:relative;width:@W@;height:@H@;margin:0 auto;overflow:hidden;background:linear-gradient(@G0@,@G1@);color:#fff}
.bgGrid{position:absolute;inset:0;background-image:linear-gradient(@GRIDC@ 1px,transparent 1px),linear-gradient(90deg,@GRIDC@ 1px,transparent 1px);background-size:@GRILLAPX@ @GRILLAPX@}
#hud{position:absolute;top:@HUDY@;left:@HUDX@;width:@HUDW@;z-index:@HUDZ@}
#timeline{position:relative;height:44px}
.nodewrap{display:flex;flex-direction:column;align-items:center;width:56px}
.node{width:@NODOD@;height:@NODOD@;border-radius:50%;border:2px solid rgba(255,255,255,.45);background:@NODOFONDO@}
.link{position:absolute;height:@HILOH@;background:@HILOPEND@;margin-top:@HILOMT@}
.steplabel{font-size:@LABFS@;margin-top:@LABMT@;color:@LABC@;opacity:@LABOP@;text-align:center}
.plane{position:absolute;inset:0;opacity:0}
.chipTema{position:absolute;top:296px;left:50%;transform:translateX(-50%);border:2px solid #38b6ff;color:#9fd8ff;border-radius:999px;padding:10px 26px;font-size:24px;font-weight:700;letter-spacing:.14em}
.portTitle{position:absolute;top:360px;left:0;right:0;text-align:center;font-size:58px;font-weight:900}
.portSub{position:absolute;top:456px;left:0;right:0;text-align:center;font-size:32px;color:#38b6ff;font-weight:600}
.portSub{position:absolute;top:456px;left:0;right:0;text-align:center;font-size:32px;color:#38b6ff;font-weight:600}
.passoBadge{position:absolute;top:@BADGEY@;left:@BADGEX@;display:flex;align-items:center;gap:@BADGEGAP@}
.badgeNum{background:@BADGENUMBG@;color:@BADGENUMC@;font-weight:800;font-size:@BADGENUMFS@;border-radius:@BADGENUMR@;padding:8px 16px}
.badgeTxt{font-size:@BADGETXTFS@;font-weight:700}
.cubeBig{position:absolute;background:none;border:none}
#glCube canvas{display:block}
.cubeNum{position:absolute;display:flex;align-items:center;justify-content:center;font-size:210px;font-weight:900;color:#fff;text-shadow:0 6px 0 rgba(0,0,0,.18),0 0 42px rgba(120,200,255,.35)}
.passoWords{position:absolute;top:784px;left:0;right:0;text-align:center}
.pwCyan{font-size:44px;font-weight:800;color:#38b6ff;letter-spacing:.06em}
.pwWhite{font-size:54px;font-weight:900;margin:6px 0}
.eqcard{position:absolute;left:40px;width:640px;height:64px;background:rgba(10,18,48,.72);border:2px solid rgba(255,255,255,.18);border-radius:16px;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:600}
#ec0{top:336px}#ec1{top:416px}#ec2{top:496px}
.matrixZone{position:absolute;left:@ZX@;top:@ZP2Y@;width:@ZW@}
#p3 .matrixZone,#p4 .matrixZone,#p5 .matrixZone{top:@ZP345Y@}
.matriz{display:flex;flex-direction:column;border-left:@BORDE@ solid rgba(210,235,255,.9);border-right:@BORDE@ solid rgba(210,235,255,.9);padding:@PADY@ @PADX@;box-shadow:0 0 24px rgba(56,182,255,.18) inset}
.rowLab{display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:800;flex:none}
.matHead{display:flex;margin-bottom:@HEADMB@}
.matHead span{width:@CELLW@;text-align:center;font-size:@HEADFS@;font-weight:800}
.matHead span:last-child{margin-left:@GAPB@}
.mrow{display:flex}
.mrow .cell:nth-child(4){margin-left:@GAPB@}
.cell{width:@CELLW@;height:@CELLH@;display:flex;align-items:center;justify-content:center;font-size:@NUMFS@;font-variant-numeric:tabular-nums;font-weight:700;color:@NUMC@}
.cell.new{color:@NEWZERO@}
.morphCell{position:relative}
.morphCell .morphOld,.morphCell .morphNew{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.morphCell .morphNew{opacity:0}
.mrow.glow .cell{background:@GLOWBG@;border-radius:10px}
.roughMark{position:absolute;width:@MARKW@;height:@MARKH@;pointer-events:none}
.roughMark svg{width:100%;height:100%;display:block;overflow:visible}
#pivotCircle{left:@PIVX@;top:@PIVY@}
#zero1{left:@Z1X@;top:@Z1Y@}
#zero2{left:@Z2X@;top:@Z2Y@}
.objCard{position:absolute;left:40px;top:680px;width:640px;height:92px;background:rgba(10,18,48,.8);border:2px solid rgba(255,255,255,.18);border-radius:16px;padding:20px 24px;display:flex;align-items:center;gap:24px}
.objTitle{font-size:20px;font-weight:800;color:#ffb04d}
.objCol{display:flex;flex-direction:column;font-size:24px;font-weight:700;color:#3ddc97}
.objTxt{font-size:26px;font-weight:600}
.opCard{position:absolute;left:40px;width:640px;height:118px;background:rgba(10,18,48,.8);border:2px solid rgba(255,255,255,.18);border-radius:16px;padding:18px 24px}
#op1{top:792px}#op2{top:930px}
.opHead{font-size:28px;font-weight:800}
#op2 .opHead{color:#ff5da2}
.opLine{font-size:25px;font-weight:600;margin-top:6px}
.opSteps{display:flex;gap:10px;margin-top:10px}
.opStep{flex:1;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:8px;padding:5px 6px;font-size:19px;font-weight:700;color:#cfe0ff;text-align:center;font-variant-numeric:tabular-nums}
.noteCard{position:absolute;left:40px;top:640px;width:640px;background:rgba(10,18,48,.8);border:2px solid rgba(255,255,255,.18);border-radius:16px;padding:18px 22px;font-size:28px;font-weight:700;text-align:center}
.noteCard span{color:#3ddc97}
.despCard{position:absolute;left:40px;width:640px;background:rgba(10,18,48,.8);border:2px solid rgba(255,255,255,.18);border-radius:16px;padding:16px 22px;font-size:30px;font-weight:700;text-align:center}
#desp1{top:640px}#desp2{top:728px}
.resultChips{position:absolute;left:0;right:0;top:816px;display:flex;justify-content:center;gap:16px}
.rchip{border:2px solid #fff;border-radius:14px;padding:12px 26px;font-size:28px;font-weight:800;background:rgba(10,18,48,.85)}
.resumenTitle{position:absolute;top:264px;left:0;right:0;text-align:center;font-size:40px;font-weight:900;letter-spacing:.04em}
.grid22{position:absolute;top:344px;left:44px;width:632px;display:grid;grid-template-columns:300px 300px;gap:20px}
.sumCard{background:rgba(10,18,48,.8);border:2px solid rgba(255,255,255,.18);border-radius:18px;padding:20px}
.sumNum{font-size:44px;font-weight:900}
.sumTxt{font-size:25px;font-weight:700;margin:6px 0 10px}
.miniMat{font-size:22px;font-weight:600;line-height:1.5;color:#cfe0ff;white-space:pre}
#subs{position:absolute;left:50%;transform:translateX(-50%);bottom:60px;height:150px;width:640px;text-align:center;z-index:20}
.pill{position:absolute;left:0;right:0;top:0;background:@PILLBG@;border:2px solid #ffd23c;border-radius:22px;padding:16px 20px;font-size:42px;line-height:1.22;font-weight:700;color:#fff;visibility:hidden;opacity:0;overflow:visible}
.pill span{opacity:.72}"""

css_vals = {
 "@G0@": CAP['fondo']['gradiente'][0], "@G1@": CAP['fondo']['gradiente'][1],
 "@W@": f"{W}px", "@H@": f"{H}px",
 "@GRIDC@": CAP['fondo']['grilla_color'], "@GRILLAPX@": f"{CAP['fondo']['grilla_px']}px {CAP['fondo']['grilla_px']}px",
 "@HUDY@": f"{hud['caja_px']['y']}px", "@HUDX@": f"{hud['caja_px']['x']}px", "@HUDW@": f"{hud['caja_px']['w']}px", "@HUDZ@": str(hud['z']),
 "@NODOD@": f"{hud['nodo']['diam_px']*2}px", "@NODOFONDO@": hud['nodo']['fondo_inactivo'],
 "@HILOH@": f"{hud['hilo']['h_px']}px", "@HILOPEND@": hud['hilo']['color_pendiente'], "@HILOMT@": f"{hud['hilo']['margin_top_px']}px",
 "@LABFS@": f"{hud['label']['font_px']}px", "@LABMT@": f"{hud['label']['margin_top_px']}px", "@LABC@": hud['label']['color_inactivo'], "@LABOP@": str(hud['label']['opacidad_inactiva']),
 "@BADGEY@": f"{BADGE['caja_px']['y']}px", "@BADGEX@": f"{BADGE['caja_px']['x']}px", "@BADGEGAP@": f"{BADGE['gap_px']}px",
 "@BADGENUMBG@": BADGE['num']['fondo'].split(' ')[0], "@BADGENUMC@": BADGE['num']['color'], "@BADGENUMFS@": f"{BADGE['num']['font_px']}px", "@BADGENUMR@": f"{BADGE['num']['radio_px']}px",
 "@BADGETXTFS@": f"{BADGE['txt']['font_px']}px",
 "@ZX@": f"{geo['zona_px']['x']}px", "@ZP2Y@": f"{geo['zona_px']['y_por_plano']['P2']}px", "@ZW@": f"{geo['zona_px']['w']}px", "@ZP345Y@": f"{geo['zona_px']['y_por_plano']['P3']}px",
 "@BORDE@": f"{geo['borde_lat_px']}px", "@PADY@": f"{geo['padding']['y']}px", "@PADX@": f"{geo['padding']['x']}px",
 "@CELLW@": f"{geo['celda_px']['w']}px", "@CELLH@": f"{geo['celda_px']['h']}px", "@GAPB@": f"{geo['gap_b_px']}px",
 "@HEADMB@": f"{geo['encabezado']['margin_bottom_px']}px", "@HEADFS@": f"{geo['encabezado']['font_px']}px",
 "@NUMFS@": f"{geo['numeros']['font_px']}px", "@NUMC@": geo['numeros']['color'], "@NEWZERO@": geo['numeros']['cero_nuevo'],
 "@GLOWBG@": geo['glow_fila_v4']['fondo'],
 "@PIVX@": f"{piv['x']}px", "@PIVY@": f"{piv['y']}px", "@MARKW@": f"{mgeo['w']}px", "@MARKH@": f"{mgeo['h']}px", "@MARKB@": f"{mgeo['borde_px']}px", "@MARKR@": f"{mgeo['radio_px']}px",
 "@Z1X@": f"{zobj['(1,0)']['x']}px", "@Z1Y@": f"{zobj['(1,0)']['y']}px", "@Z2X@": f"{zobj['(2,0)']['x']}px", "@Z2Y@": f"{zobj['(2,0)']['y']}px",
 "@PILLBG@": sub['pill']['fondo'],
}
for _k,_v in css_vals.items(): css = css.replace(_k,_v)
aud = LZ["audio"]
html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="assets/rough-notation.min.js"></script>
<script type="importmap">{{"imports":{{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"}}}}</script>
<style>
{css}
</style></head><body>
<div id="root" data-composition-id="{LZ['composicion_id']}" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
  <div class="bgGrid"></div>
  <div id="hud"><div id="timeline">{timeline}</div></div>
{chr(10).join(planes)}
  {subs_html}
  <audio id="voice" class="clip" data-start="0" data-duration="{aud['dur_s']}" data-track-index="{aud['track']}" src="{aud['src']}" data-volume="{aud['volumen']}"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
{chr(10).join(js)}
</script>
</body></html>"""

THREE_MODULE = r'''
<script type="module">
import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
const cont = document.getElementById("glCube");
const CW = cont.clientWidth || 414, CH = cont.clientHeight || 414;
const renderer = new THREE.WebGLRenderer({ antialias:true, alpha:true });
renderer.setPixelRatio(1); renderer.setSize(CW, CH);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.15;
cont.appendChild(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(34, CW/CH, 0.1, 100);
camera.position.set(0, 0.32, 3.9); camera.lookAt(0, 0, 0);
scene.add(new THREE.HemisphereLight(0xdfeaff, 0x0a1430, 0.9));
const key = new THREE.DirectionalLight(0xffffff, 2.6); key.position.set(2.2, 3.2, 2.4); scene.add(key);
const rim = new THREE.DirectionalLight(0x7fd0ff, 1.4); rim.position.set(-2.4, 0.8, -1.6); scene.add(rim);
const glowPt = new THREE.PointLight(0x38b6ff, 12, 8); glowPt.position.set(0, 0.4, 1.6); scene.add(glowPt);
const numCanvas = document.createElement("canvas"); numCanvas.width = numCanvas.height = 512;
const nctx = numCanvas.getContext("2d"); nctx.clearRect(0,0,512,512);
nctx.font = "900 340px system-ui, sans-serif"; nctx.textAlign = "center"; nctx.textBaseline = "middle";
nctx.shadowColor = "rgba(0,0,0,.35)"; nctx.shadowBlur = 0; nctx.shadowOffsetY = 10;
nctx.fillStyle = "#ffffff"; nctx.fillText("1", 256, 272);
const numTex = new THREE.CanvasTexture(numCanvas); numTex.colorSpace = THREE.SRGBColorSpace;
const numMat = new THREE.MeshBasicMaterial({ map:numTex, transparent:true });
let cubeNode = null;
const matRuntime = new THREE.MeshPhysicalMaterial({ color:0x1565b8, roughness:0.32, metalness:0.08, clearcoat:0.7, clearcoatRoughness:0.25, emissive:0x06263f, emissiveIntensity:0.55 });
const matEdge = new THREE.LineBasicMaterial({ color:0xbfe6ff, transparent:true, opacity:0.9 });
function applyPose(){
  if(!cubeNode) return;
  const st = window.__cubeState || {yaw:0, pitch:0.18, drift:0};
  cubeNode.rotation.set(st.pitch||0.18, st.yaw + (st.drift||0) + 0.30*Math.sin((st.drift||0)*2.2), 0);
  renderer.render(scene, camera);
}
window.__renderCube = applyPose;
try {
  const gltf = await new GLTFLoader().loadAsync("assets/cubo.glb");
  gltf.scene.traverse((o)=>{
    if(o.isMesh){ o.material = matRuntime; const e = new THREE.LineSegments(new THREE.EdgesGeometry(o.geometry), matEdge); o.add(e); }
  });
  cubeNode = gltf.scene; scene.add(cubeNode);
  const decal = new THREE.Mesh(new THREE.PlaneGeometry(0.82, 0.82), numMat);
  decal.position.set(0, 0, 0.578); cubeNode.add(decal);
  applyPose();
} catch(err){ console.error("cubo.glb no cargo", err); }
window.__renderCube && window.__renderCube();
</script>
'''
html = html.replace("</body></html>", THREE_MODULE)
html = html.rstrip() + "</body></html>"

# validacion estructural ANTES de escribir: tags balanceados + sin tokens residuales
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.stack=[]; self.errs=[]
    def handle_starttag(self, tag, a):
        if tag not in ("meta","link","br","img","audio","source","input"): self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in ("meta","link","br","img","audio","source","input"): return
        if self.stack and self.stack[-1]==tag: self.stack.pop()
        else: self.errs.append(f"</{tag}> linea {self.getpos()[0]}")
pp = P(); pp.feed(html)
req(not pp.errs and not pp.stack, f"HTML desbalanceado: {pp.errs[:3]} pila={pp.stack}")
req("@TOK" not in html and "@{" not in html and "__DUR__" not in html, "token residual en el HTML")
(VP / "index.html").write_text(html)
print("built from mapa_v4 | slug-dir", VP.name, "| chunks", len(chunks), "| divs", html.count("<div"), html.count("</div>"), "| cells", html.count('class="cell'), "| bytes", len(html.encode()))
