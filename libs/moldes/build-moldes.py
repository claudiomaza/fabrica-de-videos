#!/usr/bin/env python3
"""Genera libs/moldes/moldes.svg y moldes.json desde una unica fuente de verdad.
Componentes SVG parametrizados estilo 'reel vertical' (contorno negro grueso, flat).
No renderiza: solo emite libreria + catalogo en el repo."""
import json, pathlib

OUT = pathlib.Path("projects/fabrica-de-videos/libs/moldes")
OUT.mkdir(parents=True, exist_ok=True)

# Paleta canonica del estilo (medida de los 4 reels)
C = {
  "ink": "#111111", "skin": "#f7c8a0", "skin2": "#e8a878", "hair": "#2b1a10",
  "red": "#c0392b", "navy": "#1d3557", "teal": "#2e4a4d", "gold": "#e8a91c",
  "mustard": "#e0a83c", "green": "#2e8b57", "blue": "#2a6fb5", "white": "#ffffff",
  "gray": "#8d99a8", "wood": "#7a4a26",
}
SW = 6  # trazo grueso canonico

def person(cx, cy, s=1.0, skin=None, hair=None, shirt=None, hoodie=False,
           glasses=False, expr="neutro", crown=False, name="p"):
    """Cuerpo de persona: cabeza + torso + brazos, con ids de rig para GSAP."""
    skin = skin or C["skin"]; hair = hair or C["hair"]; shirt = shirt or C["green"]
    r = 46*s; hy = cy - 68*s  # centro de cabeza
    parts = []
    parts.append(f'<g id="{name}-body">')
    # torso (redondeado)
    parts.append(f'<path d="M{cx-52*s:.0f} {cy+52*s:.0f} Q{cx-58*s:.0f} {cy:.0f} {cx-40*s:.0f} {cy-16*s:.0f} '
                 f'L{cx+40*s:.0f} {cy-16*s:.0f} Q{cx+58*s:.0f} {cy:.0f} {cx+52*s:.0f} {cy+52*s:.0f} Z" '
                 f'fill="{shirt}" stroke="{C["ink"]}" stroke-width="{SW}"/>')
    # brazos
    parts.append(f'<path d="M{cx-44*s:.0f} {cy-8*s:.0f} L{cx-78*s:.0f} {cy+38*s:.0f}" stroke="{shirt}" stroke-width="{14*s:.0f}" stroke-linecap="round"/>')
    parts.append(f'<path d="M{cx+44*s:.0f} {cy-8*s:.0f} L{cx+78*s:.0f} {cy+38*s:.0f}" stroke="{shirt}" stroke-width="{14*s:.0f}" stroke-linecap="round"/>')
    if hoodie:
        parts.append(f'<path d="M{cx-34*s:.0f} {cy-14*s:.0f} Q{cx} {cy-34*s:.0f} {cx+34*s:.0f} {cy-14*s:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="{SW}" stroke-linecap="round"/>')
    if crown:
        y0 = hy - r - 24*s; x0 = cx - 36*s; w = 72*s; h = 34*s
        parts.append(f'<path d="M{x0:.0f} {y0+h:.0f} L{x0:.0f} {y0:.0f} L{x0+w*0.33:.0f} {y0+h*0.45:.0f} L{x0+w*0.5:.0f} {y0-14*s:.0f} '
                     f'L{x0+w*0.67:.0f} {y0+h*0.45:.0f} L{x0+w:.0f} {y0:.0f} L{x0+w:.0f} {y0+h:.0f} Z" fill="{C["gold"]}" stroke="{C["ink"]}" stroke-width="{SW}" stroke-linejoin="round"/>')
    parts.append('</g>')
    # cabeza
    parts.append(f'<g id="{name}-head">')
    parts.append(f'<ellipse cx="{cx}" cy="{hy:.0f}" rx="{r:.0f}" ry="{r*1.14:.0f}" fill="{skin}" stroke="{C["ink"]}" stroke-width="{SW}"/>')
    # pelo: arco grueso arriba
    parts.append(f'<path d="M{cx-r:.0f} {hy-r*0.45:.0f} Q{cx} {hy-r*1.5:.0f} {cx+r:.0f} {hy-r*0.45:.0f} Q{cx} {hy-r*0.95:.0f} {cx-r:.0f} {hy-r*0.45:.0f} Z" fill="{hair}"/>')
    # ojos (bajo gaze para deriva)
    parts.append(f'<g id="{name}-gaze">'
                 f'<ellipse cx="{cx-17*s:.0f}" cy="{hy-4*s:.0f}" rx="{8*s:.0f}" ry="{10*s:.0f}" fill="#fff" stroke="{C["ink"]}" stroke-width="3"/>'
                 f'<ellipse cx="{cx-17*s:.0f}" cy="{hy-3*s:.0f}" rx="{3.5*s:.0f}" ry="{5*s:.0f}" fill="{C["ink"]}"/>'
                 f'<ellipse cx="{cx+17*s:.0f}" cy="{hy-4*s:.0f}" rx="{8*s:.0f}" ry="{10*s:.0f}" fill="#fff" stroke="{C["ink"]}" stroke-width="3"/>'
                 f'<ellipse cx="{cx+17*s:.0f}" cy="{hy-3*s:.0f}" rx="{3.5*s:.0f}" ry="{5*s:.0f}" fill="{C["ink"]}"/></g>')
    # boca por expresion (destinos morph en coordenadas absolutas)
    mouths = {
      "neutro":   (f"M{cx-18*s:.0f} {hy+26*s:.0f} Q{cx} {hy+32*s:.0f} {cx+18*s:.0f} {hy+26*s:.0f}"),
      "sonrisa":  (f"M{cx-20*s:.0f} {hy+22*s:.0f} Q{cx} {hy+42*s:.0f} {cx+20*s:.0f} {hy+22*s:.0f}"),
      "sorpresa": (f"M{cx-12*s:.0f} {hy+22*s:.0f} Q{cx-3*s:.0f} {hy+42*s:.0f} {cx+12*s:.0f} {hy+22*s:.0f} Q{cx+3*s:.0f} {hy+42*s:.0f} {cx-12*s:.0f} {hy+22*s:.0f}"),
    }
    mp = mouths.get(expr, mouths["neutro"])
    parts.append(f'<g id="{name}-mouth"><path id="{name}-mouthPath" d="{mp}" fill="none" stroke="{C["ink"]}" stroke-width="{SW}" stroke-linecap="round"/></g>')
    if glasses:
        parts.append(f'<g stroke="{C["ink"]}" stroke-width="4" fill="none"><circle cx="{cx-17*s:.0f}" cy="{hy-4*s:.0f}" r="{15*s:.0f}"/><circle cx="{cx+17*s:.0f}" cy="{hy-4*s:.0f}" r="{15*s:.0f}"/><line x1="{cx-2*s:.0f}" y1="{hy-4*s:.0f}" x2="{cx+2*s:.0f}" y2="{hy-4*s:.0f}"/></g>')
    parts.append('</g>')
    return "".join(parts), {"mouth": mp, "cx": cx, "hy": hy, "r": r}

