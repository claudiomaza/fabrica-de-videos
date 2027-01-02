# -*- coding: utf-8 -*-
"""Builder YOU — Las 10 series mas adictivas (reverse IG DhoTab2hwzz).
Molde historia-2d flat: varios HTML por escena (patron v7) + gate autonomo.
Fuente de verdad: storyboard.json (mapa_v4.planos con accion declarada).
Lee assets/wordtimings.json; falla si falta la accion de un plano (gate capa 1).
"""
import json, pathlib, sys, re
V = pathlib.Path("projects/fabrica-de-videos/videos/20270102-you-adictivas-reverse-60")
SB = json.loads((V/"storyboard.json").read_text()); M = SB["mapa_v4"]
WT = json.loads((V/"assets/wordtimings.json").read_text())
def req(c, m):
    if not c: sys.exit("MAPA INCOMPLETO: " + m)
LAST = WT[-1]["start"] + WT[-1]["dur"]
DUR = round(LAST + 1.6, 1)
LZ = {"dur_s": DUR}
def _strip_acc(s):
    import unicodedata as _u
    return "".join(c for c in _u.normalize("NFD", s) if _u.category(c) != "Mn")
def anchor(word, scene=None):
    hits = [w for w in WT if _strip_acc(w["text"].lower()).strip(".,:") == _strip_acc(word.lower()) and (scene is None or w["scene"] == scene)]
    req(len(hits) > 0, f"ancla '{word}' escena {scene} no existe")
    return hits[0]["start"]
def esc(n):
    ws = [w for w in WT if w["scene"] == n]
    return (min(w["start"] for w in ws), max(w["start"]+w["dur"] for w in ws))
N = 16
S = {n: esc(n) for n in range(1, N+1)}
# GATE capa 1
PLANOS = M.get("planos", [])
req(len(PLANOS) >= N, "gate: mapa_v4.planos debe tener los 16 planos con accion")
VERBOS_MEDIBLES = {"caer","bajar","subir","entrar","crecer","girar","avanzar","dibujarse","encenderse","resaltar"}
_verbos_debiles = 0
for _pl in PLANOS:
    _ac = _pl.get("accion") or {}
    req(bool(_ac.get("verbo") and _ac.get("objeto") and _ac.get("magnitud")),
        f"gate capa1: {_pl.get('plano')} sin accion declarada")
    _v = _ac.get("verbo")
    req(_v in VERBOS_MEDIBLES,
        f"gate capa1: {_pl.get('plano')} verbo '{_v}' no medible por diff; usar {sorted(VERBOS_MEDIBLES)}")
    if _v in ("aparecer","resaltar"): _verbos_debiles += 1
req(_verbos_debiles <= 4,
    f"gate capa1: {_verbos_debiles} verbos debiles (aparecer/resaltar); maximo 4")


# ---------- capa de mundo por escena (fix A) ----------
def mundo(n, top, bot, foco_cy=640, foco_rx=340, foco_ry=520, vi_op=".34", grain_op=".055"):
    """Gradiente vertical + foco radial + viniata + grano. Todo estatico (seekable)."""
    return (f'<defs>'
      f'<linearGradient id="bg{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>'
      f'<radialGradient id="fc{n}" cx="0.5" cy="{foco_cy/1280:.3f}" r="0.62"><stop offset="0" stop-color="#ffffff" stop-opacity=".16"/><stop offset="0.55" stop-color="#ffffff" stop-opacity=".05"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>'
      f'<radialGradient id="vg{n}" cx="0.5" cy="0.46" r="0.85"><stop offset="0.62" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{vi_op}"/></radialGradient>'
      f'<filter id="gr{n}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>'
      f'<filter id="bl{n}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="10"/></filter>'
      f'</defs>'
      f'<rect x="0" y="0" width="720" height="1280" fill="url(#bg{n})"/>'
      f'<ellipse cx="360" cy="{foco_cy}" rx="{foco_rx}" ry="{foco_ry}" fill="url(#fc{n})"/>')
def sombra(n, cx, cy, rx, ry=22):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#000" opacity=".42" filter="url(#bl{n})"/>'
def cierre_mundo(n, grain_op=".055"):
    return (f'<rect x="0" y="0" width="720" height="1280" fill="url(#vg{n})" pointer-events="none"/>'
            f'<rect x="0" y="0" width="720" height="1280" filter="url(#gr{n})" opacity="{grain_op}" pointer-events="none"/>')

# ---------- componentes flat medidos del original ----------
WALL = '<rect x="0" y="0" width="720" height="1280" fill="#2e4a4d"/>' + "".join(
    f'<rect x="{x}" y="0" width="26" height="1280" fill="#274044"/>' for x in range(40, 720, 86))
