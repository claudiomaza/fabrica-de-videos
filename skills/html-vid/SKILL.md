---
name: html-vid
description: "Create prompt-driven videos with HyperFrames, validate the layout locally, render them in GitHub Actions (public repo fabrica-de-videos) and deliver the MP4 by Telegram. Use when the user asks to make, animate, recreate, render or send a video from a brief, a script or a reference video, especially in HyperFrames portrait format, or when they mention the fabrica de videos / GitHub Actions render."
metadata:
  presentation:
    title: Video desde un prompt
    description: Arma guion y animacion con HyperFrames, valida local y renderiza en GitHub Actions entregando por Telegram
    what_it_does:
      - Convierte un brief o video de referencia en guion y composicion animada
      - Valida el layout antes de disparar el render
      - Renderiza en GitHub Actions y entrega el MP4 por Telegram
    try_asking:
      - Hace un video de lanzamiento
      - Anima este concepto en 10 segundos
      - Recrea este estilo con otro guion y otra voz
---

# html-vid — método de construcción (refactorizado 2026-12-31)

Construir videos con HyperFrames: la IA arma guion, voz y animación; GitHub Actions renderiza y entrega por Telegram. Esta skill está organizada por **mi manera de construir** (la que funcionó en las reproducciones fieles del 31/12 tras el fracaso de la batería): cada etapa tiene su diagnose obligatorio y su gate. El conocimiento histórico (reverses, referencias, moldes) quedó al final como anexo — se consulta, no se sigue de memoria.

**Principio rector:** el render obedece el código pero no entiende el sentido. El check técnico valida solapes/contraste; el gate visual (snapshot → MP4 auditado) valida sentido. Sin gate visual, un video no se da por cerrado.

## Etapas con diagnose (orden obligatorio)

### Fuente de verdad obligatoria: storyboard.json por ilustración (corrección del usuario 2027-01-01)
Antes de codificar un solo plano, el video tiene `storyboard.json` (uno por video, junto a `storyboard.md`): **por cada ilustración/plano** declara, en datos y no en prosa:
- `guion_instruccion`: que debe decir/explicar ese plano en una frase (es la instrucción que el builder traduce a guion hablado).
- `voz_esperada`: el texto hablado tentativo del plano (luego se mide con `wordtimings` tras generar la voz; jamás se estima a ojo).
- `elementos[]`: cada elemento HTML/SVG/3D del plano con su `pos` en píxeles del lienzo (720x1280 o el de la referencia: `x`,`y`,`w`,`h` o `cx`+`y`), su tipo y su descripción visual breve.
- `animaciones[]` o `entra_con_palabra`: con qué palabra-ancla entra/actúa cada elemento (se resuelve ESTA palabra contra `wordtimings`; si no existe en la voz, se reescribe el guion, no se inventa el instante).
- `capas_persistentes[]`: lo que vive en todos los planos de ese molde (fondo, timeline, cubo-esquina...) con su posición.
- `tipografia{}` y `paleta{}` (bloques globales, una vez por video): font_px/peso/color de CADA clase de texto (título de paso, celda de matriz, operación, chip) y el hex de cada rol (incógnitas, filas, ceros nuevos, bordes). Lo que no está en `paleta` no se tiñe a ojo en el código.
- `spec{}` por elemento (cuando aplica): dimensiones concretas más allá de `pos` — `card_px{w,h}`, `celda_px{w,h}`, `corchete_px`, `badge_px`, `chip_px`, `gap_px`, `nodo_r_px` (también `grid` y `filas_ops`/`cols` cuando es una grilla/matriz). La matriz de Gauss lleva su caja completa en `matriz_spec` (caja px + celda px + separador de columna de términos + corchetes).
- Regla de completitud (corrección del usuario 2027-01-01): el JSON incorpora TODO aspecto o dimensión que el constructor necesite para recrear sin improvisar — tipografías, celdas, badges, z-order de capas persistentes (`capas_persistentes[].spec`: grilla de fondo, radios/opacidades de la timeline). Si al codificar falta una medida, se agrega al JSON PRIMERO (con su diagnose) y después al código; jamás se inventa la medida en el builder.
**Diagnose de origen embebido:** un JSON que solo trae `pos` fuerza al constructor a inventar tamaños de celda, fuentes y chips en el código — exactamente el ciclo de adivinación que el JSON vino a cortar (Nelito v1-v4).
El builder consume el JSON: posición/tamaño/timing salen del archivo, no de la cabeza del constructor. Validado en `20270101-gauss-3x3-reverse-60/storyboard.json` (pizarra Gauss 3x3, 7 planos con pos en px). Un plano sin entrada en el JSON no se construye; una posición que no está en el JSON no se improvisa en el código.
**Diagnose de origen (Nelito v1-v4):** los fallos en cadena (cámara al pistón, frazada, poses) vinieron de no tener la posición ni el beat escritos por plano: cada corrección era un ciclo de render a ciegas. Con el JSON, el encuadre y el ancla se auditan ANTES del render (en el papel) y el frame-real-en-el-beat confirma después.

