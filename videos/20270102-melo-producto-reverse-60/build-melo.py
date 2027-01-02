#!/usr/bin/env python3
"""Builder Melo — presentacion de producto (reverse IG DhsirQlBfpB, copia identica).
Molde producto: titular cinetico arriba (clave con caja rough), tarjeta centro, chips.
Fuente de verdad: storyboard.json + assets/wordtimings.json. Gate capa 1: falla sin accion."""
import json, pathlib, re, sys, unicodedata
V = pathlib.Path("projects/fabrica-de-videos/videos/20270102-melo-producto-reverse-60")
SB = json.loads((V/"storyboard.json").read_text()); M = SB["mapa_v4"]
WT = json.loads((V/"assets/wordtimings.json").read_text())
def req(c, m):
    if not c: sys.exit("MAPA INCOMPLETO: " + m)
def _strip(s): return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
def anchor(word, scene=None):
    hits = [w for w in WT if _strip(w["text"].lower()).strip(".,:") == _strip(word.lower()) and (scene is None or w["scene"] == scene)]
    req(len(hits) > 0, f"ancla '{word}' escena {scene} no existe")
    return hits[0]["start"]
def esc(n):
    ws = [w for w in WT if w["scene"] == n]
    return (min(w["start"] for w in ws), max(w["start"]+w["dur"] for w in ws))
N = 6
S = {n: esc(n) for n in range(1, N+1)}
LAST = WT[-1]["start"] + WT[-1]["dur"]
DUR = round(LAST + 1.6, 1)
PLANOS = M.get("planos", [])
req(len(PLANOS) >= N, "gate: mapa_v4.planos debe tener los 6 planos con accion")
VERBOS = {"caer","bajar","subir","entrar","crecer","girar","avanzar","dibujarse","encenderse","resaltar","descender"}
for _pl in PLANOS:
    _a = _pl.get("accion") or {}
    req(bool(_a.get("verbo") and _a.get("objeto") and _a.get("magnitud")), f"gate capa1: {_pl.get('plano')} sin accion")
    req(_a["verbo"] in VERBOS, f"gate capa1: verbo '{_a['verbo']}' no medible")

# ---------- utilidades de caja (palabra clave con recuadro tipo rough) ----------
def cuadro(x, y, w, h, rid, col="#5b8fd6"):
    """Recuadro estilo sketch: doble trazo levemente irregular (visible siempre; la caja no se anima)."""
    j1 = f"M{x} {y+6} L{x+w-3} {y+2} L{x+w} {y+h-4} L{x+3} {y+h} Z"
    j2 = f"M{x+5} {y+h-3} L{x+w+2} {y+h+2} L{x+w-4} {y+4} L{x+2} {y-2} Z"
    return (f'<path id="{rid}a" d="{j1}" fill="none" stroke="{col}" stroke-width="3" opacity=".9"/>'
            f'<path id="{rid}b" d="{j2}" fill="none" stroke="{col}" stroke-width="2" opacity=".55"/>')

F_SANS = 'font-family="Inter,system-ui,sans-serif"'
F_SERIF = "font-family=\"Georgia,'Times New Roman',serif\" font-style=\"italic\""

def chip(x, y, w, label, cid, col="#ffffff", dot=None, bg="#0d1620", stroke="#2c4a66", fs=25):
    dot_svg = (f'<circle cx="{x+24}" cy="{y+26}" r="7" fill="{dot}"/>' if dot else "")
    tx = x + (44 if dot else w/2)
    anch = "start" if dot else "middle"
    return (f'<g id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="52" rx="26" fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
            f'{dot_svg}<text x="{tx}" y="{y+36}" text-anchor="{anch}" font-size="{fs}" font-weight="700" fill="{col}" {F_SANS}>{label}</text></g>')

def fondo(n):
    """Negro + resplandores azules (capa de mundo del molde producto)."""
    return (f'<defs><linearGradient id="bg{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04090e"/><stop offset="1" stop-color="#020507"/></linearGradient>'
            f'<radialGradient id="gl{n}a" cx="0.5" cy="0.38" r="0.62"><stop offset="0" stop-color="#1663a0" stop-opacity=".55"/><stop offset="1" stop-color="#1663a0" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="gl{n}b" cx="0.5" cy="0.78" r="0.55"><stop offset="0" stop-color="#0d2f52" stop-opacity=".5"/><stop offset="1" stop-color="#0d2f52" stop-opacity="0"/></radialGradient>'
            f'<filter id="bl{n}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="22"/></filter></defs>'
            f'<rect x="0" y="0" width="720" height="1280" fill="url(#bg{n})"/>'
            f'<ellipse cx="360" cy="490" rx="340" ry="270" fill="url(#gl{n}a)"/>'
            f'<ellipse cx="360" cy="990" rx="320" ry="250" fill="url(#gl{n}b)"/>')