SHELF = '<rect x="0" y="896" width="720" height="54" rx="10" fill="#7a4a26" stroke="#4a2b12" stroke-width="5"/>'
def tv(x, y, w, h, num, kind="q", label="TV"):
    """TV retro: antenas, pantalla, perillas, numero. kind: q=? dorado, b=brown ?, libreria, mentalista, robo, preso, luces"""
    cx = x + w//2
    body = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#6d4a32" stroke="#2b1c10" stroke-width="6"/>'
    ant = (f'<line x1="{cx-14}" y1="{y}" x2="{cx-52}" y2="{y-30}" stroke="#2b1c10" stroke-width="5"/>'
           f'<line x1="{cx+14}" y1="{y}" x2="{cx+52}" y2="{y-30}" stroke="#2b1c10" stroke-width="5"/>'
           f'<circle cx="{cx-52}" cy="{y-30}" r="7" fill="#f2c14e"/><circle cx="{cx+52}" cy="{y-30}" r="7" fill="#f2c14e"/>')
    if kind == "gold":
        body = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#e8a91c" stroke="#7a5200" stroke-width="6"/>'
        scr = f'<rect x="{x+16}" y="{y+14}" width="{w-84}" height="{h-28}" rx="10" fill="#f7c948"/><text x="{x+(w-84)//2+16}" y="{y+h//2+26}" text-anchor="middle" font-size="64" font-weight="900" fill="#fff8e6" stroke="#7a5200" stroke-width="2">?</text>'
    elif kind == "q":
        scr = f'<rect x="{x+16}" y="{y+14}" width="{w-84}" height="{h-28}" rx="10" fill="#1d2f4d"/><text x="{x+(w-84)//2+16}" y="{y+h//2+26}" text-anchor="middle" font-size="64" font-weight="900" fill="#f2c14e">?</text>'
    elif kind == "mentalista":
        _cx = x + (w-84)//2 + 16; _cy = y + h//2; _r = min(w-84, h-28) * 0.44
        scr = (f'<rect x="{x+16}" y="{y+14}" width="{w-84}" height="{h-28}" rx="10" fill="#123528"/>'
               f'<circle cx="{_cx}" cy="{_cy}" r="{_r:.0f}" fill="none" stroke="#e33b3b" stroke-width="8"/>'
               f'<circle cx="{_cx}" cy="{_cy+_r*0.1:.0f}" r="{_r*0.66:.0f}" fill="#f7c8a0" stroke="#111" stroke-width="4"/>'
               f'<path d="M{_cx-_r*0.62:.0f} {_cy-_r*0.28:.0f} Q{_cx-_r*0.6:.0f} {_cy-_r*0.7:.0f} {_cx:.0f} {_cy-_r*0.72:.0f} Q{_cx+_r*0.6:.0f} {_cy-_r*0.7:.0f} {_cx+_r*0.62:.0f} {_cy-_r*0.28:.0f} Q{_cx+_r*0.4:.0f} {_cy-_r*0.5:.0f} {_cx:.0f} {_cy-_r*0.52:.0f} Q{_cx-_r*0.4:.0f} {_cy-_r*0.5:.0f} {_cx-_r*0.62:.0f} {_cy-_r*0.28:.0f} Z" fill="#e8c33c" stroke="#111" stroke-width="3"/>'
               f'<path d="M{_cx-_r*0.42:.0f} {_cy-_r*0.1:.0f} Q{_cx-_r*0.26:.0f} {_cy-_r*0.2:.0f} {_cx-_r*0.1:.0f} {_cy-_r*0.12:.0f}" stroke="#111" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M{_cx+_r*0.1:.0f} {_cy-_r*0.12:.0f} Q{_cx+_r*0.26:.0f} {_cy-_r*0.2:.0f} {_cx+_r*0.42:.0f} {_cy-_r*0.1:.0f}" stroke="#111" stroke-width="4" fill="none" stroke-linecap="round"/>'
               f'<ellipse cx="{_cx-_r*0.26:.0f}" cy="{_cy+_r*0.1:.0f}" rx="{_r*0.13:.0f}" ry="{_r*0.16:.0f}" fill="#fff" stroke="#111" stroke-width="3"/><ellipse cx="{_cx+_r*0.26:.0f}" cy="{_cy+_r*0.1:.0f}" rx="{_r*0.13:.0f}" ry="{_r*0.16:.0f}" fill="#fff" stroke="#111" stroke-width="3"/>'
               f'<circle cx="{_cx-_r*0.26:.0f}" cy="{_cy+_r*0.11:.0f}" r="{_r*0.07:.0f}" fill="#3a6ea8"/><circle cx="{_cx+_r*0.26:.0f}" cy="{_cy+_r*0.11:.0f}" r="{_r*0.07:.0f}" fill="#3a6ea8"/>'
               f'<circle cx="{_cx-_r*0.26:.0f}" cy="{_cy+_r*0.11:.0f}" r="{_r*0.035:.0f}" fill="#111"/><circle cx="{_cx+_r*0.26:.0f}" cy="{_cy+_r*0.11:.0f}" r="{_r*0.035:.0f}" fill="#111"/>'
               f'<circle cx="{_cx-_r*0.29:.0f}" cy="{_cy+_r*0.07:.0f}" r="{_r*0.025:.0f}" fill="#fff"/><circle cx="{_cx+_r*0.23:.0f}" cy="{_cy+_r*0.07:.0f}" r="{_r*0.025:.0f}" fill="#fff"/>'
               f'<path d="M{_cx-_r*0.2:.0f} {_cy+_r*0.42:.0f} Q{_cx:.0f} {_cy+_r*0.56:.0f} {_cx+_r*0.2:.0f} {_cy+_r*0.42:.0f}" stroke="#111" stroke-width="4" fill="none" stroke-linecap="round"/>')
    elif kind == "libreria":
        books = "".join(f'<rect x="{x+22+i*14}" y="{y+24+(i%3)*8}" width="10" height="{h-52-(i%3)*8}" fill="{c}"/>' for i, c in enumerate(["#c33","#36a","#392","#e63","#63c","#c93"]))
        scr = f'<rect x="{x+16}" y="{y+14}" width="{w-84}" height="{h-28}" rx="10" fill="#3a2b18"/>{books}'
    elif kind == "robo":
        scr = (f'<rect x="{x+16}" y="{y+14}" width="{w-84}" height="{h-28}" rx="10" fill="#4d0f14"/>'
               f'<circle cx="{x+(w-84)//2+16}" cy="{y+h//2}" r="30" fill="#f2f2f2"/><path d="M{x+(w-84)//2-16} {y+h//2-10} Q{x+(w-84)//2} {y+h//2-24} {x+(w-84)//2+16} {y+h//2-10} M{x+(w-84)//2-12} {y+h//2+2} Q{x+(w-84)//2} {y+h//2-10} {x+(w-84)//2+12} {y+h//2+2}" stroke="#111" stroke-width="5" fill="none"/>')
    elif kind == "preso":
        scr = (f'<rect x="{x+16}" y="{y+14}" width="{w-84}" height="{h-28}" rx="10" fill="#22344d"/>'
               + "".join(f'<line x1="{x+20}" y1="{y+26+i*22}" x2="{x+w-76}" y2="{y+26+i*22}" stroke="#5b7a9e" stroke-width="4"/>' for i in range(4))
               + f'<circle cx="{x+(w-84)//2+16}" cy="{y+h//2+6}" r="18" fill="#f7c8a0"/>')
    else:  # luces (show nocturno)
        scr = (f'<rect x="{x+16}" y="{y+14}" width="{w-84}" height="{h-28}" rx="10" fill="#2b1230"/>'
               + "".join(f'<circle cx="{x+36+i*((w-110)//4)}" cy="{y+34}" r="6" fill="{c}"/>' for i, c in enumerate(["#e33","#3cf","#fc3","#6f6"]))
               + "".join(f'<path d="M{x+34+i*((w-110)//4)} {y+h-30} L{x+48+i*((w-110)//4)} {y+h-58} L{x+62+i*((w-110)//4)} {y+h-30} Z" fill="#111"/>' for i in range(2)))
    knobs = (f'<circle cx="{x+w-26}" cy="{y+30}" r="9" fill="#e8dcc8" stroke="#2b1c10" stroke-width="3"/>'
             f'<circle cx="{x+w-26}" cy="{y+58}" r="9" fill="#e8dcc8" stroke="#2b1c10" stroke-width="3"/>')
    tag = f'<rect x="{x+w-58}" y="{y+h-34}" width="42" height="26" rx="4" fill="#e8dcc8"/><text x="{x+w-37}" y="{y+h-14}" text-anchor="middle" font-size="19" font-weight="900" fill="#222">{num}</text>'
    return f'<g>{ant}{body}{scr}{knobs}{tag}</g>'