### 0 — Planificación (antes de construir, decisión de Claudio 31/12)
- Pedir **imágenes de ejemplo/referencia** al usuario y **revisar el guion con él**; acordar la **secuencia de imágenes plano por plano** en el `storyboard.md`.
- **Sin HUD de capítulo superior por defecto** (`CAPÍTULO CAP n/3 · %`): duplica la palabra y ocupa arriba sin aportar. Solo entra si se acuerda en planificación.

### 1 — Guion
- Carpeta `videos/<AAAAAAAAMDD>-<slug>/` con `guion.txt` y `molde.txt` (un video = un molde).
- Una sola oración encadenada con comas, **sin `.`/`!`/`?` intermedios** (Edge TTS pausa ~1 s tras ellos; ni `?` inicial ni `:`). Estructura: hook con resultado/pregunta → tensión → reveal → 3-5 pasos → número que prueba → cierre con acción. Una idea por plano (~19 palabras habladas por escena).
- **Comas en enumeraciones (TTS)**: una enumeración larga sin comas la lea el TTS de corrido, sin respirar (dictamen de Claudio en Gauss v22: 'construir la matriz generar ceros escalonar…' sonaba pegado). Las enumeraciones de 3+ ítems llevan coma entre ítems (y antes de 'resuelve…' la coma de cierre) para que la voz haga las pausas naturales. Verificar siempre con el audio: si se escucha encadenado, faltan comas.
- El guion manda sobre el storyboard: cada frase es una unidad de subtítulo y cada palabra clave ancla un elemento visual.

### 2 — Voz (módulo congelado, no se toca salvo que rompa un gate)
- Edge TTS `es-AR-ElenaNeural` rate **−12%** (a Claudio no le gustó Tomás), `boundary="WordBoundary"` → `assets/voz.mp3` + `assets/wordtimings.json` (palabra/start/dur).
- **Diagnose de voz obligatorio:** medir silencios con `ffmpeg silencedetect` sobre la voz sola. Meta: 0 pausas internas >0,5 s. Si hay una >1 s, reescribir esa zona y regenerar (máx 2 intentos). Se acepta y se documenta **un** hueco ~1,1 s heredado del TTS por llamada.
- **Voz por PLANOS, no una sola llamada plana (correccion del usuario 31/12):** una llamada Edge TTS por escena, con prosodia propia por plano — alternar voces es-AR Elena / es-CL Catalina / es-MX Dalia / es-PE Camila, rate -4..0%, pitch -3..+2Hz segun emocion (clima +2Hz, tension -2Hz, cierre -3Hz). Concatenar con ffmpeg -threads 1 -f concat (con 19 inputs el filter_complex revienta hilos) recortando cada segmento a fin de ultima palabra +0,12s y gap fijo 0,25s; offsets de wordtimings = suma acumulada de keeps+gaps. Una sola codificacion final MP3 desde el WAV. Validado en Motivamente visual v3 (87 palabras, huecos solo entre escenas).
- **NUNCA concatenar voz repetida** para estirar duración (el atajo ×2 de la batería: rechazo explícito del usuario). Si falta duración, guion más largo y otra sola llamada.
- `DUR` de la composición = fin de última palabra + ~0,8 s de aire. Verificar con ffprobe.

