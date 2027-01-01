# Storyboard — Gauss 3x3 reverse

Fuente de verdad: `storyboard.json` (7 planos P0-P6 con guion_instruccion, voz_esperada, elementos con pos en px 720x1280 y entra_con_palabra). Verificar aritmetica del original: F2=[0,1,-1,-1], F3=[0,1,2,8]->[0,0,3,9]; solucion x=1,y=2,z=3 (recalculada, coincide).

## v1 auditada (2027-01-01)
Render 53160209119 success HEAD d84cfc2. MP4 38,4 s, 720x1280 h264+aac, 3.238.244 bytes, -15,94 LUFS TP -2,90, SHA-256 7b4a5841. VoZ por planos medida (7 escenas, 102 palabras; silencios solo entre escenas 0,63-0,71s).
Defectos v1 (frames reales): (1) badge PASO 2 pisado por la card ec0 (ec0 top:240 vs badge top:285) — en f-11 se lee sobrepuesto; el check no lo marco porque la card entra con opacity pero el solape existe. Fix: ec cards a top 320/420/520 o badge a 285 sin card encima: mover ec0-2 a partir de 330. (2) Marco del pivote en f-17 encierra F2/F3 col1-2 (posicion izquierda equivocada: left:118 cubre 2 celdas) en vez del 1 de F1; fix: left sobre col1 fila1 y caja ceros en col1 filas2-3. (3) Cards op solapan entre si ~10px (F2 card top:805 con alto ~110 pisa F3 en 895): espaciado 805/905 con alto 88.
Leccion: el check valida solape de TEXTO; un badge pisado por una card CON texto dentro sigue siendo solape si las cajas se cruzan — auditar solapes VISIBLES en frames aunque el check de verde.

## v2 auditada (2027-01-01)
Render 53161550657 success HEAD 997c4be. Snapshot 53161159392 success. MP4 38,4s 720x1280 h264+aac 3.224.799 bytes, -15,94 LUFS TP -2,90, SHA-256 b8e8c90a.
Fixes v2 verificados en frames: badge PASO 2 libre (f-11); pivote EXACTO sobre celda (0,0) via geometria JSON (100,428,112x72) (f-17/f-19); cajas objetivo sobre (1,0)/(2,0) (f-19); cards op con alto fijo sin pisarse (f-19).
Defectos v2 (diagnose -> v2.1): (1) opCards/despCards/objCard visibles desde el inicio del plano: los selectores nth-of-type apuntaban a otros divs (cubo/banda) y los tweens no entraban. Fix: id propio por elemento + selector #id declarado en storyboard.json (animaciones[].selector). (2) banda ELIMINACION DE GAUSS en una linea pisa la punta superior del marco del pivote (348+52=400 vs marco 428: el roce es con la curva de la banda) — se deja en dos lineas dentro de su caja.
Leccion: un tween con selector equivocado NO da error (GSAP ignora el target vacio) y el check pasa — solo se ve auditando frames. Todo elemento animado necesita id propio y el selector vive en el JSON.

## v2.1 auditada (2027-01-01)
Render 53162095187 success HEAD 6520b10. MP4 38,4s 720x1280 h264+aac 3.236.783 bytes, -15,94 LUFS TP -2,90, SHA-256 485325f9.
Verificado en frames: f-16 (t=16s, antes de 'ceros' 17,125) opCards/objCard/cajas NO visibles — la sync por palabra con #ids funciona; f-19 (t=19s) todo el sistema de P3 presente: pivote sobre (0,0), cajas sobre (1,0)/(2,0), OBJETIVO, op1/op2 sin pisarse; f-29 (P5) despejes y chips con sync por palabra.
Defecto residual menor: el cuboEsquina persistente (120px, bottom:300 -> top ~860, x 8..128) queda visible detras/allado de las cards op en P3 (f-19: su borde se ve en el margen izquierdo de op1/op2). Se corrige en v3 moviendolo a bottom:1050 (top ~110) fuera de la zona de cards, o sacandolo en P3/P5. No bloqueante: no tapa texto (las cards empiezan en x=40 y el cubo asoma solo en el borde).
Lecciones cerradas: selector #id declarado en el JSON + sync medida (bloque sync_voz) + marcas computadas de la geometria de la matriz = cero errores visuales de posicion/sync en los beats auditados.