def person(cx, cy, hair="#3a2415", shirt="#2e8b57", skin="#f7c8a0", scale=1.0, expr="happy", hair_style="short", glasses=False, collar="plain", iris="#3a6ea8", rig=None):
    """Rostro estilo original: cabeza alta, pelo con volumen+costura, cejas, ojos con iris, nariz, mejillas, cuello y brazos con manos."""
    S = scale
    def X(v): return f"{cx+v*S:.0f}"
    def Y(v): return f"{cy+v*S:.0f}"
    sw = f"{4*S:.0f}"
    # brazos detras del torso (mangas + manos)
    arms = (f'<path d="M{X(-52)} {Y(72)} Q{X(-86)} {Y(118)} {X(-78)} {Y(164)}" stroke="{shirt}" stroke-width="{26*S:.0f}" fill="none" stroke-linecap="round"/>'
            f'<path d="M{X(52)} {Y(72)} Q{X(86)} {Y(118)} {X(78)} {Y(164)}" stroke="{shirt}" stroke-width="{26*S:.0f}" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{X(-78)}" cy="{Y(170)}" r="{13*S:.0f}" fill="{skin}" stroke="#111" stroke-width="{sw}"/>'
            f'<circle cx="{X(78)}" cy="{Y(170)}" r="{13*S:.0f}" fill="{skin}" stroke="#111" stroke-width="{sw}"/>'
            f'<path d="M{X(-84)} {Y(163)} L{X(-84)} {Y(177)} M{X(-72)} {Y(161)} L{X(-72)} {Y(177)}" stroke="#111" stroke-width="{2.5*S:.0f}" stroke-linecap="round"/>'
            f'<path d="M{X(72)} {Y(161)} L{X(72)} {Y(177)} M{X(84)} {Y(163)} L{X(84)} {Y(177)}" stroke="#111" stroke-width="{2.5*S:.0f}" stroke-linecap="round"/>')
    # pelo segun estilo
    if hair_style == "long":
        hair_svg = (f'<path d="M{X(-58)} {Y(38)} Q{X(-64)} {Y(-58)} {X(0)} {Y(-64)} Q{X(64)} {Y(-58)} {X(58)} {Y(38)} L{X(46)} {Y(6)} Q{X(30)} {Y(26)} {X(12)} {Y(18)} Q{X(0)} {Y(10)} {X(-12)} {Y(18)} Q{X(-30)} {Y(26)} {X(-46)} {Y(6)} Z" fill="{hair}" stroke="#111" stroke-width="{sw}"/>')
    elif hair_style == "sweep":
        hair_svg = (f'<path d="M{X(-54)} {Y(-6)} Q{X(-50)} {Y(-62)} {X(2)} {Y(-66)} Q{X(56)} {Y(-60)} {X(54)} {Y(-10)} Q{X(30)} {Y(-26)} {X(8)} {Y(-30)} Q{X(-24)} {Y(-34)} {X(-54)} {Y(-6)} Z" fill="{hair}" stroke="#111" stroke-width="{sw}"/>'
          f'<path d="M{X(-34)} {Y(-48)} Q{X(0)} {Y(-60)} {X(36)} {Y(-46)}" stroke="#fff" stroke-width="{3*S:.0f}" fill="none" stroke-dasharray="6 5" opacity=".7"/>')
    elif hair_style == "bun":
        hair_svg = (f'<circle cx="{X(0)}" cy="{Y(-66)}" r="{18*S:.0f}" fill="{hair}" stroke="#111" stroke-width="{sw}"/>'
          f'<path d="M{X(-54)} {Y(-8)} Q{X(-48)} {Y(-60)} {X(0)} {Y(-62)} Q{X(48)} {Y(-60)} {X(54)} {Y(-8)} Q{X(28)} {Y(-24)} {X(0)} {Y(-26)} Q{X(-28)} {Y(-24)} {X(-54)} {Y(-8)} Z" fill="{hair}" stroke="#111" stroke-width="{sw}"/>')
    else:  # short cap con volumen
        hair_svg = (f'<path d="M{X(-55)} {Y(-4)} Q{X(-56)} {Y(-58)} {X(0)} {Y(-64)} Q{X(56)} {Y(-58)} {X(55)} {Y(-4)} Q{X(38)} {Y(-22)} {X(14)} {Y(-16)} Q{X(0)} {Y(-24)} {X(-14)} {Y(-16)} Q{X(-38)} {Y(-22)} {X(-55)} {Y(-4)} Z" fill="{hair}" stroke="#111" stroke-width="{sw}"/>'
          f'<path d="M{X(-30)} {Y(-46)} Q{X(0)} {Y(-56)} {X(30)} {Y(-46)}" stroke="#fff" stroke-width="{3*S:.0f}" fill="none" stroke-dasharray="6 5" opacity=".65"/>')
    # cejas + ojos + nariz + boca segun expresion (rig: blancos / mirada / boca en grupos propios)
    bw = f"{5*S:.0f}"
    def _eyes(rx, ry, ir, pr, hi=True):
        whites = (f'<ellipse cx="{X(-24)}" cy="{Y(-8)}" rx="{rx*S:.0f}" ry="{ry*S:.0f}" fill="#fff" stroke="#111" stroke-width="{3*S:.0f}"/>'
                  f'<ellipse cx="{X(24)}" cy="{Y(-8)}" rx="{rx*S:.0f}" ry="{ry*S:.0f}" fill="#fff" stroke="#111" stroke-width="{3*S:.0f}"/>')
        gaze = (f'<circle cx="{X(-24)}" cy="{Y(-7)}" r="{ir*S:.0f}" fill="{iris}"/><circle cx="{X(24)}" cy="{Y(-7)}" r="{ir*S:.0f}" fill="{iris}"/>'
                f'<circle cx="{X(-24)}" cy="{Y(-7)}" r="{pr*S:.0f}" fill="#111"/><circle cx="{X(24)}" cy="{Y(-7)}" r="{pr*S:.0f}" fill="#111"/>')
        if hi:
            gaze += f'<circle cx="{X(-26)}" cy="{Y(-10)}" r="{2*S:.0f}" fill="#fff"/><circle cx="{X(22)}" cy="{Y(-10)}" r="{2*S:.0f}" fill="#fff"/>'
        return whites, (f'<g id="{rig}-gaze">{gaze}</g>' if rig else gaze)
    if expr == "happy":
        brows = f'<path d="M{X(-36)} {Y(-24)} Q{X(-24)} {Y(-32)} {X(-10)} {Y(-26)}" stroke="#111" stroke-width="{bw}" fill="none" stroke-linecap="round"/><path d="M{X(10)} {Y(-26)} Q{X(24)} {Y(-32)} {X(36)} {Y(-24)}" stroke="#111" stroke-width="{bw}" fill="none" stroke-linecap="round"/>'
        _w, _g = _eyes(11, 13, 6, 3); eyes = _w + _g
        mouth = f'<path d="M{X(-18)} {Y(22)} Q{X(0)} {Y(34)} {X(18)} {Y(22)}" stroke="#111" stroke-width="{bw}" fill="none" stroke-linecap="round"/>'
    elif expr == "sad":
        brows = f'<path d="M{X(-36)} {Y(-20)} Q{X(-24)} {Y(-30)} {X(-10)} {Y(-24)}" stroke="#111" stroke-width="{bw}" fill="none" stroke-linecap="round"/><path d="M{X(10)} {Y(-24)} Q{X(24)} {Y(-30)} {X(36)} {Y(-20)}" stroke="#111" stroke-width="{bw}" fill="none" stroke-linecap="round"/>'
        _w, _g = _eyes(11, 13, 6, 3, hi=False); eyes = _w + _g
        mouth = f'<path d="M{X(-16)} {Y(32)} Q{X(0)} {Y(20)} {X(16)} {Y(32)}" stroke="#111" stroke-width="{bw}" fill="none" stroke-linecap="round"/>'
    elif expr == "surprise":
        brows = f'<path d="M{X(-36)} {Y(-28)} Q{X(-24)} {Y(-36)} {X(-10)} {Y(-30)}" stroke="#111" stroke-width="{bw}" fill="none" stroke-linecap="round"/><path d="M{X(10)} {Y(-30)} Q{X(24)} {Y(-36)} {X(36)} {Y(-28)}" stroke="#111" stroke-width="{bw}" fill="none" stroke-linecap="round"/>'
        _w, _g = _eyes(13, 15, 4, 4, hi=False); eyes = _w + _g
        mouth = f'<ellipse cx="{X(0)}" cy="{Y(26)}" rx="{10*S:.0f}" ry="{13*S:.0f}" fill="#7a2b2b" stroke="#111" stroke-width="{3*S:.0f}"/><ellipse cx="{X(0)}" cy="{Y(31)}" rx="{6*S:.0f}" ry="{5*S:.0f}" fill="#e87a8a"/>'
    else:
        brows = eyes = mouth = ""
    if rig:
        eyes = f'<g id="{rig}-eyes">{eyes}</g>'
        if mouth: mouth = f'<g id="{rig}-mouth">{mouth}</g>'
    face = (brows + eyes
      + f'<path d="M{X(2)} {Y(2)} Q{X(8)} {Y(12)} {X(1)} {Y(16)}" stroke="#111" stroke-width="{3*S:.0f}" fill="none" stroke-linecap="round"/>'
      + mouth
      + f'<ellipse cx="{X(-38)}" cy="{Y(14)}" rx="{11*S:.0f}" ry="{7*S:.0f}" fill="#f2a08a" opacity=".55"/><ellipse cx="{X(38)}" cy="{Y(14)}" rx="{11*S:.0f}" ry="{7*S:.0f}" fill="#f2a08a" opacity=".55"/>')
    if glasses:
        face += (f'<circle cx="{X(-24)}" cy="{Y(-8)}" r="{19*S:.0f}" fill="none" stroke="#111" stroke-width="{4*S:.0f}"/>'
          f'<circle cx="{X(24)}" cy="{Y(-8)}" r="{19*S:.0f}" fill="none" stroke="#111" stroke-width="{4*S:.0f}"/>'
          f'<path d="M{X(-5)} {Y(-10)} Q{X(0)} {Y(-14)} {X(5)} {Y(-10)}" stroke="#111" stroke-width="{4*S:.0f}" fill="none"/>'
          f'<line x1="{X(-43)}" y1="{Y(-10)}" x2="{X(-55)}" y2="{Y(-12)}" stroke="#111" stroke-width="{4*S:.0f}"/><line x1="{X(43)}" y1="{Y(-10)}" x2="{X(55)}" y2="{Y(-12)}" stroke="#111" stroke-width="{4*S:.0f}"/>')
    # cuello + torso + cuello de ropa
    collar_svg = ""
    if collar == "hoodie":
        collar_svg = (f'<path d="M{X(-20)} {Y(58)} L{X(-14)} {Y(96)} M{X(20)} {Y(58)} L{X(14)} {Y(96)}" stroke="#f2ead8" stroke-width="{5*S:.0f}" stroke-linecap="round"/>'
          f'<path d="M{X(-34)} {Y(104)} L{X(34)} {Y(104)} L{X(26)} {Y(142)} L{X(-26)} {Y(142)} Z" fill="none" stroke="#111" stroke-width="{3*S:.0f}" opacity=".5"/>')
    elif collar == "shirt":
        collar_svg = f'<path d="M{X(-22)} {Y(54)} L{X(0)} {Y(82)} L{X(22)} {Y(54)} L{X(14)} {Y(52)} L{X(0)} {Y(68)} L{X(-14)} {Y(52)} Z" fill="#f2ead8" stroke="#111" stroke-width="{3*S:.0f}"/>'
    elif collar == "vest":
        collar_svg = f'<circle cx="{X(0)}" cy="{Y(104)}" r="{4*S:.0f}" fill="#111"/><circle cx="{X(0)}" cy="{Y(124)}" r="{4*S:.0f}" fill="#111"/><circle cx="{X(0)}" cy="{Y(144)}" r="{4*S:.0f}" fill="#111"/>'
    face = face + f'<path d="M{X(-42)} {Y(40)} Q{X(0)} {Y(56)} {X(42)} {Y(40)}" stroke="#c98a6a" stroke-width="{3*S:.0f}" fill="none" opacity=".55"/>'
    head = (f'<circle cx="{X(-54)}" cy="{Y(4)}" r="{12*S:.0f}" fill="{skin}" stroke="#111" stroke-width="{sw}"/>'
      f'<circle cx="{X(54)}" cy="{Y(4)}" r="{12*S:.0f}" fill="{skin}" stroke="#111" stroke-width="{sw}"/>'
      f'<path d="M{X(-20)} {Y(44)} L{X(20)} {Y(44)} L{X(22)} {Y(66)} L{X(-22)} {Y(66)} Z" fill="{skin}" stroke="#111" stroke-width="{sw}"/>'
      f'<ellipse cx="{X(0)}" cy="{Y(0)}" rx="{54*S:.0f}" ry="{60*S:.0f}" fill="{skin}" stroke="#111" stroke-width="{5*S:.0f}"/>'
      f'{hair_svg}{face}')
    torso = (f'<path d="M{X(-56)} {Y(60)} Q{X(-66)} {Y(84)} {X(-64)} {Y(116)} Q{X(-62)} {Y(150)} {X(-52)} {Y(172)} L{X(52)} {Y(172)} Q{X(62)} {Y(150)} {X(64)} {Y(116)} Q{X(66)} {Y(84)} {X(56)} {Y(60)} Q{X(0)} {Y(90)} {X(-56)} {Y(60)} Z" fill="{shirt}" stroke="#111" stroke-width="{5*S:.0f}"/>{collar_svg}')
    if rig:
        return f'<g><g id="{rig}-body">{arms}{torso}</g><g id="{rig}-head">{head}</g></g>'
    return f'<g>{arms}{torso}{head}</g>'