### 3 — Storyboard por palabra (ANTES de codificar)
- Tabla palabra → instante (desde `wordtimings`, nunca a mano) → elemento → forma → etiqueta. Una idea por plano; el elemento entra **con su palabra**, acumula sin borrar.
- Buscar primero en la biblioteca propia `projects/fabrica-de-videos/pista-imagen/componentes/COMPONENTES.md` y en el registry oficial (ver Anexo). Solo se inventa lo que no existe.
- Registrar el diagnose de cada etapa en el `storyboard.md` del video (paper trail).
- **El storyboard manda en JSON:** `storyboard.json` (fuente de verdad de arriba) es la entrada del builder — `pos`, `elementos`, `entra_con_palabra` y `guion_instruccion` por plano. Si el JSON y el código difieren, el que manda es el JSON: se corrige el código o se corrige el JSON (y se deja el diagnose), nunca se deja la diferencia silenciosa.

### 4 — Composición (recetas probadas)
- HTML seekable: raíz `data-composition-id="main"` con lienzo y fps **exactos de la referencia**, clips con `class="clip"` + `data-start`/`data-duration`/`data-track-index` distinto, GSAP timeline pausada en `window.__timelines["main"]`. Sin `repeat:-1`, timers, red ni `Math.random()` sin semilla.
- **Audio siempre desde el builder:** `<audio id="voice" class="clip" data-start="0" data-duration="DUR" data-track-index="30" src="assets/voz.mp3" data-volume="1">` **dentro** de `#root`. (La batería salió muda porque el builder nunca lo insertó: el snapshot no lo detecta.)
- **Subtítulo congelado (solo cuando el molde no trae frase central):** una `#subs` (`data-track-kind="captions"`), píldoras de 5-6 palabras **ABSOLUTAS con alto fijo** dentro de `#subs` (en flujo crecen hacia arriba y el check marca `content_overlap` contra todo), frase completa ≤2 líneas, `overflow:visible`, sin escala, **una sola activa** por ventana, hold 0,15 s con apagado estricto **antes** del siguiente encendido (ocultar ≤ siguiente visible −0,01), tweens de palabra de 0,001 s (con 0,08 s se ven translúcidas en render frame a frame). `bottom:250px` en 1280 (nada con texto por encima de ~870-900 px si vive hasta el final).
- **Nunca tweens de `visibility`/`autoAlpha` sobre elementos con `class="clip"`** (`gsap_animates_clip_element`): pancartas, número físico y CTA van como **clips temporizados disjuntos** con su propio `data-start`/`data-duration`, sin tocar visibility.
- **Franja inferior exclusiva** para el subtítulo; ningún elemento visual con texto ahí. Zona segura 90% acción / 80% título. Sellos/carteles **dentro** del contenedor de su escena, nunca bajo una `<img>` escalada por cámara ni pisando la franja.
- `fromTo` con `opacity:0→1` deja el elemento **invisible hasta su instante**: si debe verse desde el inicio, `set` en 0 (el año dorado de Motivamente).
- Cámara con causa: `scale`/`x`/`y` sobre un **wrapper interior**, nunca sobre el clip temporizado; eases por rol (`power2.inOut` cámara, `expo.out` llegada). Three.js seekable: cámara/poses como **función de t** sobre un objeto state con `onUpdate`, sin zoom invasivo (la cámara queda donde el código dice, tal cual).
- **Nunca doble karaoke** (titular palabra-por-palabra + subtítulo abajo = rechazo): una sola capa de lectura activa. **Decidir la capa de lectura desde la referencia, no desde el molde genérico**: si el original manda con frase central (Motivamente/Eitan), esa frase ES el subtítulo — activa en dorado subrayado, pasadas en blanco hueso/gris, y **no se agrega píldora abajo** (v1 falló justo por duplicar). La píldora congelada de abajo solo va cuando el molde no tiene frase central propia.
- **Auditoria por beats, no solo por snapshot (leccion del reverse Nelito1 v2-turno 2027-01-01):** el snapshot por defecto mira 0 s/2 s y el final (44.95 s); los beats de accion quedan FUERA y un punch-in fallido pasa el check tecnico sin que se note (en Nelito v2, el piston dorado en su palabra-ancla `piston` 10.96s quedo fuera de cuadro con la camara demasiado cerrada y el dormir quedo tapado por la frazada vista de frente: el check dio 0 errores). Regla: despues de cada render, extraer y MIRAR frames del MP4 en CADA palabra-ancla del storyboard (wordtimings), no solo inicio/medio/fin; si un herraje/accion no se lee en su beat exacto, corregir el encuadre (camara mas abierta / lateral) aunque el check este en verde. El gate valido es frame-real-en-el-beat.
- **Punch-in a un herraje: encuadrar el mecanismo entero, no el detalle (Nelito v3):** al acercar la camara a un piston/bisagra/engranaje, dejar SIEMPRE el vastago/cuerpo completo en cuadro durante todo su recorrido; un zoom que recorta el extremo convierte el beat clave en mancha oscura tras el subtitulo. Verificar en el frame del beat (no en el t=0) y, si el herraje sale del cuadro, abrir la camara antes que agrandarlo.
- **Herrajes articulados (piston/bisagra/brazo) como strut de 2 puntos, nunca rotacion estimada (Nelito v3->v4, frames 11.5s):** un piston de gas se modela entre sus DOS anclas reales (base fija en el gabinete -> punta anclada al marco movil, transformada por la rotacion del pivot) y se orienta con `quaternion.setFromUnitVectors(up, dir)`; el telescopado emerge de la distancia entre anclas. Una rotacion "que mas o menos sigue" apunta a cualquier lado: en Nelito v3 el vastago dorado quedo oculto tras el panel plegado y solo asomaba la punta negra tras el subtitulo, con el check en verde. Abrir la camara no rescata un herraje mal orientado: se corrige la geometria primero, el encuadre despues.
- **La frazada se define sobre el cuerpo rotado, no sobre la cama (Nelito v3->v4, frame 24.5s):** al acostarse, torso y piernas ocupan ejes distintos (el cuerpo rotado -90deg extiende torso a un lado y piernas al otro); una caja centrada en la cama cubre todo y lee como losa. Receta: frazada SOLO sobre las piernas (caja en la zona de piernas del cuerpo ya rotado), torso y cabeza libres sobre la sabana, sabana de la cama en tono neutro para que el color de la frazada marque solo lo cubierto. Verificar en el frame del beat `acuesta` que se distingan cabeza, torso y frazada como tres zonas.
- **Personaje durmiendo/acostado: de perfil y con la cabeza fuera de la frazada (Nelito v3):** la frazada cubre hasta la cintura (nunca sobre cabeza/torso); camara alta y lateral (perfil) para que se lea el cuerpo sobre la cama y la cabeza apoyada en la almohada. De frente + frazada entera = "hay una cama" pero no se lee "duerme" (falla silenciosa de Nelito v2, 24.5s: el maniqui quedo tapado casi entero). Capas: cama/sabana en tono neutro, frazada de color SOLO sobre el cuerpo, para que el contraste marque lo que duerme.
- **El texto es un recurso, no el mensaje (correccion del usuario 31/12):** la mayor parte del mensaje es VISUAL. Solo se dora/subraya la palabra-clave del plano en su beat (1-2 palabras); el resto de la frase transita en gris tenue como fondo. La ilustracion del plano debe entenderse sin leer: cada idea = una escena (violín roto/medalla con polvo = 'no hace falta talento'; amaneceres/checks = 'repetir todos los dias'; arco cruzado = 'nota torcida'; arco deslizandose = 'obedecio sin pensar'; escenario/auditorio = 'toca de memoria'; sendero de piedras = 'constancia aburrida' sin atajos; cajon con cinta dorada = 'guardalo'; puente de piedra = 'la forma te sostendra'). Si un plano solo se entiende leyendo, la ilustracion fallo: rehacerla antes que renderizar. Jerarquia: ilustracion grande (mitad inferior) > palabra-clave > frase de apoyo.
- **Iconografía de trazo**: setear `strokeDasharray/offset` sin animar el offset = icono invisible (falla silenciosa de Motivamente v2, corrida 53055072453). Receta: al cargar, `getTotalLength()` por path; en el tween de la palabra ancla, `tl.to(path,{strokeDashoffset:0,duration:1.1,ease:"none"})` — el dibujo se traza CON la frase, no aparece.
- **Badges numéricos bajo la frase, nunca sobre ella**: fila de badges a `top:~745px` en 720×900 (lejos de la frase que termina ~450px); el check marcó `text_occluded` con el badge 1962 a 505px tapando "personas" (corrida 53054848387). Frase a 58px/top 225px deja aire suficiente sin pisar iconos ni badges.
- Sin marca de agua (`watermark: ""`), sin marcas ajenas, sin persona real, **sin Blender, sin ComfyUI** (excluidos por decisión).
- Escenas dibujadas (historia): personaje como silueta/props SVG definidos una vez y reutilizados; **sin numeros/textos falsos** (solo los badges reales del guion); escenas **continuas sin huecos** (primera en t=0, ultima hasta DUR). Numero fisico y CTA **nunca tapan caras**. **NUNCA imagenes generadas** (solo SVG/GSAP/Three.js del stack).
- **Ilustraciones SOLO con el stack previsto (2D+3D), NADA de imagenes generadas (correccion explicita del usuario 31/12 20:50):** las escenas se dibujan en SVG/GSAP (siluetas, props, trazos sincronizados) y, donde suma profundidad, en Three.js seekable dentro de HyperFrames (puente de piedra con clave dorada que se coloca en su palabra). **Prohibido generate_image para las ilustraciones de los videos**: nada de que un modelo invente el arte. Si una escena SVG sale pobre, se mejora el dibujo por capas/poses/parallax, no se reemplaza por imagen generada. Validado en Motivamente 2D+3D v4 (9 SVG + puente Three.js, MP4 auditado 32,5 s, -16,3 LUFS, run 53058749649).