def stickman(cx, cy, s=1.0, shirt="#ffffff", pants="#111111", name="stick"):
    """Palito hueso-simple tipo reel 2: cabeza redonda, tronco, brazos, piernas."""
    p = []
    p.append(f'<g id="{name}">')
    p.append(f'<circle cx="{cx}" cy="{cy-70*s:.0f}" r="{26*s:.0f}" fill="#fff" stroke="{C["ink"]}" stroke-width="{SW}"/>')
    p.append(f'<circle cx="{cx-9*s:.0f}" cy="{cy-74*s:.0f}" r="{3*s:.0f}" fill="{C["ink"]}"/><circle cx="{cx+9*s:.0f}" cy="{cy-74*s:.0f}" r="{3*s:.0f}" fill="{C["ink"]}"/>')
    p.append(f'<path d="M{cx-7*s:.0f} {cy-58*s:.0f} Q{cx} {cy-52*s:.0f} {cx+7*s:.0f} {cy-58*s:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="3" stroke-linecap="round"/>')
    # tronco camiseta
    p.append(f'<path d="M{cx-16*s:.0f} {cy-44*s:.0f} L{cx+16*s:.0f} {cy-44*s:.0f} L{cx+14*s:.0f} {cy+16*s:.0f} L{cx-14*s:.0f} {cy+16*s:.0f} Z" fill="{shirt}" stroke="{C["ink"]}" stroke-width="{SW/1.5:.0f}"/>')
    # brazos/piernas hueso: (x1,y1,x2,y2) relativos
    for (rx1,ry1,rx2,ry2) in [(-16,-38,-40,-6),(16,-38,40,-6),(-10,16,-26,58),(10,16,26,58)]:
        p.append(f'<line x1="{cx+rx1*s:.0f}" y1="{cy+ry1*s:.0f}" x2="{cx+rx2*s:.0f}" y2="{cy+ry2*s:.0f}" stroke="{C["ink"]}" stroke-width="{9*s:.0f}" stroke-linecap="round"/>')
    # manos/pies redondos
    for (hx,hy2) in [(cx-40*s,cy-6*s),(cx+40*s,cy-6*s)]:
        p.append(f'<circle cx="{hx:.0f}" cy="{hy2:.0f}" r="{7*s:.0f}" fill="#fff" stroke="{C["ink"]}" stroke-width="3"/>')
    p.append('</g>')
    return "".join(p)