def sofa(x, y, w=460, h=300):
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="#e0a83c" stroke="#111" stroke-width="6"/>'
      f'<rect x="{x+18}" y="{y+24}" width="{w-36}" height="{h-140}" rx="24" fill="#c98f2e"/>'
      f'<rect x="{x-14}" y="{y+70}" width="64" height="{h-70}" rx="26" fill="#e0a83c" stroke="#111" stroke-width="6"/>'
      f'<rect x="{x+w-50}" y="{y+70}" width="64" height="{h-70}" rx="26" fill="#e0a83c" stroke="#111" stroke-width="6"/>'
      f'<line x1="{x+18}" y1="{y+h-120}" x2="{x+w-18}" y2="{y+h-120}" stroke="#9e6d14" stroke-width="6"/></g>')

def pyramid(suf=""):
    parts = [WALL, SHELF]
    parts.append(tv(268, 300, 184, 128, 1, "gold"))
    parts.append(tv(150, 452, 184, 128, 2, "q")); parts.append(tv(386, 452, 184, 128, 3, "q"))
    parts.append(tv(46, 604, 184, 128, 6, "luces")); parts.append(tv(268, 604, 184, 128, 5, "q")); parts.append(tv(490, 604, 184, 128, 4, "q"))
    parts.append(tv(18, 756, 160, 128, 10, "mentalista")); parts.append(tv(192, 756, 160, 128, 9, "libreria"))
    parts.append(tv(366, 756, 160, 128, 8, "robo")); parts.append(tv(540, 756, 160, 128, 7, "preso"))
    # espalda en sillon (abajo)
    parts.append(sofa(130, 1010, 460, 250))
    parts.append(person(360, 1088, hair="#2b1a10", shirt="#2e8b57", expr="happy", scale=0.9, collar="hoodie", glasses=True, iris="#5b3a2b", rig=("p1watch"+suf if suf else "p1watch")))
    return "".join(parts)