### 5 — Snapshot QA en Actions (gate visual rápido)
- Push a `claudiomaza/fabrica-de-videos` (vía VM1 con su token, identidad `Claudio Maza`, verificar HEAD por API **antes** de disparar — un push fallido corre código viejo) y dispatch `mode=snapshot` con `at` en los instantes clave de cada elemento.
- Leer frames reales a dos niveles (completo + crop/`--zoom`): ¿entra el elemento con su palabra? ¿señala lo que nombra? ¿algo tapa caras o recorta la última línea? Una variable por ciclo (diagnose), re-verificando el **mismo instante**.
- **Diagnose por log antes que por conjetura**: si el check falla, bajar el log del run (`actions/runs/<id>/logs`, vía token de VM1) y buscar la línea `✗` (`text_occluded #id`, `content_overlap`) — el id nombra el par exacto que se pisa; corregir solo esa variable (corrida 53054848387 → 53055072453).
- El snapshot **no** incluye audio: da verde con un video mudo. Por eso el gate de entrega es el siguiente.

### 6 — Render + auditoría del MP4 (gate válido de entrega)
- `mode=render` (mismo workflow): check → render → loudnorm −16 LUFS → validación ffprobe → Telegram. Secrets solo en Settings del repo, nunca por chat.
- **Auditoría obligatoria del MP4 renderizado:** ffprobe de streams (video + **aac presente**), duración/frames, LUFS medido, y frames mirados (inicio/medio/fin + sheet denso del último cuarto). El snapshot ≠ MP4: hay defectos que solo se ven en el render (transiciones a mitad de tween, CTA bajo un panel).
- Informar siempre: archivo, duración, resolución, tamaño, SHA-256, corridas, y **defectos conocidos declarados**. Nunca dar por entregado sin confirmación.