def titular(n, lineas, clave):
    """Titular 2 lineas arriba; la palabra clave lleva su caja (clave = (escena_linea, texto))."""
    out = []
    y = 168
    for li, ln in enumerate(lineas):
        out.append(f'<text x="360" y="{y}" text-anchor="middle" font-size="44" font-weight="800" fill="#f2f6fb" {F_SANS}>{ln}</text>')
        y += 60
    return "".join(out)

def escena(n):
    if n == 1:
        inner = (
          '<g id="logoMELO">'
          f'{chip(238, 520, 244, "aarush-io / melo", "chipRepo", col="#dfe9f5", dot="#ffffff", fs=24)}'
          # logo MELO: marca menta + texto punteado (simulado con puntos)
          '<path d="M108 640 Q150 560 196 640 Q228 690 262 640 Q296 596 330 640 L330 676 Q300 660 268 676 Q232 694 196 676 Q160 660 126 676 Z" fill="#7fe8c8"/>'
          '<text x="352" y="672" font-size="64" font-weight="900" letter-spacing="6" fill="#eaf6f0" stroke="#eaf6f0" stroke-width="0.6" stroke-dasharray="0.1 7" stroke-linecap="round" font-family="monospace">MELO</text>'
          '</g>'
          '<g id="chipsLibre">'
          + chip(96, 716, 150, "FREE", "chipFree", col="#9fe8c8", dot="#2fae72", bg="#0a2016", stroke="#1e5c3e")
          + chip(262, 716, 362, "OPEN SOURCE • GPL-3.0", "chipGPL", col="#cfe4ff", dot="#5b8fd6", fs=24)
          + '</g>'
          '<g id="chipsPlat">'
          + f'<g id="chipAndroid"><rect x="212" y="800" width="132" height="104" rx="18" fill="#0d1620" stroke="#2c4a66" stroke-width="2"/><text x="278" y="856" text-anchor="middle" font-size="34" fill="#3ddc84" {F_SANS}>▽</text><text x="278" y="890" text-anchor="middle" font-size="21" font-weight="800" fill="#dfe9f5" {F_SANS}>ANDROID</text></g>'
          + f'<g id="chipKotlin"><rect x="360" y="800" width="132" height="104" rx="18" fill="#0d1620" stroke="#2c4a66" stroke-width="2"/><text x="426" y="856" text-anchor="middle" font-size="34" fill="#c084fc" {F_SANS}>K</text><text x="426" y="890" text-anchor="middle" font-size="21" font-weight="800" fill="#dfe9f5" {F_SANS}>KOTLIN</text></g>'
          + '</g>'
        )
        return fondo(1) + f'<g id="tit1">{titular(1, ["Melo is a free", "open-source music player"], "free")}{cuadro(392, 118, 112, 62, "cajaFree")}</g>' + inner
    if n == 2:
        def telefono(x, y, w, h, tid, accent):
            return (f'<g id="{tid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#101820" stroke="#33465c" stroke-width="3"/>'
                    f'<rect x="{x+10}" y="{y+16}" width="{w-20}" height="70" rx="10" fill="{accent}" opacity=".85"/>'
                    f'<rect x="{x+10}" y="{y+100}" width="{w-20}" height="12" rx="6" fill="#2c3f52"/><rect x="{x+10}" y="{y+122}" width="{w-44}" height="12" rx="6" fill="#223244"/>'
                    f'<circle cx="{x+w/2:.0f}" cy="{y+h-34}" r="17" fill="#eaf6f0"/></g>')
        inner = (
          '<g id="chipsFuentes">'
          + chip(66, 360, 176, "YT Music", "chipYT", dot="#e8483f")
          + chip(254, 360, 168, "Spotify", "chipSP", dot="#1db954")
          + chip(434, 360, 196, "Local Files", "chipLF", dot="#5b8fd6")
          + '</g>'
          '<g id="tarjetaClara"><rect x="48" y="440" width="624" height="322" rx="26" fill="#eaf6f0"/>'
          '<path d="M84 508 Q104 474 126 508 Q142 532 162 508 Q182 482 202 508 L202 524 Q184 514 164 524 Q142 536 120 524 Q102 514 84 524 Z" fill="#1e7a5c"/>'
          '<text x="214" y="522" font-size="30" font-weight="900" fill="#123528" letter-spacing="3" font-family="monospace">MELO</text>'
          f'<text x="84" y="592" font-size="44" font-weight="900" fill="#0b1e16" {F_SANS}>Your music.</text>'
          f'<text x="84" y="644" font-size="44" font-weight="900" fill="#0b1e16" {F_SANS}>Your space.</text>'
          f'<text x="84" y="692" font-size="21" fill="#33503f" {F_SANS}>YouTube Music, your Spotify library</text>'
          f'<text x="84" y="720" font-size="21" fill="#33503f" {F_SANS}>and the songs on your phone, in one</text>'
          f'<text x="84" y="748" font-size="21" fill="#33503f" {F_SANS}>free Android player.</text>'
          + telefono(486, 478, 92, 264, "telA", "#e8483f")
          + telefono(560, 462, 104, 296, "telB", "#f2c14e")
          + telefono(594, 482, 78, 240, "telC", "#5b8fd6")
          + '</g>'
        )
        # (los tres telefonos quedan dentro de la tarjeta)
        return fondo(2) + f'<g id="tit2">{titular(2, ["brings all three", "into one"], "all three")}{cuadro(348, 118, 196, 62, "cajaAll")}</g>' + inner
    if n == 3:
        inner = (
          '<g id="tarjetaLyrics"><rect x="60" y="470" width="600" height="316" rx="28" fill="#0a1210" stroke="#2fae72" stroke-width="3"/>'
          f'<g id="chipLyrics">{chip(92, 498, 216, "SYNCED LYRICS", "chipSL", col="#9fe8c8", dot="#2fae72", bg="#0a2016", stroke="#1e5c3e", fs=20)}</g>'
          '<circle id="puntoDinamico" cx="604" cy="524" r="11" fill="#2fae72"/>'
          '<text id="lin1" x="96" y="592" font-size="38" font-weight="800" fill="#5b6a7a" font-family="system-ui,sans-serif">Feel the sound tonight</text>'
          '<text id="lin2" x="96" y="648" font-size="38" font-weight="800" fill="#5b6a7a" font-family="system-ui,sans-serif">Colors move in time</text>'
          '<text id="lin3" x="96" y="704" font-size="38" font-weight="800" fill="#5b6a7a" font-family="system-ui,sans-serif">Every word alive</text>'
          '<rect x="96" y="732" width="528" height="10" rx="5" fill="#24313c"/>'
          '<rect id="barraProgreso" x="96" y="732" width="528" height="10" rx="5" fill="#35c8d8"/>'
          '</g>'
          '<g id="chipGlass"><rect x="250" y="822" width="220" height="46" rx="23" fill="#0d1620" stroke="#2c4a66" stroke-width="2"/>'
          f'<text x="360" y="853" text-anchor="middle" font-size="22" font-weight="700" fill="#cfe4ff" {F_SANS}>LIQUID GLASS UI</text></g>'
        )
        return fondo(3) + f'<g id="tit3">{titular(3, ["liquid glass", "word-synced lyrics"], "liquid glass")}{cuadro(196, 118, 252, 62, "cajaGlass")}</g>' + inner
    if n == 4:
        inner = (
          '<g id="tarjetaAds"><rect x="150" y="510" width="420" height="252" rx="30" fill="#2a0f0d" stroke="#e8483f" stroke-width="4"/>'
          '<text x="360" y="662" text-anchor="middle" font-size="72" font-weight="900" fill="#4a2a26" font-family="system-ui,sans-serif">ADS</text>'
          '<path d="M330 606 L390 666 M390 606 L330 666" stroke="#e8483f" stroke-width="16" stroke-linecap="round"/>'
          '</g>'
          + chip(232, 800, 256, "ZERO ADS FOREVER", "chipZero", col="#ffb3ab", dot="#e8483f", bg="#2a0f0d", stroke="#7a2d08", fs=21)
        )
        return fondo(4) + f'<g id="tit4">{titular(4, ["zero ads"], "zero")}{cuadro(232, 122, 116, 64, "cajaZero")}</g>' + inner
    if n == 5:
        def fono(x, tid, label):
            return (f'<g id="{tid}"><rect x="{x}" y="560" width="168" height="236" rx="26" fill="#0a141e" stroke="#2fa8d8" stroke-width="3"/>'
                    f'<rect x="{x+66}" y="636" width="36" height="58" rx="8" fill="none" stroke="#2fa8d8" stroke-width="4"/>'
                    f'<circle cx="{x+84}" cy="686" r="4" fill="#2fa8d8"/>'
                    f'<text x="{x+84}" y="742" text-anchor="middle" font-size="20" fill="#cfe4ff" {F_SANS}>{label}</text></g>')
        inner = ('<g id="telefonosNFC">' + fono(140, "fonoYou", "You") + fono(412, "fonoFriend", "Friend") + '</g>'
          + '<g id="ondasNFC" fill="none" stroke="#2fa8d8" stroke-linecap="round">'
            '<path d="M332 640 A40 40 0 0 1 332 720" stroke-width="5" opacity=".9"/>'
            '<path d="M356 624 A62 62 0 0 1 356 736" stroke-width="5" opacity=".6"/>'
            '<path d="M380 608 A84 84 0 0 1 380 752" stroke-width="5" opacity=".35"/></g>'
          + chip(212, 836, 296, "NFC LISTENING ROOM", "chipNFC", col="#9fe8c8", dot="#2fae72", bg="#0a2016", stroke="#1e5c3e", fs=20))
        return fondo(5) + f'<g id="tit5">{titular(5, ["NFC listening rooms"], "NFC")}{cuadro(120, 122, 118, 64, "cajaNFC")}</g>' + inner
    # n == 6
    inner = (
      '<g id="tarjetaComment"><rect id="marcoComment" x="60" y="500" width="600" height="220" rx="28" fill="#0a121e" stroke="#2c4a66" stroke-width="3"/>'
      f'<text x="96" y="556" font-size="24" font-weight="800" fill="#cfe4ff" letter-spacing="2" {F_SANS}>COMMENT</text>'
      '<rect x="96" y="588" width="490" height="64" rx="16" fill="#0d1a28" stroke="#24313c" stroke-width="2"/>'
      '<text id="textoMELO" x="124" y="632" font-size="36" font-weight="900" fill="#f2f6fb" letter-spacing="3" font-family="monospace">MELO</text>'
      '<rect id="cursorMELO" x="252" y="600" width="4" height="40" fill="#5b8fd6"/>'
      '<circle cx="622" cy="620" r="26" fill="#2a8fe8"/><path d="M612 620 L632 620 M624 610 L634 620 L624 630" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>'
      '</g>'
      '<path id="flechaAbajo" d="M360 770 L360 806 M344 792 L360 808 L376 792" stroke="#2a8fe8" stroke-width="6" fill="none" stroke-linecap="round"/>'
    )
    return fondo(6) + f'<g id="tit6">{titular(6, ["Comment “MELO”"], "MELO")}{cuadro(356, 122, 180, 64, "cajaMELO")}</g>' + inner