def escena(n):
    if n == 1:
        return mundo(1, "#38565a", "#1c2c2c", foco_cy=620) + '<g id="piramideP1">' + pyramid() + '</g><g id="piramide"></g>' + cierre_mundo(1)
    if n == 2:
        return (mundo(2, "#3a5c60", "#1c2c2c", foco_cy=700) + WALL
          + '<circle cx="168" cy="402" r="78" fill="#e8dcc8" stroke="#111" stroke-width="6"/><line x1="168" y1="402" x2="168" y2="342" stroke="#111" stroke-width="6"/><line x1="168" y1="402" x2="204" y2="372" stroke="#111" stroke-width="6"/><rect x="104" y="494" width="128" height="36" rx="10" fill="#274a7a"/><text x="168" y="520" text-anchor="middle" font-size="24" font-weight="900" fill="#fff">3:53 AM</text>'
          + '<rect x="470" y="308" width="180" height="168" rx="8" fill="#16263f" stroke="#8a6a3a" stroke-width="8"/><path d="M610 352 A34 34 0 1 0 610 420 A26 26 0 1 1 610 352" fill="#f2e8b0"/>'
          + '<g id="sillonNocheFig">' + sombra(2, 360, 1188, 250) + sofa(130, 880, 460, 300) + person(360, 968, hair="#2b1a10", shirt="#2e8b57", expr="surprise", scale=1.15, collar="hoodie", glasses=True, iris="#5b3a2b", rig="p2watch")
          + '</g>' + cierre_mundo(2))
    if n == 3:
        return mundo(3, "#38565a", "#1c2c2c", foco_cy=620) + pyramid("-b") + '<rect x="86" y="150" width="548" height="64" rx="20" fill="#b83a2a" stroke="#5e1608" stroke-width="5"/><text x="360" y="194" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">EMPEZAMOS DEL DIEZ AL SEIS</text><g id="titDiezSeis"></g>' + cierre_mundo(3)
    if n == 4:
        s = mundo(4, "#3a5c60", "#1c2c2c", foco_cy=700) + WALL + sombra(4, 360, 870, 230) + '<g id="tv10Big">' + tv(150, 560, 420, 280, 10, "mentalista") + '</g>'
        s += '<rect x="110" y="900" width="500" height="70" rx="22" fill="#b83a2a" stroke="#5e1608" stroke-width="5"/><text x="360" y="946" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">EL MENTALISTA</text>'
        s += cierre_mundo(4)
        return s
    if n == 5:
        return (mundo(5, "#1d4d38", "#0b2418", foco_cy=760)
          + '<polygon points="300,0 420,0 560,1280 160,1280" fill="#1d5a40" opacity=".65"/>'
          + '<rect x="36" y="230" width="170" height="52" rx="16" fill="#b83a2a"/><circle cx="62" cy="256" r="8" fill="#fff"/><text x="132" y="265" text-anchor="middle" font-size="26" font-weight="900" fill="#fff">EN VIVO</text>'
          + '<g id="bolaCristal">' + person(360, 758, hair="#e8c33c", shirt="#5b6470", expr="happy", scale=1.5, hair_style="sweep", collar="shirt", rig="p5patrick")
          + '<circle cx="360" cy="1010" r="92" fill="#7fd4e8" stroke="#274a5e" stroke-width="6"/><text x="360" y="1032" text-anchor="middle" font-size="44" font-weight="900" fill="#dff8ff">?</text></g>' + cierre_mundo(5))
    if n == 6:
        return (mundo(6, "#3a5c60", "#1c2c2c", foco_cy=600) + WALL
          + '<rect x="90" y="300" width="540" height="470" rx="12" fill="#241a33" stroke="#c9a23c" stroke-width="14"/>'
          + person(300, 558, hair="#5b3a52", shirt="#7a2b4d", expr="happy", scale=1.05, hair_style="long", rig="p6wife")
          + person(470, 578, hair="#e8c33c", shirt="#5b6470", expr="sad", scale=1.3, hair_style="sweep", collar="shirt", rig="p6patrick")
          + '<g id="fotoFamilia"><rect x="60" y="812" width="600" height="220" fill="#4a3421"/></g>' + cierre_mundo(6))
    if n == 7:
        s = mundo(7, "#3a5c60", "#1c2c2c", foco_cy=560) + WALL + '<g id="tablero"><rect x="56" y="250" width="608" height="440" rx="16" fill="#8a6a42" stroke="#4a2b12" stroke-width="8"/>'
        s += '<rect x="84" y="300" width="110" height="140" rx="6" fill="#f2ead8"/><text x="139" y="390" text-anchor="middle" font-size="64" font-weight="900" fill="#c9a23c">?</text>'
        s += '<rect x="526" y="300" width="110" height="140" rx="6" fill="#f2ead8"/><text x="581" y="390" text-anchor="middle" font-size="64" font-weight="900" fill="#c9a23c">?</text>'
        s += '<rect x="84" y="500" width="110" height="130" rx="6" fill="#f2ead8"/><text x="139" y="584" text-anchor="middle" font-size="56" font-weight="900" fill="#c9a23c">?</text>'
        s += '<rect x="526" y="500" width="110" height="130" rx="6" fill="#f2ead8"/><text x="581" y="584" text-anchor="middle" font-size="56" font-weight="900" fill="#c9a23c">?</text>'
        s += '<rect x="288" y="380" width="144" height="150" rx="10" fill="#f2ead8"/><circle cx="360" cy="450" r="42" fill="none" stroke="#b83a2a" stroke-width="8"/><path id="selloSonrisa" d="M332 444 Q360 472 388 444" stroke="#b83a2a" stroke-width="8" fill="none"/>'
        s += '<rect x="200" y="590" width="320" height="58" rx="18" fill="#b83a2a"/><text x="360" y="630" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">+5 TEMPORADAS</text>'
        s += '</g>' + person(360, 978, hair="#e8c33c", shirt="#5b6470", expr="happy", scale=1.25, hair_style="sweep", collar="vest", rig="p7patrick") + cierre_mundo(7)
        return s
    if n == 8:
        s = mundo(8, "#3d2c1e", "#170f08", foco_cy=640)
        cols = ["#7a3b2e","#2e5a7a","#3f7a3a","#c98a2e","#6d3a7a","#a83a3a","#2a6d6d","#d8b13c"]
        for row, yy in enumerate((180, 430, 680, 930)):
            s += f'<rect x="0" y="{yy+150}" width="720" height="22" fill="#5b3a22"/>'
            x = 16
            k = row
            while x < 690:
                w = 34 + (k*7 % 26); h = 132 + (k*11 % 30)
                s += f'<rect x="{x}" y="{yy+150-h}" width="{w}" height="{h}" rx="4" fill="{cols[k%8]}" stroke="#1c120a" stroke-width="3"/>'
                x += w + 10; k += 1
        s += '<g id="joeLibreria">' + person(360, 958, hair="#2b1a10", shirt="#2e6d6d", expr="happy", scale=1.35, collar="hoodie", rig="p8joe") + '</g>'
        s += '<rect x="250" y="1090" width="220" height="120" rx="8" fill="#b83a2a" stroke="#111" stroke-width="5"/><line x1="360" y1="1090" x2="360" y2="1210" stroke="#111" stroke-width="5"/>'
        return s + cierre_mundo(8)
    if n == 9:
        s = (mundo(9, "#35566b", "#152936", foco_cy=640)
          + '<polygon points="300,0 420,0 560,1280 160,1280" fill="#8fb8c9" opacity=".35"/>')
        s += ('<g id="placaJoe"><rect x="66" y="360" width="588" height="170" rx="20" fill="#f2ead8" stroke="#111" stroke-width="6"/>'
          '<text x="360" y="440" text-anchor="middle" font-size="58" font-weight="900" fill="#222">JOE NO ES</text>'
          '<text x="360" y="506" text-anchor="middle" font-size="58" font-weight="900" fill="#b83a2a">ROMÁNTICO</text></g>')
        s += person(360, 778, hair="#2b1a10", shirt="#c96a2e", expr="sad", scale=1.45, collar="hoodie", rig="p9joe")
        for x in (120, 250, 380, 510, 620):
            s += f'<path d="M{x} 1080 Q{x-18} 1052 {x} 1036 Q{x+18} 1052 {x} 1080 Z" fill="#b83a2a" stroke="#5e1608" stroke-width="4"/>'
        for i, c in enumerate(["#2e8b57","#7a2b4d","#2e5aa8","#c98a2e","#2e8b57"]):
            s += person(80 + i*140, 1178, hair="#2b1a10", shirt=c, expr="surprise", scale=0.62, hair_style="bun" if i%2==0 else "long")
        return s + cierre_mundo(9)
    if n == 10:
        s = mundo(10, "#5a2c40", "#24101a", foco_cy=560)
        s += '<rect x="90" y="300" width="540" height="380" rx="18" fill="#b83a2a" stroke="#5e1608" stroke-width="6"/>'
        s += '<rect x="230" y="252" width="260" height="54" rx="16" fill="#e8a91c"/><text x="360" y="290" text-anchor="middle" font-size="28" font-weight="900" fill="#111">★ STREAMING ★</text>'
        s += person(360, 518, hair="#2b1a10", shirt="#2e6d6d", expr="happy", scale=1.25, collar="hoodie", glasses=True, iris="#5b3a2b", rig="p10watch")
        s += '<g id="netflixSign"><rect x="220" y="640" width="280" height="62" rx="18" fill="#8f1d12"/><text x="360" y="684" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">NETFLIX</text></g>'
        for r in range(3):
            for c in range(5):
                s += person(86 + c*137, 828 + r*148, hair="#3a2415", shirt=["#2e8b57","#c96a2e","#2e5aa8","#c98a2e","#7a2b4d"][(r+c) % 5], expr="happy", scale=0.58, hair_style="bun" if (r+c)%3==0 else "short")
        return s + cierre_mundo(10)
    if n == 11:
        s = mundo(11, "#661a20", "#26090c", foco_cy=620)
        s += '<circle cx="360" cy="560" r="320" fill="#2b2b33" stroke="#c98a2e" stroke-width="26"/>'
        s += '<circle cx="360" cy="560" r="96" fill="none" stroke="#e8b13c" stroke-width="16"/><path d="M360 464 L360 656 M276 512 L444 608 M444 512 L276 608" stroke="#e8b13c" stroke-width="14"/>'
        bills = "".join(f'<rect x="{60+(i*97)%560}" y="{220+(i*61)%620}" width="92" height="40" rx="4" fill="#5aa85a" stroke="#1d4d1d" stroke-width="3" transform="rotate({(i*37)%70-35} {60+(i*97)%560} {220+(i*61)%620})"/><text x="{96+(i*97)%560}" y="{248+(i*61)%620}" font-size="22" font-weight="900" fill="#dff8df">€</text>' for i in range(14))
        s += ('<g id="enmascarado"><circle cx="360" cy="800" r="150" fill="#c0392b" stroke="#111" stroke-width="6"/>'
          '<ellipse cx="360" cy="812" rx="96" ry="104" fill="#f2ead8" stroke="#111" stroke-width="5"/>'
          '<circle cx="322" cy="788" r="10" fill="#111"/><circle cx="398" cy="788" r="10" fill="#111"/>'
          '<path id="mascaraBoca" d="M322 812 Q360 796 398 812" stroke="#111" stroke-width="7" fill="none"/><path id="mascaraBocaO" d="M330 872 Q360 904 390 872" stroke="#111" stroke-width="7" fill="none"/>'
          '<path d="M288 900 L432 900 L452 1150 L268 1150 Z" fill="#c0392b" stroke="#111" stroke-width="6"/></g>')
        s += '<g id="billetesCaen">' + bills + '</g>' + cierre_mundo(11)
        return s
    if n == 12:
        s = (mundo(12, "#1f3552", "#0a141f", foco_cy=640)
          +           '<g id="globoTerraqueo"><circle cx="360" cy="640" r="300" fill="#1d4d6d" stroke="#5fb8d8" stroke-width="6"/>'
          '<path d="M150 520 Q220 430 300 520 Q330 640 260 760 Q180 700 150 600 Z" fill="#3f9e5f"/>'
          '<path d="M360 480 Q450 420 520 500 Q550 620 460 720 Q380 640 360 560 Z" fill="#3f9e5f"/>'
          '<path d="M490 700 Q560 680 580 740 Q540 800 480 760 Z" fill="#3f9e5f"/>'
          '<path id="rutaGlobo" d="M180 560 L420 520 L500 640" stroke="#f2c14e" stroke-width="5" fill="none"/>'
          '<circle cx="180" cy="560" r="12" fill="#e33b3b"/><circle cx="420" cy="520" r="12" fill="#e33b3b"/><circle cx="500" cy="640" r="12" fill="#e33b3b"/>'
          '</g><rect x="110" y="1020" width="500" height="70" rx="20" fill="#b83a2a"/><text x="360" y="1066" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">FENÓMENO MUNDIAL</text>' + cierre_mundo(12))
        return s
    if n == 13:
        s = mundo(13, "#3a4658", "#141a24", foco_cy=700)
        for r in range(14):
            y = 60 + r*84
            off = 60 if r % 2 else 0
            for c in range(6):
                s += f'<rect x="{off+c*124}" y="{y}" width="112" height="68" rx="10" fill="#3d4a5e" stroke="#1c232e" stroke-width="4"/>'
        s += ('<g id="presoFig">' + person(470, 918, hair="#2b1a10", shirt="#3a6ea8", expr="happy", scale=1.5, collar="hoodie", iris="#3a6ea8", rig="p13preso")
          + '<rect x="500" y="1040" width="90" height="36" rx="6" fill="#e8dcc8"/><text x="545" y="1066" text-anchor="middle" font-size="22" font-weight="900" fill="#222">94941</text></g>')
        return s + cierre_mundo(13)
    if n == 14:
        s = mundo(14, "#17507e", "#081e33", foco_cy=700)
        s += "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="1280" stroke="#2a6db0" stroke-width="2"/>' for x in range(0, 720, 60))
        s += "".join(f'<line x1="0" y1="{y}" x2="720" y2="{y}" stroke="#2a6db0" stroke-width="2"/>' for y in range(0, 1280, 60))
        s += '<rect id="marcoFox" x="70" y="220" width="580" height="300" fill="none" stroke="#7fd4e8" stroke-width="4"/><text x="90" y="258" font-size="22" fill="#7fd4e8">FOX RIVER — SECTOR A</text><text x="470" y="258" font-size="22" fill="#7fd4e8">BLOQUE C-14</text>'
        torso = (person(360, 758, hair="#2b1a10", shirt="#d8b48f", expr="surprise", scale=1.55, collar="plain", iris="#5b3a2b", rig="p14preso")
          + '<g id="planosTorso" fill="none" stroke="#4a2b12" stroke-width="5"><rect id="pt1" x="288" y="868" width="144" height="118"/><line id="pt2" x1="288" y1="927" x2="432" y2="927"/><line id="pt3" x1="360" y1="868" x2="360" y2="986"/><path id="pt4" d="M300 978 L330 940 L360 978 M360 940 L390 978 L420 940"/></g>')
        return s + torso + cierre_mundo(14)
    if n == 15:
        s = mundo(15, "#3a5c60", "#1c2c2c", foco_cy=560) + WALL
        s += '<g id="sobresRech">'
        for i, (x, y, r) in enumerate([(110, 330, -18), (120, 560, 10), (460, 340, 8), (480, 520, -6), (540, 640, 14)]):
            s += (f'<g transform="translate({x} {y}) rotate({r})"><rect x="0" y="0" width="190" height="120" rx="8" fill="#f2ead8" stroke="#8a7a5e" stroke-width="4"/>'
                  f'<path d="M0 0 L95 62 L190 0" fill="none" stroke="#8a7a5e" stroke-width="4"/>'
                  f'<rect x="28" y="52" width="134" height="38" rx="12" fill="#b83a2a"/><text x="95" y="80" text-anchor="middle" font-size="22" font-weight="900" fill="#fff">RECHAZADA</text></g>')
        s += '</g>'
        return s + cierre_mundo(15)
    if n == 16:
        s = (mundo(16, "#3a5c60", "#1c2c2c", foco_cy=720) + WALL
          + '<circle cx="160" cy="300" r="78" fill="#e8dcc8" stroke="#111" stroke-width="6"/><line x1="160" y1="300" x2="160" y2="234" stroke="#111" stroke-width="6"/><line x1="160" y1="300" x2="206" y2="332" stroke="#e33b3b" stroke-width="6"/>'
          + '<rect x="96" y="392" width="128" height="36" rx="10" fill="#c96a2e"/><text x="160" y="418" text-anchor="middle" font-size="24" font-weight="900" fill="#fff">6:00 AM</text>'
          + '<rect x="470" y="206" width="180" height="168" rx="8" fill="#7a4a2e" stroke="#4a2b12" stroke-width="8"/><circle cx="560" cy="290" r="40" fill="#f2c14e"/>'
          + sombra(16, 360, 1160, 270) + '<g id="sillonFinal">' + sofa(110, 820, 500, 320)
          + person(270, 938, hair="#2b1a10", shirt="#2e8b57", expr="surprise", scale=1.15, collar="hoodie", glasses=True, iris="#5b3a2b", rig="p16a")
          + person(470, 938, hair="#5b3a52", shirt="#c0392b", expr="happy", scale=1.15, hair_style="bun", collar="hoodie", rig="p16b")
          + '<rect x="318" y="1060" width="100" height="110" rx="8" fill="#f2ead8" stroke="#b83a2a" stroke-width="6"/><path d="M330 1060 L330 1170 M352 1060 L352 1170 M374 1060 L374 1170 M396 1060 L396 1170" stroke="#b83a2a" stroke-width="7"/>'
          + '<rect x="180" y="640" width="360" height="78" rx="20" fill="#f2ead8" stroke="#111" stroke-width="5"/><text x="360" y="692" text-anchor="middle" font-size="32" font-weight="900" fill="#222">¡Solo un capítulo más!</text>'
          + '</g>' + cierre_mundo(16))
        return s
    return WALL