## Flujo de entrega (resumen operativo)

1. Carpeta del video: `guion.txt`, `molde.txt`, `storyboard.md`, `index.html`, `package.json`, `hyperframes.json`, `meta.json`, `assets/{voz.mp3, wordtimings.json, escenas…}`.
2. Push vía VM1 (tar + SFTP + commit identidad Claudio Maza + push background + verificar HEAD por API). El sandbox no tiene node/git: la validación HyperFrames corre en VM1 o en Actions (hoy: **snapshot/render en Actions**; VM1 solo aloja el checkout y el token de push).
3. Snapshot QA → correcciones (una variable por ciclo) → render → auditoría MP4 → entrega automática a Telegram por el workflow.

## Límites

- Un único MP4 final salvo pedido expreso de versiones.
- No leer ni registrar tokens/secrets.
- No versionar videos ajenos descargados (yt-dlp solo para estudio de formato).
- Distinguir siempre: proyecto armado / snapshot pasado / render auditado / entregado.

---

## Anexo A — Moldes (elegir uno por video, registrar en `molde.txt`)

Todos comparten voz/subtítulo congelados, snapshot QA, auditoría de MP4, Actions→Telegram, sin persona, sin Blender, sin ComfyUI.

1. **Historia ilustrada** (Showpinart): escenas generadas continuas + banner de acto + número físico + SOLO karaoke abajo. Molde validado (v6 aprobada por Claudio: "es muy superior").
2. **Cuento stickman color pleno** (Poseidon): fondo de color por acto, banner amarillo de idea, personaje de palitos con poses, CTA final.
3. **Tutorial captura→modelo**: captura real → modelo animado Three.js + comparativa antes/después.
4. **Explainer motion-graphics / dashboard** (MateManiáticos, Chankonez): una idea por plano, trazado sincronizado que acumula, paleta por concepto, fórmula por términos, HUD calculado desde `wordtimings`, cierre-resumen.
5. **Pizarra con clave dorada** (Motivamente, 720×900 4:5): **frase central como ÚNICA capa de lectura** (activa dorada subrayada, pasadas blanco hueso, SIN píldora abajo — corregido en v2), año dorado como badge bajo la frase, iconografía de trazo que se dibuja con su palabra, stickman de línea. Validado: `20261231-motivamente-fiel-v2-60`, MP4 auditado 45,2 s, −16,4 LUFS (run 53055890964).
6. **Mundo persistente + titular único** (Eitan Film): mismo fondo, cámara que viaja, objetos que entran con su palabra, diagrama que crece, sellos-veredicto (solo si no duplican un banner).
7. **Mundo 3D seekable** (Cyberom, molde 5): Three.js dentro de HyperFrames; oficina/set primitivo + maniquí articulado por juntas + cámara función de t. GLB externo (Sculta+BoneDry) solo como técnica aislada con OK explícito, nunca como motor.
8. **Promo de producto**: captura real + tarjetas de planos con beat sync.

