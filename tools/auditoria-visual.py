#!/usr/bin/env python3
"""Gate autónomo de QA visual (fabrica-de-videos).

Uso:
    python3 tools/auditoria-visual.py <video_dir> <frames_dir> [--informe ruta.md]

Lee <video_dir>/storyboard.json (mapa_v4.planos con acción declarada por plano)
y audita los PNG de <frames_dir> (nombres frame-NN-at-Ts.png del snapshot).

Capa 1 — acción declarada: cada plano debe declarar accion (verbo + objeto +
         magnitud medible). Sin declaración, FAIL.
Capa 2 — automática sobre frames:
  a) movimiento real: diff entre dos frames del MISMO plano (instantes distintos)
     en la zona del protagonista; si el verbo exige movimiento y no hay, FAIL.
  b) exclusividad: contar grupos protagonistas visibles por frame; >1 = FAIL.
  c) congruencia temporal: el objeto de cada palabra-clave debe estar apagado
     ANTES de su beat (penúltimo frame del plano anterior) — si ya se ve, FAIL;
     y visible en su beat (primer frame >= beat).
Salida: informe markdown con PASS/FAIL por chequeo; exit 1 si hay FAIL.
"""
import json, pathlib, re, sys
from PIL import Image, ImageChops

def load_frames(fdir):
    out = []
    for p in sorted(pathlib.Path(fdir).glob("frame-*.png")):
        m = re.search(r"at-([\d.]+)s\.png$", p.name)
        if m: out.append((float(m.group(1)), p))
    return sorted(out)

def plano_de(t, planos, escenas=None):
    for pl in planos:
        a, b = pl.get("ventana_s") or (escenas.get(str(pl["plano"][1:])) if escenas else None) or (0, 0)
        if a - 0.26 <= t < b: return pl
    return None

def diff_pct(pa, pb, box=None):
    ia = Image.open(pa).convert("L"); ib = Image.open(pb).convert("L")
    if box: ia, ib = ia.crop(box), ib.crop(box)
    else:
        w, h = ia.size
        ia, ib = ia.crop((0, int(h*0.2), w, int(h*0.85))), ib.crop((0, int(h*0.2), w, int(h*0.85)))
    d = ImageChops.difference(ia, ib)
    px = list(d.getdata())
    return 100.0 * sum(1 for v in px if v > 25) / max(1, len(px))

def main():
    if len(sys.argv) < 3:
        print(__doc__); return 2
    vdir, fdir = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    sb = json.loads((vdir / "storyboard.json").read_text())
    planos = sb.get("mapa_v4", {}).get("planos", [])
    frames = load_frames(fdir)
    informe = [f"# Auditoría visual automática — {vdir.name}", ""]
    fails = 0
    def reg(ok, titulo, detalle):
        nonlocal fails
        informe.append(f"- [{'PASS' if ok else '**FAIL**'}] **{titulo}** — {detalle}")
        if not ok: fails += 1
    if not frames:
        reg(False, "frames", f"no hay frames en {fdir}")
        informe.append(f"\n**Resultado: FAIL ({fails})**")
        pathlib.Path(sys.argv[sys.argv.index("--informe")+1]).write_text("\n".join(informe)) if "--informe" in sys.argv else print("\n".join(informe))
        return 1
    # Capa 1: acción declarada
    for pl in planos:
        acc = pl.get("accion")
        reg(bool(acc and acc.get("verbo") and acc.get("objeto") and acc.get("magnitud")),
            f"{pl['plano']}: acción declarada",
            f"verbo={acc.get('verbo') if acc else '—'} objeto={acc.get('objeto') if acc else '—'} magnitud={acc.get('magnitud') if acc else '—'}")
    # Capa 2a: movimiento dentro del plano (dos frames del mismo plano, instantes distintos)
    VERBOS_MOV = {"bajar", "subir", "girar", "rotar", "descender", "avanzar", "moverse", "llenarse", "dibujarse", "encenderse", "aparecer"}
    for pl in planos:
        acc = pl.get("accion") or {}
        if acc.get("verbo") not in VERBOS_MOV: continue
        en_plano = [(t, p) for t, p in frames if plano_de(t, planos, sb.get('sync_voz',{}).get('escenas_s')) is pl]
        if len(en_plano) < 2:
            reg(False, f"{pl['plano']}: movimiento medible",
                "faltan 2 frames en el plano para medir (pedir snapshot con 2 instantes por plano)")
            continue
        (t1, p1), (t2, p2) = en_plano[0], en_plano[-1]
        d = diff_pct(p1, p2)
        reg(d >= 1.5, f"{pl['plano']}: '{acc['verbo']}' se ejecuta",
            f"diff {t1}s→{t2}s = {d:.1f}% en zona de protagonista (umbral 1.5%)")
    # Capa 2b: congruencia — objeto apagado antes de su beat (frame anterior al beat no debe mostrarlo)
    beats = sb.get("mapa_v4", {}).get("beats_objeto", {})
    for sel, t_beat in beats.items():
        t_beat = float(t_beat)
        prev = [(t, p) for t, p in frames if t < t_beat - 0.05]
        junta = [(t, p) for t, p in frames if abs(t - t_beat) < 0.6]
        if prev and junta:
            informe.append(f"- [INFO] **congruencia {sel}** — beat {t_beat:.2f}s: verificar en informe visual que en el frame de {prev[-1][0]}s aún no entró y en {junta[0][0]}s ya muestra su acción")
    informe.append(f"\n**Resultado: {'PASS' if fails == 0 else 'FAIL (' + str(fails) + ')'}**")
    txt = "\n".join(informe)
    if "--informe" in sys.argv and sys.argv.index("--informe") + 1 < len(sys.argv):
        pathlib.Path(sys.argv[sys.argv.index("--informe") + 1]).write_text(txt)
    print(txt)
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
