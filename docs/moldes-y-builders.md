# Moldes y builders — registro de la fábrica

Un molde = tipo de video. Cada molde tiene SU builder (mismo contrato:
lee el mapa JSON, valida y nunca inventa medidas). Este registro dice qué
builder consume cada molde y dónde vive.

| Molde | Builder | Lee | Estado |
|---|---|---|---|
| Pizarra matemática secuencial | `tools/build-from-mapa.py` | `mapa_v4` + `assets/wordtimings.json` | Vigente — Gauss v21 (rough-notation + morph propio) |
| Mundo 3D persistente / mecanismo | builder Three.js seekable por video (`videos/<slug>/`) | `storyboard.json` del video | Nelito v4 auditado; Cyberom pendiente de decisión |
| Historia ilustrada 2D+3D | builder por molde en `videos/<slug>/` | `storyboard.json` del video | Motivamente v4 2D+3D auditado |
| Sprite-stacking / HD-2D | builder propio sobre `libs/ply2d-fork/` (fork seekable) | mapa del molde (a definir) | Técnica probada (slug `20270101-ply2d-prueba-60`), sin molde aún |

## Bases comunes (invariantes de todo molde)
1. Referencia medida, no copiada (protocolo reverse v12/v14).
2. `storyboard.json`/mapa como fuente de verdad — ver `docs/especificacion-mapa-json.md`.
3. Guion y voz propios por planos; `wordtimings.json` es el reloj real.
4. QA en dos niveles: snapshot en beats + diff temporal entre frames.
5. Render solo por GitHub Actions → Telegram (sin bajar el MP4 al sandbox).
6. Aprendizajes registrados en `storyboard.md` y `docs/aprendizajes.md`.

## Librerías (fuente única en `libs/`)
- `libs/rough-notation/` — adoptada (Gauss v19b).
- `libs/ply2d-fork/` — fork mínimo seekable, apto como técnica.
- `techniques/morph-propio.md` — receta sin librería (sustituye a torph descartado).

## Skills (fuente canónica en `skills/`)
- `skills/html-vid/` — método por etapas + bundle oficial de HyperFrames.
- `skills/motion-video-forense/` — criterio de movimiento.
- `skills/diseno-video-experto/` — criterio UI/UX para video vertical.
