#!/usr/bin/env python3
"""Fábrica de videos — pipeline liviano sin HyperFrames.

Uso:
  python3 scripts/render.py guiones/mi-guion.txt [--salida nombre] [--sin-voz]

Qué hace:
  1. Lee el guión (texto plano, un párrafo por escena si hay líneas separadas).
  2. Genera la voz con Edge TTS (gratis, es-AR por defecto) salvo --sin-voz.
  3. Genera subtítulos .srt desde el audio con Whisper si está disponible;
     si no, usa el propio guión como subtítulo fijo (fallback honesto).
  4. Renderiza un video vertical 1080x1920 con FFmpeg: fondo y texto del
     molde (molde/marca.json), subtítulo quemado y marca de agua.
  5. Valida con ffprobe y deja el MP4 en salidas/.

Requisitos: ffmpeg + ffprobe en PATH, python3, paquete edge-tts (pip install edge-tts).
Para animaciones ricas (HTML/CSS/JS por frame) se usa HyperFrames en VM1:
ver README.md, sección "HyperFrames".
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOLDE = ROOT / "molde" / "marca.json"


def run(cmd, **kw):
    print("+", " ".join(cmd), flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.stderr.write(r.stdout[-3000:] + r.stderr[-3000:])
        raise SystemExit(f"Falló: {cmd[0]} (exit {r.returncode})")
    return r


def voz_edge_tts(texto, dest, voz, ritmo):
    exe = shutil.which("edge-tts") or str(Path.home() / ".local/bin" / "edge-tts")
    run([exe, "-f", str(texto), "-v", voz,
         "--rate", ritmo.get("rate", "+0%"),
         "--volume", ritmo.get("volumen", "+0%"),
         "--pitch", ritmo.get("pitch", "+0Hz"),
         "--write-media", str(dest),
         "--write-subtitles", str(dest.with_suffix(".vtt"))])


def duracion(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", str(path)])
    return float(r.stdout.strip())


def main():
    ap = argparse.ArgumentParser(description="Fábrica de videos (liviana)")
    ap.add_argument("guion", help="archivo .txt con el texto a decir")
    ap.add_argument("--salida", help="nombre base del video (default: raíz del guión)")
    ap.add_argument("--sin-voz", action="store_true", help="video mudo (solo texto)")
    ap.add_argument("--voz", help="voz Edge TTS (default: la del molde)")
    args = ap.parse_args()

    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            raise SystemExit(f"Falta {tool} en PATH")

    molde = json.loads(MOLDE.read_text(encoding="utf-8"))
    guion = Path(args.guion).resolve()
    texto = guion.read_text(encoding="utf-8").strip()
    if not texto:
        raise SystemExit("El guión está vacío")
    nombre = args.salida or guion.stem
    outdir = ROOT / "salidas" / nombre
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "guion.txt").write_text(texto, encoding="utf-8")

    audio = outdir / "voz.mp3"
    if args.sin_voz:
        dur = 6.0
    else:
        voz_edge_tts(guion, audio, args.voz or molde["voz_edge_tts"], molde.get("ritmo", {}))
        dur = duracion(audio)

    W, H = molde["formato"]["ancho"], molde["formato"]["alto"]
    fondo = molde["color_fondo"].lstrip("#")
    acento = molde["color_acento"].lstrip("#")
    def partir(s, ancho=34):
        palabras, filas, fila = s.split(), [], ""
        for p in palabras:
            if len(fila) + len(p) + 1 > ancho and fila:
                filas.append(fila); fila = p
            else:
                fila = (fila + " " + p).strip()
        if fila:
            filas.append(fila)
        return "\n".join(filas)
    titulo = partir(" ".join(l.strip() for l in texto.replace("\n", " ").split(".") if l.strip())[:110])
    titulo_path = outdir / "titulo.txt"
    titulo_path.write_text(titulo, encoding="utf-8")
    # .srt simple desde el VTT de Edge TTS (o el guión completo como única línea)
    vtt = outdir / "voz.vtt"
    srt_path = outdir / "subtitulos.srt"
    if vtt.exists():
        srt_path.write_text(vtt.read_text(encoding="utf-8").replace(".", ",").replace("WEBVTT", "").strip(), encoding="utf-8")
    else:
        fin = f"00:00:{int(dur):02d},000"
        srt_path.write_text(f"1\n00:00:00,000 --> {fin}\n{texto}\n", encoding="utf-8")

    draw = (
        f"drawtext=textfile='{titulo_path}':"
        f"fontcolor=white:fontsize=64:x=(w-text_w)/2:y=(h-text_h)/2-120:"
        f"box=1:boxcolor=0x{fondo}:boxborderw=24:line_spacing=14"
    )
    if molde.get("watermark"):
        wm_path = outdir / "watermark.txt"
        wm_path.write_text(molde["watermark"], encoding="utf-8")
        draw += (f",drawtext=textfile='{wm_path}':fontcolor=0x{acento}:"
                 f"fontsize=36:x=w-text_w-40:y=h-text_h-40")
    draw += f",subtitles='{srt_path}':force_style='FontSize=28,PrimaryColour=&HFFFFFF,OutlineColour=&H80000000,Outline=2,Alignment=2,MarginV=180'"

    clip = outdir / f"{nombre}.mp4"
    cmd = ["ffmpeg", "-y", "-f", "lavfi", "-i",
           f"color=c=0x{fondo}:s={W}x{H}:d={dur:.2f}:r={molde['formato']['fps']}"]
    if not args.sin_voz:
        cmd += ["-i", str(audio)]
    cmd += ["-vf", draw,
            "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p"]
    if not args.sin_voz:
        cmd += ["-c:a", "aac", "-shortest"]
    cmd += [str(clip)]
    run(cmd)

    v = run(["ffprobe", "-v", "error", "-show_entries",
             "stream=codec_name,width,height:format=duration,size",
             "-of", "default=noprint_wrappers=1", str(clip)])
    print("\n=== RESULTADO ===")
    print(v.stdout)
    print("Archivo:", clip, f"({clip.stat().st_size} bytes)")
    print("Para animación rica con HyperFrames, ver README.md")


if __name__ == "__main__":
    main()