def frase_full(scene):
    ws = [w for w in WT if w["scene"] == scene]
    out = []
    for i, w in enumerate(ws):
        txt = w["text"]
        m = re.match(r"^([A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+)([.,:]*)$", txt)
        if m:
            word, punct = m.group(1), m.group(2)
            out.append(f'<span id="f{scene}w{i}">{word}</span>' + (f'<span class="fp">{punct}</span>' if punct else ""))
        else:
            out.append(f'<span id="f{scene}w{i}">{txt}</span>')
    return " ".join(out)

planos = ""
for n in range(1, N+1):
    planos += f'<section class="plane" id="p{n}"><div class="arte" id="arte{n}"><svg class="arteSvg" viewBox="0 0 720 1280" preserveAspectRatio="xMidYMid slice" width="720" height="1280">{escena(n)}</svg></div><div class="frase" id="frase{n}">{frase_full(n)}</div></section>\n'

css = """*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;background:#1d2f33;font-family:system-ui,sans-serif}
#root{position:relative;width:720px;height:1280px;margin:0 auto;overflow:hidden;background:#2e4a4d;color:#fff}
.plane{position:absolute;inset:0;opacity:0;pointer-events:none}
.arte{position:absolute;inset:0}
.arteSvg{display:block;width:720px;height:1280px}
.frase{position:absolute;left:56px;right:56px;top:96px;text-align:center;font-size:44px;line-height:1.2;font-weight:900;color:#cfe0e8;text-shadow:0 3px 12px rgba(0,0,0,.7);z-index:5}
.frase span{color:#cfe0e8}
.frase .fp{color:#8aa3ae}"""