## Anexo B — Ingeniería inversa de una referencia (protocolo)

Fuente: skill oficial `reverse-any-video` en `references/hyperframes-official/` (su parte automatizada `reverse start` es **Pro**: no es nuestra ruta; la reconstrucción manual frame por frame sí).

1. **El original manda:** ffprobe del lienzo/fps exactos y duración = frames/fps (no la del audio).
2. **Cortes:** `measure cuts` (incluye punch-ins que el scene-score pierde); tiempos como frame/fps truncado hacia abajo.
3. **Frames en cada cambio**, consecutivos a cada lado (las hojas a 1 s pierden timing de 1-3 frames).
4. **Cada capa se reconstruye, nunca el frame entero:** texto/UI en HTML; sub-assets como recortes del original o logo real; persona = fuera de formato → ilustración/mascota.
5. **Sonido:** para recrear, re-voz propia con Elena y `wordtimings` propios; el original solo como referencia de tiempos.
6. **Verificar:** diff en momentos clave + `check` + render + auditoría; corregir lo visible, re-renderizar, parar. Escribir `REVERSE.md` (qué se reconstruyó/recortó/aproximó).
7. Reconstruir formato y estructura, nunca copiar voz, textos, marcas ni arte con derechos: guion propio sobre el tema.

## Anexo C — Referencias estudiadas (estrategias, no plantillas)

