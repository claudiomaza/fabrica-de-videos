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

## Librería de moldes prediseñados — `libs/moldes/` (2027-01-02)

Componentes SVG parametrizados (contorno negro 6px, flat, lienzo 720×1280) relevados de los reels DhVsNFtB2AX / DhseZp-Byvm / DhsfMI1BlbQ / DhnmE5fBzOp. Fuente única: `libs/moldes/build-moldes.py` → genera `moldes.svg` + `moldes.json` (catálogo con rig, origen y descripción). Los builders los consumen por id (`comp-<id>`) o instanciando la función con params desde el mapa JSON de cada video.

| Componente | Tipo | Origen | Uso típico |
|---|---|---|---|
| host-corona | persona (rig completo) | DhVsNFtB2AX | Host persistente que abre/cierra a cámara |
| joe-glasses | persona (rig completo) | YOU | Espectador con anteojos/hoodie |
| stickman | persona hueso-simple | DhseZp-Byvm | Protagonista en ambientes completos |
| abuela | persona | DhnmE5fBzOp | Personaje secundario cálido |
| paleta-kawaii / virus-kawaii / organo-kawaii | objeto-personificado | DhnmE5fBzOp | Anatomía/ciencia con cara (garganta, virus, paleta) |
| sillon / casa / supermercado / globo-terraqueo | objeto | varios | Ambientes y objetos-firma reutilizables |
| chat-bubble / sol-pantalla | objeto | DhVsNFtB2AX | Mensaje en pantalla / sol gráfico |

### Estilo de videos registrado

- Vertical 720×1280@30; trazo negro grueso, colores planos, sombra de contacto bajo el protagonista.
- Un **ambiente completo por plano** (living, supermercado, casa, librería): nunca mundo continuo ni cámara por bandas (regla v7 Kola/YOU).
- **Host persistente** opcional que habla a cámara (corona/anteojos) o stickman hueso-simple como protagonista según el tema.
- **Data-viz**: objeto-firma + número grande + barra (molde DhsfMI1BlbQ).
- **Objetos personificados** con cara kawaii para ciencia/anatomía (molde DhnmE5fBzOp).
- Frase central única por plano (2 líneas, activa blanca/dorada); la palabra clave se dice en su beat exacto.
- Voz: UNA por video (ver nota de voces abajo).

### Nota de voces (pedido de Claudio, 2027-01-02)

**Las voces del inicio eran mejores que las recientes.** Las primeras generaciones (Edge TTS por escena, sin rate forzado, con pausas naturales de la puntuación) sonaban más expresivas que las últimas (rate -8% + realineación por WordBoundary). Antes de generar voces nuevas: test A/B de UNA escena (voz inicial vs reciente) y decidir por escucha, no por LUFS. Asentado en `libs/moldes/moldes.json > nota_voces` y `docs/aprendizajes.md`.