planos = ""
for n in range(1, N+1):
    planos += f'<section class="plane" id="p{n}"><div class="arte" id="arte{n}"><svg class="arteSvg" viewBox="0 0 720 1280" preserveAspectRatio="xMidYMid slice" width="720" height="1280">{escena(n)}</svg></div></section>\n'

css = """*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;background:#020507;font-family:system-ui,sans-serif}
#root{position:relative;width:720px;height:1280px;margin:0 auto;overflow:hidden;background:#020507;color:#fff}
.plane{position:absolute;inset:0;opacity:0;pointer-events:none}
.arte{position:absolute;inset:0}
.arteSvg{display:block;width:720px;height:1280px}"""

js = []
TRANS_DEFAULT = {"tipo": "fundido", "dur": 0.45}
TRANS = M.get("transiciones", {})
for n in range(1, N+1):
    a = S[n][0]; b = (S[n+1][0] if n < N else DUR)
    js.append(f'tl.set("#p{n}",{{opacity:1}},{a:.3f});')
    if b < DUR: js.append(f'tl.set("#p{n}",{{opacity:0}},{b:.3f});')
    tr = TRANS.get(f"{n-1}->{n}", TRANS_DEFAULT)
    if n > 1 and tr.get("tipo") == "fundido":
        js.append(f'tl.fromTo("#arte{n}",{{opacity:0}},{{opacity:1,duration:{tr.get("dur",0.45):.2f},ease:"power1.out"}},{a:.3f});')
        js.append(f'tl.fromTo("#arte{n-1}",{{opacity:1}},{{opacity:0,duration:{tr.get("dur",0.45):.2f},ease:"power1.in"}},{a:.3f});')