js = []
TRANS_DEFAULT = {"tipo": "fundido", "dur": 0.45}
TRANS = M.get("transiciones", {})
for n in range(1, N+1):
    a = S[n][0]; b = (S[n+1][0] if n < N else DUR)
    js.append(f'tl.set("#p{n}",{{opacity:1}},{a:.3f});')
    if b < DUR: js.append(f'tl.set("#p{n}",{{opacity:0}},{b:.3f});')
    tr = TRANS.get(f"{n-1}->{n}", TRANS_DEFAULT)
    if n > 1 and tr.get("tipo") == "fundido":
        js.append(f'tl.fromTo("#arte{n}",{{opacity:0}},{{opacity:1,duration:{tr.get("dur",0.45):.2f},ease:power1.out}},{max(a,0):.3f});')
        js.append(f'tl.fromTo("#arte{n-1}",{{opacity:1}},{{opacity:0,duration:{tr.get("dur",0.45):.2f},ease:power1.in}},{max(a,0):.3f});')
for n in range(1, N+1):
    ws = [w for w in WT if w["scene"] == n]
    for i, w in enumerate(ws):
        js.append(f'tl.set("#f{n}w{i}",{{color:"#ffffff",fontWeight:900,backgroundColor:"#b83a2a"}},{w["start"]:.3f});')
        if i > 0: js.append(f'tl.set("#f{n}w{i-1}",{{color:"#cfe0e8",fontWeight:800,backgroundColor:"transparent"}},{w["start"]:.3f});')
# rig de personajes (OpenMontage, seekable): parpadeo, mirada, respiracion, boca por palabra
RIGS = {"1":"p1watch","2":"p2watch","5":"p5patrick","6":"p6patrick","7":"p7patrick","8":"p8joe","9":"p9joe","10":"p10watch","13":"p13preso","14":"p14preso","16":"p16a"}
RIG_CENTRO = {"p1watch":(360,1088),"p2watch":(360,968),"p5patrick":(360,758),"p6patrick":(470,578),"p7patrick":(360,978),"p8joe":(360,958),"p9joe":(360,778),"p10watch":(360,518),"p13preso":(470,918),"p14preso":(360,758),"p16a":(270,938)}
for _esc, _rig in RIGS.items():
    _n = int(_esc); _cx, _cy = RIG_CENTRO[_rig]
    _ws = [w for w in WT if w["scene"] == _n]
    if not _ws: continue
    _t0 = _ws[0]["start"]; _t1 = _ws[-1]["start"] + _ws[-1]["dur"]
    # respiracion: vaiven suave del cuerpo (funcion de t, seekable)
    js.append(f'tl.fromTo("#{ _rig}-body",{{y:0}},{{y:-4,duration:1.1,ease:"sine.inOut",yoyo:true,repeat:{max(0,int((_t1-_t0)/2.2))}}},{_t0:.3f});')
    # mirada: drift suave y esparso (calmo, no erratico)
    _mi = 0; _gt = _t0 + 1.6
    while _gt < _t1 - 0.5:
        _gx = 3 if (_mi % 2 == 0) else -3; _mi += 1
        js.append(f'tl.to("#{ _rig}-gaze",{{x:{_gx},duration:0.45,ease:"sine.inOut"}},{_gt:.3f});')
        _gt += 2.8
    # parpadeo: cada ~3s, escalaY de ojos con origen en el ojo
    _bt = _t0 + 1.4
    while _bt < _t1 - 0.3:
        js.append(f'tl.fromTo("#{ _rig}-eyes",{{scaleY:1,svgOrigin:"{_cx} {_cy-8}"}},{{scaleY:0.12,svgOrigin:"{_cx} {_cy-8}",duration:0.07,ease:power1.in}},{_bt:.3f});')
        js.append(f'tl.to("#{ _rig}-eyes",{{scaleY:1,svgOrigin:"{_cx} {_cy-8}",duration:0.09,ease:power1.out}},{_bt+0.09:.3f});')
        _bt += 3.1
    # boca por palabra calma: recorrido menor (0.72->1), sin saltos bruscos
    for _w in _ws:
        _d = max(_w["dur"], 0.12)
        js.append(f'tl.fromTo("#{ _rig}-mouth",{{scaleY:0.72,svgOrigin:"{_cx} {_cy+26}"}},{{scaleY:1,svgOrigin:"{_cx} {_cy+26}",duration:{_d*0.45:.3f},ease:"sine.out"}},{_w["start"]:.3f});')
        js.append(f'tl.to("#{ _rig}-mouth",{{scaleY:0.72,svgOrigin:"{_cx} {_cy+26}",duration:{_d*0.55:.3f},ease:"sine.in"}},{_w["start"]+_d*0.45:.3f});')
# acciones especiales por plano (gate capa 2: movimiento medible)
try:
    t_men = anchor("mentalista", 4)
    js.append(f'tl.fromTo("#tv10Big",{{scale:0.82,svgOrigin:"360 700"}},{{scale:1.08,svgOrigin:"360 700",duration:0.7,ease:"back.out(1.5)"}},{t_men:.3f});')
except SystemExit: pass
try:
    t_bola = anchor("vidente", 5)
    js.append(f'tl.fromTo("#bolaCristal",{{y:-30}},{{y:26,duration:{max(S[5][1]-t_bola,0.1):.3f},ease:"none"}},{t_bola:.3f});')