## v3 rediseno UI auditada (2027-01-01)
Render 53166823205 success HEAD 6d140bb. MP4 38,4s 720x1280 h264+aac 3.225.839 bytes, -15,94 LUFS TP -2,90, SHA-256 8012345c.
Verificado en frames b11/b19/b24/b29/b37: HUD chico sin nodos gigantes; badge PASO uniforme dorado; matriz blanca con encabezado x/y/z/b coloreado (el color ya no tiñe las celdas); separador b real (margen 24px); pivote y cajas exactos sobre celdas; cards de 560 centradas con aire; fuera banda ELIMINACION y cubo esquina; cero asoma detras de cards.
Diagnose de Claudio: 'con un buen json no deberia haber problemas visuales salvo que no tengas criterio de disenador ui' — correcto: el JSON v1/v2 especificaba posiciones pero no jerarquia (que manda, que acompana, que sobra). v3 agrega al JSON el bloque diseno_ui_v3 (criterio, roles de color, que sale) y lo aplica.
Pendiente menor declarado: en P5 la fila F2 marcada (glow dorado solido) tapa los numeros con fondo gris — el glow pone background por celda; revisar opacidad en v4 si Claudio lo marca.

## v4 mapa completo auditada (2027-01-01)
Render 53169310790 success HEAD 5f6a427. MP4 38,4s 720x1280 h264+aac 3.237.592 bytes, -15,94 LUFS TP -2,90, SHA-256 e157e00e.
El storyboard.json suma bloque mapa_v4 (45.760 bytes): lienzo, capas (fondo/HUD con centros de nodos y activaciones/subtitulos con caja y estilo de pill), matriz_geometria con origen de celdas (155,375) y centros, matriz_por_plano P2-P5, badge, y por plano: ventana_s, protagonista, elementos con selector+texto+caja+estilo, y animaciones con selector/tipo/desde-hasta/dispara_con_palabra/t_s/dur/ease. Incluye palabras_clave_karaoke (sel + ventana) y lista fuera_del_mapa_no_se_dibuja.
Fixes v4 verificados en frames c19/c29 (y c22/c24 extraidos): glow P5 .18->.07 (numeros de F2 legibles, fondo apenas perceptible); noteCard P4 gana id #noteP4 y tween en t=22.563 ('restando') — en v3 se veia desde la entrada del plano.
Regla asentada: el builder lee solo el mapa; lo que no esta en el mapa no se dibuja; si falta un dato se agrega al mapa primero.