def _add(sel, frm, to, word, scene, fmt="{:.3f}"):
    try:
        _t = anchor(word, scene)
        js.append('tl.fromTo("' + sel + '",{' + frm + '},{' + to + '},' + format(_t, ".3f") + ');')
    except SystemExit:
        pass

# P1: logo entra con Melo; chips entran en sus beats; titular 2 lineas
_add("#logoMELO", "y:60,opacity:0", "y:0,opacity:1,duration:0.6,ease:power2.out", "Melo", 1)
_add("#chipFree", "opacity:0,y:14", "opacity:1,y:0,duration:0.35,ease:power1.out", "free", 1)
_add("#chipGPL", "opacity:0,y:14", "opacity:1,y:0,duration:0.35,ease:power1.out", "open-source", 1)
_add("#chipAndroid", "opacity:0,y:18", "opacity:1,y:0,duration:0.4,ease:power2.out", "Android", 1)
_add("#chipKotlin", "opacity:0,y:18", "opacity:1,y:0,duration:0.4,ease:power2.out", "Kotlin", 1)
_add("#tit1", "opacity:0,y:-20", "opacity:1,y:0,duration:0.5,ease:power2.out", "Melo", 1)
# P2: chips por fuente; tarjeta crece con 'one'
_add("#chipYT", "opacity:0,y:16", "opacity:1,y:0,duration:0.35,ease:power1.out", "YouTube", 2)
_add("#chipSP", "opacity:0,y:16", "opacity:1,y:0,duration:0.35,ease:power1.out", "Spotify", 2)
_add("#chipLF", "opacity:0,y:16", "opacity:1,y:0,duration:0.35,ease:power1.out", "local", 2)
_add("#tarjetaClara", "scale:0.9,opacity:0,svgOrigin:\"360 600\"", "scale:1,opacity:1,svgOrigin:\"360 600\",duration:0.55,ease:back.out(1.4)", "Spotify", 2)
_add("#tit2", "opacity:0,y:-20", "opacity:1,y:0,duration:0.5,ease:power2.out", "brings", 2)
# P3: tarjeta lyrics con liquid; lineas se encienden; barra avanza; borde/punto dinamicos con dynamic
_add("#tarjetaLyrics", "opacity:0,y:36", "opacity:1,y:0,duration:0.55,ease:power2.out", "liquid", 3)
_add("#tit3", "opacity:0,y:-20", "opacity:1,y:0,duration:0.5,ease:power2.out", "liquid", 3)
_add("#chipGlass", "opacity:0,y:14", "opacity:1,y:0,duration:0.4,ease:power1.out", "app", 3)
try:
    js.append('tl.set("#lin1",{fill:"#5b6a7a"},0);')
    js.append(f'tl.to("#lin1",{{fill:"#ffffff",duration:0.3,ease:"none"}},{anchor("word-synced",3):.3f});')
    js.append(f'tl.to("#lin2",{{fill:"#ffffff",duration:0.3,ease:"none"}},{anchor("lyrics",3):.3f});')
    js.append(f'tl.to("#lin1,#lin2",{{fill:"#5b6a7a",duration:0.3,ease:"none"}},{anchor("dynamic",3):.3f});')
    js.append(f'tl.to("#lin3",{{fill:"#ffffff",duration:0.3,ease:"none"}},{anchor("colors",3):.3f});')
    js.append(f'tl.fromTo("#barraProgreso",{{scaleX:0.25,svgOrigin:"96 737"}},{{scaleX:0.85,svgOrigin:"96 737",duration:{max(S[3][1]-anchor("word-synced",3),0.2):.3f},ease:"none"}},{anchor("word-synced",3):.3f});')
    js.append(f'tl.to("#puntoDinamico",{{fill:"#b388ff",duration:0.4,ease:"none"}},{anchor("dynamic",3):.3f});')