except SystemExit: pass
try:
    t_joe = anchor("sabe", 9)
    js.append(f'tl.fromTo("#placaJoe",{{scale:0.6,opacity:0,svgOrigin:"360 445"}},{{scale:1,opacity:1,svgOrigin:"360 445",duration:0.55,ease:"back.out(1.6)"}},{t_joe:.3f});')
    js.append(f'tl.fromTo("#placaJoe",{{strokeDashoffset:0}},{{strokeDashoffset:0,duration:0.01}},{t_joe:.3f});')
except SystemExit: pass
try:
    t_sob = anchor("rechazo", 15)
    js.append(f'tl.fromTo("#sobresRech",{{y:0,opacity:1}},{{y:-14,opacity:1,duration:0.28,ease:power1.out}},{t_sob:.3f});')
    js.append(f'tl.to("#sobresRech",{{y:0,duration:0.38,ease:bounce.out}},{t_sob+0.28:.3f});')
except SystemExit: pass
# acciones medibles fix B (verbos del mapa declarados en storyboard.json)
def _add(sel, frm, to, word, scene, fmt="{:.3f}"):
    try:
        _t = anchor(word, scene)
        js.append('tl.fromTo("' + sel + '",{' + frm + '},{' + to + '},' + format(_t, ".3f") + ');')
    except SystemExit:
        pass
_add("#piramideP1", "y:-140,opacity:0", "y:0,opacity:1,duration:0.9,ease:power2.out", "diez", 1)
_add("#sillonNocheFig", "x:-260", "x:0,duration:0.55,ease:power2.out", "al", 2)
_add("#titDiezSeis", "y:-90,opacity:0", "y:0,opacity:1,duration:0.6,ease:power2.out", "diez", 3)
_add("#fotoFamilia", "y:120,opacity:0", "y:0,opacity:1,duration:0.7,ease:power2.out", "perdio", 6)
_add("#tablero", "y:-160", "y:0,duration:0.8,ease:power2.out", "persecucion", 7)
_add("#joeLibreria", "x:-260", "x:0,duration:0.55,ease:power2.out", "numero", 8)
_add("#netflixSign", "y:-160,opacity:0", "y:0,opacity:1,duration:0.6,ease:power2.out", "netflix", 10)
_add("#billetesCaen", "y:-180,opacity:0", "y:0,opacity:1,duration:0.55,ease:power1.out", "dinero", 11)
_add("#globoTerraqueo", "rotation:0,svgOrigin:\"360 640\"", "rotation:7,svgOrigin:\"360 640\",duration:0.55,ease:sine.inOut", "volvio", 12)
try:
    _t = anchor("volvio", 12)
    js.append(f'tl.to("#globoTerraqueo",{{rotation:0,svgOrigin:"360 640",duration:0.55,ease:"sine.inOut"}},{_t+0.7:.3f});')
except SystemExit: pass
_add("#presoFig", "x:-180", "x:0,duration:0.55,ease:power2.out", "numero", 13)
_add("#sillonFinal", "x:300", "x:0,duration:0.55,ease:power2.out", "un", 16)
# --- preview plugins GSAP (v5 morph/draw): MorphSVG mascara + DrawSVG planos del torso
try:
    _t_morph = anchor("propio", 11)
    js.append(f'tl.to("#mascaraBoca",{{morphSVG:"#mascaraBocaO",duration:0.45,ease:"power2.inOut"}},{_t_morph:.3f});')
    _t_morph2 = anchor("dinero", 11)
    js.append(f'tl.to("#mascaraBoca",{{morphSVG:"M322 812 Q360 796 398 812",duration:0.4,ease:"power2.inOut"}},{_t_morph2:.3f});')
except SystemExit: pass
try:
    _td0 = anchor("planos", 14)
    _strokes = [("#pt1", 0.0, 0.55), ("#pt2", 0.45, 0.3), ("#pt3", 0.75, 0.3), ("#pt4", 1.05, 0.5)]
    for _sel, _off, _d in _strokes:
        js.append(f'tl.fromTo("{_sel}",{{drawSVG:"0% 0%"}},{{drawSVG:"0% 100%",duration:{_d:.2f},ease:"power1.inOut"}},{_td0+_off:.3f});')
except SystemExit: pass
# --- plugins GSAP pleno (v6): MorphSVG bocas por expresion + DrawSVG ruta/sello/marco
MORPH_BOCAS = [
    # (selector boca, path destino O en coords absolutas del lienzo, palabra ancla, escena)
    ("#p2watch-mouthPath", "M342 992 Q360 1006 378 992", "amanecer", 2),
    ("#p5patrick-mouthPath", "M342 786 Q351 802 360 790 Q369 802 378 786", "vivo", 5),
    ("#p9joe-mouthPath", "M344 806 Q360 792 376 806", "romantico", 9),
    ("#p10watch-mouthPath", "M346 540 Q360 556 374 540", "netflix", 10),
    ("#p14preso-mouthPath", "M344 786 Q360 772 376 786", "tatuo", 14),
    ("#p16a-mouthPath", "M252 962 Q270 978 288 962", "capitulo", 16),
]
for _sel, _dst, _pal, _esc in MORPH_BOCAS:
    try:
        _tm = anchor(_pal, _esc)
        js.append('tl.to("' + _sel + '",{morphSVG:"' + _dst + '",duration:0.4,ease:"power2.inOut"},' + format(_tm, ".3f") + ');')
    except SystemExit:
        pass
DRAW_EXTRA = [
    ("#rutaGlobo", "volvio", 12, 0.0, 0.6),
    ("#selloSonrisa", "temporadas", 7, 0.0, 0.45),
    ("#marcoFox", "tatuo", 14, -0.9, 0.9),
]
for _sel, _pal, _esc, _off, _d in DRAW_EXTRA:
    try:
        _td = anchor(_pal, _esc) + _off
        js.append('tl.fromTo("' + _sel + '",{drawSVG:"0% 0%"},{drawSVG:"0% 100%",duration:' + format(_d, ".2f") + ',ease:"power1.inOut"},' + format(_td, ".3f") + ');')
    except SystemExit:
        pass
js.append('window.__timelines["main"]=tl;')
# normalizar eases: GSAP exige string ("power1.out"); pelado => ReferenceError en runtime
js = [re.sub(r'ease:((?:power[12]|sine|bounce|back|elastic|circ|expo)\.(?:in|out|inOut))(?=[,}])', r'ease:"\1"', _j) for _j in js]
js = ['gsap.registerPlugin(MorphSVGPlugin, DrawSVGPlugin);', 'const tl=gsap.timeline({paused:true});'] + js

html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/MorphSVGPlugin.min.js"></script>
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
        if tag in ("meta","link","br","img","audio","source","input"): return
        if self.stack and self.stack[-1]==tag: self.stack.pop()
        else: self.errs.append(f"</{tag}> linea {self.getpos()[0]}")
pp=P(); pp.feed(html)
req(not pp.errs and not pp.stack, f"HTML desbalanceado {pp.errs[:3]} pila={pp.stack}")
(V/"index.html").write_text(html)
SB["sync_voz"] = {"fuente": "assets/wordtimings.json v2 (16 escenas, JorgeNeural rate -8%, WordBoundary real del TTS puntuado, silencios 0.9s)",
 "escenas_s": {str(n): [round(S[n][0],3), round(S[n][1],3)] for n in range(1, N+1)}}
M["lienzo"] = {"dur_s": DUR, "audio": {"dur_s": DUR}}
(V/"storyboard.json").write_text(json.dumps(SB, ensure_ascii=False, indent=1))
print("built you | bytes", len(html.encode()), "| DUR", DUR, "| ultima palabra", round(LAST,2))