## v5 builder-desde-mapa + motion auditada (2027-01-01)
Builder nuevo scratch/build-gauss-mapa.py: lee SOLO mapa_v4 + assets/wordtimings.json (falla si falta un dato). Reemplaza al builder v1 hardcodeado (que tenia fantasmas, banda, numeros teñidos y __DUR__ roto). Motion v5 aplicada: celdas P2 en stagger fila x fila 60ms desde 10.697, settle del cubo back.out(1.4), pops de ceros nuevos P4 back.out(2) en 24.846/24.946/25.046, chips P5 pop escalonado, sumCards P6 stagger 140ms, sweep fila P5.
Render 53171442376: check 0 errores en todo (Lint/Layout/Motion/Contrast/Audio en verde); el run marco failure SOLO en el envio a Telegram (400 can't parse entities, caption con + sin escapar) — el MP4 se genero y se bajo del artefacto. 38,4s 720x1280 h264+aac 2.881.057 bytes, -15,94 LUFS TP -2,90, SHA-256 121a9f45.
Frames auditados: d11 (t=11s, celdas entrando en cascada: fila 1 completa, fila 2 cayendo — el stagger se ve), d25 (P4 con ceros verdes y noteCard en su beat), d19/d29/d37 sin regresiones de v4.
Diagnoses de la corrida: (a) css_parse_error token residual hud['nodo']['borde'] sin reemplazar en el CSS generado; (b) unclosed_tag_swallowed_element: eq_html usaba str.replace("x",...) sobre texto ya coloreado y pisaba la x de style="color:..." -> tokenizado por regex de palabra. Leccion: validar parseo HTML (tags balanceadas) ANTES de pushear, no solo conteos de divs.
Skill nueva: skills/user/motion-video-forense (criterio de motion destilado de LottieFiles/motion-design-skill + jakubkrehel better-motion/better-ui de GitHub + Emil propio; MengTo evaluada y descartada).

## v6 builder generico (2027-01-01)
**tools/build-from-mapa.py** (en el repo fabrica-de-videos, no en scratch): lee solo mapa_v4 + wordtimings, valida parseo HTML y balance de tags ANTES de escribir, y falla si falta un dato. Uso: `python3 tools/build-from-mapa.py --video-dir videos/<slug>`. Reconstruye el Gauss v5 sin tocar su salida (33449 bytes, 48 celdas, invariantes OK). A partir de ahora: video nuevo = storyboard.json (con mapa_v4) + voz por planos + este builder. El epilogo MOTION sigue declarado en mapa_v4.motion_v5.

## v7 armonizacion de diseño (2027-01-01) — snapshot 53173250679 success, SIN renderizar
Skill nueva skills/user/diseno-video-experto (better-layout/better-ui/better-typography/better-interface de jakubkrehel/skills + choreography de LottieFiles + ui-ux-pro-max propio).
Criterio aplicado (bloque mapa_v4.diseno_v7): columna unica x=40/w=640, matriz centrada al eje (celda 104x72, zona 123/474 — correccion medida: 2*3+2*14+4*104+24=474), ritmo de 8, radio concentrico 16, tabular-nums en celdas, origen/cajas recomputados (pivote 136/385, cajas 457/529).
Frames leidos (2s y 38.05s): portada y resumen alineados a la misma columna; timeline completa simetrica. **Defectos visibles nuevos**: (1) el titulo de portada parte en dos lineas ("METODO DE" / "GAUSS" fuera de cuadro) — el span #titleGauss ya no entra en una linea a 64px; fix: bajar portTitle a 56px o partir en dos lineas centradas declaradas; (2) miniMat del resumen se pega ("111|6") — los espacios colapsan; fix: &nbsp; entre numeros o celdas inline-block.
Pendiente: fix de esos 2 + snapshot de planos intermedios (11/17/25s) antes de pedir aprobacion de diseño. Sin render hasta OK de Claudio.

## v7.8 fix titulo (2027-01-01)
Diagnose con experimento de una variable (expA, commit a421990, snapshot 53177733255): sin el tween de #titleGauss el titulo se lee entero y centrado ("METODO DE GAUSS" en una linea, GAUSS celeste). Causa raiz: el epilogo motion aplicaba y:18 sobre un <span> inline; GSAP al animar transform lo vuelve inline-block y rompe el centrado del bloque en los frames del snapshot (el lint no lo ve). Fix en tools/build-from-mapa.py: el tween de #titleGauss pasa a solo opacity. Las versiones v7.2-v7.7 (3 lineas, 56px, nowrap, margin-auto, transform) quedan descartadas — el layout de portada correcto ya existia en v5.

## v7.9 fix titulo DEFINITIVO (2027-01-01)
Experimentos de una variable: expA (sin tween, con span#id) = titulo entero pero ya corrido en v7.8?? no: expA leido OK; v7.8 (tween solo opacity) volvio a cortar. expB (53178594741, texto plano sin id ni tween) = titulo entero, centrado, GAUSS celeste. Conclusion: el par span#titleGauss + cualquier fromTo GSAP sobre el desplaza el texto en los frames del snapshot/render. Fix final en tools/build-from-mapa.py: el titulo nace como TEXTO PLANO coloreado (sin id, sin tween). Verificado por frame expB antes de generalizarlo al builder.

## v7.9b QA final de diseño (2027-01-01, snapshot 53178884314)
Frames leidos: portada = "METODO DE GAUSS" entero y centrado en una linea, GAUSS celeste, chip y subtitulo en su eje (fix titulo cerrado). Resumen = miniMat con espacios dobles legibles ("1  1  1  6"), ceros verdes, sin glifo |. Corrigiendo el SyntaxError del commit v7.9 (comentario JS suelto en el builder) el generico compila y regenera sin titleGauss. Queda pendiente tu aprobacion del diseño antes del render.

## v8 ritmo vertical 8px (2027-01-01, snapshot 53179554109)
Auditoria geometrica por codigo antes de tocar: tops fuera de ritmo (268,300,338,418,455,498,700,730,820,856) y hueco HUD->badge de 126px sin multiplo consistente. Ritmo v8 declarado en mapa_v4.diseno_v7.ritmo_v8: HUD 120, matriz 328, gaps de cards 24 (752->848), ec 336/416/496, chips 816, desp2 728, resumenTitle 264, grid 344. Origen de celdas y marcas recomputados (pivote 136/383, cajas 455/527 — los unicos tops no multiplo de 8 porque nacen de centrar la marca en la celda, correcto por diseno).
Frames 2s/38.05s leidos: portada y resumen intactos tras el ritmo. Pendiente de tu OK: render completo para auditar planos intermedios (11/17/25s) que el snapshot no trae.

## v8 render auditado por beats (2027-01-01, run 53180091335)
38,4s 720x1280 h264+aac, 2.787.552 bytes, -15,94 LUFS TP -2,90, SHA-256 92f5b67a (local=VM1). Frames leidos: v2 portada OK; v11 stagger de celdas P2 cayendo en cascada OK; v17 pivote ambar exacto sobre celda (0,0) OK; v19 cajas objetivo rosas exactas + cards en columna OK; v25 ceros verdes (celda (1,1) aun en pop-transicion, correcto); v29 fila marcada con glow suave sin lavar numeros OK; v37 resumen OK.
**Defecto v8 (detectado en v19):** los encabezados de las tarjetas de operacion muestran el color del mapa como texto literal: "F2 <- F2 - 2F1 (#f2c14e)" y "F3 <- F3 - F1 (#ff5da2)". Causa: texto_head del JSON trae la anotacion "(#hex)" pensada como instruccion de color, y opz() la imprimia tal cual. Fix en el builder: sanear el sufijo (#hex) al leer texto_head (el color ya va en style). Requiere re-render para cerrar.

## v9 simetria HUD + campos de animacion (2027-01-01, por frames de Claudio)
Diagnose con pixeles medidos en las capturas de Claudio (no a ojo): nodos dorados en x720 = 68 y 165 -> el HUD estaba corrido a la derecha. Causa raiz doble: (1) centros_x del JSON [68..680] centro 374 != 360; (2) el builder IGNORABA centros_x y armaba el HUD con flex space-between, asi que ni siquiera mandaba el JSON. Cubo P1: su caja {cx:360} existia en el mapa pero el builder usaba left:50% hardcodeado en CSS.
Fix v9: centros [60,160,260,360,460,560,660] paso 100 centro 360; builder posiciona nodos/hilos por left calculado desde centros_x; el cubo se genera desde su caja del mapa. Verificado por codigo: centros 60..660 centro 360, cubo centro 360.
Animacion (por que el original se siente mejor): le faltaban campos al JSON, ahora declarados en mapa_v4.animacion_v9_campos: origen de transform por elemento, desde/hasta exactos, ease+stagger en el elemento (no en prosa global), proposito nombrable, persistencia, y sombra/glow como propiedad animada. Aplicado ya: pops de nodos al activarse (scale .55->1 back.out(2)) y hilos que se dibujan (scaleX origen izquierdo) en vez de cambiar de color de golpe.

## v9.1 fix snapshot (2027-01-01)
Snapshot 53182437718 failure: unico error text_box_overflow #stepLbl6 "Resumen" 6,28px fuera del lienzo. Con paso 100 el ultimo nodo centro 660 + etiqueta 53px centrada se pasaba. Fix: paso 96, centros 72..648 (borde de etiqueta 675 < 720), centro sigue 360 simetrico.

## v9.2 fix de coordenadas (2027-01-01)
El frame v9.1 mostro el nodo0 dorado en x=112 (medido) en vez de 72: los centros_x del JSON estan en coordenadas de lienzo pero el builder los posicionaba relativos a la caja #hud (x=40), sumando 40px. Fix en el builder: restar caja_px.x al consumir centros_x. Verificado por codigo: centros en lienzo [72,168,264,360,456,552,648].

## v9.2 verificada + cubo wireframe (2027-01-01)
Snapshot 53183269565 success (HEAD 32185e09e, el run de la v9.2 si se habia despachado antes del timeout). Medicion de pixeles en el frame 2s: nodo dorado en x=71,5 (esperado 72); conjunto centrado en 359,5. Simetria del HUD CONFIRMADA por medicion y por frame leido.
Contra la captura de Claudio: el recuadro del Paso 1 SI estaba centrado (medido x210..509, centro 360); el defecto real era de forma: el original es un cubo wireframe 3D y el nuestro un recuadro plano 2D. Fix v9.3: cubo como SVG wireframe isometrico generado desde la caja del mapa (cara frontal + posterior punteada desplazada +28,-28 + 4 aristas), numero 1 centrado en la cara frontal. Declarado en el JSON (estilo.wireframe_3d).

## v9.3 render auditado por beats (2027-01-01, run 53184266588)
38,4s 720x1280 h264+aac, 2.852.120 bytes, -15,94 LUFS TP -2,90, SHA-256 e86553ff (local=VM1). Frames leidos: v2 portada (HUD simetrico, oro en x=71,5); v7 cubo wireframe 3D centrado con cara posterior punteada — el "1" centrado en la cara frontal, ya no recuadro plano; v19 pivote/cajas exactos, encabezados op SIN (#hex) (fix v8.1 confirmado en MP4), OBJETIVO y operaciones en columna. HUD medido en cada frame: el borde dorado avanza 56->663 y el centro final 359,5 (simetria por pixeles en el MP4, no solo en snapshot).
output.mp4 actualizado a la v9.3.

## v10 bandas verticales (2027-01-01, por critica de Claudio: Paso 1 y 3 "todo junto")
Diagnose con frames medidos de la v9.3: P1 el cubo pisaba el badge (frontal y300 vs badge hasta ~292: aire ~8px) y quedaba un vacio de ~200px entre passoWords y los subtitulos. P3: todo el bloque arriba (matriz+caps terminaba en 936) y, antes de que entren obj/op, ~460px vacios bajo la matriz.
Fix v10 (declarado en mapa_v4.diseno_v7.bandas_verticales_v10): bandas HUD 120-164 / badge 248-292 / protagonista 328-652 / apoyo 624-928 gaps 16 / subs 1070. P1: cubo frontal y324 (aire badge->cubo 32), passoWords y760 (aire cubo->texto 108, texto->subs ~140). P3: objCard 624, op1 736, op2 840. Matriz P3-5 no se mueve (328) para no recomputar marcas ya verificadas.

## v10 render auditado (2027-01-01, run 53185245441)
38,4s 720x1280 −15,94 LUFS SHA 96c6a42a. Frames leidos: P1 (v7) aire badge->cubo visible (~32px), cubo->texto comodo, texto->subs equilibrado — ya no amontonado; P3 (v19) bloque completo con aire entre tarjetas (gaps 16) y vacio inferior parejo con el superior. Queda el problema de fondo que Claudio marco: la composicion es por bandas rigidas (matriz fija arriba + tarjetas que entran), mientras el original REENCUADRA por momento (acerca la camara a la celda/operacion activa y centra el bloque en cada beat). Para reproducirlo a perfeccion falta declarar en el JSON: bloque por plano con su centro vertical propio + camara (scale/translate del plano) por beat. Ver nota en la respuesta.

## v11 sistema de espaciado CSS en el JSON (2027-01-01)
Pedido de Claudio: enriquecer el JSON con propiedades CSS de distancia (texto<->dibujos, aprovechar espacios). Bloque nuevo mapa_v4.sistema_espaciado_v11: escala 8/16/24/32/48 + tokens por componente (tarjeta padding 20/24 radio16 gap interno 20; opCard padding 18/24 head-line gap 8; objCard padding 20/24; eqcard; matriz head margin) + distancias titulo->dibujo por plano (P1 badge->cubo 32, cubo->texto 108; P3 badge->matriz 36, entre tarjetas 24) con regla dura (titulo->dibujo >=32, entre tarjetas >=24). Aplicado: tarjetas P3 con padding 20/24 y gaps 24 (obj 624 h100, op1 744, op2 856 fin 948). El builder consume los tokens: si falta uno, falla (ya no inventa).
Nota sobre HyperFrames: renderiza fielmente lo que el HTML declara; el rol de disenador no lo pone el framework — vive en estos tokens del JSON. Por eso el diseno "salia" del builder y no del mapa.

## v12 protocolo reverse (2027-01-01)
Claudio señalo la memoria de clonacion con animaciones. No existe un archivo `fabrica-reverse-html-protocolo.md`; lo mas cercano y util es el bundle oficial `skills/user/html-vid/references/hyperframes-official/reverse-any-video/` (SKILL + start/animated/match) + `hyperframes/references/motion.md|look.md`, ya en el sandbox/VM1 desde 2026-12-30. Es feature Pro (reverse start/HeyGen) -> NO se usa el CLI pago; si el metodo manual: cortes medidos por frame, frames consecutivos en cada cambio, texto medido por tinta, diff lado a lado contra el original en el mismo t, vida completa de cada palabra (entra/cambia/sale) y craft de motion con numeros (salidas 40-50% mas cortas, solapes 30-50%, eases por rol, blur 6-12px). Declarado en mapa_v4.protocolo_reverse_v12 con campos nuevos (cortes_originales, vida_en_pantalla, medicion_tinta, diff_contra_original). La skill ai-website-cloner (Next.js/Tailwind) NO aplica a este flujo: clona webs, no videos; su idea util (tokens de diseno extraidos) ya vive en sistema_espaciado_v11.

## v12 aplicado (2027-01-01): medicion contra el original en los mismos t
Referencia: el MP4 original del Gauss que bajo Claudio al principio se borro del sandbox; se vuelve a bajar para medir (441,5 s, 720x1280@24, 10596 frames). Cortes: deteccion de escena ffmpeg (threshold 0.4) + lectura de frames en cada corte. Tinta: cajas de tinta de titulos/tarjetas en frames clave (2s portada, 80s planteo, 120s matriz, 180s eliminar) comparadas contra nuestro MP4 v11 en los mismos planos relativos. VIDA: cada elemento grande se lee en frames consecutivos (0,25s) a su entrada/salida para declarar entra/cambia/sale. Diff: hojas lado a lado (original | nuestro) en los t de cada plano.

## v11 render auditado + hallazgo de memoria (2027-01-01, runs 53186176347 render / 53186781261 snapshot)
MP4 v11 recuperado del artefacto 18420163696 (la descarga por VM1 fallo 2 veces con zip de 15KB; a la tercera, en una sesion con retry, bajo completo): 38,4s 720x1280, 2.843.891 bytes, -15,94 LUFS, SHA-256 04558705... output.mp4 actualizado.
Frames leidos: P1 (v7) — cubo wireframe centrado, "1" en cara frontal, aire badges; DEFECTO RESIDUAL: la cara posterior punteada se desplaza (+28,-28) desde la frontal y28=324: su borde superior queda a ~4px del texto del badge ("Planteamiento del sistema" queda rozado por la arista superior en el frame). El gap declarado badge->cubo (32px a la cara frontal) no contempla el desplazamiento de la cara posterior. Fix: frontal y324->352 o reducir desplazamiento a (18,-18) y recalcular; pendiente de ciclo.
P3 (v19) — tarjetas con padding 20/24 y gaps 24: se lee con aire, alineadas en columna 640; OBJETIVO/portada OK. Mejora visible vs v10.
MEMORIA: no existe `memory/fabrica-reverse-html-protocolo.md` (198 memorias, ninguna con ese nombre; busqueda en threads tampoco). Lo mas cercano UTIL es el protocolo oficial reverse-any-video en `skills/user/html-vid/references/hyperframes-official/reverse-any-video/` (integrado 2026-12-30, sandbox+VM1) + motion.md/look.md del mismo bundle. Declarado en el mapa como protocolo_reverse_v12 (commit 821e922). La skill ai-website-cloner (Next.js/Tailwind) clona webs, no videos: no aplica a HyperFrames; su idea de tokens ya vive en sistema_espaciado_v11.

## v13 cubo + metodo de clonacion (2027-01-01)
Claudio compartio el contenido de la memoria de clonacion web (AI Website Cloner: inspeccionar con browser, extraer tokens, componentizar, diff visual). Se guarda como `memory/fabrica-reverse-html-protocolo.md` y se ADAPTA en protocolo_reverse_v12.metodo_clonacion_adaptado (el clonador Next.js/Tailwind no se usa tal cual; se transfiere el metodo a HyperFrames). El workflow ya soporta snapshot en instantes arbitrarios (input `at`) -> el diff contra el original en el mismo t ya es operable desde Actions.
Fix cubo P1: la caja del mapa pasa frontal y=352 (posterior y=324); el gap badge->cubo se mide ahora a la cara posterior punteada (32px reales), no a la frontal. Verificado por codigo en el HTML generado: contenedor y324, centro x360.

## v13 verificada por frame (2027-01-01, snapshot 53188847542)
Frame 7s leido: la cara posterior punteada del cubo ya no roza "Planteamiento del sistema" — aire real titulo->cubo. Medicion: cyan superior en y=324 (contenedor), frontal y=352. P1 armonizado. Snapshot con instantes arbitrarios (2,7,19) operando: el diff contra el original en el mismo t ya es posible desde Actions.

## v14 protocolo reverse APLICADO contra el original del enlace (2027-01-01)
Bajado del enlace de Claudio (FB reel 30114172581540320): 720x1280@24 AV1, 441,5s, 10596 frames. Cortes por diff de frames consecutivos (miniatura gris): 18 picos (t=5.92 portada->paso1, 64.3, 68.2, 110.4, 122.3, 159.7, 160.2, 194.5, 210.5, 227.2, 249.8, 279.1, 306.9, 307.4, 349.0, 398.8, 433.0, 433.5 cierre). El original es de PLANOS LARGOS: la animacion vive dentro (cubo solido que gira, operaciones que se escriben columna por columna).
Tinta medida (segmentos): titulo ORIG 454x133 cx360 vs NUES 344x54 corrido a la izq (el span GAUSS lo corre); numero 1 ORIG 401x270 sobre cubo SOLIDO cyan 633px de masa 100k px vs NUES 49x100 sobre wireframe (4,8k px); matriz ORIG tinta x76-656 (80% del ancho, corchetes a los bordes) vs NUES x184-546 (50%); textos PASO1 parejos (cx360 ambos).
Vidas leidas: portada (titulo 2 lineas METODO DE/GAUSS dorado + planos x/y/z abajo, salida con blur ~6.0-6.3); operaciones (o180: 4 micro-tarjetas de resta por columna ANTES del cambio de matriz, fila marcada con glow de su color) — el beat "operacion escrita antes del cambio" confirmado en el original.
Diff lado a lado (sheets): P1 la brecha es de MATERIAL (solido con luz vs lineas), no de posicion; P3 el original pone el DIBUJO primero (matriz grande con corchetes, etiquetas F de color fuera, cajas solidas) y el texto despues en tarjetas.
Campos nuevos declarados en protocolo_reverse_v14: material (solido/fill/glow vs wireframe), escala dibujo 80% vs texto, pasos_operacion (micro-tarjetas), atmosfera (particulas, simbolos fantasma en bordes, cubitos persistentes).

## v15 material y escala (2027-01-01)
Reconstruido desde protocolo_reverse_v14 (medido contra el original): (1) cubo SOLIDO SVG con gradiente+luz (frontal 380x380 centrada cx360 y352, caras sup/der desplazadas +34,-34, numero 210px) — antes wireframe con numero 140px; (2) matriz al 84% del ancho: zona x58 w604, etiquetas F1/F2/F3 de color de fila AFUERA (56px), corchetes 6px luminosos, celda 118x88, numeros 40px, gap_b 32; origen P345 (136,385), pivote (130,391), cajas (130,479)/(130,567) recomputados, marcas con relleno de color de fila al 12-14%; (3) micro-pasos de resta por columna dentro de op1/op2 (2-2x1=0...) con stagger declarado; banda apoyo P3: obj680 h92, op1 792 h118, op2 930 h118 fin1048. Geometria completa en matriz_geometria.nota_v15 + material_y_escala_v15 del JSON.

## v15 auditada por frames (2027-01-01, snapshot 53201639329)
Frames leidos: P1 (7s) cubo SOLIDO con gradiente y luz, cara superior clara, numero 1 gigante centrado — masa cyan medida 44.876 px en la banda (v14 wireframe: 4.831; original: ~100k en su banda mayor). La cara superior se ve plana (trapezoide celeste) vs el solido iluminado del original: mejora clara, no paridad total. P3 (19s): matriz grande con corchetes luminosos y etiquetas F1/F2/F3 de color fuera (celeste/dorado/rosa), pivote ambar y cajas rosas con relleno sobre la columna x, tarjeta OBJETIVO y operaciones con micro-pasos de resta por columna (2-2.1=0, 3-2.1=1...) dentro de cada tarjeta. Bloque completo sin pisar subtitulos.
Pendiente honesto: el cubo del original es un solido 3D rotando con caras laterales texturadas; el nuestro es SVG frontal con 2 caras planas. La escala y el material ya estan; la iluminacion fina (textura, reflejo) queda como mejora posterior.

## v16 cubo Sculta (2027-01-01)
A pedido de Claudio ("¿No podes hacer los 3d con sculta?"): el cubo del Paso 1 ahora es un GLB modelado con Sculta v0.6.0 (`assets/cubo.sculta` -> `assets/cubo.glb`, box 1.15 watertight) renderizado seekable en Three.js dentro de #cube1, con material runtime propio (MeshPhysicalMaterial azul + aristas luminosas; leccion de la prueba 2026-12-31: los materiales de Sculta se ven apagados en Three.js plano). Rotacion = proxy GSAP sobre window.__cubeState (settle back.out 6.096 + deriva lenta en la ventana P1), mismo contrato seekable que el resto de la composicion. Numero "1" como overlay HTML. Declarado en mapa_v4.sculta_cubo_v16. Pendiente: snapshot QA en Actions en 2 instantes de P1 (settle y deriva); si WebGL falla, fallback declarado = SVG v15.

## v17 camara y numero pegado (2027-01-01)
Ajuste pedido por Claudio tras ver la v16: camara mas frontal (posicion (0,0.32,3.9), antes (0,0.55,3.4)), pitch del cubo 0.42->0.18, settle yaw -0.38 en 0.7s, deriva 0.22->0.10 rad. El numero "1" deja de ser overlay HTML y pasa a ser CanvasTexture en un plano pegado a la cara frontal del GLB (hijo del nodo): se mueve y deforma con el cubo. El cubo se mueve (settle + deriva lenta seekable en la ventana P1), no es fijo. Declarado en mapa_v4.sculta_cubo_v16.ajuste_v17.

## v17 renderizada (2027-01-01, run 53205713486)
MP4 auditado: 720x1280 h264+aac, 38,4 s, 3.045.525 bytes, -15,94 LUFS TP -2,90, SHA-256 c00afec4da541c4890ed9bb38dd40685b77a6825e9e7e6d36d42c25fcf063cdf (local=VM1). Frames del MP4 en beats 7s (cubo settle, numero pegado inclinado), 8s (deriva sutil), 19s (matriz/op), 37s (resumen) leidos sin regresiones. output.mp4 = v17.
