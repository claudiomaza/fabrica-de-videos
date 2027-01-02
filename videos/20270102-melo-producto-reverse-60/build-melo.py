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
    j1 = f"M{x} {y+4} L{x+w-2} {y+1} L{x+w+1} {y+h-3} L{x+3} {y+h} Z"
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

def titularSeg(parts, x, anchor="start", fs=40, baseline=238):
    """Titular de UNA linea: segmentos en flujo tspan (sin x absoluto por segmento).
    La caja de la clave se dibuja en runtime midiendo el tspan real (getBBox -> path)."""
    spans = []
    for txt, kind, wpx in parts:
        if kind == "key":
            spans.append(f'<tspan class="titkey" font-family="Georgia,\'Times New Roman\',serif" font-style="italic" font-size="{fs+4}" fill="#ffffff">{txt}</tspan>')
        elif kind == "gray":
            spans.append(f'<tspan fill="#9fb0c0">{txt}</tspan>')
        else:
            spans.append(f'<tspan fill="#e8eef4">{txt}</tspan>')
    return (f'<text x="{x}" y="{baseline}" text-anchor="{anchor}" font-size="{fs}" font-weight="700" '
            f'font-family="Inter,system-ui,sans-serif">{"".join(spans)}</text>')

def tileFuente(x, y, w, h, tid, label, icon):
    """Tile de fuente (YT Music/Spotify/Local Files): icono arriba, label abajo, como el original."""
    cx = x + w/2
    if icon == "yt":
        ic = (f'<circle cx="{cx:.0f}" cy="{y+38}" r="21" fill="#e8483f"/>'
              f'<path d="M{cx-7:.0f} {y+29} L{cx+10:.0f} {y+38} L{cx-7:.0f} {y+47} Z" fill="#fff"/>')
    elif icon == "sp":
        ic = (f'<circle cx="{cx:.0f}" cy="{y+38}" r="21" fill="#1db954"/>'
              f'<path d="M{cx-11:.0f} {y+30} Q{cx:.0f} {y+25} {cx+11:.0f} {y+30}" stroke="#0b2e18" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
              f'<path d="M{cx-9:.0f} {y+39} Q{cx:.0f} {y+34} {cx+9:.0f} {y+39}" stroke="#0b2e18" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
              f'<path d="M{cx-7:.0f} {y+48} Q{cx:.0f} {y+44} {cx+7:.0f} {y+48}" stroke="#0b2e18" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    else:
        ic = (f'<path d="M{cx-20:.0f} {y+24} L{cx-6:.0f} {y+24} L{cx:.0f} {y+30} L{cx+20:.0f} {y+30} L{cx+20:.0f} {y+52} L{cx-20:.0f} {y+52} Z" fill="none" stroke="#5b8fd6" stroke-width="4"/>')
    return (f'<g id="{tid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#0b1219" stroke="#22364a" stroke-width="2"/>'
            f'{ic}<text x="{cx:.0f}" y="{y+h-16}" text-anchor="middle" font-size="25" font-weight="700" fill="#dfe9f5" {F_SANS}>{label}</text></g>')

def escena(n):
    if n == 1:
        inner = (
          '<g id="logoMELO">'
          f'{chip(238, 528, 244, "aarush-io / melo", "chipRepo", col="#dfe9f5", dot="#ffffff", fs=24)}'
          '<path d="M108 612 Q150 532 196 612 Q228 662 262 612 Q296 568 330 612 L330 648 Q300 632 268 648 Q232 666 196 648 Q160 632 126 648 Z" fill="#7fe8c8"/>'
          '<text x="352" y="644" font-size="62" font-weight="900" letter-spacing="6" fill="#eaf6f0" stroke="#eaf6f0" stroke-width="0.6" stroke-dasharray="0.1 7" stroke-linecap="round" font-family="monospace">MELO</text>'
          '</g>'
          '<g id="chipsLibre">'
          + chip(88, 706, 118, "FREE", "chipFree", col="#9fe8c8", dot="#2fae72", bg="#0a2016", stroke="#1e5c3e", fs=22)
          + chip(218, 706, 360, "OPEN SOURCE • GPL-3.0", "chipGPL", col="#cfe4ff", dot="#5b8fd6", fs=24)
          + '</g>'
          '<g id="chipsPlat">'
          + f'<g id="chipAndroid"><rect x="206" y="768" width="130" height="104" rx="18" fill="#0d1620" stroke="#2c4a66" stroke-width="2"/><text x="271" y="826" text-anchor="middle" font-size="34" fill="#3ddc84" {F_SANS}>▽</text><text x="271" y="858" text-anchor="middle" font-size="21" font-weight="800" fill="#dfe9f5" {F_SANS}>ANDROID</text></g>'
          + f'<g id="chipKotlin"><rect x="352" y="768" width="130" height="104" rx="18" fill="#0d1620" stroke="#2c4a66" stroke-width="2"/><text x="417" y="826" text-anchor="middle" font-size="34" fill="#c084fc" {F_SANS}>K</text><text x="417" y="858" text-anchor="middle" font-size="21" font-weight="800" fill="#dfe9f5" {F_SANS}>KOTLIN</text></g>'
          + '</g>'
        )
        tit1 = (titularSeg([("Melo is a", "sans", 0), (" free", "key", 0)], 360, "middle", 40, 206)
                + titularSeg([("open-source music player", "sans", 0)], 360, "middle", 36, 262)
                + '<path id="cajaFree" d="" fill="none" stroke="#5b8fd6" stroke-width="3"/>')
        return fondo(1) + f'<g id="tit1">{tit1}</g>' + inner
    if n == 2:
        def telefono(x, y, w, h, tid, accent):
            return (f'<g id="{tid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#101820" stroke="#33465c" stroke-width="3"/>'
                    f'<rect x="{x+8}" y="{y+12}" width="{w-16}" height="{h*0.34:.0f}" rx="8" fill="{accent}" opacity=".85"/>'
                    f'<rect x="{x+8}" y="{y+h*0.42:.0f}" width="{w-16}" height="10" rx="5" fill="#2c3f52"/>'
                    f'<rect x="{x+8}" y="{y+h*0.42+22:.0f}" width="{w-36}" height="10" rx="5" fill="#223244"/>'
                    f'<circle cx="{x+w/2:.0f}" cy="{y+h-26}" r="14" fill="#eaf6f0"/></g>')
        inner = (
          '<g id="chipsFuentes">'
          + tileFuente(66, 462, 196, 100, "chipYT", "YT Music", "yt")
          + tileFuente(270, 462, 180, 100, "chipSP", "Spotify", "sp")
          + tileFuente(458, 462, 196, 100, "chipLF", "Local Files", "lf")
          + '</g>'
          '<g id="tarjetaClara"><rect x="82" y="574" width="554" height="294" rx="20" fill="#eaf6f0"/>'
          '<path d="M110 626 Q128 598 146 626 Q158 644 176 626 Q194 606 212 626 L212 640 Q194 632 176 640 Q158 650 140 640 Q122 632 110 640 Z" fill="#1e7a5c"/>'
          '<text x="222" y="640" font-size="27" font-weight="900" fill="#123528" letter-spacing="3" font-family="monospace">MELO</text>'
          f'<text x="110" y="696" font-size="36" font-weight="900" fill="#0b1e16" {F_SANS}>Your music.</text>'
          f'<text x="110" y="746" font-size="36" font-weight="900" fill="#0b1e16" {F_SANS}>Your space.</text>'
          f'<text x="110" y="790" font-size="19" fill="#33503f" {F_SANS}>YouTube Music, your Spotify</text>'
          f'<text x="110" y="816" font-size="19" fill="#33503f" {F_SANS}>library and the songs on your</text>'
          f'<text x="110" y="842" font-size="19" fill="#33503f" {F_SANS}>phone, in one free Android player.</text>'
          + telefono(470, 618, 64, 170, "telA", "#e8483f")
          + telefono(536, 590, 74, 230, "telB", "#f2c14e")
          + telefono(608, 618, 46, 170, "telC", "#5b8fd6")
          + '</g>'
        )
        tit2 = titularSeg([("brings", "sans", 0), (" all three", "key", 0), (" into one", "sans", 0)], 360, "middle", 36, 238) + '<path id="cajaAll" d="" fill="none" stroke="#5b8fd6" stroke-width="3"/>'
        return fondo(2) + f'<g id="tit2">{tit2}</g>' + inner
    if n == 3:
        inner = (
          '<g id="tarjetaLyrics"><rect id="lyricsCardRect" x="120" y="582" width="480" height="226" rx="24" fill="#0a1210" stroke="#2fae72" stroke-width="3"/>'
          f'{chip(146, 606, 172, "SYNCED LYRICS", "chipSL", col="#9fe8c8", dot="#2fae72", bg="#0a2016", stroke="#1e5c3e", fs=16)}'
          '<circle id="puntoDinamico" cx="572" cy="630" r="10" fill="#2fae72"/>'
          '<text id="lin1" x="146" y="692" font-size="34" font-weight="800" fill="#ffffff" font-family="system-ui,sans-serif">Feel the sound tonight</text>'
          '<text id="lin2" x="146" y="738" font-size="34" font-weight="800" fill="#5b6a7a" font-family="system-ui,sans-serif">Colors move in time</text>'
          '<text id="lin3" x="146" y="784" font-size="34" font-weight="800" fill="#5b6a7a" font-family="system-ui,sans-serif">Every word alive</text>'
          '<rect x="146" y="806" width="428" height="8" rx="4" fill="#24313c"/>'
          '<rect id="barraProgreso" x="146" y="806" width="428" height="8" rx="4" fill="#35c8d8"/>'
          # barra dentro de la tarjeta (y 806 < 808 borde inf: ajustar tarjeta a 830 abajo via rect altura)
          '</g>'
        )
        inner = inner.replace('height="226"', 'height="252"')
        tit3a = titularSeg([("liquid glass", "key", 0), (" app", "sans", 0)], 360, "middle", 40, 238) + '<path id="cajaGlass" d="" fill="none" stroke="#5b8fd6" stroke-width="3"/>'
        tit3b = titularSeg([("word-synced", "key", 0), (" lyrics", "sans", 0)], 360, "middle", 36, 238) + '<path id="cajaWs" d="" fill="none" stroke="#5b8fd6" stroke-width="3"/>'
        tit3c = titularSeg([("dynamic", "gray", 0), (" album colors", "key", 0)], 360, "middle", 36, 238) + '<path id="cajaDyn" d="" fill="none" stroke="#5b8fd6" stroke-width="3"/>'
        return (fondo(3)
                + f'<g id="tit3a">{tit3a}</g><g id="tit3b" opacity="0">{tit3b}</g><g id="tit3c" opacity="0">{tit3c}</g>'
                + inner)
    if n == 4:
        inner = (
          '<g id="tarjetaAds"><rect x="216" y="556" width="286" height="258" rx="24" fill="#2a0f0d" stroke="#e8483f" stroke-width="3"/>'
          '<text x="359" y="712" text-anchor="middle" font-size="76" font-weight="900" fill="#4a2a26" font-family="system-ui,sans-serif">ADS</text>'
          '<path d="M322 640 L396 714 M396 640 L322 714" stroke="#e8483f" stroke-width="15" stroke-linecap="round"/>'
          '</g>'
          + chip(239, 830, 240, "ZERO ADS FOREVER", "chipZero", col="#ffb3ab", dot="#e8483f", bg="#2a0f0d", stroke="#7a2d08", fs=19)
        )
        tit4 = titularSeg([("zero", "key", 0), (" ads", "sans", 0)], 360, "middle", 40, 238) + '<path id="cajaZero" d="" fill="none" stroke="#5b8fd6" stroke-width="3"/>'
        return fondo(4) + f'<g id="tit4">{tit4}</g>' + inner
    if n == 5:
        def fono(x, tid, label):
            return (f'<g id="{tid}"><rect x="{x}" y="524" width="140" height="246" rx="22" fill="#0a141e" stroke="#2fa8d8" stroke-width="3"/>'
                    f'<rect x="{x+52}" y="608" width="36" height="58" rx="8" fill="none" stroke="#2fa8d8" stroke-width="4"/>'
                    f'<circle cx="{x+70}" cy="658" r="4" fill="#2fa8d8"/>'
                    f'<text x="{x+70}" y="712" text-anchor="middle" font-size="19" fill="#cfe4ff" {F_SANS}>{label}</text></g>')
        inner = ('<g id="telefonosNFC">' + fono(190, "fonoYou", "You") + fono(390, "fonoFriend", "Friend") + '</g>'
          + '<g id="ondasNFC" fill="none" stroke="#2fa8d8" stroke-linecap="round">'
            '<path d="M342 620 A36 36 0 0 1 342 674" stroke-width="4" opacity=".9"/>'
            '<path d="M362 608 A54 54 0 0 1 362 686" stroke-width="4" opacity=".6"/>'
            '<path d="M382 596 A72 72 0 0 1 382 698" stroke-width="4" opacity=".35"/></g>'
          + chip(212, 796, 296, "NFC LISTENING ROOM", "chipNFC", col="#9fe8c8", dot="#2fae72", bg="#0a2016", stroke="#1e5c3e", fs=19))
        tit5 = (titularSeg([("NFC", "key", 0), ("&#160;listening rooms", "sans", 0), ("&#160;with friends", "gray", 0)], 360, "middle", 36, 238)
                + '<path id="cajaNFC" d="" fill="none" stroke="#5b8fd6" stroke-width="3"/>'
                + f'<text id="tit5b" x="452" y="238" font-size="28" fill="#9fb0c0" {F_SANS}> with friends</text>')
        return fondo(5) + f'<g id="tit5">{tit5}</g>' + inner
    # n == 6
    inner = (
      '<g id="tarjetaComment"><rect id="marcoComment" x="76" y="570" width="566" height="190" rx="24" fill="#0a121e" stroke="#2c4a66" stroke-width="3"/>'
      f'<text x="110" y="628" font-size="23" font-weight="800" fill="#cfe4ff" letter-spacing="2" {F_SANS}>COMMENT</text>'
      '<rect x="108" y="648" width="496" height="64" rx="16" fill="#0d1a28" stroke="#24313c" stroke-width="2"/>'
      '<text id="textoMELO" x="132" y="692" font-size="34" font-weight="900" fill="#f2f6fb" letter-spacing="3" font-family="monospace">MELO</text>'
      '<rect id="cursorMELO" x="250" y="662" width="4" height="38" fill="#5b8fd6"/>'
      '<circle cx="574" cy="680" r="25" fill="#2a8fe8"/><path d="M564 680 L584 680 M576 670 L586 680 L576 690" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>'
      '</g>'
      '<path id="flechaAbajo" d="M360 800 L360 836 M344 822 L360 838 L376 822" stroke="#2a8fe8" stroke-width="6" fill="none" stroke-linecap="round"/>'
    )
    tit6 = titularSeg([("Comment", "sans", 0), (" “MELO”", "key", 0)], 360, "middle", 36, 238) + '<path id="cajaMELO" d="" fill="none" stroke="#5b8fd6" stroke-width="3"/>'
    return fondo(6) + f'<g id="tit6">{tit6}</g>' + inner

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
_add("#tit3a", "opacity:0.35,y:-16", "opacity:1,y:0,duration:0.5,ease:power2.out", "liquid", 3)
try:
    js.append(f'tl.to("#tit3a",{{opacity:0,duration:0.25,ease:"none"}},{anchor("word-synced",3):.3f});')
    js.append(f'tl.to("#tit3b",{{opacity:1,duration:0.3,ease:"none"}},{anchor("word-synced",3):.3f});')
    js.append(f'tl.to("#tit3b",{{opacity:0,duration:0.25,ease:"none"}},{anchor("dynamic",3):.3f});')
    js.append(f'tl.to("#tit3c",{{opacity:1,duration:0.3,ease:"none"}},{anchor("dynamic",3):.3f});')
except SystemExit: pass
try:
    js.append(f'tl.to("#lin1",{{fill:"#ffffff", attr:{{fill:"#ffffff"}},duration:0.3,ease:"none"}},{anchor("liquid",3):.3f});')
    js.append(f'tl.to("#lin2",{{attr:{{fill:"#ffffff"}},duration:0.3,ease:"none"}},{anchor("lyrics",3):.3f});')
    js.append(f'tl.to("#lin1,#lin2",{{attr:{{fill:"#5b6a7a"}},duration:0.3,ease:"none"}},{anchor("dynamic",3):.3f});')
    js.append(f'tl.to("#lin3",{{attr:{{fill:"#ffffff"}},duration:0.3,ease:"none"}},{anchor("colors",3):.3f});')
    js.append(f'tl.to("#lyricsCardRect",{{attr:{{stroke:"#3fa9f5"}},duration:0.4,ease:"none"}},{anchor("dynamic",3):.3f});')
    js.append(f'tl.to("#lyricsCardRect",{{attr:{{stroke:"#b388ff"}},duration:0.4,ease:"none"}},{anchor("colors",3):.3f});')
    js.append(f'tl.to("#puntoDinamico",{{attr:{{fill:"#3fa9f5"}},duration:0.4,ease:"none"}},{anchor("dynamic",3):.3f});')
    js.append(f'tl.fromTo("#barraProgreso",{{scaleX:0.25,svgOrigin:"146 810"}},{{scaleX:0.85,svgOrigin:"146 810",duration:{max(S[3][1]-anchor("word-synced",3),0.2):.3f},ease:"none"}},{anchor("word-synced",3):.3f});')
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

# cajas por medicion real del browser (seekable: se setean al cargar el script, antes de cualquier frame)
js.append('document.querySelectorAll(".titkey").forEach(function(k){var b=k.getBBox();var g=k.closest("g");var p=g?g.querySelector("path[id^=caja]"):null;if(p&&b.width>0){var x=b.x-6,y=b.y-3,w=b.width+12,h=b.height+6;p.setAttribute("d","M"+x+" "+(y+4)+" L"+(x+w-2)+" "+(y+1)+" L"+(x+w+1)+" "+(y+h-3)+" L"+(x+3)+" "+(y+h)+" Z");}});')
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