except SystemExit: pass
# P4: tarjeta ads crece con Zero; chip con forever
_add("#tarjetaAds", "scale:0.7,opacity:0,svgOrigin:\"360 636\"", "scale:1,opacity:1,svgOrigin:\"360 636\",duration:0.5,ease:back.out(1.5)", "Zero", 4)
_add("#chipZero", "opacity:0,y:14", "opacity:1,y:0,duration:0.35,ease:power1.out", "forever", 4)
_add("#tit4", "opacity:0.35,y:-20", "opacity:1,y:0,duration:0.5,ease:power2.out", "Zero", 4)
# P5: telefonos con NFC; ondas con listening; chip con rooms
_add("#fonoYou", "x:-120,opacity:0", "x:0,opacity:1,duration:0.5,ease:power2.out", "NFC", 5)
_add("#fonoFriend", "x:120,opacity:0", "x:0,opacity:1,duration:0.5,ease:power2.out", "NFC", 5)
_add("#ondasNFC", "opacity:0", "opacity:1,duration:0.4,ease:power1.out", "listening", 5)
_add("#chipNFC", "opacity:0,y:14", "opacity:1,y:0,duration:0.35,ease:power1.out", "rooms", 5)
_add("#tit5", "opacity:0.35,y:-20", "opacity:1,y:0,duration:0.5,ease:power2.out", "NFC", 5)
# P6: marco se dibuja con Comment; MELO se tipea con MELO; flecha al final
try:
    _tcom = anchor("Comment", 6)
    js.append(f'tl.fromTo("#marcoComment",{{drawSVG:"0% 0%"}},{{drawSVG:"0% 100%",duration:0.65,ease:"power1.inOut"}},{_tcom:.3f});')
    _tmelo = anchor("MELO", 6)
    js.append(f'tl.fromTo("#textoMELO",{{opacity:0}},{{opacity:1,duration:0.05,ease:"none"}},{_tmelo:.3f});')
    js.append(f'tl.to("#textoMELO",{{opacity:1,duration:0.01}},{_tmelo+0.55:.3f});')
    js.append(f'tl.fromTo("#cursorMELO",{{opacity:0}},{{opacity:1,duration:0.05}},{_tmelo:.3f});')
    js.append(f'tl.to("#cursorMELO",{{opacity:0,duration:0.05}},{_tmelo+1.0:.3f});')