def obj_personificado(cx, cy, s=1.0, body="#ffd23f", shape="paleta", name="obj"):
    """Objeto con cara: paleta de helado, virus u organo (misma familia)."""
    p=[f'<g id="{name}">']
    if shape=="paleta":
        p.append(f'<rect x="{cx-34*s:.0f}" y="{cy-58*s:.0f}" width="{68*s:.0f}" height="{92*s:.0f}" rx="{30*s:.0f}" fill="{body}" stroke="{C["ink"]}" stroke-width="{SW}"/>')
        p.append(f'<rect x="{cx-10*s:.0f}" y="{cy+26*s:.0f}" width="{20*s:.0f}" height="{40*s:.0f}" rx="{8*s:.0f}" fill="{C["wood"]}" stroke="{C["ink"]}" stroke-width="{SW}"/>')
    elif shape=="virus":
        import math
        pts=[]
        for k in range(8):
            a=math.radians(k*45)
            x1=cx+52*s*math.cos(a); y1=cy+52*s*math.sin(a)
            x2=cx+68*s*math.cos(a); y2=cy+68*s*math.sin(a)
            p.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{C["ink"]}" stroke-width="{SW}" stroke-linecap="round"/>')
            p.append(f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="{9*s:.0f}" fill="{body}" stroke="{C["ink"]}" stroke-width="4"/>')
        p.append(f'<circle cx="{cx}" cy="{cy}" r="{52*s:.0f}" fill="{body}" stroke="{C["ink"]}" stroke-width="{SW}"/>')
    else:  # organo/gota: gota redondeada (base ancha, punta arriba suave)
        p.append(f'<path d="M{cx} {cy-64*s:.0f} C{cx-8*s:.0f} {cy-34*s:.0f} {cx-54*s:.0f} {cy-2*s:.0f} {cx-54*s:.0f} {cy+26*s:.0f} '
                 f'C{cx-54*s:.0f} {cy+52*s:.0f} {cx-28*s:.0f} {cy+60*s:.0f} {cx} {cy+60*s:.0f} '
                 f'C{cx+28*s:.0f} {cy+60*s:.0f} {cx+54*s:.0f} {cy+52*s:.0f} {cx+54*s:.0f} {cy+26*s:.0f} '
                 f'C{cx+54*s:.0f} {cy-2*s:.0f} {cx+8*s:.0f} {cy-34*s:.0f} {cx} {cy-64*s:.0f} Z" fill="{body}" stroke="{C["ink"]}" stroke-width="{SW}"/>')
    # cara kawaii
    p.append(f'<circle cx="{cx-16*s:.0f}" cy="{cy-12*s:.0f}" r="{6*s:.0f}" fill="{C["ink"]}"/><circle cx="{cx+16*s:.0f}" cy="{cy-12*s:.0f}" r="{6*s:.0f}" fill="{C["ink"]}"/>')
    p.append(f'<path d="M{cx-14*s:.0f} {cy+10*s:.0f} Q{cx} {cy+24*s:.0f} {cx+14*s:.0f} {cy+10*s:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="4" stroke-linecap="round"/>')
    p.append('</g>')
    return "".join(p)

def abuela(cx, cy, s=1.0, name="abuela"):
    p=[f'<g id="{name}">']
    # vestido
    p.append(f'<path d="M{cx-30*s:.0f} {cy-30*s:.0f} L{cx+30*s:.0f} {cy-30*s:.0f} L{cx+52*s:.0f} {cy+64*s:.0f} L{cx-52*s:.0f} {cy+64*s:.0f} Z" fill="#c03969" stroke="{C["ink"]}" stroke-width="{SW}"/>')
    # cabeza con pelo canoso recogido
    p.append(f'<ellipse cx="{cx}" cy="{cy-62*s:.0f}" rx="{36*s:.0f}" ry="{40*s:.0f}" fill="{C["skin"]}" stroke="{C["ink"]}" stroke-width="{SW}"/>')
    p.append(f'<path d="M{cx-34*s:.0f} {cy-72*s:.0f} Q{cx} {cy-118*s:.0f} {cx+34*s:.0f} {cy-72*s:.0f} Q{cx} {cy-92*s:.0f} {cx-34*s:.0f} {cy-72*s:.0f} Z" fill="#ddd5c8" stroke="{C["ink"]}" stroke-width="4"/>')
    p.append(f'<circle cx="{cx}" cy="{cy-104*s:.0f}" r="{12*s:.0f}" fill="#ddd5c8" stroke="{C["ink"]}" stroke-width="4"/>')
    # anteojos grandes + sonrisa amable
    p.append(f'<g stroke="{C["ink"]}" stroke-width="4" fill="none"><circle cx="{cx-15*s:.0f}" cy="{cy-64*s:.0f}" r="{14*s:.0f}"/><circle cx="{cx+15*s:.0f}" cy="{cy-64*s:.0f}" r="{14*s:.0f}"/><line x1="{cx-1*s:.0f}" y1="{cy-64*s:.0f}" x2="{cx+1*s:.0f}" y2="{cy-64*s:.0f}"/></g>')
    p.append(f'<circle cx="{cx-15*s:.0f}" cy="{cy-64*s:.0f}" r="{3*s:.0f}" fill="{C["ink"]}"/><circle cx="{cx+15*s:.0f}" cy="{cy-64*s:.0f}" r="{3*s:.0f}" fill="{C["ink"]}"/>')
    p.append(f'<path d="M{cx-12*s:.0f} {cy-38*s:.0f} Q{cx} {cy-28*s:.0f} {cx+12*s:.0f} {cy-38*s:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="4" stroke-linecap="round"/>')
    p.append('</g>')
    return "".join(p)

def sillon(cx, cy, w=460, h=300, color=None, name="sillon"):
    color = color or C["mustard"]
    return (f'<g id="{name}"><rect x="{cx-w/2:.0f}" y="{cy-h*0.28:.0f}" width="{w}" height="{h*0.52}" rx="28" fill="{color}" stroke="{C["ink"]}" stroke-width="{SW}"/>'
            f'<rect x="{cx-w/2-26:.0f}" y="{cy-h*0.06:.0f}" width="58" height="{h*0.52}" rx="24" fill="{color}" stroke="{C["ink"]}" stroke-width="{SW}"/>'
            f'<rect x="{cx+w/2-32:.0f}" y="{cy-h*0.06:.0f}" width="58" height="{h*0.52}" rx="24" fill="{color}" stroke="{C["ink"]}" stroke-width="{SW}"/>'
            f'<rect x="{cx-w/2+18:.0f}" y="{cy+h*0.2:.0f}" width="{w-36:.0f}" height="{h*0.26}" rx="18" fill="{color}" stroke="{C["ink"]}" stroke-width="{SW}"/></g>')

def casa(cx, cy, s=1.0, roof="#b83a2a", name="casa"):
    return (f'<g id="{name}"><rect x="{cx-90*s:.0f}" y="{cy-40*s:.0f}" width="{180*s:.0f}" height="{140*s:.0f}" fill="#f2e3c2" stroke="{C["ink"]}" stroke-width="{SW}"/>'
            f'<path d="M{cx-112*s:.0f} {cy-38*s:.0f} L{cx} {cy-110*s:.0f} L{cx+112*s:.0f} {cy-38*s:.0f} Z" fill="{roof}" stroke="{C["ink"]}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<rect x="{cx-20*s:.0f}" y="{cy+30*s:.0f}" width="{40*s:.0f}" height="{70*s:.0f}" fill="{C["wood"]}" stroke="{C["ink"]}" stroke-width="{SW}"/>'
            f'<rect x="{cx-68*s:.0f}" y="{cy-4*s:.0f}" width="{38*s:.0f}" height="{38*s:.0f}" fill="#9fd4e8" stroke="{C["ink"]}" stroke-width="4"/>'
            f'<rect x="{cx+30*s:.0f}" y="{cy-4*s:.0f}" width="{38*s:.0f}" height="{38*s:.0f}" fill="#9fd4e8" stroke="{C["ink"]}" stroke-width="4"/></g>')

def supermercado(cx, cy, s=1.0, name="super"):
    p=[f'<g id="{name}">']
    for row in range(3):
        y=cy-70*s+row*52*s
        p.append(f'<rect x="{cx-150*s:.0f}" y="{y:.0f}" width="{300*s:.0f}" height="{12*s:.0f}" fill="{C["gray"]}" stroke="{C["ink"]}" stroke-width="4"/>')
        for k in range(6):
            x=cx-135*s+k*48*s
            col=["#e8a91c","#c0392b","#2a6fb5","#2e8b57","#f2c14e","#7a4a9e"][k]
            p.append(f'<rect x="{x:.0f}" y="{y-26*s:.0f}" width="{30*s:.0f}" height="{26*s:.0f}" rx="4" fill="{col}" stroke="{C["ink"]}" stroke-width="3"/>')
    p.append(f'<text x="{cx}" y="{cy+96*s:.0f}" text-anchor="middle" font-size="{26*s:.0f}" font-weight="900" fill="#fff">SUPERMERCADO</text>')
    p.append('</g>')
    return "".join(p)

def globo(cx, cy, r=70, name="globo"):
    return (f'<g id="{name}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#2a6fb5" stroke="{C["ink"]}" stroke-width="{SW}"/>'
            f'<path d="M{cx-r*0.7:.0f} {cy-r*0.3:.0f} Q{cx-r*0.2:.0f} {cy-r*0.9:.0f} {cx+r*0.25:.0f} {cy-r*0.4:.0f} Q{cx+r*0.1:.0f} {cy+r*0.2:.0f} {cx-r*0.7:.0f} {cy-r*0.3:.0f} Z" fill="#2e8b57" stroke="{C["ink"]}" stroke-width="3"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.45:.0f}" ry="{r}" fill="none" stroke="{C["ink"]}" stroke-width="3"/>'
            f'<path d="M{cx-r:.0f} {cy} L{cx+r:.0f} {cy}" stroke="{C["ink"]}" stroke-width="3"/></g>')

def chat_bubble(x, y, w, h, text, name="chat"):
    return (f'<g id="{name}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#fff" stroke="{C["ink"]}" stroke-width="{SW}"/>'
            f'<path d="M{x+36} {y+h} L{x+24} {y+h+26} L{x+70} {y+h} Z" fill="#fff" stroke="{C["ink"]}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<text x="{x+w/2:.0f}" y="{y+h/2+10:.0f}" text-anchor="middle" font-size="30" font-weight="800" fill="{C["ink"]}">{text}</text></g>')

def sol_pantalla(cx, cy, r=90, name="sol"):
    return (f'<g id="{name}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#f7c948" stroke="{C["ink"]}" stroke-width="{SW}"/>'
            + "".join(
                f'<line x1="{cx-r*0.8:.0f}" y1="{cy+dy:.0f}" x2="{cx+r*0.8:.0f}" y2="{cy+dy:.0f}" stroke="{C["ink"]}" stroke-width="4"/>'
                for dy in (-r*0.45, -r*0.15, r*0.15, r*0.45))
            + '</g>')

# ---------- catalogo ----------
host, meta_host = person(360, 360, s=1.3, crown=True, expr="sonrisa", name="host")
joe, meta_joe = person(360, 360, s=1.2, hoodie=True, glasses=True, expr="neutro", name="joe")
cat = {
  "version": 1, "lienzo": {"w": 720, "h": 1280, "fps": 30},
  "paleta": C, "trazo": SW,
  "componentes": [
    {"id":"host-corona","tipo":"persona","funcion":"person","params":{"crown":True,"expr":"sonrisa"},"rig":["host-body","host-head","host-gaze","host-mouth","host-mouthPath"],"origen":"DhVsNFtB2AX","descripcion":"Host persistente con corona (mismo personaje todo el video).","meta":meta_host},
    {"id":"joe-glasses","tipo":"persona","funcion":"person","params":{"glasses":True,"hoodie":True},"rig":["joe-body","joe-head","joe-gaze","joe-mouth","joe-mouthPath"],"origen":"YOU harness","descripcion":"Espectador/joe con anteojos y hoodie, rig por piezas.","meta":meta_joe},
    {"id":"stickman","tipo":"persona","funcion":"stickman","params":{},"rig":["stick"],"origen":"DhseZp-Byvm","descripcion":"Figura hueso-simple para ambientes completos (living/super/casa)."},
    {"id":"abuela","tipo":"persona","funcion":"abuela","params":{},"rig":["abuela"],"origen":"DhnmE5fBzOp","descripcion":"Abuela con vestido, pelo recogido y anteojos grandes."},
    {"id":"paleta-kawaii","tipo":"objeto-personificado","funcion":"obj_personificado","params":{"shape":"paleta","body":"#ffd23f"},"rig_name":"obj-paleta","rig":["obj-paleta"],"origen":"DhnmE5fBzOp","descripcion":"Objeto con cara kawaii (helado)."},
    {"id":"virus-kawaii","tipo":"objeto-personificado","funcion":"obj_personificado","params":{"shape":"virus","body":"#e8641e"},"rig_name":"obj-virus","rig":["obj-virus"],"origen":"DhnmE5fBzOp","descripcion":"Virus con pinchos y cara; misma familia que organo."},
    {"id":"organo-kawaii","tipo":"objeto-personificado","funcion":"obj_personificado","params":{"shape":"organo","body":"#e88aa8"},"rig_name":"obj-organo","rig":["obj-organo"],"origen":"DhVsNFtB2AX/DhnmE5fBzOp","descripcion":"Gota/organo con cara, para interior corporal."},
    {"id":"sillon","tipo":"objeto","funcion":"sillon","params":{"color":"#e0a83c"},"rig":["sillon"],"origen":"DhseZp-Byvm/YOU","descripcion":"Sillon mostaza clasico del living."},
    {"id":"casa","tipo":"objeto","funcion":"casa","params":{},"rig":["casa"],"origen":"DhseZp-Byvm","descripcion":"Casa con techo rojo, puerta y ventanas."},
    {"id":"supermercado","tipo":"objeto","funcion":"supermercado","params":{},"rig":["super"],"origen":"DhseZp-Byvm","descripcion":"Gondolas con productos de colores y rotulo."},
    {"id":"globo-terraqueo","tipo":"objeto","funcion":"globo","params":{},"rig":["globo"],"origen":"DhsfMI1BlbQ","descripcion":"Globo terraqueo plano con continentes."},
    {"id":"chat-bubble","tipo":"objeto","funcion":"chat_bubble","params":{},"rig":["chat"],"origen":"DhVsNFtB2AX","descripcion":"Burbuja de chat con texto corto."},
    {"id":"sol-pantalla","tipo":"objeto","funcion":"sol_pantalla","params":{},"rig":["sol"],"origen":"DhVsNFtB2AX","descripcion":"Sol amarillo con rayas (pantalla/host grafico)."},
  ],
  "estilo": {
    "vertical": "720x1280@30, contorno negro grueso (6px en 720), flat con sombra de contacto",
    "host": "un personaje persistente abre/cierra y habla a camara (corona o anteojos)",
    "ambientes": "un ambiente completo por plano (living, super, casa, libreria), nunca mundo continuo",
    "data": "objeto-firma + numero grande + barra (molde DhsfMI1BlbQ)",
    "texto": "frase central unica por plano, 2 lineas, activa en blanco/dorado",
    "voz": "UNA voz por video, guion con acentos y puntuacion reales (ver nota de voces)",
  },
  "nota_voces": "Las voces del inicio eran mejores que las recientes (pedido de Claudio 2027-01-02). Revisar: las primeras generaciones (Edge TTS por escena sin rate, con pausas naturales) sonaban mas expresivas que las ultimas con rate -8% y realineacion. Antes de nuevas voces: test A/B de UNA escena (inicio vs reciente) y elegir por escucha, no por LUFS."
}

svg_parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 1280">',
  f'<defs></defs>',
  f'<g id="comp-host-corona">{host}</g>',
  f'<g id="comp-joe-glasses">{joe}</g>',
  f'<g id="comp-stickman">{stickman(360,360,s=1.6)}</g>',
  f'<g id="comp-abuela">{abuela(360,420,s=1.5)}</g>',
  f'<g id="comp-paleta-kawaii">{obj_personificado(360,360,s=1.5,shape="paleta",name="obj-paleta")}</g>',
  f'<g id="comp-virus-kawaii">{obj_personificado(360,360,s=1.4,shape="virus",body="#e8641e",name="obj-virus")}</g>',
  f'<g id="comp-organo-kawaii">{obj_personificado(360,360,s=1.5,shape="organo",body="#e88aa8",name="obj-organo")}</g>',
  f'<g id="comp-sillon">{sillon(360,640)}</g>',
  f'<g id="comp-casa">{casa(360,500,s=1.4)}</g>',
  f'<g id="comp-supermercado">{supermercado(360,480,s=1.2)}</g>',
  f'<g id="comp-globo-terraqueo">{globo(360,500,110)}</g>',
  f'<g id="comp-chat-bubble">{chat_bubble(180,420,360,110,"Hola!")}</g>',
  f'<g id="comp-sol-pantalla">{sol_pantalla(360,500,110)}</g>',
  '</svg>']
(OUT/"moldes.svg").write_text("\n".join(svg_parts))
(OUT/"moldes.json").write_text(json.dumps(cat, ensure_ascii=False, indent=1))
print("OK", OUT, (OUT/"moldes.svg").stat().st_size, (OUT/"moldes.json").stat().st_size, "componentes:", len(cat["componentes"]))
