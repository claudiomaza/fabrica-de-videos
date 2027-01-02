# Fábrica de videos

Arma reels verticales (1080×1920) desde un texto en español. Replica la receta del
Reel de Instagram **@realgrowth.pro** (Alek | Marketing y Ventas con IA,
https://www.instagram.com/reel/DhbcECixfZg/ , 26/12/2026): “Google prácticamente
está regalando una fábrica de videos animados, y la montas hablándole en español”.

> Este documento es **autosuficiente**: con los pasos de abajo podés recrear el
> proyecto desde cero en otra máquina (sandbox, VM1 u otra), con los mismos
> resultados verificados. No depende de rutas ni secretos de una sola máquina.

---

## 1. Las cuatro máquinas

| Máquina | Rol en el Reel | Herramienta usada | Repo / origen | Licencia |
|---|---|---|---|---|
| **HyperFrames** (anima) | Animación HTML/CSS/JS por frame → MP4 | HyperFrames CLI (HeyGen) | https://github.com/heygen-com/hyperframes | Apache-2.0 |
| **FFmpeg** (corta) | Render, corte, quemado de texto/subtítulos | `ffmpeg` + `ffprobe` del sistema | https://ffmpeg.org | GPL/LGPL (binario del SO) |
| **Whisper** (subtítulos) | Audio → texto/subtítulos | *(opcional, no instalado acá; ver §7)* | https://github.com/openai/whisper | MIT |
| **Edge TTS** (voz) | Texto → voz en español gratis | Paquete Python `edge-tts` (servicio de voz de Microsoft Edge) | https://pypi.org/project/edge-tts/ · https://github.com/rany2/edge-tts | MIT (paquete) |

Auxiliar usado durante la investigación (no necesario para producir):

| Herramienta | Para qué | Repo |
|---|---|---|
| `yt-dlp` | Bajar el Reel público para transcribir sus subtítulos quemados | https://github.com/yt-dlp/yt-dlp (Unlicense) |

Versiones verificadas al armar esto (2026-12-29/30):

| Componente | Sandbox (este entorno) | VM1 |
|---|---|---|
| FFmpeg | 7.1.6 (Debian) | **4.4.2** (`ffmpeg` de Ubuntu 22.04, instalado en el paso a paso) |
| Node.js | — (no usado por el pipeline liviano) | **v22.23.1** (requisito HyperFrames: ≥22.19) |
| Python | 3.14.10 | 3.10.12 |
| edge-tts | instalado con `pip install --user edge-tts` | **7.4.3** (`pip3 install --user edge-tts`) |
| Fuentes para `drawtext` | DejaVu Sans | DejaVu Sans (`/usr/share/fonts/truetype/dejavu/`) |

> Nota de portabilidad: el pipeline **no** depende de la versión de FFmpeg
> (probado en 7.1.6 y en 4.4.2 con el mismo resultado). Solo requiere que el
> binario tenga `libx264`, `drawtext` y `subtitles/libass` — se verifica con:
> `ffmpeg -hide_banner -encoders | grep libx264` y
> `ffmpeg -hide_banner -filters | grep -E 'drawtext|subtitles'`.

---

## 2. Estructura del proyecto

```text
fabrica-de-videos/
├── molde/
│   └── marca.json            ← EL MOLDE: color, letra, voz y ritmo (tu regla)
├── guiones/
│   └── ejemplo-tres-errores.txt   ← textos sueltos para el pipeline liviano
├── scripts/
│   └── render.py             ← pipeline liviano Edge TTS + FFmpeg (ver §5)
├── salidas/<nombre>/         ← salidas del pipeline liviano (histórico/pruebas)
│   ├── <nombre>.mp4          ← resultado (h264 + aac)
│   ├── voz.mp3 / voz.vtt     ← voz generada y sus tiempos
│   └── subtitulos.srt / titulo.txt / watermark.txt / preview.jpg
├── videos/
│   └── <AAAAAAAAMDD>-<slug>/ ← UNA CARPETA POR VIDEO (estructura canónica, §2.1)
│       ├── guion.txt         ← el texto de ESTE video
│       ├── assets/voz.mp3 (+ voz.vtt)
│       ├── index.html        ← composición HyperFrames (si aplica)
│       └── salida/           ← MP4 final + frames de control
└── README.md                 ← este documento
```

Ubicaciones donde ya quedó creado y probado:

- Sandbox/Zapia: `projects/fabrica-de-videos/`
- VM1: `/home/ubuntu/projects/fabrica-de-videos/`

### 2.1 Organización por video (canónica desde 2026-12-29)

**Un video = una carpeta** `videos/<fecha>-<slug>/` con todo adentro: guión,
assets, composición y salida. Nada del video vive suelto en `guiones/` ni en
`salidas/` (esas carpetas quedan solo para el pipeline liviano rápido).

```text
videos/20261229-prueba-hyperframes/
├── guion.txt                  ← "Tres errores al cobrar. El primero: ..."
├── assets/
│   ├── voz.mp3                ← voz Edge TTS de este guión
│   └── voz.vtt
├── index.html                 ← composición HyperFrames (molde aplicado)
└── salida/
    ├── render-hyperframes.mp4 ← MP4 animado final (h264+aac, 1080×1920)
    └── frame-3s.jpg           ← frame de control para mirar el resultado
```

Ejemplo real ya creado y verificado (§6.3): `20261229-prueba-hyperframes`.

---

### 2.2 Estructura nueva (2027-01-02): skills, libs y especificación en el repo

Todo lo adoptado y las librerías con pequeños forks viven en este repo.
Los moldes existentes no cambian (cada video vendoriza su copia en `assets/`);
`libs/` es la fuente de verdad para copiar/actualizar.

```text
fabrica-de-videos/
├── skills/                 ← fuente canónica de las skills de la fábrica
│   ├── html-vid/           ← método por etapas + bundle oficial HyperFrames
│   ├── motion-video-forense/
│   └── diseno-video-experto/
├── libs/                   ← librerías adoptadas (fuente única)
│   ├── rough-notation/     ← 0.5.1 MIT (Gauss v19b)
│   └── ply2d-fork/         ← fork mínimo seekable de ply2d 0.1.1 (MIT)
├── techniques/
│   └── morph-propio.md     ← receta de morph como función de t (sin JS)
├── tools/
│   └── build-from-mapa.py  ← builder genérico del molde pizarra (JSON→HTML)
├── docs/
│   ├── especificacion-mapa-json.md  ← contrato formal del storyboard/mapa
│   ├── moldes-y-builders.md         ← registro molde→builder (bases comunes)
│   └── aprendizajes.md              ← bitácora de aprendizajes
└── videos/<slug>/          ← storyboard.json + storyboard.md por video
```

La especificación del mapa JSON (bloques, reglas duras, precedencia) está en
`docs/especificacion-mapa-json.md`; el registro de qué builder consume cada
molde, en `docs/moldes-y-builders.md`. Las skills en `skills/` deben coincidir
por SHA-256 con VM1 (`/skills/skills-zapia/`) y con `zapia-skills`.

### 2.3 Cómo agregar un molde nuevo (paso a paso, completo)

Un video nuevo de un molde que todavía no existe se suma así, sin tocar los
moldes anteriores:

1. **Crear la carpeta**: `videos/<AAAAAAAAMDD>-<slug>/` con `guion.txt`,
   `storyboard.json` (el mapa, ver `docs/especificacion-mapa-json.md`),
   `storyboard.md` (bitácora), `molde.txt` (una línea: el molde registrado)
   y `assets/` (voz.mp3, wordtimings.json, librerías copiadas desde `libs/`).
2. **Declarar el mapa primero**: planos con guion_instruccion, elementos con
   pos/spec, animaciones con palabra ancla, tipografía y paleta con rol.
   Sin entrada en el mapa, el plano no se construye.
3. **Voz por planos**: un guion de una oración encadenada por plano (sin
   `.`/`!`/`?` intermedios), una llamada TTS por escena (Elena por defecto),
   y `assets/wordtimings.json` como reloj real de las anclas.
4. **Builder del molde**: si el molde ya existe, se reutiliza su builder
   (`tools/build-from-mapa.py` para pizarra; el builder propio del molde en
   su carpeta para 3D/historia). Si es un molde nuevo, se escribe SU builder
   con el mismo contrato (lee solo el mapa, valida tags/tokens, falla si
   falta un dato, nunca inventa medidas) y se registra en
   `docs/moldes-y-builders.md`.
5. **Librerías**: si el molde usa una librería adoptada, se copia desde
   `libs/` a `assets/` del video y se registra la versión en el storyboard.
   Si es una librería nueva, primero se prueba aislada (snapshot gate) y
   recién después se suma a `libs/` con su licencia.
6. **Composición**: `index.html` generado por el builder (no a mano).
7. **package.json del video**: copiar el de un video vigente (scripts
   `check`/`render` con `hyperframes@0.10.82`).
8. **QA**: snapshot en Actions en los beats clave (`mode=snapshot`, input
   `at`) + diff temporal entre frames consecutivos. Snapshot verde solo
   prueba que HyperFrames no se rompe; el diseño se aprueba con frames.
9. **Render**: `mode=render` en Actions → el MP4 llega a Telegram (ver §12).
   El artefacto de Actions (90 días) es respaldo; el video vive en Telegram.
   Nunca bajar el MP4 al sandbox como paso intermedio.
10. **Registrar**: aprendizajes en `storyboard.md` del video y en
    `docs/aprendizajes.md`; commit por cambio (el repo es el versionado).

Checklist de lo que necesita un video para renderizar: `index.html` +
`package.json` en su carpeta, `assets/voz.mp3` referenciado por el audio
(`data-track-index="30"`), y los assets que la composición carga (GLB, JS de
`libs/` copiado, etc.) dentro de `assets/`. Sin eso, el paso “Resolver
carpeta del video” del workflow corta con error claro.

## 3. El molde (`molde/marca.json`)

Es la “regla” del Reel: le das tu color, tu letra y tu ritmo una sola vez, y
todos los videos salen con tu marca. Valores actuales (editables):

```json
{
  "marca": "Claudio Maza",
  "color_fondo": "#0f1115",
  "color_texto": "#ffffff",
  "color_acento": "#ffb020",
  "fuente_titulos": "system-ui, sans-serif",
  "fuente_cuerpo": "system-ui, sans-serif",
  "voz_edge_tts": "es-AR-ElenaNeural",
  "ritmo": { "rate": "+5%", "volumen": "+0%", "pitch": "+0Hz" },
  "formato": { "ancho": 1080, "alto": 1920, "fps": 30 },
  "watermark": "",
  "cta_final": ""
}
```

- `voz_edge_tts`: voces en español disponibles con `edge-tts -l | grep '^es-'`.
  Probadas en el molde: `es-AR-ElenaNeural` (femenina, es-AR). Otra opción:
  `es-AR-TomasNeural`.
- `ritmo.rate`: `+5%` acelera apenas; `+0%` es el ritmo natural.
- `watermark`: vacío por defecto (sin marca sobre el video). Si se completa, `render.py` lo dibuja abajo a la derecha en `color_acento`.
- Las `fuente_*` son decorativas para el pipeline liviano (FFmpeg usa la fuente
  del sistema vía `drawtext`); quedan reservadas para la ruta HyperFrames (§6),
  donde sí se aplican como CSS.

---

## 4. Paso a paso para recrear el proyecto en otra máquina

### 4.1 Requisitos

- **Python 3.10+** y `pip`.
- **FFmpeg + ffprobe** en `PATH`, con `libx264`, `drawtext` y `subtitles` (libass).
- (Solo ruta HyperFrames) **Node.js ≥ 22.19** y `npx`.
- Fuentes DejaVu (o cualquier fuente del sistema para `drawtext`).

### 4.2 Instalar FFmpeg

**Ubuntu/Debian (como VM1, Ubuntu 22.04):**

```bash
sudo apt-get update -qq
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y ffmpeg
ffmpeg -version | head -1        # debe imprimir 4.4.2 en Ubuntu 22.04
```

**Debian del sandbox:** ya viene FFmpeg 7.1.6; si faltara:

```bash
sudo apt-get install -y ffmpeg   # o el paquete que provea tu entorno
```

**macOS:** `brew install ffmpeg` · **Windows:** binarios oficiales en
https://ffmpeg.org/download.html (agregar la carpeta `bin` al `PATH`).

Verificar capacidades mínimas (las tres deben aparecer):

```bash
ffmpeg -hide_banner -encoders | grep libx264
ffmpeg -hide_banner -filters  | grep -E 'drawtext|subtitles'
```

### 4.3 Instalar la voz (Edge TTS)

```bash
python3 -m pip install --user edge-tts     # o: pip3 install --user edge-tts
~/.local/bin/edge-tts --version            # 7.4.3 al momento de escribir esto
~/.local/bin/edge-tts -l | grep '^es-'     # lista de voces en español
```

> Si `~/.local/bin` no está en el `PATH`, el script lo busca ahí igual
> (`render.py` prueba `which edge-tts` y después `~/.local/bin/edge-tts`).

### 4.4 Crear la estructura y el molde

```bash
mkdir -p fabrica-de-videos/{molde,guiones,salidas,scripts}
cd fabrica-de-videos
```

Crear `molde/marca.json` con el contenido de §3 (ajustar marca, colores, voz).

### 4.5 Crear un guión de ejemplo

`guiones/ejemplo-tres-errores.txt` (el mismo del Reel):

```text
Tres errores al cobrar. El primero: no decir el precio de una vez.
```

Reglas del guión: texto plano; el punto `.` separa frases; el título en pantalla
se arma partiendo el texto en líneas cortas (máx. ~34 caracteres, ver §5). Sin
markdown ni marcas.

### 4.6 Copiar el script de render

Copiar `scripts/render.py` desde este proyecto (es el único código del pipeline
liviano; no tiene dependencias fuera de la stdlib de Python). Si lo recreás a
mano, debe hacer exactamente esto, en orden:

1. Leer `molde/marca.json` y el guión `.txt`.
2. Generar la voz: `edge-tts -f <guion> -v <voz> --rate <rate> --volume <vol>
   --pitch <pitch> --write-media <salida>/voz.mp3 --write-subtitles <salida>/voz.vtt`.
3. Medir la duración del audio con `ffprobe` (el video dura eso).
4. Armar el **título**: unir las frases por espacios, cortar a ~110 caracteres
   y partir en líneas de ≤34 caracteres → `titulo.txt`
   (esto evita que el texto se corte a los lados del lienzo vertical).
5. Armar el **subtítulo**: convertir `voz.vtt` a `subtitulos.srt`
   (reemplazar `.` por `,` en los tiempos y quitar la cabecera `WEBVTT`).
   Si no hay VTT (modo `--sin-voz`), una única línea `00:00:00,000 --> fin`
   con todo el guión.
6. Renderizar con FFmpeg: fuente de color del tamaño del molde + filtro
   `drawtext` (título, caja con `boxborderw`, centrada) + `drawtext`
   (watermark, abajo a la derecha, en color acento) + filtro `subtitles`
   con `force_style` (fuente 28, contorno, `Alignment=2`, `MarginV=180`).
   Codificar `libx264 -preset ultrafast -pix_fmt yuv420p` + audio `aac`,
   `-shortest` si hay voz.
7. **Validar siempre** con `ffprobe`: códec de video `h264`, `1080`×`1920`,
   códec de audio `aac`, duración ≈ duración de la voz, tamaño > 0.

Detalles que ya costaron una iteración (no repetir):
- `-vf` va **después** de todas las entradas (`-i`), nunca entre medio.
- El texto del `drawtext` va por `textfile=` (archivo), **nunca inline**:
  un `:` o una `'` dentro del guión rompe el grafo de filtros de FFmpeg.
- El filtro `subtitles` NO acepta `.txt` plano: necesita un `.srt` válido.
- Imprescindible `-preset ultrafast` en máquinas chicas (VM1 tiene 956 MB de
  RAM; con el preset por defecto el proceso puede morir a mitad de render).

### 4.7 Producir y verificar el primer video

```bash
python3 scripts/render.py guiones/ejemplo-tres-errores.txt --salida prueba
```

Salida esperada (verificado en sandbox y en VM1):

```text
=== RESULTADO ===
codec_name=h264
width=1080
height=1920
codec_name=aac
duration=5.76
size=189194
Archivo: .../salidas/prueba/prueba.mp4 (193016 bytes)   # sandbox: 189 KB · VM1: 185 KB
```

Y un frame de control para mirar el resultado con los ojos:

```bash
ffmpeg -y -v error -ss 2 -i salidas/prueba/prueba.mp4 \
  -frames:v 1 salidas/prueba/preview.jpg
```

---

## 5. Uso diario

```bash
# Nuevo video desde un guión nuevo (copiar el ejemplo y editar el texto):
python3 scripts/render.py guiones/mi tema.txt --salida <nombre-corto>

# Cambiar la voz solo para esta vez (sin tocar el molde):
python3 scripts/render.py guiones/mi-tema.txt --voz es-AR-TomasNeural

# Video mudo, solo texto (6 segundos):
python3 scripts/render.py guiones/mi-tema.txt --sin-voz
```

- Cada corrida crea `salidas/<nombre>/` con el MP4, la voz, los subtítulos
  derivados y los textos intermedios. Nada se pisa entre videos.
- Para cambiar **marca** (color, letra, voz, ritmo, watermark): editar
  `molde/marca.json` una vez; todos los videos siguientes salen con tu marca.
- **Tip del Reel (voz alternativa):** si la voz de Edge TTS no te gusta, crear
  cuenta gratis en ElevenLabs (https://elevenlabs.io), pegar el guión,
  descargar el audio y reemplazar `voz.mp3` de la salida antes de renderizar
  (o pedirle al script una opción `--voz-archivo` cuando se implemente).
  En esta fábrica eso todavía no está automatizado: el audio propio se puede
  usar solo editando la corrida a mano.

---

## 6. Ruta HyperFrames (animación HTML rica) — en VM1

Para videos **animados de verdad** (entradas, destacados, captions cinéticos)
se usa HyperFrames, siguiendo la skill `html-vid` de Zapia
(`skills/user/html-vid/SKILL.md`): VM1 es la fuente de verdad del render; no se
renderiza en el sandbox. La pieza vive en `videos/<fecha>-<slug>/` (§2.1),
**no** en `html-vid/runs/` (esa era la ruta histórica de la skill).

Estado verificado de VM1 (2026-12-29):

| Requisito | Estado |
|---|---|
| Node.js ≥ 22.19 | ✅ v22.23.1 |
| FFmpeg | ✅ **4.4.2 instalado** (`sudo apt-get install -y ffmpeg`) |
| HyperFrames CLI | ✅ **0.10.82** (`npx -y hyperframes --version`) |
| RAM | ⚠️ 956 MB totales (~560 MB disponibles): renders cortos/livianos |
| Disco | ✅ 60 GB libres (97 GB, 39% usado) |
| Piezas | `/home/ubuntu/projects/fabrica-de-videos/videos/<fecha>-<slug>/` |

Comandos (crear la pieza, ver §6.3 para el ejemplo real completo):

```bash
# En VM1, dentro de la fábrica:
cd ~/projects/fabrica-de-videos/videos
npx -y hyperframes init <AAAAAAAAMDD>-<slug> \
  --resolution portrait --non-interactive --skip-skills
cd <AAAAAAAAMDD>-<slug>
npm run check               # lint + runtime (puede tardar ~2-4 min en VM1)
npm run render              # → renders/<...>.mp4 (validar con ffprobe, §4.7)
```

### 6.1 Contrato mínimo de la composición (`index.html`)

- Lienzo portrait **1080×1920** (`data-resolution="portrait"`, viewport fija).
- Raíz `data-composition-id="main"` con `data-start="0"`,
  `data-duration="<duración de la voz en s>"`, `data-width="1080"`,
  `data-height="1920"`.
- Cada elemento visible es un `.clip` con `data-start`, `data-duration`
  (igual al de la raíz) y `data-track-index` distinto.
- El audio entra como clip: `<audio class="clip" src="assets/voz.mp3">`.
  **Su `data-duration` debe ser la duración real del mp3** (medida con
  `ffprobe`); si no, el check advierte y el render acorta el slot.
- Animación con GSAP: `window.__timelines["main"] = tl` con timeline pausada
  y `tl.seek(0)` al final. Todo `seekable` (nada de `setTimeout` ni rAF libre).
- El molde se aplica como CSS: fondo/acento/fuente de `molde/marca.json`
  en `:root` (`--ground`, `--accent`, `--font-display`).
- Nada de red en runtime salvo el CDN de GSAP que el scaffold ya trae
  (`cdn.jsdelivr.net/npm/gsap@3.15.0`); los assets propios van en `assets/`.

### 6.2 Tiempos reales en VM1 (medidos 2026-12-29)

| Paso | Tiempo en VM1 (956 MB RAM) |
|---|---|
| `init` (scaffold portrait) | segundos |
| `npm run check` | ~2-4 min (con 100 s muere por SIGTERM: usar `timeout 280`) |
| `npm run render` (5,76 s, 173 frames) | **1 min 31 s** (306 KB, screenshot capture, GPU por software) |

Warnings normalizados del check (no bloquean): watermark/líneas cerca del
borde inferior dentro de la *safe zone* de TikTok/Reels/Shorts y
`first_frame_empty` si el título entra recién a los 0,1 s. Corregirlos solo
si el video va a esas plataformas con UI encima.

### 6.3 Ejemplo real verificado: `videos/20261229-prueba-hyperframes/`

Creado, chequeado y renderizado el 2026-12-29 en VM1:

- Guión: “Tres errores al cobrar. El primero: no decir el precio de una vez.”
  → voz Edge TTS `es-AR-ElenaNeural` (`assets/voz.mp3`, 5,76 s).
- Composición: barra acento que se dibuja, título con blur-in, “El primero:”
  en acento a los 2,2 s, bajada explicativa a los 3,2 s, watermark.
- `npm run check` → **passed** (0 errores; warnings de safe-zone/primer frame).
- `npm run render` → `renders/20261229-prueba-hyperframes_2026-12-29_23-30-27_b0a477cbb4be.mp4`
  (306,5 KB, 5,8 s). Copiado a `salida/render-hyperframes.mp4`
  (313.902 bytes, SHA-256 `9769a2337035d92b473411869ddf76b2a069f950f6509b1b801c97b798c550b7`,
  idéntico en VM1 y sandbox).
- Validado con `ffprobe`: h264 1080×1920 + aac, 5,766667 s. Frame a los 3 s
  mirado en vivo: molde aplicado, sin recortes laterales.

Las opciones con cuenta (HyperFrames Studio / cloud render) están en el repo:
https://github.com/heygen-com/hyperframes (guías en
https://hyperframes.heygen.com). Este proyecto **no** requiere cuenta para el
pipeline liviano de §4–§5.

Entrega por Telegram Inbox (flujo `html-vid`, solo si se pide): el bot
`@vm1_oracle_bot` envía archivos de `/home/ubuntu/inbox/telegram/files/`
con el comando `/send <nombre>.mp4` (máx. 50 MiB). Detalle completo en la skill
`html-vid` citada arriba; no repetir tokens ni tocar el bot sin autorización.

---

## 7. Whisper (subtítulos automáticos) — estado honesto

El Reel usa Whisper para sacar subtítulos del audio. En esta fábrica quedó
**documentado pero NO instalado**: los intentos de instalar
`faster-whisper`/`openai-whisper` en el sandbox explotaron el espacio
temporales (modelos de cientos de MB) y el proceso murió sin transcribir.

Lo que sí funciona hoy, sin Whisper:

- **Subtítulo desde la propia voz generada**: Edge TTS entrega `voz.vtt` con
  tiempos por frase; de ahí se deriva el `.srt` que se quema (§4.6 paso 5).
  Como el audio *dice* el guión, el subtítulo coincide palabra por palabra.
- **Subtítulo desde el guión** (modo `--sin-voz` o fallback): una línea SRT
  con todo el texto.

Para transcribir un **audio ajeno** (un Reel, una nota de voz) hace falta
Whisper de verdad. Opciones de repo, en orden de livianez:

1. **API de Whisper** (OpenAI): https://github.com/openai/whisper (MIT) —
   requiere clave; el audio sale a un proveedor externo.
2. **faster-whisper** (local, CTranslate2): https://github.com/SYSTRAN/faster-whisper
   — modelo `tiny`/`base` en CPU; en VM1 (956 MB de RAM) es riesgoso.
3. **whisper.cpp** (local, liviano): https://github.com/ggml-org/whisper.cpp
   — el más apto para una VM chica.

Hasta elegir e instalar una, **no** afirmar que transcribe audios ajenos.
La transcripción del Reel original se hizo leyendo los subtítulos quemados
en pantalla (`yt-dlp` + frames con FFmpeg), no con Whisper.

---

## 8. Links de referencia (todos verificados 2026-12-29)

| Qué | Link |
|---|---|
| Reel original (@realgrowth.pro) | https://www.instagram.com/reel/DhbcECixfZg/ |
| HyperFrames (repo) | https://github.com/heygen-com/hyperframes |
| HyperFrames (guías/docs) | https://hyperframes.heygen.com |
| FFmpeg (descarga oficial) | https://ffmpeg.org/download.html |
| Whisper (OpenAI) | https://github.com/openai/whisper |
| edge-tts (paquete PyPI) | https://pypi.org/project/edge-tts/ |
| edge-tts (repo) | https://github.com/rany2/edge-tts |
| yt-dlp (solo investigación) | https://github.com/yt-dlp/yt-dlp |
| ElevenLabs (voz alternativa del Reel) | https://elevenlabs.io |

---

## 9. Problemas conocidos / límites

- **El pipeline liviano no anima**: produce fondo de color + título + subtítulo
  quemado + voz + watermark. Es un video válido y publicable, pero sin
  movimiento. La animación rica es la ruta HyperFrames de §6 (ya probada con
  `videos/20261229-prueba-hyperframes/`; cada pieza nueva sigue esa ruta).
- **Una sola voz en todo el video**: Edge TTS con una voz por corrida. Cambios
  de voz por frase requieren guiones por separado y mezcla manual.
- **El título se corta a 110 caracteres** y en líneas de ≤34: guiones largos
  muestran solo el comienzo como título (el texto completo va en el subtítulo
  y en la voz). Ajustar en `partir()` dentro de `render.py` si se quiere más.
- **Sin música ni SFX**: el Reel tampoco los trae; agregarlos es trabajo manual
  con FFmpeg (`-i musica.mp3` + mezcla) o con HyperFrames.
- **RAM de VM1 (956 MB)**: renders largos o `whisper` local pueden morir.
  Videos de ≤30 s con `-preset ultrafast` entran bien (probado: 5,76 s).

---

### Subtítulos quemados: SIEMPRE (regla desde 2026-12-30)

Pedido de Claudio tras ver el primer render de Actions sin subtítulos
(message_id 217): **todo video lleva subtítulos quemados por frase**. Los
títulos grandes de la composición no reemplazan al subtítulo.

- Fuente de verdad: el **VTT de la voz** (`assets/voz.vtt`, lo genera Edge TTS
  desde el guión). Cada bloque VTT = una frase = un cambio de subtítulo.
- Implementación en HyperFrames: contenedor `#subs` (track propio, ej. 20)
  con una *pill* inferior centrada (`bottom: 230px`, fondo oscuro con borde
  de acento, máx. 2 líneas, 52 px). El timeline hace `tl.set("#subpill",
  {innerHTML: ...}, t_start)` en cada tiempo de inicio del VTT, con la
  **palabra clave de la frase en `<span class="hl">`** (color acento).
- Verificado en vivo (corrida 52765331976, commit `e19d411`): check passed,
  render ~1 min, `sendVideo` ok (message_id 218, 1.877.137 bytes,
  1080×1920). Frame a los 3,5 s mirado: subtítulo visible abajo con
  “primero” y “precio” en acento, sin recortes.
- La ruta liviana (FFmpeg) ya quema subtítulo desde el `.srt` derivado del
  VTT (§4): mismo criterio, dos motores.

## 10. Historial de verificación

| Fecha | Qué se probó | Resultado |
|---|---|---|
| 2026-12-29 | Guión de ejemplo en sandbox (FFmpeg 7.1.6) | MP4 1080×1920, 5,76 s, 189 KB, frame mirado en vivo |
| 2026-12-29 | FFmpeg instalado en VM1 (`apt install ffmpeg`) | 4.4.2, con libx264/drawtext/subtitles |
| 2026-12-29 | Mismo guión en VM1 (`~/projects/fabrica-de-videos`) | MP4 1080×1920, 5,767 s, 189.194 bytes, exit 0 |
| 2026-12-29 | HyperFrames init+check+render en VM1 (`videos/20261229-prueba-hyperframes`) | CLI 0.10.82; check passed; MP4 animado 1080×1920, 5,77 s, 313.902 bytes (SHA `9769a233…`), 1m31s de render |
| 2026-12-29 | Render corregido sin watermark + fondo animado (CSS/GSAP) | MP4 1080×1920, 5,77 s, 1.856.807 bytes (SHA `d9de0c00…`), 4m24s; frame 3 s verificado sin marca |
| 2026-12-29 | Workflow Actions `render-telegram.yml` escrito (render en Actions → Telegram, sin VM1) | Revisado a mano; falta publicar repo + cargar secrets para probarlo en vivo |
| 2026-12-30 | Actions → Telegram en vivo (corrida 52764518878) | Render ~1 min en Actions; `sendVideo` ok (message_id 217, 1.871.260 bytes). Fix previo: ffmpeg no viene en `ubuntu-latest` (`41bb065`) |
| 2026-12-30 | Subtítulos quemados por frase en HyperFrames (corrida 52765331976) | Pill inferior desde el VTT; `sendVideo` ok (message_id 218, 1.877.137 bytes); frame 3,5 s verificado |
| 2026-12-29 | Whisper/faster-whisper local | ❌ no instalado (espacio/RAM); ver §7 |


## 11. Sin watermark y fondo visual (2026-12-29, pedido de Claudio)

- **Watermark eliminada**: `molde/marca.json` quedó con `"watermark": ""` y la
  composición ya no incluye el elemento `#wm` ("Claudio Maza" abajo a la
  derecha). El pipeline liviano ya salteaba el watermark si estaba vacío.
- **Por qué el primer video era “solo texto”**: la composición HyperFrames de
  prueba solo tenía fondo plano (`--ground` sólido), barra, 3 líneas de texto
  y el audio. No había ningún asset visual (ni imagen, ni video de fondo, ni
  formas animadas de fondo): lo que se movía era solo la entrada del texto.
  HyperFrames renderiza texto+formas con la misma fidelidad; la diferencia es
  de contenido, no de motor.
- **Corrección aplicada**: fondo animado 100% generado por CSS/GSAP en la
  composición (sin archivos externos): gradiente oscuro con dos resoles de
  acento, 3 orbes difuminados con deriva lenta, 2 anillos (uno punteado que
  gira), grilla con máscara radial, viñeta y el número `03` grande en acento.
  Todo `seekable` (la deriva corre en un tween `ease:"none"` de 0→5,76 s).
- **Lección de contraste**: el `03` decorativo empezó en `rgba(255,176,32,.16)`
  y el check lo reprobó (1.37:1, necesita 3:1). Subido a `rgba(255,190,70,.55)`;
  check aprobado 15/15.
- **Render corregido** (VM1, 2026-12-29 23:48): 1,8 MB, 5,77 s, **4m24s**
  (más lento que la versión plana: 1m31s — más capas animadas por frame).
  Archivo: `renders/20261229-prueba-hyperframes_2026-12-29_23-48-16_e6bb72cd1ed1.mp4`,
  copiado a `salida/render-hyperframes.mp4` (1.856.807 bytes, SHA-256
  `d9de0c00fbdea710af1f633e666d8b8492c2bf84ba5bc4165a69185759f2a74a`,
  idéntico en VM1 y sandbox). Frame a los 3 s verificado en vivo: fondo
  visible, texto centrado, **cero marca de agua**.


## 12. Render en GitHub Actions → Telegram (flujo principal, sin pasar por VM1)

Decisión de Claudio (2026-12-29): renderizar en GitHub Actions y entregar el
video en Telegram, así **VM1 no se llena de archivos multimedia** y el video
queda guardado en Telegram. La pieza ya probada ahí en VM1 sigue siendo el
respaldo liviano (§6); el canal de entrega usado hasta ahora (`/send` vía
inbox de VM1) queda como ruta alternativa, no principal.

> **Aclaración honesta sobre “almacenamiento ilimitado”**: Telegram no tiene
> cuota de disco para el usuario, pero cada archivo que un bot sube por la
> Bot API tiene límite de **50 MB** (`sendVideo`, doc oficial
> core.telegram.org/bots/api). Un MP4 de 1080×1920 de pocos minutos pesa
> ~2–5 MB/min: entra cómodo. Si un día supera 50 MB, el workflow lo detecta,
> falla con mensaje claro y no envía nada — hay que recomprimirlo.

### Qué hace el workflow (`.github/workflows/render-telegram.yml`)

1. Se dispara a mano (`workflow_dispatch`) con el **slug** del video
   (`videos/<slug>/`) y un caption opcional.
2. Valida que existan los dos secrets (si falta alguno, corta con error claro).
3. `checkout` en `ubuntu-latest` (2 vCPU/8 GB privado, 4 vCPU/16 GB público).
4. `npm ci` (o `npm install` si no hay lockfile) en la carpeta del video.
5. `npm run check` → `npm run render` (HyperFrames).
6. Valida el MP4 con `ffprobe` y chequea que no supere 50 MB.
7. Sube el MP4 como **artefacto** (respaldo temporal, retención 90 días).
8. Envía el video por `sendVideo` al chat configurado (respuesta `"ok":true`).

El artefacto es respaldo, **no** el archivo permanente: el video queda en
Telegram. La carpeta `videos/<slug>/` del repo solo guarda lo liviano
(`index.html`, `guion.txt` y `assets/voz.mp3`); el MP4 en `renders/` se
genera en el runner efímero, se envía a Telegram y no se commitea.

### Qué tenés que cargar vos (una sola vez, nunca por chat)

Repo → **Settings → Secrets and variables → Actions → New repository secret**:

| Secret | Valor | De dónde sale |
|---|---|---|
| `TELEGRAM_BOT_TOKEN` | token del bot `@vm1_oracle_bot` | @BotFather → `/mybots` → [@vm1_oracle_bot](https://t.me/vm1_oracle_bot) → API Token. Es el mismo token que ya usa el bot en VM1. |
| `TELEGRAM_CHAT_ID` | `963787724` (tu id numérico) | Ya verificado en esta cuenta: @claudiomaza, id 963787724. **No** pongas `@claudiomaza`: la API acepta username solo si el bot ya tuvo conversación, pero el id numérico no falla nunca. |

**No me pases el token por chat.** Lo cargás vos en la pantalla de secrets de
GitHub; nadie (ni yo) lo lee de ahí — solo lo usa el workflow en tiempo de
corrida. Si el token alguna vez se filtra por cualquier lado, se revoca en
@BotFather (`/revoke`) y se genera uno nuevo en el mismo lugar.

### Cómo dispararlo después

GitHub → repo → **Actions → “Render + Telegram” → Run workflow** → slug
(ej. `20261229-prueba-hyperframes`) → Run. En 2–5 min el MP4 llega a tu chat
con el bot, con caption. VM1 no se entera (cero disco, cero RAM).

### Estado

- Workflow escrito y revisado a mano; **repo publicado** 2026-12-30:
  https://github.com/claudiomaza/fabrica-de-videos (público, `main` = `535425f`).
  Los dos secrets ya están cargados y probados en vivo (ver abajo).
  https://github.com/claudiomaza/fabrica-de-videos — secrets cargados y flujo probado.
- **PROBADO EN VIVO 2026-12-30** (corrida 52764518878): con los dos secrets
  cargados, Actions renderizó en ~1 min (vs 4m24s en VM1) y Telegram aceptó
  el `sendVideo` (`{"ok":true}`, message_id 217, archivo
  `20261229-prueba-hyperframes_2026-12-30_13-57-11_a71fa3d6ca6c.mp4`,
  1.871.260 bytes, 1080×1920). Trampa encontrada: `ubuntu-latest` **no trae
  ffmpeg** — el workflow instala ffmpeg antes del render (commit `41bb065`).
- Comparación de fondo: en VM1 el clip de prueba con fondo animado tardó
  **4m24s** con 956 MB de RAM; en Actions el runner tiene 8–16 GB, así que el
  render debería bajar a 30–90 s (más ~1–3 min de arranque). Repo público =
  minutos gratis; privado = 2.000 min/mes en el plan Free.
- Entrega anterior por VM1 (respaldo, probada 2026-12-29): archivo copiado a
  `/home/ubuntu/inbox/telegram/files/fabrica-20261229-prueba-hyperframes.mp4`
  (1,8 MB ≤ 50 MiB) y enviado con `/send` al `@vm1_oracle_bot` desde
  `telegram-cli`; el bot respondió con el documento + “Envié 1 archivo(s)”.

## 13. Pipeline extendido: captura real -> modelo animado (sin Blender, 2026-12-30)

Decisión del usuario: **sin persona en cámara**. Formato objetivo: comparativa antes/después con captura real animada (ejemplo de referencia: “tablas en mobile”: a la izquierda la tabla de escritorio ilegible, a la derecha tarjetas mobile legibles).

Ruta en GitHub Actions (`ubuntu-latest` público: 4 CPU / 16 GB / 14 GB disco, gratis):

1. Capturas reales aportadas por el usuario (antes/después), guardadas como assets del video en `videos/<fecha>-<slug>/assets/`.
2. **Three.js** (npm, dentro de la composición HyperFrames): teléfono 3D con la captura como textura de pantalla; rotación, inclinación y zoom seekable con GSAP. Pantalla plana y legible = ideal para comparativas.
3. **Sculta** (opcional): modela teléfono/cuarto isométrico y exporta GLB para Three.js. No renderiza.
4. **Blender excluido** por decisión del usuario: no instalar ni usar en la fábrica. (Si algún acabado fotográfico lo exigiera, se avisa antes y se decide aparte.)
5. HyperFrames compone carteles, comparativa lado a lado, subtítulo por palabra (karaoke) y voz (Edge TTS) alrededor del modelo.

Molde reusable a crear: “comparativa de capturas” (teléfono Three.js inclinado + tarjeta antes/después + karaoke). Sirve para tablas mobile, app genérica vs pulida, Nginx y Homepage.

## 14. Stack ampliado evaluado (2026-12-30): yt-dlp, faster-whisper, ComfyUI, explainroo

Piezas propuestas por Claudio para sumar a la fábrica. Evaluación honesta, pieza por pieza:

| Pieza | Qué suma de verdad | Dónde corre | Veredicto |
|---|---|---|---|
| yt-dlp | Bajar reels/Shorts que funcionan y estudiar cada plano (copiar formato, no contenido protegido) | PC / VM1 / Actions (no meter videos ajenos al repo) | SUMAR ya: es la herramienta de estudio |
| faster-whisper | Voz->texto con timestamps por palabra (`word_timestamps=True`, modelo small CPU int8) para karaoke y para transcribir audios ajenos | CPU: PC, VM1 o Actions. En VM1 entra con modelo tiny/small (antes explotaba por RAM/disco con whisper completo) | SUMAR: cierra el karaoke y el subtítulo desde audio real |
| ComfyUI | Fotos/fondos con IA (modelos locales) para ilustraciones por escena | **NO_MAXIMO**: la única PC del usuario es un Celeron N4020 con Intel UHD 600 integrada (~128 MB reportados, memoria compartida): sin GPU útil. NO en VM1 (956 MB) ni en Actions (sin GPU) | **NO registrar como dependencia necesaria** (decisión 2026-12-30). Queda como fuente externa opcional/futura si hubiera GPU; hoy la fábrica debe funcionar sin ComfyUI |
| explainroo | Kit completo script->escenas->voz->timing->MP4 (Kokoro + Whisper + Chrome/Rough.js + ffmpeg), con `record` de la app real y check/verify de videos ajenos | PC con Node+Chrome (~100 MB primera vez); también usable en Actions con más setup | SUMAR como molde/rival: su look de “grabación de la app real con puntero y zoom a la narración” calza con el formato comparativa/captura; HyperFrames sigue siendo el motor principal de la fábrica |
| FFmpeg | Amarre final, cortes, extracción de frames/audio | Ya está (Actions lo instala; VM1 4.4.2) | Ya incluido |

Notas:
- faster-whisper `word_timestamps` son estimaciones: para karaoke ajustado, el timing de Edge TTS (WordBoundary) es más exacto cuando la voz es sintética nuestra; faster-whisper brilla con voz humana/ajena.
- ComfyUI **no** es dependencia de la fábrica: la PC del usuario (N4020/UHD 600) no puede correr difusión en tiempo razonable y VM1/Actions no tienen GPU. Si alguna vez hay GPU, ComfyUI podrá generar assets locales; mientras tanto los assets visuales vienen de: SVG/CSS/Sprites en HyperFrames, capturas reales, ilustraciones generadas por servicios en la nube (p.ej. el generador de imágenes de Zapia, que corre del lado del servicio) y se versionan en `assets/`.
- Requisitos duros de la fábrica (sin GPU): Node + HyperFrames/Three.js + FFmpeg + Edge TTS. yt-dlp = herramienta de estudio; faster-whisper = opcional para karaoke desde audio ajeno; explainroo = auxiliar opcional.
- explainroo y HyperFrames se solapan: explainroo = estudio rápido dibujado a mano/record-app; HyperFrames = molde de marca con captura->Three.js. No migrar la fábrica; tomar de explainroo el `record`/`check`/`cut` como herramientas auxiliares.

## 15. ¿Correr todo en GitHub Actions? Estrategia de forks y pinning (2026-12-30)

Pregunta de Claudio: ¿puede correr todo el stack en Actions? ¿qué pasa si enlaces/repos caen? ¿forkear y actualizar cada tanto?

### Qué puede correr en Actions hoy (runner público 4 CPU/16 GB/14 GB, sin GPU)

| Pieza | ¿En Actions? | Cómo |
|---|---|---|
| HyperFrames + Three.js + FFmpeg | SI (ya probado) | npm ci + step ffmpeg |
| Edge TTS (voz+timmings) | SI | pip install edge-tts |
| yt-dlp | SI | pip/yt-dlp release; sin versionar videos ajenos |
| faster-whisper small CPU | SI, con cache | pip install faster-whisper; modelo small int8 se cachea con actions/cache (descarga ~500 MB la primera vez) |
| explainroo | SI con setup extra | npx explainroo; instala runtime npm + modelos HF (~100 MB+) y usa Chrome headless; viable pero suma minutos por corrida |
| ComfyUI | **NO** | Sin GPU: modo --cpu es impracticable para imagen; y los modelos pesan GB. Corre solo en la PC del usuario con GPU; los PNGs resultantes se versionan como assets |

### Riesgo “se cae un repo/enlace” y mitigación

- Un workflow que hace `pip install yt-dlp` o `npx explainroo` sin versión fija depende de PyPI/npm/HuggingFace en cada corrida: si cae el registro o sale una versión rota, la corrida falla sin que toquemos nada.
- Mitigación estándar (sin forks): **pinear versiones exactas** en requirements/package-lock y cachear modelos/descargas con `actions/cache`. El workflow queda reproducible aunque mañana cambie el upstream.
- Forkear todo SOLO protege contra repo borrado/renombrado, no contra API caída. Y cada fork suma mantenimiento (sync por release, como ya hacemos con fork-release-sync).

### Recomendación

1. **No forkear el stack entero.** Pinear versiones + cache en Actions ya da el 90% de la robustez.
2. **Forkear solo si una pieza es crítica y su repo es chico/inestable** (ej. un molde o una plantilla propia), o si necesitás parchear algo. Para tools maduras (yt-dlp, faster-whisper, ffmpeg, HyperFrames) el pin+cache alcanza.
3. **ComfyUI nunca en Actions ni como dependencia necesaria**: sin GPU disponible (PC N4020/UHD 600, VM1 y Actions sin GPU). Los assets por IA, si se usan, se generan en la nube y se versionan; la fábrica consume PNGs, no genera difusión localmente.
4. Si mañana un enlace cae, el plan B es cambiar el pin a una versión anterior en cache o espejar ese binario/modelo puntual en el repo (binario chico sí; modelos de GB no, van a cache/releases).