except SystemExit: pass
_add("#flechaAbajo", "opacity:0,y:-10", "opacity:1,y:0,duration:0.4,ease:power1.out", "link", 6)
_add("#tit6", "opacity:0,y:-20", "opacity:1,y:0,duration:0.5,ease:power2.out", "Comment", 6)

js.append('window.__timelines["main"]=tl;')
js = [re.sub(r'ease:((?:power[12]|sine|bounce|back|elastic|circ|expo)\.(?:in|out|inOut)(?:\([^)]*\))?)', r'ease:"\1"', _j) for _j in js]
js = ['gsap.registerPlugin(DrawSVGPlugin);', 'const tl=gsap.timeline({paused:true});'] + js

html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/DrawSVGPlugin.min.js"></script>
<script src="assets/rough-notation.min.js"></script>
<style>
{css}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="720" data-height="1280" data-fps="30">
{planos}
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
        if tag in ("meta","link","br","img","audio","source","input"): self.stack.append(tag)
    def handle_endtag(self,tag):
        if tag in ("meta","link","br","img","audio","source","input"): return
        if self.stack and self.stack[-1]==tag: self.stack.pop()
        else: self.errs.append(f"</{tag}> linea {self.getpos()[0]}")
pp=P(); pp.feed(html)
req(not pp.errs and not pp.stack, f"HTML desbalanceado {pp.errs[:3]} pila={pp.stack}")
(V/"index.html").write_text(html)
SB["sync_voz"] = {"fuente": "assets/wordtimings.json (6 escenas, JorgeNeural rate -8%, WordBoundary real, silencios 0.9s)",
 "escenas_s": {str(n): [round(S[n][0],3), round(S[n][1],3)] for n in range(1, N+1)}}
M["lienzo"] = {"dur_s": DUR, "audio": {"dur_s": DUR}}
try:
    (V/"storyboard.json").write_text(json.dumps(SB, ensure_ascii=False, indent=1))
except PermissionError:
    print("nota: storyboard.json no reescrito (root-owned en sandbox)")
print("built melo | bytes", len(html.encode()), "| DUR", DUR, "| ultima palabra", round(LAST,2))