- **Eitan Film (río hirviendo):** mundo persistente, titular sin fondo como única lectura, marco azul sobre la clave, objetos que escalan/flip a su celda, sellos rotados, diagrama subterráneo que crece, números físicos, cierre abierto.
- **Showpinart:** historia por actos, escenas ilustradas grandes, banner amarillo, número físico, personajes reutilizables.
- **Cyberom:** mundo 3D con cámara que viaja, maqueta de cubos que se tiñen con su palabra, titular amarillo, chips de fecha, 0.299s → 0.887s.
- **Motivamente:** pizarra 4:5 persistente, frase central con clave dorada subrayada como única lectura (0 subtítulo), años dorados como badges numéricos, iconografía de línea dibujada por trazo sincronizado, X/check de alternativas, CTA como badge dorado.
- **MateManiáticos / Chankonez / Descifrado:** trazado con la frase, acumular sin borrar, paleta por concepto, flecha-etiqueta, HUD vivo, mascota-duda, cierre-resumen o desafío. Educativo óptimo acordado: 2-3 min, 30-45 planos de ~4 s.
- **Racks (cuaderno):** marker/óvalo sobre la clave, badge "PASO N", grilla que se revela con contador, poses de mascota. No adoptar fondo papel claro ni titular+subtítulo.
- **Canguro Gymbro:** personaje articulado por huesos con ciclos reales, HUD persistente, número físico, grilla circular. Rig SVG por huesos = componente pendiente.
- **Natación stickman:** color pleno por acto, banner de idea, badges que nombran lo visto, CTA al espectador.

## Anexo D — Técnicas adoptadas de repos/skills oficiales (sin instalar nada entero)

- Registry oficial de HyperFrames (~450 bloques): buscar antes de reinventar (`references/hyperframes-official/hyperframes-registry/`, templates que ya pasan check).
- Gates antes de producir (OpenMontage): referencia → conceptos → muestra corta antes del render completo.
- Self-eval por corte (video-use): borde de cada corte (salto visual, subtítulo tapado) antes de entregar.
- Tarjetas de planos (video-shotcraft): receta por plano (qué entra, cuándo, easing).
- Scoring (claude-shorts): hook/coherencia/emoción/valor/payoff para recortar.
- GSAP: plugins gratis útiles = MotionPathPlugin y DrawSVG a evaluar; ScrollTrigger/Lenis no aplican (sin scroll en seekable); Vanta no tal cual (RAF libre).
- **Editor de video: NO sumar otro.** HyperFrames+GSAP+Three+FFmpeg+Actions ya es el editor. Revideo/Motion Canvas documentados, Remotion descartado (licencia comercial), motion-js sin repo público.
- Stack 100% gratis/open-source ya vivo (HyperFrames MIT, GSAP, Three.js MIT, FFmpeg, Edge TTS). Kokoro/faster-whisper documentados para audio ajeno, no instalados. Diffusion necesita GPU real: no hay en VM1, Actions ni la PC del usuario (Celeron N4020).

## Anexo E — Historia y respaldo

- Flujo VM1 + Telegram Inbox: respaldo histórico (VM1 956 MB RAM; snapshot en VM1 pegaba ~942 MB RSS). Hoy snapshot/render corren en Actions.
- Skills oficiales integradas en `references/hyperframes-official/` (hyperframes, hyperframes-cli, media-use, reverse-any-video, hyperframes-registry; 95 archivos): son referencia; esta capa manda (voz Elena, subtítulo congelado, Actions→Telegram, sin Blender/ComfyUI).
- Aprendizajes detallados por video: `projects/fabrica-de-videos/docs/aprendizajes.md`. Biblioteca de componentes: `pista-imagen/componentes/COMPONENTES.md`.
