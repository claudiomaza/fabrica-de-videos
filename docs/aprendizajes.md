
## Diagnóstico 2026-12-30 (skill diagnose) — guion, voz y subtítulos

Causa raíz medida (no hipótesis): Edge TTS inserta ~0,9–1,0 s de silencio tras `.`, `!` y `?` de fin de frase, y ~0,25–0,35 s tras `,`. El test de ventas sonaba bien porque tiene **una sola** pausa interna larga entre 2 frases cortas; con 8 frases, la voz queda entrecortada como lista. A/B verificado: mismo texto con punto vs `!` = pausas idénticas; texto en **una oración con comas** = 0 pausas internas >0,4 s. La puntuación emocional NO elimina pausas; lo que funciona es guion encadenado con comas y oraciones cortas de 4–8 palabras por idea. Rate +5% (test, v2, v4) suena mejor que +2% (v3); el loudnorm subió presencia pero no naturalidad.

### Referencia aceptable: Reel DhDSA1Ss9K_ (NamasData, PL-300)

Medido con ffmpeg: 45,2 s, 720×1280; voz −14,2 LUFS, pico −0,5 dB, pausas internas >0,25 s solo 7 (máx. 0,42 s). Subtítulo quemado: píldora blanca angosta abajo, **ventana corrida de 1–4 palabras** con la activa en azul sólido y texto blanco; avance palabra a palabra dentro de la frase (ej. "Domingo," → "Domingo, jueves," → "lunes."). La parte superior repite la palabra clave grande (“Mira el orden”, “¿Qué elijes?”) como titular de escena. Escenas: una idea por pantalla, personaje/mascota fija, tarjetas con sombra. Conclusión: nuestro molde v4 es correcto en estructura (frase corta por idea + karaoke); falta: ventana 3–4 en vez de frase entera de 9–14 palabras, palabra clave con fondo sólido (no solo color de texto), y titular de escena igual a la clave del subtítulo.

### Reglas nuevas para v5+

1. Guion: una oración con comas, sin `.`/`!`/`?` intermedios; 4–8 palabras por idea en pantalla (subtítulo), no por frase gramatical.
2. Voz: Elena +5%, medir siempre silencios de la voz sola antes de renderizar (meta: 0 pausas internas >0,4 s).
3. Subtítulo: ventana corrida 3–4 palabras, activa con fondo sólido; titular de escena = palabra clave.
4. No usar `!` como “energía”: no cambia la pausa, solo la entonación.

### Corrección accesibilidad (v6, feedback 2026-12-30 23:02)

La ventana corrida de 4 palabras (v5) es ilegible para accesibilidad: obliga a releer ventanas que cambian cada ~0,3 s y el resaltado de la primera palabra parpadea sin seguir el ritmo real de lectura; hablar rápido da ansiedad y no permite captar la información. Regla accesible: subtítulo = **frase completa visible mientras se dice** (6–14 palabras por idea, en pantalla ≥1,5 s), resaltado suave con persistencia (hold 0,35 s tras la palabra, fade 0,12 s, scale ≤1,10) para seguir sin parpadear, y voz a **−5% (≈147 wpm)** en vez de +5% (≈175 wpm). Verificado en v6: sin pausas internas >0,4 s, check 0 errores.

### v7 (2026-12-30 23:11): max. 2 lineas, voz mas lenta, fondo sincronizado

Subtitulo: max. 2 lineas siempre (frases de 5-9 palabras por idea en pantalla, `max-height:190px`); si una frase no entra en 2 lineas, se parte en pantalla antes de renderizar. Ritmo: voz Elena a -12% (~123 wpm, guion reescrito con pausas de lectura mas parejas y comas frecuentes para fluidez) en vez de +5% (175 wpm). Fondo vivo: orbes/anillos derivan lento durante todo el video (seekable, sin repeat) y cada elemento de escena (telefono, terminal, teclas, monitor, gauge, chips, searchbar) entra en el instante en que se dice su palabra (`fromTo` anclado a `wordtimings`), no en tiempos de escena fijos: sinergia fondo-explicacion sin depender de la pausa de frase.

### v8 (2026-12-30 23:31): karaoke que se sale de la caja + guion sin sentido

Auditoria frame a frame de v7: la ultima palabra de la frase final ("cuenta") quedaba fuera de la caja (se veia solo el borde cian): la pill tenia `max-height:190px; overflow:hidden` y scala de palabra 1.10; con 2 lineas + padding + escala, la linea inferior se recortaba en el borde inferior de la caja. Ademas, el hold de 0,35s sobre palabras cortas dejaba 2-3 resaltadas a la vez ("de la PC", "desde la terminal", "veinte cuadros"). Correccion segun `captions.md` oficial: `overflow:visible` (nunca hidden, corta palabras escaladas), sin escala en la palabra (solo color/fondo), hold corto 0,15s para que haya una sola activa, caja full-width centrada sin `translateX(-50%)` sobre el grupo, y grupos cortos (calm: 4-6 palabras por grupo visible; frase completa max 2 lineas). Guion: estructura de las skills oficiales (faceless-explainer / story.md / explainer.md): NO empezar por la definicion del producto; abrir con el resultado en pantalla ("esto es tu Android en vivo en la computadora"), una idea por escena, el mecanismo revelado paso a paso (conectar USB -> aparece -> sin instalar nada), prueba concreta (120 cuadros), y cierre con la accion (buscalo como Genymobile/scrcpy). La idea para recordar va en palabras del espectador, no en el nombre de la herramienta.

### Formato historia ilustrada (referencia Showpinart, 2026-12-30 23:56)

Video de referencia: reel de Showpinart sobre el robo a Binance (entrevista falsa), 14:50 min, 720x1280@30, bajado por yt-dlp (sandbox sin cuota de navegador). Errores de ingesta: el preset de este turno (descargue/ffmpeg) mas la limpieza de scratch hicieron que el workspace cruzara 400MB y un comando fuera terminado; despues se libero y se reintento.

Formato medido por frames:
- Historia narrada encadenada (setup -> tension -> reveal -> prueba -> payoff), no lista de features.
- Una idea por plano; escena ilustrada grande detras, personajes/props SVG reutilizables.
- Texto superior en word-by-word: la frase va apareciendo con la voz; palabra clave en blanco/negrita, resto atenuada. No es pill inferior: el knob vive arriba como titular cinetico.
- Numeros y carteles como prueba fisica (badge -$4 MILLONES, tarjetas $6,360/$6,400/$6,430, +$6,300 MILLONES, 81 MILLONES, "9 h RETIROS +$4,000 MILLONES"): gancho numerico + suma final.
- Fondo con gradiente temático por acto (dorado boveda, rojo tension, violeta tech, azul payoff), nunca un solo canvas oscuro.
- Personajes fijos reutilizables (los 3), con cambios de ropa/expresion/props por escena; sprites HTML/SVG, sin persona real.
- Ritmo: duracion larga de historia (14:50) con ~1 idea cada pocos segundos; para Shorts se condensa a 30-60s con la misma estructura.

### Reel DhdhfU1p-Py (natacion, @poseidonzaca) + formatos y repos (2026-12-31 00:24)

Reel medido: 37,5 s, 360x640 (versión bajada), vos -14,48 LUFS / pico -1,56, 0 pausas >0,25s. Formato stickman plano: titular arriba palabra por palabra (palabra activa en azul, resto oscuro), banner amarillo con sombra dura = nombre de la idea de la escena ("TU CUERPO EN MODO NATACION", "TODO EL CUERPO TRABAJA", "CON PRACTICA CONSTANTE"), fondo de color pleno por acto (azul piscina / amarillo), personaje de palitos reutilizable con poses (nadando, plancha, de pie saludando), badges inferiores que nombran lo que se ve ("BRAZOS + ESPALDA", "ABDOMEN", "RESISTENCIA + FUERZA MUSCULAR"), cierre con CTA al espectador ("¡ENVIASELO A ESA AMIGA!"). Sin persona real, sin UI: molde "cuento stickman con color pleno".

Formatos que quedan guardados como moldes de la fabrica (ver skill html-vid seccion Formatos):
1. Historia ilustrada (Showpinart): relato encadenado, titular arriba, escena grande, numeros fisicos.
2. Cuento stickman color pleno (Poseidon): fondo de color entero por acto, banner amarillo de idea, badges que nombran, personaje de palitos con poses, CTA final.
3. Tutorial captura->modelo (existente): captura real, modelo animado, comparativa antes/despues.
4. Explainer motion-graphics: una idea por escena, diagrama que crece, barra de progreso por capitulo.
5. Cuento 2D en mundo 3D (Three.js): personaje plano con contorno en set 3D coloreado, camara que se desplaza.
6. Promo de producto (shotcraft): planos de receta con beat sync y diseno de sonido (Remotion; en nuestra fabrica se adapta a HyperFrames).

Repos revisados (imagenes de julian.goldie_ y del carrusel): HyperFrames (nuestro motor, ya), OpenMontage (pipeline con gates: referencia -> 2-3 conceptos -> costo -> muestra antes de producir; storyboard como gate de aprobacion; QC multipunto), video-use (transcripcion como superficie de lectura, self-eval en cada corte, 30ms fades, captions 2 palabras), video-shotcraft (124 tarjetas de planos, beat sync, diseno de sonido), FFmpeg Skill (kajish05: 404, no existe en GitHub con ese nombre al momento de revisar), Stickman Director (motor por codigo: capas reutilizables, estilo fijo; el motor por modelo de video no aplica sin GPU/claves), Remotion Skills (oficiales), Animated Shorts (Three.js+Remotion, STYLE_BIBLE medido de 20 refs), Anything2Explainer (una idea por plano, paper trail, QC por frames), Ghost Editor (21 estilos de edicion de talking-head: no aplica sin persona, salvo estilos sin camara), Claude Shorts (recorte largo->corto con scoring: hook/coherencia/emocion/valor/payoff), Motion Skills/Graphics (iart-ai, Barty-Bart, mattypark), Three.js Skills (CloudAI-X), MotionClone (paper ICLR de clonado de movimiento con diffusion: necesita GPU, no aplica), Awesome Video (zhuyansen, indice). Ningun repo nuevo se instala entero: se adoptan las tecnicas (gates, self-eval por corte, tarjetas de planos, scoring de clips) dentro del flujo HyperFrames/Actions existente.

### Reel Dhl06tkqIvX (historia de vida, 2:26) — 2026-12-31 00:33

Video estudiado: 146 s, 360x640 (version bajada), vos -14,14 LUFS / pico -1,78, 1 sola pausa >0,25s (0,37). Formato: historia ilustrada vertical con titular cinetico arriba (texto blanco grande, palabra activa con fondo solido oscuro y texto blanco; el resto atenuado), cartel numerico fisico ("$20,000"), escena interior grande (sala con sillones y TV), personaje stickman reutilizable con poses (de pie con maletin, sentado), banner inferior amarillo que nombra la escena, y cierre con captura real de comentarios. Lecciones para la fabrica: (1) el titular cinetico es la capa que sostiene la atencion en historias largas; (2) el banner de escena nombra la idea sin competir con el titular; (3) el numero fisico entra con su palabra y queda como prueba; (4) una pausa unica larga por acto esta bien, las pausas por signo no.

### Historia disco lleno (prueba de mejoras, 2026-12-31)

Primer video en molde historia ilustrada: guion propio de una oracion encadenada (Marcos / disco lleno de copias / 120 GB), voz Elena -12%, titular cinetico arriba palabra por palabra (activa en fondo cyan solido con texto oscuro; resto blanco pleno sobre caja oscura solida), personaje stickman reutilizable, cards por acto (noche -> copias -> idea simple), numero fisico 120 GB, CTA final. Bugs de layout pagados: el tween de apagado del titular no apagaba el fondo cyan (contraste 1.57:1 en las 71 palabras; corregido apagando backgroundColor explicito); DUR debe dejar 0.6s despues de la ultima palabra. Check local: 0 errores.
- Leccion titular cinetico (historia v1): mostrar las 71 palabras juntas aplasta la escena. El titular va POR SEGMENTO (solo la frase actual visible), como en las referencias. Corregido antes de entregar v2 de la historia.
- Leccion doble karaoke (historia v2, rechazo usuario 2026-12-31): titular cinetico arriba + subtitulo abajo = dos karaoke a la vez. Dejar SOLO el de abajo. Las referencias (Showpinart/Poseidon) muestran ambos porque su titular NO lleva la palabra activa sincronizada como lectura; acá el karaoke vive solo en el subtitulo.
- Leccion ilustracion (historia v2): las "escenas" eran tarjetas de texto con borde (titulo + linea + barra). No es ilustracion. v3 rehace cada acto como escenario dibujado: interior nocturno con luna/ventana/mesa/monitor + personaje integrado; estanteria de discos; escritorio de alivio con "120 GB" en pantalla. Verificar frames antes de entregar: si predomina texto en caja, rehacer.
- Historia v5/v6 (2026-12-31): escenas SVG primitivas rechazadas (hueco de 3s sin escena 22,9-25,8, stick flotando, 120 GB duplicado). v5 paso a ilustraciones generadas por acto (assets/escena1..4.png, continuas sin huecos; prohibir numeros/textos en el prompt: el modelo inventa "12%" falso). v6: numero fisico y CTA subidos para no tapar rostros. Defecto menor v6: CTA final queda sobre la parte alta de la escena 4 (legible, no tapa cara). Corrida 52902495298 success, SHA 0846f3e3...

### Aprendizaje validado por el usuario (2026-12-31 01:44): "Es muy superior"

El usuario aprobo la historia v6: "Me encanto, es muy superior. Este aprendizaje debe quedar registrado." Molde historia validado en produccion: escenas ilustradas generadas por acto + SOLO subtitulo karaoke abajo (una activa) + numero fisico sin tapar rostros. NO volver a: doble karaoke, tarjetas-texto como "escena", escenas con huecos, numeros inventados por el generador de imagenes.

## Animacion de imagenes (paso siguiente, buscado 2026-12-31)

Objetivo del usuario: que las imagenes se muevan / videos tipo historia con animaciones. Rutas evaluadas (sin Blender, sin GPU, sin planes pagos nuevos):

1. **Camara sobre imagen fija (Ken Burns / punch-in / pan)** — ya disponible HOY en HyperFrames sin costo: tween scale+x/y sobre un WRAPPER de la imagen (no sobre el clip temporizado), eases por rol (power2.inOut camara), blur de movimiento opt-in `data-motion-blur="on"`, transiciones con causa (zoom-through, colour flood, whip, blur-swap). Fuente: references/motion.md oficial (ya en la skill). Es el primer paso: gratis, seekable, corre en Actions.
2. **Capas separadas de la ilustracion**: generar escena y personaje como capas separadas (mismo prompt de personaje) y mover capas con distinta velocidad (parallax) + poses del personaje por estados (rig de parametros: posicion, squash, brazos, cara; anticipacion->accion->settle, nunca snap). Fuente: character.md oficial + animated.md (codigo = camara/luz/texto sobre el plano; generado = personaje actuando).
3. **Motor B de Stickman Video Director** (doorlessai, MIT): capas animadas por codigo con consistencia de personaje y gate de preview 20s — compatible con nuestro flujo Actions; tecnica a adoptar, no instalar el repo entero. El Motor A (video models: Flow/APIs pagas por segundo) queda FUERA por costo/claves.
4. **Video generado imagen->video (HeyGen generate `--type video --reference <plate> --motion <guia>`, o APIs tipo Replicate/Runway)**: es la ruta "personaje actuando de verdad", pero es paga por creditos/segundo y HeyGen exige sign-in; ademas el retiming es manual (llega tarde a los movimientos). Solo si el usuario decide pagar un servicio; nunca por defecto.
5. **Three.js (molde 5, cuento 2D en mundo 3D)**: personaje plano en set 3D con camara; ya estaba documentado, sigue vigente como ruta intermedia con consistencia total.

Orden de adopcion: (1) camara inmediata -> (2) capas/parallax + poses -> (5) Three.js si hace falta profundidad -> (4) solo con decision paga explicita.

### Ingenieria inversa — Reel Facebook rio hirviendo (Eitan Film, PARTE 2) — 2026-12-31

Bajado con yt-dlp: 1080x1920@30 exacto, 4608 frames, 153,6s (video 153,600 / audio 153,622). Cortes por cambio de escena escasos (~14 en 153s = planos largos ~11s); la animacion vive DENTRO del plano. Pausas de voz >0,25s: solo 2 (0,42s y 0,31s, en uniones de acto). Formato decodificado capa por capa:
1. **Mundo persistente**: el mismo rio/selva de fondo en casi todos los planos; la camara se mueve (viaje hacia adelante, zoom a objetos). El agua se mueve siempre (textura viva = el plano nunca esta quieto).
2. **Titular cinetico arriba (texto SIN fondo)**: palabras que ya pasaron en gris tenue, la activa en blanco pleno; la frase se arma palabra a palabra. CLAVE: es la UNICA capa de lectura — no hay subtitulo-duplicado abajo. (Nuestro rechazo al doble karaoke se respeta: en referencias buenas el titular ES el subtitulo.)
3. **Palabra seleccionada con marco azul** (borde + 2 puntos en esquinas) sobre la palabra clave cuando la escena la prueba ("informes", "sospechosos:") — el marco dice "mira aca" sin texto extra.
4. **Objetos que entran con su palabra y escalan hasta ocupar su celda** (flip de tarjeta ? -> Petroleo en ~0,4s); sellos grandes rotados ("CREENCIA", "DESCARTADO", "TEORIA") como veredicto fisico del acto.
5. **Personajes reutilizables con poses** (investigador, nativo con vincha/collar, cientifico): entran, gesticulan (manos arriba = anticipacion), reaccionan; la cara cambia de estado con take (nunca snap seco).
6. **Diagrama que crece**: el corte de tierra se construye por partes (rio -> grietas -> presion -> vapor) a medida que se explica; numeros fisicos con etiqueta ("50 m", "10 metros", "+25 C", "-11 % variedad").
7. **Estructura de serie**: hook con lugar -> pregunta -> sospechosos (tarjetas) -> pruebas una por una (descartar con sello) -> teoria aceptada -> dato nuevo -> cierre abierto ("Pero...") + "PARTE 2" fijo abajo-izquierda durante el hook.
Aplicacion a la v7 (seccion Animacion de imagenes de la skill): camara con causa sobre ilustraciones, sello-veredicto, objeto que entra con su palabra, diagrama que crece; titular cinetico SOLO como unica capa de lectura cuando el molde lo pida (historia: sigue solo el subtitulo de abajo).
- Historia v7 animada (2026-12-31, reverse rio hirviendo): adoptadas camara con causa (sobre .cam seekable), diagrama que crece/cae (barra del disco por acto) y numero fisico con su palabra. Los sellos-veredicto tipo "CREENCIA" NO se adoptaron en esta plantilla: duplicaban el banner del acto y el check los marco text_occluded contra imagen/subtitulos; quedan como tecnica para casos donde no haya banner. Corrida 52976651646 success, SHA 12ebaafc...

### Reverse + adaptacion — Reel Racks "motor de video con Antigravity" (DhnGpu5hDg1) — 2026-12-31

Bajado con yt-dlp: 540x960@30 (formato de estudio), 58,5s, 1754 frames. Voz: -14,15 LUFS / pico -0,51 / LRA 2,5; **0 pausas >0,25s** (una sola voz continua, igual que nuestro encadenado con comas). Autor: racks.group; CTA "Comenta ANTI".
**Capas decodificadas:**
1. **Papel cuaderno como mundo**: fondo cuadriculado crema + espiral a la izquierda (rail fijo) + linea amarilla vertical = progreso de capitulo. Todo el video vive sobre el mismo papel (mundo persistente, como el rio de Eitan).
2. **Titular arriba = UNICA capa de lectura** (sin subtitulo abajo): la frase se arma palabra a palabra; la activa lleva **resaltador amarillo detras** (marker) o **subrayado dibujado a mano`; las pasadas quedan en gris tenue; la palabra clave se **encierra en ovalo** (circulo a mano) cuando la escena la prueba.
3. **Badge de paso fijo** ("PASO 1/2/3/4" negro con numero amarillo) arriba-izquierda bajo el titular: orienta sin texto extra; cambia por acto.
4. **Mascota robot reutilizable** (cabeza amarilla + auriculares): poses por estado — saluda, sostiene la carpeta, mira preocupado, encoge los hombros, apunta con lupa. Siempre en el suelo o integrada a la ventana.
5. **Ventanas/pantallas dibujadas** (barra amarilla con 3 puntos + titulo) que contienen la escena: la compu/plataforma ES el escenario.
6. **Grilla de tarjetas que se revelan**: 4 tarjetas "?" que giran a herramientas reales con sello "0EUR" en la esquina y contador "1 de 4... 4 de 4" (el diagrama crece contando).
7. **Objetos que entran con su palabra**: carpetas que se abren (brutos/referencias/exportados), lista "Guia de estilo" que se escribe por items, render que avanza con barra de progreso, reloj tachado = "ni horas de edicion".
8. Estructura: hook (resultado/ganador) -> 4 pasos numerados -> advertencia ("si te lo saltas" fotocopias) -> guia de estilo -> render -> CTA.
**Adaptacion a nuestra produccion (que SI se adopta):**
- Resaltador tipo marker detras de la palabra activa (CSS: fondo amarillo translucido; en nuestro molde oscuro = fondo solido cian, ya lo tenemos) y **subrayado/ovalo a mano para la palabra clave** cuando la escena la prueba: CSS puro (border-radius irregular + rotacion leve), sin assets.
- **Badge de acto/capitulo** (fondo solido, numero grande) arriba-izquierda: en historia = numero de acto; en tutorial = numero de paso. Barato y orienta.
- **Grilla que se revela con contador** ("1 de 4"): tarjetas ? -> contenido con flip; aplica a listas de herramientas/opciones.
- Mascota con poses = nuestro stick/personaje generado con misma descripcion (ya en molde); poses por estados keyed (skill oficial character.md).
- **NO se adopta**: papel crema claro (nuestro molde es oscuro, aprobado), espiral/rail (decoracion del autor, ocuparia zona segura), ni titular-como-subtitulo en historia (doble karaoke prohibido; en tutorial/explainer el titular cinetico puede ser la unica capa, como en el modelo).

### Reverse — MateManiaticos "que es realmente una derivada" (Facebook 1SragcPbRC) — 2026-12-31

Bajado con yt-dlp: **1617 s (26:57)**, 720x1280@30 (formato de estudio; existe 1440x2560), **48.510 frames exactos**. Video largo de YouTube migrado a Reel. Voz: pausas >0,5 s solo en uniones de capitulo (~0,51-0,87 s medidas en los primeros 650 s); loudnorm completo no medido (AV1+1617 s excede timeouts; muestra de 300 s sin cerrar).
**Capas decodificadas (todo vectorial/CSS viable):**
1. **Sistema de diseno oscuro tipo dashboard**: fondo #0a1626 con puntitos tipo estrellas, paneles con borde fino azulado y radio grande, tarjetas apiladas (formula/gráfico). Paleta por concepto: h=celeste, v=verde, a=naranja, delta t=violeta, delta h=naranja.
2. **Graficos animados que se dibujan** (curva h(t) que crece, secante rosa que rota a tangente naranja, punto con anillo y guiones que aparece): SVG paths con stroke-dashoffset = lo que ya sospechabamos de HyperFrames.
3. **Formulas construidas por partes con flechas-etiqueta**: cada termino entra con su color y su flecha ("CAMBIO DE POSICION", "TIEMPO TRANSCURRIDO"); las flechas se dibujan en ~0,4 s (tr1->tr3 en 320/320,4/320,8).
4. **Mascota fija reutilizable** (carita con lentes): aparece en los momentos de duda ("QUE SIGNIFICA ESA UNIDAD?") con burbuja "?"; cohete SVG con llama = mismo asset en todos los planos, escala/posicion variables.
5. **HUD vivo**: T+ 00:44 + ALTURA 20 003 m + flecha VELOCIDAD + pregunta grande cerrando el plano; el HUD es un personaje mas que reacciona (scale pop al cambiar el numero).
6. **Escena de videojuego 2D** (soldado/monstruo pixel-art plano + trayectoria de puntos + 2 graficos sincronizados x/y): mismo stack, sin 3D.
7. **Cierre-resumen**: lista numerada con checks por concepto + mini-formulas; "LO QUE HICIMOS" = el espectador sale con el indice.
**Recreable con nuestro pipeline — SI, con matices:**
- Graficos/formulas/HUD/mascota/tarjetas: 100 % HTML/CSS/SVG + GSAP seekable (mismo molde; cartas apiladas en vez de escena unica grande).
- El cohete y el monstruo son vectores planos simples (formas basicas), no ilustraciones IA: se dibujan una vez y se reutilizan.
- Diferencias de costo: (a) volumen de escenas — 1617 s = ~130 planos; nuestro ritmo de produccion hace cortos de 30-60 s; recrearlo entero es trabajo de dias, no de una corrida; (b) no hay subtitulo karaoke: la lectura va por titulos de panel + formulas; nuestro molde de subtitulo accesible abajo sigue siendo compatible (es lo que separa 3-4 palabras de delta de una lectura); (c) las formulas matematicas van como HTML (sup/sub) o MathJax lite; sin assets externos.
- **Veredicto: recreable al ~90 % tal cual** (y al 100 % de la mecanica). La calidad percibida viene del sistema (paleta por concepto + graficos que se dibujan + mascota), no de un motor especial. Adoptable por piezas: paleta por concepto, flecha-etiqueta por termino, HUD con numeros que poppean, mascota-duda.
- Prueba derivada (2026-12-31, corrida 52985266037 success, SHA e7442f16...): estilo MateManiaticos recreado en 23,4s — paneles, paleta por concepto (h celeste / v verde / dt violeta), grafico h(t) que se dibuja con punto movil, flecha-etiqueta por termino, mascota-duda con burbuja, HUD. Defectos honestos: (1) el HUD no se anima (queda 0 s / 0,0 m todo el video — en el modelo los numeros cambian y poppean); (2) el titular "instante." pisa la formula (en el modelo viene en su propio plano despejado); (3) la mascota/burbuja pisan el eje del grafico. Lecciones de check pagadas: el check local puede pasar y CI fallar en (a) text_occluded del subtitulo contra elementos cercanos a la franja inferior, y (b) contraste de texto SVG (fill claro no alcanza: el checker mide contra el fondo renderizado; etiquetas de eje como texto DOM solido si pasan). No entregar defectos 1-2 como finales: v2 debe animar HUD con keyframes de texto y dar plano propio al titular.

### Reverse x2 — Academia Chankonez (triangulos, 119,6 s) + Descifrado (5 familias IA, 765,9 s horizontal) — 2026-12-31

Ambos bajados con yt-dlp. Chankonez: 1080x1920@30 exacto, 3588 frames, **0 pausas >0,25 s** (voz continua total). Descifrado: 1280x720@30, 22977 frames, muestra de audio -14,14 LUFS / pico -0,95 / LRA 2,7 (practicamente la medicion de la referencia NamasData).

**Chankonez — la sincronia como sistema:**
1. **Mundo persistente minimo**: papel verde cuadriculado + panel central + titulo fijo arriba. Todo ocurre dentro del panel: el dibujo ES la explicacion.
2. **El dibujo se construye con la frase**: los lados se trazan (stroke) cuando se nombran ("base 3, altura 4, hipotenusa 5" — u1/u2 en 12,0/12,4 s muestran la frase y el lado apareciendo); las marcas de lados iguales (||) entran cuando se dice "son iguales"; el angulo se rellena de amarillo al nombrarlo.
3. **La formula se arma por iconos**: las deducciones se escriben con simbolos (cuña + cuña = 53 grados) debajo del panel, en el momento exacto de la frase. La pasada queda visible (no borra: acumula).
4. **Subtitulo de dos niveles**: frase ambiental tenue arriba ("53 y 37 son aproximados" fija) + frase activa en píldora oscura abajo. Es karaoke por bloques, no por palabra: la frase activa cambia con la idea.
5. Cierre con desafio ("AHORA TU: el de 8 grados? base? altura?") = el espectador sale con tarea.

**Descifrado — la sincronia como orquestacion (horizontal 16:9):**
1. **HUD de capitulo persistente**: barra "FAMILIA 01/05 - CEREBROS DE TEXTO + CAP 02 + 15,7 %" (el % es el progreso del video a un decimal: 12,1 -> 12,8 entre v3 y v1). Orientacion constante sin texto extra.
2. **Fondo por familia** (azul=cv texto, violeta=imagen, naranja=video, verde=audio): el color ORIENTA antes de leer.
3. **Tarjetas con datos que se llenan**: barras de porcentaje (Fotorrealismo 99 %), contadores, opciones CAMBIO 01/02/03 que aparecen con la frase. El dato entra con su palabra, nunca antes ni despues (s1->s3 en 0,8 s solo cambia el % del HUD: todo lo demas quieto).
4. **Metáfora animada central** (Bibliotecario Infinito con anemia de punteros/puntos que derivan): capa ambiental siempre viva detras del dato.
5. La mascota/avatar es un icono reutilizable (carita con lentes), no un personaje actuando.

**Conclusion para educativos 2-3 min (adoptar):**
- **Dibujo que se traza con la frase** (stroke-dashoffset anclado a wordtimings): es EL recurso de sincronia; nuestro grafico de la derivada ya lo usa; generalizarlo a todo trazo/lado/borde.
- **Acumular, no borrar**: cada paso queda visible; el panel muestra el razonamiento completo al final.
- **HUD de capitulo con progreso %**: barato (un div + un contador por keyframes de texto, como el HUD de la derivada pendiente de animar), orienta en videos largos.
- **Fondo/color por capitulo**: el ojo ubica sin leer.
- **Bloque activo en píldora** (frase actual destacada, resto tenue): patron de subtitulo por bloques compatible con nuestro karaoke por palabra (la activa es la palabra; el bloque es la frase).
- Duracion 2-3 min confirmada como optima educativa: 30-45 planos de ~4 s, una idea por plano, cierre con resumen o desafio.

## Stack evaluado 2026-12-31 (Lenis, GSAP/plugins, Vanta, React Bits, motion-js)

- **GSAP ya es el motor** (cdn 3.15.0 pinneado en cada composicion). Lo nuevo
  util de los plugins gratis (Webflow los libero todos): **MotionPathPlugin**
  (la pelota del ejemplo 2min podria seguir la curva con un path, sin
  keyframes manuales), **DrawSVG** para trazados (equivalente a nuestro
  dashoffset, mas comodo), **ScrollTrigger NO aplica** (sin scroll en
  seekable), **SplitText** para titular por palabra sin armado manual.
  Registrar MotionPathPlugin/DrawSVG como opciones del molde, no instalar.
- **Lenis** (smooth scroll): NO aplica a video seekable (no hay scroll, no
  hay RAF libre). Solo revisitar si algun dia el pipeline graba una pagina
  real con scroll (molde captura en vivo).
- **Vanta** (fondos 3D Three.js/p5, ~120kb gz, RAF libre): NO tal cual
  (sus efectos corren con reloj propio, no seekable). USAR la tecnica:
  shaders deterministas (tiempo = t de la composicion) ya probables con
  shaders propios; three ya esta en el stack (molde 5). No instalar Vanta.
- **React Bits** (repo real: DavidHDev/react-bits, el link DavidHaz da 404;
  240 componentes animados React gratuitos + Pro pago): NO como dependencia
  (React, RAF libre, interactivo). SI como catalogo de ideas: copiar la
  receta de un efecto (texto/fondos/tarjetas) y reimplementarla seekable en
  vanilla+GSAP dentro de la biblioteca propia. Pro = pago, fuera.
- **Reel DhlyF5wh9jV** (@techfren): "reemplace Remotion con mi herramienta
  motion-js, 3 escenas 6,9s en M1 Pro vs 18,2s Remotion". Confirmacion de la
  ruta ligera (ya estamos ahi con HyperFrames); motion-js no se instala:
  nuestro cuello no es el render (~5 min en Actions) sino QA/construccion.
- **Post DhKFTCjheko** (@vdmsocial): carrusel "15 repos para Antigravity
  editor de video IA" detras de comentario-gate; sin acceso al contenido,
  sin valor accionable (ya cubierto: HyperFrames/forks/registry oficial).

## Post-mortem QA — derivada-2min (corrida 53012577778), 2026-12-31 18:08

Auditoria frame a frame del MP4 renderizado (no snapshots): el QA paso por
3 agujeros reales:
1. **Muestreo sesgado**: snapshots solo en 16/24/32/44/80 s. El defecto de la
   pelota tapando "MOVIMIENTO" vive en 2-11 s; el de "por/eso" translucidas
   en los quiebres de 0,09 s; el tangente mal dibujada (pendiente 0,653 en vez
   de real, calculada mal) es visible en 32-86 s sin que nadie la mirara con
   ojo matematico. Regla nueva: auditar el MP4 final con frames cada ~3 s +
   un sheet denso del ultimo cuarto, no solo snapshots previos al render.
2. **Snapshot != MP4**: el snapshot de VM1 miente en dos cosas: (a) los
   tweens de color con duracion 0,08 quedaron a mitad de camino (opacidad
   ~0,5) en captura de frame a frame real, en snapshot se veian limpios;
   (b) los tl.call() de HUD se ejecutan al avanzar el reloj en snapshot pero
   en render por seek se disparan en orden distinto. El gate valido es el
   MP4 renderizado, siempre.
3. **Sin verificacion matematica/semantica del contenido**: la tangente con
   pendiente 0,653 era geometricamente falsa (el valor real de la curva en
   pantalla es ~0,33 con el preserveAspectRatio="none" estirando x) y el
   punto verde quedo clavado en t=9 desde los 23 s. El check tecnico no
   valida sentido: hay que leer cada elemento con la frase que lo nombra.
Defectos del ultimo cuarto (74-86 s): ninguna palabra activa durante un
silencio de voz de 1,26 s (44,9-46,2) ni en los huecos de 0,42 s; "por/eso"
quedan translucidas ~0,5 opacidad en cada quiebre de pildora.

## Editor de video: evaluacion 2026-12-31 (pregunta de Claudio)

- **HyperFrames ES nuestro editor**: HTML+GSAP+Three+FFmpeg en Actions, con
  check/snapshot/render. Es el mismo oficio que editar a mano (Motion
  Canvas / Revideo abren editor visual, pero el "lienzo" sigue siendo
  codigo y el render es el mismo). El cuello no es el render: es
  construccion + QA (el post-mortem de arriba).
- **Revideo** (fork open-source de Motion Canvas, rendering headless):
  candidato real si se quisiera editor visual; hoy agregaria un segundo
  motor para cero ganancia medida. **Remotion**: licencia por empresa para
  uso comercial -> descartado. **motion-js** (@techfren): sin repo publico
  verificable hoy, no instalable.
- Conclusion: NO sumar un editor. Extraer la logica util al pipeline
  actual: codificacion con parametros editables (como el builder de la
  pista) + preview en el gate (snapshot/MP4 auditado). El "editor" es el
  builder + el storyboard por palabra + el QA post-render.

## Reverse — Reel Facebook 1EDeqpi4o5 (El Canguro Gymbro, "sin parar", 35,8 s, 720x1280@30, 1073 frames) — 2026-12-31

- Voz: silencios >0,25 s solo 3 (0,31/0,29/cola 0,70) = continua total. Mundo
  persistente: gimnasio con piso y linea roja, camara casi fija con punch-ins.
- Capas: (1) **personaje articulado por huesos** (maniqui con articulaciones
  visibles: flexiones/abdominales/escaladores/plancha con ciclo real);
  (2) **HUD persistente** badge "Vuelta 1/3..2/3" + barra de ejercicios
  (10/20/15/40/30s) que se enciende por ejercicio; (3) **numero fisico grande**
  con etiqueta del ejercicio; (4) **grilla circular del circuito** (5 tarjetas
  en orbita punteada que se revelan); (5) **barra de Energia** vertical que
  baja; (6) **titular arriba** + karaoke por palabra **grande sin pildora**
  (1-2 palabras, escalar: titular con fondo vs karaoke solo texto);
  (7) mascota/logo canguro con bata (presenter fijo); (8) **barras Apunta/No
  apunta** de comparativa con personaje parado sobre la verde; (9) tarjetas
  Lunes vs siguiente con "?" (progreso). Estructura hook->circuito->energia->
  que-apuntar->dato 138 estudios->CTA loop.
- Viabilidad en nuestro stack: **90 % tal cual** (todo es SVG/GSAP por capas
  sobre mundo persistente; el personaje por huesos es la unica pieza nueva:
  rig SVG por estados, planas como las ilustraciones generadas de la
  historia). Lo pago: NO hay nada pago en este modelo (sin diffusion).
- Tiempo estimado con metodo (biblioteca + storyboard + QA post-render):
  este formato (35 s, ~8 planos, personaje articulado 1a vez) = **2-3 h**
  (personaje-rig ~45-60 min la primera vez, reusable despues); un educativo
  de este estilo de 2-3 min con el rig ya hecho = **3-5 h**. Sin rig
  (personaje estatico por poses sueltas) baja a ~1-1,5 h pero se pierde el
  ciclo de ejercicio real.

## Reel Df09_QZh_-w (10 repos para editar video, @sahni.ai) — evaluado 2026-12-31

Instagram dio 429 para descargar; el guion completo viene del fetch publico.
Repos nombrados (verificados por API, 2026-12-31): lemo-opuscar
(lemomo-ai, 34,9k estrellas, estilos de cine en codigo para Claude Code),
openfilm (editor local en navegador para tweaks por plano, sin repo
confirmado), ffmpeg-skill (kajisho5, 19,7k, 42 herramientas FFmpeg para
agentes), anything2explainer (Vincentwei1021, 4,4k, tema->explainer
narrado), manimgx (academa-labs, 3,2k, Manim con core Rust/GPU).
Veredicto para nuestro stack: ninguno reemplaza HyperFrames+Actions (ya
cubierto y medido); ffmpeg-skill y anything2explainer ya estan como
tecnicas adoptadas; lemo-opuscar = catalogo de estilos para copiar recetas
seekable; manimgx solo si se quiere 3D matematico real (Three.js ya cubre
el molde 5); openfilm sin repo verificable = no instalable. Los otros 5 de
la lista quedan detras del gate de comentarios, sin valor accionable.

## Repo raea (shinyobjectz/raea, Render Anything) — evaluado 2026-12-31

- Que es: motor de render TypeScript (Solid+Three.js) sobre GPU propia,
  180 frames en 0,8 s, `raea render scene.tsx out.mp4`, ray tracing Slang/
  WebGPU, MCP para agentes, editor en navegador (`raea serve/page`), corte
  "by the words" (captions siguen al corte), variantes por parametros.
  Licencia FSL-1.1-ALv2 (uso libre salvo producto competidor; 2 anos ->
  Apache 2.0). Instala con curl desde raea.io.
- Veredicto: NO para nuestro pipeline. (1) Su ventaja es GPU local (M5 Pro);
  en VM1 (956 MB, sin GPU) y en runners de Actions sin GPU cae al camino
  FFmpeg lento — perdemos justo lo que promete. (2) Licencia FSL no es
  MIT/Apache: no se puede redistribuir ni usar en producto competidor sin
  pensarlo. (3) Es un segundo motor completo (Solid/TSX + editor propio)
  cuando HyperFrames+GSAP+Actions ya esta probado en vivo.
- Util (tecnicas, no adopcion): corte por palabras con captions que siguen
  al corte (en nuestro caso: subtitulo generado desde wordtimings, ya
  hecho), variantes por parametros desde un solo archivo (`--in k=v`),
  y render de un solo frame para probar antes del video completo (nuestro
  snapshot --at, ya hecho). Registrar como referencia, no instalar.

## Optimizacion del pipeline con avances de la comunidad (2026-12-31)

Busqueda web: registry oficial de HyperFrames (~450 bloques/componentes:
transiciones, overlays, titulos, kinetic type, captions, charts, mapas,
3D, camera moves — ya descargado en la skill oficial), skills de
faceless-explainer (sweet spot 30-90 s, cap ~3 min), higgsfield-faceless,
storyboard skills, Remotion como alternativa programatica. faster-whisper
(SYSTRAN, CTranslate2) sigue siendo el camino para word_timestamps desde
audio ajeno (sin instalar todavia en el pipeline).

Palancas para NUESTRO pipeline (sin cambiar de motor):
1. **Registry oficial ya integrado**: usar bloques verificados (templates/
   captions/charts) en vez de reinventar cada plano -> menos iteraciones
   de check. La biblioteca propia suma lo que el registry no trae (HUD que
   cuenta, trazado sincronizado, mascota).
2. **Storyboard por palabra ANTES de construir** (ya es el metodo): el
   ahorro grande no es el render sino no construir dos veces.
3. **Snapshot inmediato + auditoria post-render**: snapshot para iterar,
   MP4 auditado para entregar (post-mortem 31/12).
4. **Paralelizar planos con subagentes**: cada plano aislado (4-6 s) es una
   unidad de trabajo independiente; construir N planos en paralelo baja el
   tiempo de pared sin tocar el metodo.
5. **faster-whisper cuando haya audio ajeno**: hoy la voz propia sale del
   WordBoundary de Edge TTS (mas exacto); Whisper solo para audios de
   terceros. Sigue sin instalar (documentado, no ejecutado).
Lo NO adoptado: Remotion (licencia comercial), diffusion/video-gen pago,
editores visuales nuevos (mismo modelo, ganancia no medida).

## Alternativas open source para lo pago / con licencia (2026-12-31)

Busqueda web por pieza descartada:
- **Remotion (licencia comercial por empresa) -> Revideo / Motion Canvas
  (MIT, HyperFrames tambien MIT)**: open-source real, headless rendering.
  NO se adoptan hoy: seria un segundo motor sin ganancia medida; quedan
  como candidatos documentados si alguna vez se quiere editor visual.
- **Video-gen pago (Runway/Replicate/HeyGen Pro) -> modelos open-source
  (HunyuanVideo 13B, LTX-2.5, Wan VACE)**: TODOS necesitan GPU real; en
  N4020/UHD600, VM1 sin GPU y runners sin GPU no corren. La alternativa
  gratis real sigue siendo NO usar diffusion: capas SVG/GSAP por codigo
  (Motor B) + ilustraciones generadas puntuales. Sin GPU no hay plan B de
  diffusion, y eso esta bien: el modelo de referencia (Canguro) se hace
  90 % con codigo.
- **Voz TTS paga (ElevenLabs/Cartesia) -> Kokoro (Apache-2.0, 82M params,
  CPU, timing por palabra)**: candidato serio SOLO si Edge TTS deja de ser
  gratis/suficiente; hoy Elena -12% + WordBoundary es gratis y exacto para
  voz propia.Kokoro queda documentado, no instalado.
- **Whisper pago -> faster-whisper (MIT, CTranslate2, CPU int8)**: ya
  documentado; solo para audio ajeno.
- **HyperFrames Pro (reverse automatizado) -> reconstruccion manual frame
  por frame (protocolo reverse paso a paso)**: ya es nuestro metodo
  gratuito y verificado en 6 reverses.
Conclusion: el stack ya es 100 % open-source/gratis en sus piezas vivas
(HyperFrames MIT, GSAP gratis, Three.js MIT, FFmpeg, Edge TTS). Lo pago
descartado tiene alternativa documentada pero ninguna corre en nuestro
hardware sin GPU; no se instala nada nuevo por esto.

## Evaluacion de 5 repos para el pipeline (2026-12-31) — SIN INSTALAR

| Repo | Licencia | Agrega a la PC | Uso comercial | Veredicto |
|---|---|---|---|---|
| fahniazz/shorts-studio-skills | MIT (repo + cartoon-3d-short) | Node 20+ (ya), Remotion + @remotion/three + three + @react-three/fiber en un proyecto aparte, Chrome para render, Python3+pillow/numpy, ffmpeg (ya). Opcional ElevenLabs (pago) | El codigo MIT si; Remotion tiene licencia por empresa para uso comercial — el motor NO es libre para vender | NO instalar: exige Remotion (descartado por licencia) y un segundo motor React/GL. Util solo como referencia de tecnicas (captions word-synced, gate numerico de staging, QA de saves) |
| danielwh2/ply2d | MIT | npm ply2d (renderer 6,9 KiB gzip, cero deps runtime; React peer opcional). Skill: Python3+Pillow+NumPy solo para el slicer de 4 vistas. Cero WebGL | Si, MIT pleno | **Candidato real**: sprite-stacking 2.5D sin WebGL (corre en VM1/CPU), adaptadores vanilla/React/Godot/Phaser/Unity, importers glb/obj/vox/aseprite/png, IK rig 2-3 huesos + gait controller (util para el personaje tipo Canguro). Falta: probar seekable (su loop es RAF -> hay que manejar t por frame, no es drop-in). No instalado; requiere OK explicito |
| Aaryan1524/Visualize | MIT (c) 2026 Aaryan1524 | Node 24+ (VM1 tiene 22: habria que actualizar), Chrome/Chromium (ya en VM1 como headless-shell de HyperFrames), Kokoro TTS ~90 MB offline una sola vez, pnpm 11 para dev. Es una skill de agente, no un motor de video | Si, MIT | NO como motor de video: produce lecciones HTML interactivas (no MP4 seekable). Util como referencia de metodo: modelo verificado contra casos independientes (domains/), strict builds con review, player con captions/camera. El chequeo semantico nuestro va por ese camino |
| scrolltide/ai-studio-skill | Skill/instrucciones MIT; **las 12 builds y assets son (c) Scrolltide: uso en tus sitios y de clientes, NO redistribuir como templates**; libreria completa 700+ = plan pago (Yearly/Lifetime) | Playwright + Chromium (npm i -D playwright && npx playwright install chromium) una vez por proyecto; plugin Claude Code o copia manual a ~/.claude/skills | Parcial: el codigo de las builds se puede usar en sitios propios/de clientes; no revender/redistribuir. Para VIDEO comercial propio, riesgo de interpretacion | NO instalar: es para paginas con scroll (Lenis-like), no video seekable. Sus patterns (self-drawing paths, parallax por capas, camera moves) refuerzan tecnicas que ya usamos; nada accionable directo |
| mankidev/antialgorithm | MIT | Python3; check.py pide numpy+Pillow+rsvg-convert (o cairosvg + lib cairo de sistema). Skill de texto + scripts chicos (seed/moves/rough/check) | Si, MIT | NO como pieza de video: es una skill creativa (alejarse de la primera idea promedio). Util indirecto: check.py de SVG (texto fuera de borde/bajo contraste) se parece a nuestro gate visual; la idea de "nombrar el primer pick y moverse" sirve para guiones. No instala nada del pipeline |

Conclusion general: de los 5, solo ply2d es candidato a pieza del
pipeline (sprite-stacking sin WebGL + rig IK), y aun asi requiere prueba
seekable previa. Los demas: MIT en el papel pero motor equivocado
(Remotion/React, HTML interactivo, scroll web) o licencia de assets
limitada (Scrolltide). Nada instalado; queda a decision de Claudio.


## Sculta + BoneDry + Jolteon - animacion 3D headless (verificado 2026-12-31)

Pregunta: ¿podemos hacer animaciones 3D con Sculta? Verificado en vivo:

- **Sculta (wrong-nebula/sculta)**: motor de modelado 3D en Rust sin GPU
  (`box/cyl | mat | cut`), exporta `.glb` estatico + preview PNG + SVG. NO
  anima: sin rig, sin clips. Binarios nativos <9 MB, `npx -y sculta-3d`.
- **BoneDry (wrong-nebula/bonedry)**: la hermana de animacion. Rig/kinematics
  headless Rust 1,5 MB: rig procedural 2D/3D, IK (2-huesos, Jacobian,
  FABRIK), piel DQS, cloth XPBD, ciclos procedurales (walk/gait), clips
  keyframed, retargeting `.glb`->`.glb sorted` (lee clips de Blender GLB).
  Exporta animaciones a glTF 2.0 morph targets (`.glb`), OpenUSD, Spine,
  Godot, SMIL (`.anim.svg`). Render propio: SOLO contact-sheet de 8 frames
  (software Z-buffer, sin MP4); MP4 via Jolteon o ffmpeg. Licencia dual
  MIT/Apache-2.0. Modo seekable: sin confirmacion oficial de seek por
  tiempo (no figura en el README verificado); su modelo es Baker/clips
  pre-renderizados, no timeline seekable de HyperFrames.
- **Jolteon (wrong-nebula/jolteon)**: renderer headless Rust ~1 MB,
  cero dependencias, CPU realtime/fast/path-traced OpenPBR v1.1.2,
  deterministico. Turntable MP4 real-time 1080p/4K solo con backend GPU
  (Metal/Vulkan); en CPU sin GPU: frames PNG sueltos/hojas de contacto.
  Renderiza escenas y animaciones de otro productor. MIT.

Veredicto para la fabrica: NO adoptar como motor. El stack vivo
(HyperFrames seekable + GSAP + Three.js dentro de la pagina) ya hace 3D
seekable y lo prueba en cada render; Sculta/BoneDry/Jolteon serian un
segundo motor con salida por frames/GLB pre-renderizada, fuera del
contrato seekable probado (snapshot/t en cualquier instante).

Uso legitimo futuro (solo con OK explicito y prueba aislada previa):
cadena post-render en Actions = sculta (modela pieza) -> bonedry (anima
rig/clip) -> frames GLB -> ffmpeg (MP4) -> insertar como clip temporizado
dentro de una composicion HyperFrames. Tractor de uso: objetos rigidos o
mecanismos simples (robot, brazo, vehiculo), NO personajes expresivos:
eso sigue en poses SVG/CSS o, si algun dia se aprueba, ply2d (candato
con prueba seekable pendiente).


## Prueba real Sculta+BoneDry en la fabrica (2026-12-31, corrida 53042901232)

La cadena se probo de punta a punta, no solo en papel: binarios oficiales
Linux x86_64 descargados de releases (`bonedry v0.2.0` 2,6 MB, `sculta
v0.6.0` 7,3 MB, ELF verificados, NO versionados), brazo robotico modelado
en Sculta-Pipe (4 partes, watertight), rig de 3 juntas hinge + clip
`saludo` 4 s/30 fps en BoneDry (`--strict`, lint swept_collision limpio),
GLB de 27 KB con animacion `saludo` (8 canales), renderizado seekable en
Three.js dentro de HyperFrames (`mixer.setTime(t)` conducido por un tween
GSAP de 4 s): snapshot QA en Actions (0/2/3,9 s) + render completo +
auditoria del MP4 (sheet 1/s) confirman movimiento continuo y consistente.

Veredicto actualizado: la cadena ES viable como tecnica aislada (objetos
rigidos con juntas reales), no como motor. El GLB externo se comporta
como cualquier elemento temporizado (seekable, snapshot, render en
Actions). Costo real: materiales de Sculta se ven apagados en Three.js
plano (look CAD oscuro) - a un video final hay que darle materiales/luces
propios. Sigue la regla: default Three.js dentro de HyperFrames; Sculta+
BoneDry solo con OK explicito y prueba aislada por proyecto nuevo.


## Reverse - Reel Facebook 19peV6P4iC (Cyberom Systems, ataque XZ) - 2026-12-31

Bajado con yt-dlp: 720x1280@30, 172,6 s, 5178 frames, AV1 5,5 MB.
Titulo: "Medio segundo freno el ataque mas paciente de Internet".
Voz -14,1 LUFS, pico +0,6 dBTP (picoso), LRA 2,6. Cortes: solo 15
cambios en 172 s = planos largos de 4-32 s; la animacion vive DENTRO del
plano. Voces sin silencios medibles con silencedetect (registro continuo;
el silencio de respiracion queda bajo el umbral del filtro).

Capas decodificadas:
1. Mundo 3D persistente: maniqui articulado de cabeza blanca en oficina
   oscura (escritorio, monitor, lampara, taza, estanteria). Personaje
   reutilizable, poses por plano (teclea, se inclina, mira). Camara que
   viaja y hace punch-in (desk -> pared de cubos -> detalle).
2. Maqueta 3D del ecosistema: pared de cubos 3D que representan proyectos;
   el cubo del proyecto nombrado se ilumina/rodea con su palabra; tarjeta
   con titulo + descripcion + leader-line a la pieza. Cubos corruptos en
   ROJO con tarjeta "archivos de prueba".
3. Titular cinetico arriba SIN fondo, frase corta por plano, activa en
   AMARILLO (nunca fondo solido). Sin subtitulo abajo: el titular ES la
   unica capa de lectura (molde historia sigue prohibiendo doble).
4. Chips de fecha/era ("MARZO 2024", "FEBRERO 2024") arriba-izquierda con
   punto de color; numeros fisicos grandes ("2024", "0.299s -> 0.887s"
   antes/ahora en rojo/verde); cronometro/objetos 3D (reloj, robot) como
   cierre de acto.
5. Estructura: hook (numero) -> personaje con problema -> prueba (los
   cubos se tiñen) -> numero que prueba -> cierre abierto.

Factibilidad con nuestro stack: ~90 % tal cual. El mundo 3D se resuelve
con Three.js dentro de HyperFrames (maniqui simple + oficina primitiva +
camara seekable; ya probado en el molde 5). La maqueta de cubos es
instancing trivial + emissive por bloque anclado a la palabra + leader
line SVG/CSS. Lo que NO se copia: render path-traced tipo Jolteon/Blender
(calidad de luz cinematografica) ni el maniqui con skinning fino; con
luces Three.js propias se llega al mismo lenguaje visual, mas plano.
Sculta+BoneDry aportaria las piezas rigidas, pero Three.js seekable solo
es mas simple (ver prueba 53042901232).

## Reverse - Reel Facebook 1D53kNkB3Z (Motivamente, Musashi) - 2026-12-31

Bajado con yt-dlp: 720x900@30 (4:5 vertical, NO 9:16), 1105,2 s, 33155
frames, AV1 22,4 MB. Titulo: "Que hace falta para dominar algo de verdad"
(7 momentos de vida + 7 ideas del Libro de los cinco anillos).
Voz -14,1 LUFS, pico -1,2 dBTP, LRA 3,9. Sin silencios medibles
(silencedetect 0 pares a todos los umbrales probados, registro continuo).

Capas decodificadas:
1. Pizarron oscuro persistente (fondo unico todo el video) con textura.
2. Titular/lectura central por frase, activa en AMARILLO DORADO con
   subrayado de rotulador; resto blanco/gris. Cero subtitulo abajo:
   la frase grande ES el subtitulo (unico capa de lectura).
3. Numero-año dorado grande ("1596", "1612", "1645", "1978", "2008") +
   nombre en versales + subtitulo tenue; numeros fisicos ("60+", "+100",
   "x2,85", "76%/39%" con barras).
4. Iconografia de linea blanca dibujada por trazo (isla, olas, balanza,
   flecha, casa): stroke-draw sincronizado con la frase.
5. Personaje minimalista de linea (stickman con corona/espada) como
   mascota recurrente en poses simples.
6. Tarjetas de capitulo "IDEA IV / V / VI" con titulo; listas con checks
   y tachaduras (alternativas descartadas); citas entrecomilladas; barra
   de progreso NO visible (el indice es verbal).

Factibilidad con nuestro stack: ~95 % tal cual, sin nada nuevo. Es el
molde explainer/dashboard ya validado: fondo persistente + frase central
con clave dorada + trazado sincronizado + numeros fisicos + mascota.
El formato 4:5 (720x900) es cambio de lienzo trivial en HyperFrames.
Lo que NO se copia: duracion 18 min (nuestro optimo educativo acordado
es 2-3 min; la estructura capitular se condensa a ~30-45 planos).

## Conclusion conjunta (2026-12-31)

Ambos son replicables con el stack vivo (HyperFrames + GSAP + Three.js +
Edge TTS congelado + Actions). El primero suma el mundo 3D con camara que
viaja (molde 5 ya existente, sin motor nuevo); el segundo confirma el
explainer de pizarron con clave dorada como variante de la biblioteca.
Ninguno pide dependencia nueva ni cambio de motor. Lo unico caro en
ambos: el volumen de storyboard (A=16 planos / B=7 capitulos).


## Bateria de pruebas 30 s por tipo (2026-12-31)

Cuatro pruebas cortas, una por tipo de video que el stack ya puede
hacer, todas con snapshot QA en Actions y check 0 errores en CI:
tutorial captura-modelo (corrida 53044611078), historia ilustrada
(53044613732), explainer/dashboard de triangulo (53044616178) y
pizarra Motivamente/Musashi (53046313871 tras fix de CSS). Las cuatro
pasaron el gate de snapshot: elementos entrando con su palabra,
subtitulo accesible con una sola activa, numeros fisicos sin tapar
caras. La de Musashi exigio 3 ciclos de diagnose por CSS del builder
(regla .goldline que nunca se inyecto; el contenedor .board era
inocente) + separacion de lineas por content_overlap del check.
Leccion: el builder generico de la bateria inyectaba la paleta del
tutorial en los cuatro tipos; en produccion cada tipo lleva su CSS
propio verificado por snapshot antes del render (gate ya vigente).

Las pruebas usan voz concatenada x2 (Edge TTS Elena -12% sobre guion
propio corto, sin voz nueva larga) para aislar la tecnica visual, no
son videos finales: quedan como moldes reutilizables por tipo.

**Render completo de la bateria (mismo 31/12 19:28)**: tras el gate
de snapshots, las 4 se renderizaron con mode=render y llegaron a
Telegram (corridas 53048520503 tutorial, 53048522746 historia,
53048524957 explainer, 53048526865 musashi; MP4s de 1,1 a 3,6 MB).
Auditoria del MP4 de Musashi (sheet 1/4 s): textos centrales grandes
y centrados, una sola activa por frame, sin recortes. Los snapshots
de QA no envian nada a Telegram por diseno (mode=snapshot); el modo
render si entrega.

**Causa raiz (auditoria MP4 19:32): el builder generico de la bateria
nunca inserto el `<audio>`** -> MP4s sin stream de audio (verificado
con ffprobe: solo h264). Ademas: tweens de karaoke con duracion
0.08 s dejaban palabras translucidas a mitad de fundido en los
quiebres de pillula (mismo defecto que la derivada-2min; en snapshot
se ven limpios), y en Musashi un `</div>` huerfano del fix de CSS
cerraba #root antes del audio (extra_closing_tag en check).
Fix en una tanda: audio `<audio class=clip data-track-index=30>`
dentro de #root en los 4, karaoke duration 0.001 (salto limpio),
div balanceado en Musashi. Renders nuevos: tutorial 53049436985,
historia 53049439741, explainer 53049442594, musashi 53049759117
— los 4 con stream aac y LUFS -16,2/-16,5 tras loudnorm.
Regla: toda composicion lleva audio desde el builder; el gate
valido sigue siendo el MP4 auditado (ffprobe de streams + frames),
no el snapshot.

**BATERIA DESCARTADA POR DEFECTUOSA (2026-12-31 19:48, juicio de Claudio):**
repetia la voz x2 concatenada (atajo invalido), la historia (Marcos)
salio mal en imagenes, y las 4 tenian defectos. NO usar como moldes
ni referencia. Decision nueva: reproducciones fieles frame x frame,
~60 s, con diagnose en cada etapa (guion/voz/storyboard/snapshot/
render/auditoria MP4). Las referencias documentadas (Eitan, Showpinart,
Cyberom, Motivamente, MateManiaticos, Chankonez, Descifrado, Canguro,
Racks, natacion) siguen vigentes como fuente de estrategias; lo que
se descarta es la implementacion de la bateria.

**Reproducciones fieles 60 s (2026-12-31 19:48-20:05, diagnose por etapa):**
4 carpetas 20261231-repro-{eitan,showpinart,cyberom,motivamente}-60,
voz UNICA por video (Edge TTS Elena -12% WordBoundary, 46-54 s; 1
hueco interno ~1,1 s heredado del TTS cada uno, documentado; jamas
voz repetida concatenada). Diagnose de snapshots en Actions cazo en
vivo: (a) pills en flujo que crecen hacia arriba pisando todo ->
pills absolutas con alto fijo en #subs; (b) tweens de visibilidad
sobre clips (bignum/CTA de Showpinart) prohibidos por el check ->
clips temporizados disjuntos; (c) solape de 0,35 s entre pill saliente
y entrante (ocultacion tardia en el builder) -> cap a entrante-0,01;
(d) numero fisico/pressure/line3 en la franja del subtitulo -> arriba;
(e) camara 3D de Cyberom dentro de la cabeza -> mas lejos, sin zoom;
(f) ano dorado invisible hasta su palabra (fromTo) -> set visible en 0.
Renders finales auditados en el MP4 (no snapshot): los 4 con stream
aac (LUFS -16,2/-16,4), frames con una sola activa y sin recortes.
Defectos menores restantes declarados: Cyberom = cubo rojo apenas
visible en el borde y brazo del maniqui cruzado; Eitan = bigword ?
chico; el titular cinetico unico de las referencias se mantiene como
titular de escena + subtitulo congelado abajo (regla de fabrica:
nunca doble karaoke) — no es copia literal de esa capa.

## 2026-12-31 — Motivamente fiel v2 (validacion del metodo refactorizado)
Rehacer la repro mas desligada del molde (Motivamente) con el metodo por etapas: frase central como UNICA capa de lectura sin pildora abajo (el error de v1), iconografia de trazo que se dibuja con su palabra, badges numericos bajo la frase. Diagnoses reales: voz limpiada por reescritura de la clausula con hueco TTS (1,08 s aceptado documentado); check marco text_occluded del badge 1962 sobre 'personas' (53054848387) -> badges a top 745px; snapshot mostro iconos invisibles (strokeDashoffset seteado sin animar, 53055072453) -> tween de dibujo por palabra ancla (53055423325). Render auditado 53055890964: 45,2 s h264+aac 720x900, -16,37 LUFS. Lecciones incorporadas a la skill html-vid v3 (commit zapia-skills 7a7d285).

## 2026-12-31 — Motivamente 2D+3D v4 (solo stack previsto, sin imagenes generadas)
Pedido explicito de Claudio: ilustraciones con el stack previsto (animaciones 2D y 3D), no generate_image. 9 escenas SVG/GSAP (silueta+vela, violin roto+medalla, amaneceres/checks, reloj, pentagrama torcido, arco suave, sendero, cajon) + puente Three.js seekable con clave dorada en 'sostener'. Diagnoses: check marco invalid_inline_script_syntax (selectores con comillas sin escapar en fromTo de reloj/flama) -> selectores simples; snapshot mostro bignum 1962 recortado y duplicado 2D/3D -> bignum arriba, escena 10 sin SVG. MP4 auditado 53058749649: 32,5 s, -16,29 LUFS. Skill v5 prohíbe imagenes generadas para ilustraciones.

## 2027-01-01 — Reverse Nelito1 cama abatible v1 (prueba 60 s)
Repro del reel FB 1550390270317811 (Nelito1) SOLO con el stack: mundo 3D Three.js seekable 720x1280, maniqui articulado por juntas, cama abatible (bisagra+pistones+patas), voz por planos ES, karaoke abajo. Render 53085831406: 45,3 s h264+aac 720x1280, -16,14 LUFS, SHA f31c70f4.
Diagnoses de la corrida: (a) check Contrast 2 errores (53084259577): titulo blanco sobre pared crema clara + palabras .pill span opacity .45 sobre fondo oscuro no era el problema, lo era el titulo; fix titulo con fondo oscuro+bordes y span .72. (b) outside_safe_zone (#titulo top, #subs bottom) -> titulo top 220px con laterales 110px, subs bottom 360px ancho 560px; OJO: warnings quedan pero no bloquean (contraste si bloquea). (c) Snapshots que pasaban el check tecnico pero mostraban errores reales: maniqui hundido en el final (hips.y 0.02), acostado sin rotar cuerpo entero, escritorio leido como losa vacia; fix poses por pesos (sitW/standW/lieW/endW) + props en el panel + camara wide mas cerca.
Defectos v1 declarados: poses primitivas; al bajar la cama el maniqui queda de pie junto al gabinete; acostado rigido; piston de gas poco visible desde la camara elegida; escritorio final plano.
Pendiente v2 (ver MEJORAS.md del video): transiciones con peso (sentarse->pararse->acostarse sin saltos), camara al piston en el beat 'piston' (punch-in al herraje), props de escritorio con volumen (monitor con pie, libros, taza), frazada que sube, patas con zapata visible.

## 2027-01-01 — Nelito v2: diagnose de poses/camara/piston (frames reales)
Render v2 53088220041: 45,3 s, 720x1280, -16,14 LUFS, SHA 20da2dec (byte-distinto de v1, misma voz/camara base).
Mejoras confirmadas en frames: contraste del titulo (caja oscura), poses por pesos continuos (sitW/standW/lieW/endW) sin saltos, escritorio con volumen (monitor con pie, libros, taza), frazada sobre el cuerpo al dormir, respiracion del torso.
Defectos que QUEDAN (observados en f-11.5 y f-24.5 del MP4, no en el snapshot): (1) Punch-in al piston en su beat (11,5s): la camara c1 quedo tan cerrada que el piston dorado se sale del cuadro y solo se ve el extremo negro tras el subtitulo; el beat `piston` no se lee. Fix v3: c1 mas lejos (x -2.2,z 4.6) y lookAt al piston real (-1.45,0.9,-1.85) con el vastago dorado en cuadro durante todo el descenso. (2) Dormir (24,5s): el maniqui acostado queda tapado casi entero por la frazada+la cama vista desde c3; se lee "cama" pero no "duerme". Fix v3: c3 mas alta y lateral (ver al maniqui de perfil sobre la cama, cabeza en la almohada visible) y frazada solo hasta la cintura.
Leccion nueva: punch-in a un herraje sin verificar el encuadre en el beat exacto = herraje fuera de cuadro. El snapshot por defecto (2s/44.95s) NO cubre los beats de accion; hay que auditar frames del MP4 en cada ancla (piston 10.96, patas 16.41, acuesta 23.30, cerrarse 31.48) antes de dar por bueno un plano.


## 2027-01-01 — Reverse Nelito1 v3: beats, punch-in y dormir de perfil (lecciones a la skill)
v3 (solo 2 variables: encuadre del piston en `piston` 10.96 y camara/frazada al dormir en `acuesta` 23.30): (1) c1 de x=-2.6,z=3.6 a x=-2.2,z=4.6 con lookAt al piston (-1.45,0.95,-1.85) para dejar el vastago dorado entero en cuadro durante el descenso; en v2 el punch-in demasiado cerrado recortaba el herraje y solo se veia el extremo negro tras el subtitulo. (2) Dormir: c3 de frontal-baja (2.2,1.8,4.4) a alta-lateral (3.4,2.6,2.6) de perfil, frazada solo hasta la cintura (blanketTop) y sabana de la cama en crema para que el azul marque solo lo que cubre al maniqui; en v2 la frazada entera + camara de frente tapaba al personaje (frame 24.5s: se leia cama, no dormir).
Leccion de metodo (a la skill html-vid v6): el snapshot por defecto (2s/final) NO cubre los beats de accion y puede dar verde con el herraje fuera de cuadro; la auditoria valida es frame-real del MP4 en CADA palabra-ancla (wordtimings). Un punch-in se verifica en el beat, con el mecanismo entero en cuadro; un personaje acostado se lee de perfil y con la cabeza fuera de la frazada.


## 2027-01-01 — Nelito v3 auditada: el check dio verde y los beats seguian mal (diagnose de frames)
Render v3 53097034491 success, -16,14 LUFS, pero frames reales del MP4: (1) beat `piston` 11.5s: el vastago dorado NO se lee; solo asoma la punta negra detras de la pildora del subtitulo. Causa raiz: el piston era rotacion estimada (`rotation.x=-0.35-0.85*ff`) que apuntaba hacia atras/oculta tras el panel plegado; abrir la camara (c1 v3) no alcanza si el herraje mismo esta mal orientado. (2) beat `acuesta` 24.5s: la frazada (blanket+blanketTop) cubria torso y piernas como una losa azul; solo asomaba el casco. La frazada "hasta la cintura" de v3 seguia cubriendo el torso porque el cuerpo acostado (rotacion -1.52 sobre man) extiende torso hacia -Z y piernas hacia +Z, y la caja cubria z0.0..1.8.
Fix v4 (una variable por beat): piston como STRUT de 2 puntos calculado en pose3 (base anclada (-1.45,0.55,-1.85) -> punta del marco de la cama transformada por la rotacion del pivot; quaternion setFromUnitVectors, telescopado emerge de la geometria, cero angulos estimados); frazada solo sobre las piernas (z~1.18, sin cubrir torso/cabeza), cuerpo acostado mas alto sobre el colchon, sabana crema. Leccion a la skill: un herraje articulado se modela entre sus dos anclas reales y se orienta por lookAt/quaternion, nunca con una rotacion estimada "que mas o menos sigue"; y la cobertura de una frazada se define sobre la geometria del cuerpo rotado, no sobre el centro de la cama.


## 2027-01-01 — Reverse Gauss 3x3 v1: JSON-spec funciona, solapes visuales que el check no ve
Prueba 60s (38,4s reales) construida consumiendo storyboard.json (pos/spec/tipografia/paleta por plano): pizarra secuencial 720x1280, timeline 7 nodos persistente, matriz HTML 4x3 con corchetes, operaciones escritas, chips de resultado. Render 53160209119 -15,94 LUFS SHA 7b4a5841.
Diagnoses de la corrida: (a) win_js antes de `const tl` -> page_error tl-before-init (orden de emision en el builder); (b) timeline en top:150/190 pisaba chip de portada y badges (content_overlap) -> bandas: HUD top:140 labels 13px, badges top:285, portada bajo HUD; (c) `__DUR__` dentro de #subs nunca reemplazado (invalid_data_duration) — el placeholder viaja en el fragmento insertado DESPUES del replace global; (d) simbolos fantasma decorativos -> text_occluded x2 (ultimos errores): el check trata texto decorativo como contenido; o se sacan o se dibujan como fondo CSS sin texto; (e) cards sin top explicito se apilan y pisan (opCards) -> todo elemento absoluto con top escrito.
Defectos v1 que el check NO marco (auditoria de frames): badge PASO 2 pisado por la primera card de ecuacion (solape de cajas con texto dentro de ambas: el overlap se detecta texto-vs-texto, pero la card ec0 tapa el badge); marco del pivote corrido una celda. Leccion: auditar solapes VISIBLES de cajas en frames, no solo errores del lint.


## 2027-01-01 — Reverse Gauss v2.1: JSON con sync+animaciones elimina errores visuales
v1 inventaba medidas en el builder (matriz a ojo, selector nth-of-type, instantes estimados) -> 4 ciclos de check + defectos invisibles al lint. v2: storyboard.json declara sync_voz (escenas_s, anclas palabra->t medido de wordtimings), animaciones[] con selector #id propio + dispara_con_palabra + t_s + tipo/dur/ease, y marcas geometricas computadas (celda(r,c) -> px centrado). Resultado: render 53162095187 -15,94 LUFS SHA 485325f9; frames f-16/f-19/f-29 verificados: pivote exacto sobre (0,0), cajas objetivo sobre (1,0)/(2,0), cards que entran con su palabra, sin solapes. Residual menor: cuboEsquina persistente asoma detras de las cards op en P3 (mover en v3).
Regla asentada en la skill: si un elemento se anima, su selector, su instante y su posicion viven en el JSON; el builder no estima angulos, celdas ni tiempos. Un tween con selector vacio no da error de build: solo se detecta auditando frames (v2 lo probo).


## 2027-01-01 — Reverse Gauss v3: el JSON tambien necesita criterio de diseno UI
Claudio tras ver v2.1: "con un buen json no deberia haber problemas visuales salvo que no tengas el criterio de disenador ui". Tenía razón: el JSON especificaba posiciones y sync, pero no jerarquía — todo competía (HUD con nodos gigantes, badge de color distinto por paso, números teñidos por columna, banda redundante sobre el pivote, cubo decorativo asomando). v3 aplica criterio de diseñador dentro del JSON (bloque diseno_ui_v3): una cosa protagonista por plano (la matriz), color solo en el encabezado x/y/z/b y en los ceros nuevos, HUD como contexto silencioso, badge uniforme, cards alineadas a la columna de la matriz, y lista explicita de lo que SALE. Render 53166823205 -15,94 LUFS SHA 8012345c, frames auditados.
Regla para la skill: el storyboard.json declara ademas de pos/sync (a) protagonista del plano, (b) roles de color (que texto lleva color y por que), (c) elementos prohibidos en ese plano. Sin (a)-(c) el builder rellena con decoracion.


## 2027-01-01 — Reverse Gauss v4: storyboard.json como mapa completo
A pedido de Claudio ("el json debe ser el mas completo que se pueda... todo exactamente donde debe"), el JSON suma bloque mapa_v4: lienzo/audio, capas con caja y estilo, HUD con centros y t de activacion por nodo, geometria de matriz con origen de celda y centros, contenido numerico por plano, badge, y por plano ventana_s + protagonista + elementos (selector, texto, caja px, estilo, hijos) + animaciones (selector, tipo, desde/hasta, palabra disparadora, t_s, dur, ease). Tambien palabras clave de karaoke con selector y ventana, y lista de lo que NO se dibuja (css residual sin divs). Render 53169310790 -15,94 LUFS SHA e157e00e; fixes verificados en frames (glow P5, tween noteP4 que en v3 no existia y la card se veia desde el inicio).


## 2027-01-01 — Reverse Gauss v5: builder que lee el mapa + skill de motion forense
A pedido de Claudio: el builder (scratch/build-gauss-mapa.py) ahora lee SOLO mapa_v4 + wordtimings y falla si falta un dato — el HTML entero (planos, CSS, timeline, ventanas, karaoke, animaciones) se genera desde el JSON. Motion v5 con criterio de skills de GitHub destilado en skills/user/motion-video-forense (LottieFiles/motion-design-skill: coreografia multi-elemento y patterns; jakubkrehel better-motion/better-ui: valores exactos; Emil propio: stagger/ease-out/nunca scale(0)). Recetas: stagger de celdas por fila, settle back.out del cubo, pops de confirmacion en ceros nuevos y chips, stagger de sumCards. Render 53171442376 check 0 errores (failure solo en envio Telegram por caption sin escapar); MP4 -15,94 LUFS SHA 121a9f45; frames d11/d25 verifican el stagger en vivo.
Diagnoses: (a) token de CSS sin reemplazar (hud borde) -> css_parse_error; (b) str.replace sobre HTML ya coloreado rompe tags (la x de style=) -> tokenizar. Regla: parsear el HTML generado (balance de tags) antes de pushear.

## 2027-01-01 — Builder generico desde el mapa (tools/build-from-mapa.py)
A pedido de Claudio ("generalizar el builder"): el generador de HTML salio de scratch/build-gauss-mapa.py (especifico) a projects/fabrica-de-videos/tools/build-from-mapa.py, que lee SOLO mapa_v4 + assets/wordtimings.json de cualquier carpeta de video, valida balance de tags y tokens residuales antes de escribir, y falla si falta un dato. Reconstruye el Gauss v5 (33449 bytes) sin cambiar la salida auditada. Flujo vigente para videos nuevos con molde pizarra: storyboard.json con mapa_v4 -> voz por planos (wordtimings) -> build-from-mapa.py -> snapshot/render en Actions -> auditoria por beats. El epilogo de motion vive declarado en mapa_v4.motion_v5.recetas_aplicadas_por_el_builder.

## 2027-01-01 — Gauss v7: armonizacion de diseño antes de renderizar
A pedido de Claudio ("luego de armonizar todo recien ahi hace el video; es HTML versionado, como desarrollar codigo"): se creo la skill diseno-video-experto (criterio de better-layout/better-ui/better-typography/better-interface de jakubkrehel/skills + choreography de LottieFiles/motion-design-skill + ui-ux-pro-max propio) y se declaro bloque diseno_v7 en mapa_v4 (columna unica x=40/w=640, matriz centrada al eje, ritmo de 8, radios concentricos, tabular-nums). Snapshot 53173250679 success; frames 2s/38.05s leidos: columna armonizada OK, pero aparecen dos defectos visibles nuevos — titulo de portada partido en 2 lineas y miniMat del resumen con numeros pegados (espacios HTML colapsados). Regla asentada: el diseño se aprueba con frames ANTES del render; un snapshot verde no alcanza (el lint no ve el titulo cortado ni los espacios colapsados).

## 2027-01-01 — Gauss v7.9b: el par span+tween cortaba el titulo (diagnose por experimentos)
El titulo de portada se cortaba en los frames pese a CSS correcto. Diagnose por experimentos de una variable en Actions: expA (sin tween, con span#id) bien; v7.8 (tween solo opacity) volvio a cortar; expB (texto plano sin id ni tween) bien. Conclusion: cualquier fromTo GSAP sobre el span#titleGauss lo desplaza en el snapshot/render (el lint no lo ve porque el layout estatico esta bien). Fix: titulo como texto plano coloreado, sin id ni tween, declarado en mapa_v4.diseno_v7.fix_titulo_expB y en el builder generico. Leccion durable: NUNCA animar con GSAP un span inline hijo de un bloque centrado por texto; si hay que animarlo, envolver en un <div> block propio. Ademas: verificar py_compile del builder ANTES de pushear (v7.9 subio con SyntaxError por un comentario JS suelto).

## 2027-01-01 — Gauss v8: ritmo vertical de 8px auditado por codigo
Antes de tocar CSS se relevaron todos los top absolutos del builder: 10 valores fuera del ritmo de 8 (268/300/338/418/455/498/700/730/820/856) y un hueco HUD->badge irregular. Se declaro ritmo_v8 en el JSON (HUD 120, matriz 328, gaps de tarjetas 24, ecuaciones 336/416/496, chips 816) y se recomputaron origen/marcas desde la geometria (pivote/cajas centrados en celda: los unicos tops no multiplo de 8, correctos por diseno). Snapshot 53179554109 verde y frames 2s/38.05s leidos OK. Leccion: la armonizacion se audita con numeros (tops/gaps) antes que a ojo; el ojo confirma despues en frames.

## 2027-01-01 — Gauss v9: el HUD no mandaba el JSON y los centros estaban corridos
Claudio marco con rojo en frames: el timeline superior corrido a la derecha. Medicion: nodos dorados en 68/165 (escala 720). Causa raiz: centros_x declarados [68..680] con centro 374 (eje 360) Y el builder ignoraba ese campo (flex space-between). Leccion durable: todo campo del mapa debe ser consumido por el builder o no existe; verificar con numeros (centros generados del HTML) antes de renderizar. Fix: centros simetricos paso 100 centrados en 360, posicion absoluta desde el JSON, cubo P1 generado desde su caja cx del mapa. Animacion: al JSON le faltaban origen/desde-hasta/ease-en-el-elemento/proposito/persistencia (bloque animacion_v9_campos); aplicado: pops de nodos y hilos dibujados con scaleX.

## 2027-01-01 — Gauss v9.2/v9.3: simetria verificada por pixeles; cubo recuadro -> wireframe
Medicion en frame de snapshot (no a ojo): nodo0 dorado x=71,5 vs esperado 72; centro del conjunto 359,5 vs eje 360. La asimetria marcada por Claudio (HUD corrido +14px) quedo cerrada con 3 fixes en cadena que el ojo no distinguia: (1) centros declarados corridos, (2) el builder ignoraba centros_x (flex), (3) centros en coords de lienzo aplicados relativos a la caja (x=40) sumando 40px. Leccion: verificar cada campo del mapa con medicion de pixeles en el frame real, no solo con el HTML generado. El cubo del Paso 1 estaba centrado pero era un recuadro plano: el original es wireframe 3D; ahora SVG isometrico desde la caja del mapa.

## 2027-01-01 — Gauss v10: bandas verticales por plano (critica "todo junto" Paso 1 y 3)
Claudio marco que en P1/P3 "pierde armonia y se ve todo junto". Medido en frames v9.3: P1 cubo pisando el badge (aire 8px) + vacio 200px abajo; P3 bloque pegado arriba con 460px vacios antes de las tarjetas. Causa raiz: el mapa declaraba posiciones sueltas pero NO los huecos entre bandas ni el centro vertical del bloque por plano. Fix: bloque bandas_verticales_v10 en el JSON (bandas + huecos explicitos por plano) y redistribucion medida (P1 cubo y324, texto y760; P3 tarjetas gaps 16 desde 624). Leccion durable para "reproducir a la perfeccion": sin bandas/huecos declarados, elemento a elemento siempre amontona.

## 2027-01-01 — Protocolo reverse oficial (manual): medir contra el original en el mismo t
El bundle reverse-any-video de HyperFrames es Pro (CLI/HeyGen): no se usa. Su metodo SI: (1) cortes medidos por frame incluidos punch-ins, (2) frames consecutivos en cada cambio (las hojas cada 1/4s pierden entradas de 1-3 frames), (3) texto comparado por caja de tinta en px contra el original, (4) diff lado a lado en los mismos instantes, (5) vida completa de cada elemento grande (entra/cambia/sale declarados), (6) motion con numeros de motion.md (llegada cola larga, salida 40-50% mas corta, solape 30-50%, nunca el mismo ease en todo). Nuestro QA hasta v11 era solo sobre nuestro MP4: verde = "no se rompe", no "copia". Campos nuevos en el mapa: protocolo_reverse_v12.

## 2027-01-01 — Gauss v14: el protocolo reverse manual mide MATERIAL, no solo posicion
Aplicado el metodo de clonacion (inspeccionar/tokens/componentizar/diff) sobre el original del enlace de Claudio: 18 cortes por diff de frames, tinta por segmento original vs nuestro, vidas leidas (operacion = micro-tarjetas de resta antes del cambio) y diff lado a lado. Hallazgo central: la brecha de calidad NO es de espaciado (los textos estan a escala, cx360 en ambos) sino de MATERIAL y ESCALA DEL DIBUJO: cubo solido cyan de 633px con numero de 401px vs nuestro wireframe con numero de 49px; matriz al 80% del ancho vs 50%. Leccion durable: antes de tocar tokens CSS, medir masa de color y tinta del dibujo contra el original; un token de gap no convierte un wireframe en un solido. Campos nuevos en el mapa: protocolo_reverse_v14. Memoria: memory/fabrica-reverse-html-protocolo.md (guardada).

## Auditoria de repos para el stack (2027-01-01, diagnose + diseno UI/IX + ingeniero de software)
Pedido de Claudio con la leccion de Sculta: no descartar por prejuicio; probar aislado. Criterio aplicado a los 23 repos contra NUESTRO stack (HyperFrames seekable + GSAP + Three.js, render en GitHub Actions, entrega Telegram, VM1 ~1GB RAM, sandbox limitado): requisito duro = seekable por tiempo (snapshot en t arbitrario). Lo que vive de scroll/mouse/live sale; lo que se puede congelar como funcion de t entra.

- **YA EN EL STACK / NO REEMPLAZAR**: GSAP (motor actual; licencia hoy gratuita para uso comercial via Webflow, verificar texto vigente antes de publicar con fines comerciales). Lenis: scroll suave para webs, en video seekable no aporta (no hay scroll): NO.
- **TEXT MOTION UTILES (extraer tecnica, no instalar el framework)**: rough-notation (3.8KB MIT, anotaciones mano-alzada SVG: circulos/subrayados de pizarra, seekable via strokeDashoffset+GSAP: ALTO para pizarra matematica). torph (morph de caracteres entre palabras, vanilla JS, 0 deps: reutilizable como funcion de t para cambiar numeros/etiquetas). flowtoken/react-text-transition/typewriterjs: React + streaming/live: solo PATRON (entrada de palabras con blur/stagger ya cubierto por motion-video-forense): NO instalar.
- **3D (familia wrong-nebula, misma leccion Sculta)**: bonedry ya probado aislado (GLB rig seekable en Three.js, corrida 53042901232): sigue como tecnica aislada con OK explicito. jolteon (renderer Rust ~1MB, MIT, frames PNG/contact-sheet sin GPU en CPU): util como QA/preview de malla, NO como motor (rompe seekable). hullyeah (acondicionador de malla: retopo/UV/watertight, licencia NOASSERTION en API: REVISAR texto antes de comercial): solo si entran mallas sucias (scans/fotogrametria), hoy no. blendrelay-mcp: exige Blender 4.5+ y addon: EXCLUIDO por canon (sin Blender).
- **SPRITE 2.5D**: ply2d (MIT, 0 deps, 6.9KiB gzip, render en canvas 2D sin WebGL, importa .glb/.vox/.aseprite): candidato REAL para moldes sprite-stacking estilo HD-2D sin GPU; seekable si el angulo/frame se pasa como funcion de t (a probar aislado antes de adoptar). rigby2d (Apache-2.0, editor skeletal 2D completo): potente pero es un EDITOR (superficie grande); solo si un molde pide rig 2D serio con PSD-capas; hoy sobredimensionado.
- **SKILLS DE AGENTE (leer criterio, no copiar el pipeline)**: shorts-studio-skills (MIT, skills + engine Remotion+three.js para Shorts en PC local): su pipeline es Remotion/local, el nuestro es HyperFrames/Actions; VALE como referencia de beats/captions sincronizadas y de estructura de skill, NO se instala tal cual. Visualize (MIT, skill v5 con MCP propio, Node24+Chrome, usage accounting): demasiado acoplada a su harness; rescatar idea de Evidence Panel y routing de tema, no adoptarla entera. make-the-film (Apache-2.0, skill de 57 lineas para cortos con brief abierto): criterio liviano compatible; revisar como checklist, no como motor. antialgorithm (MIT, skill de creatividad anti-promedio): util en etapa 0/1 (guion/ideas), cero codigo al pipeline. scrolltide (licencia NOASSERTION en API, builds de scroll-film): su patron "checkpoint screenshots que detectan escena congelada" ES nuestro diff temporal ya adoptado; no importar builds de scroll.
- **FONDOS/EXTRAS**: vanta (MIT, fondos WebGL three/p5 interactivos): en video seekable el mouse no existe; solo si un fondo se congela como funcion de t (hoy Three propio alcanza): NO salvo pedido expreso. react-bits (DavidHDev/react-bits, 56k stars, componentes React animados): biblioteca de TEXTURAS de motion para webs; extraer 2-3 recetas concretas (split text, magnetico no), no meter React al pipeline.
- **Regla aplicada (Sculta)**: ningun NO de arriba es definitivo en papel: el que entre, entra como prueba aislada de 1 variable dentro de un molde, con snapshot + diff temporal, y solo despues se declara en el JSON.

## Prueba aislada rough-notation (Gauss v19, 2027-01-01)
- Snapshot `53215680914` (v19 sin show): success tecnico pero SIN anillos — el constructor `annotate()` solo crea `<svg>` vacio; el trazo aparece recien con `show()`.
- Fix v19b (`ed4ede92d`, snapshot `53216012036` success): `annotate({animate:false, roughness:1.1, strokeWidth:3.2})` + `show()` SINCRONICO en carga (nunca `animate:true`: usa setTimeout, no seekable). La entrada se anima con tween GSAP `fromTo` sobre los `<path>` de `a._svg` (`strokeDashoffset` desde `(i,el)=>el.getTotalLength()`), seekable y auditable por snapshot.
- Resultado visual (frames 14.9/15.2/19 s): pivote ambar y objetivos rosas como circulos mano-alzada sobre la celda exacta (misma geometria declarada), sin tapar numeros. Mejora real vs anillo CSS: lectura "pizarra del profesor" que el molde pizarra pide.
- Estado: APTO para adoptar en el builder del molde pizarra (declarado en `mapa_v4.rough_notation_v19_prueba`). Pendiente de Claudio: render v19 a Telegram o seguir probando el resto antes.

## Prueba aislada torph (Gauss v20, 2027-01-01) — DESCARTADO
- Diagnose de codigo previo: el core usa Web Animations + setTimeout en play()/closeUp() (i.at por frame): no es seekable por t arbitrario.
- Prueba en Actions: dos corridas de check (53217187487, 53217468032) fallaron con `page_error: Failed to execute 'replaceWith' on 'Element': Unexpected identifier 'type'`, tanto con el uso inicial incorrecto como con la API real `MorphController({element})` + `update(text)`. El bundle de torph no contiene replaceWith: el choque es del entorno headless/HyperFrames sobre el modulo.
- Veredicto: NO adoptar torph. La tecnica (morph entre caracteres de una celda) se recrea como funcion de t con spans GSAP (misma familia que rough-notation, que SI pasa): el builder genero el morph de la celda F2-col0 como proxy seekable y luego se retiro el modulo; el HTML quedo limpio (sin torph), verificado por conteo y balance.
- Criterio durable: un componente "de web viva" (scroll/mouse/tiempo real) no entra al stack seekable aunque la tecnica sea buena; se extrae la tecnica y se reimplementa como funcion de t.

## Morph propio v21 (Gauss, 2027-01-01) — ADOPTADO
- Recreacion de la tecnica torph sin la libreria: spans viejo/nuevo dentro de la celda; viejo sale (opacity/y/scale/blur) y nuevo entra, dur 0.45 power2.out en los instantes ancla ya declarados (24.846/24.946/25.046). Declarado en `mapa_v4.morph_propio_v21` antes del codigo.
- Snapshot `53220424906` success: frames 24.95 s (2->0 difuminandose, 1 aun nitido), 25.05 s (0 fijado en verde, 1->0 en curso), 25.4 s (tres ceros verdes cerrados). El intermedio existe y es fijable por t: SEEKABLE confirmado.
- Mejora vs el pop anterior (scale back.out): el digito se TRANSFORMA en su celda en vez de aparecer; el ojo sigue el valor viejo hasta el nuevo sin perder la fila. Sin libreria externa, sin setTimeout.
- Molde pizarra: rough-notation (v19b) + morph propio (v21) quedan como recetas del builder generico.

## Prueba aislada ply2d (slug 20270101-ply2d-prueba-60, 2027-01-02)
- Diagnose: ply2d 0.1.1 MIT, 0 deps runtime (React opcional solo para el adapter /react). Core vanilla: index/volume/controller/raster/stage/math (~88 KB sin minificar, ~112 KB con style.css; renderer anunciado 6.9 KiB gzip). Sin WebGL: rasteriza en canvas 2D desde un Volume voxel.
- Hipotesis seekable: `createSpriteStack(canvas,{volume, interactive:false, autoSpin:0, reducedMotion:false})` + `ctrl.setPose({yaw,pitch})` desde un proxy GSAP `window.__plyState`. El controller trae dampedSpring/explode (tiempo real) pero con interactive:false y pose por setPose no deberia necesitar rAF.
- Volumen procedural de prueba: cubo 12^3 azul con "1" blanco en la cara +Z (buildCubito con fillBox/bevel), scale 28, sin scene/fx/rig (fuera del core vanilla).
- Gate: snapshot en t=0.5/1.5/2.5 debe mostrar el cubo rotando con el 1 deformandose con la cara. Si el check falla o el frame no se fija, NO ADOPTAR (misma familia de descarte que torph).

## Prueba aislada ply2d — resultado (2027-01-02) — NO ADOPTADO como dependencia del builder
- Corrida 1 (`53221040414`, HEAD `1b1765a0f`): 3 errores de check — `timeline_id_mismatch` (composition-id propio vs timeline "main"), `requestanimationframe_in_composition` (el lint detecta el token rAF en el controller), `page_error: cubo-procedural.js does not provide an export named 'buildCubito'` (faltaba `export` al vendorizar).
- Fixes de uso (corrida 2 `53221315943`, HEAD `c1f23fbb0`): export agregado, `data-composition-id="main"`, y `paused:true` en createSpriteStack (needsLoop devuelve false con paused: el loop rAF no agenda, verificado en el fuente del controller linea 182). Resultado: SIN page_error, pero el lint SIGUE rechazando por la sola presencia del token `requestAnimationFrame` en el archivo, aunque el loop este apagado.
- Veredicto: ply2d no entra como dependencia del builder generico HOY. La tecnica (sprite-stacking voxel en canvas 2D sin WebGL) es valida y el volumen procedural funciona; el bloqueo es del entorno (lint textual de HyperFrames sobre assets vendorizados). Reabrir solo si: (a) el lint pasa a analizar ejecucion y no texto, o (b) se vendoriza una version del controller sin el loop rAF (fork minimo: borrar schedule/tick y dejar render+setPose).
- El slug de prueba queda en el repo como evidencia (assets vendorizados + storyboard con hipotesis/criterio). No se renderiza.

## Fork minimo ply2d (2027-01-02) — APTO como tecnica, con limites declarados
- Recorte del controller vendorizado: `needsLoop=()=>false`, `schedule=()=>{}`, `tick=()=>{}`, fuera rafId/lastMs/cancelAnimationFrame (19.154 -> 15.680 bytes, fuente en `videos/20270101-ply2d-prueba-60/assets/controller.js` con cabecera del fork). La pose entra SOLO por setPose()+render() desde el proxy GSAP.
- Snapshot `53221777060` (HEAD `533794c91`) SUCCESS: frames 0.5/1.5/2.5 s muestran el cubo voxel rotando con el "1" deformandose con la cara (no sticker): SEEKABLE confirmado.
- Limites honestos de la prueba: (a) squash vertical 0.68 por defecto estira el cubo (se lee alto, no cuboide cuadrado) — habria que corregirlo por molde; (b) bevel+outline celeste le dan look de lata/caja, no de cubo Solido tipo Gauss v16; (c) el volumen procedural de 12^3 es grueso (pixeles grandes): para un molde real haria falta importar .glb/.vox o voxelizar con mas resolucion.
- Veredicto: ply2d-fork queda como TECNICA disponible para un futuro molde sprite-stacking/HD-2D (builder propio, no el generico de pizarra). NO reemplaza a Three.js en el molde 3D (Nelito) ni al cubo GLB de Gauss. Reabrir solo con un molde que pida sprite-stacking.

## Estructura nueva del repo fabrica-de-videos (2027-01-02)
- `skills/` pasa a ser parte del repo fabrica-de-videos y su fuente canonica: `html-vid/` (con el bundle oficial de HyperFrames en references/), `motion-video-forense/`, `diseno-video-experto/` (SKILL.md + references/fuentes.md). Sync con VM1 (/skills/skills-zapia/) y zapia-skills por SHA-256.
- `libs/` fuente unica de librerias adoptadas: `rough-notation/` (0.5.1 MIT, seekable con annotate animate:false + show() + tweens sobre paths) y `ply2d-fork/` (fork minimo seekable de ply2d 0.1.1: sin loop rAF; pose por setPose+render desde proxy GSAP). Cada video vendoriza en su assets/ la copia que usa y registra la version en su storyboard.
- `techniques/morph-propio.md`: receta de morph de celda como funcion de t (sustituye a torph descartado).
- Los moldes existentes no cambian: sus assets vendorizados siguen siendo la copia que el render consume; libs/ es la fuente de verdad para copiar/actualizar.

## Especificación y builders por molde en el repo (2027-01-02)
- `docs/especificacion-mapa-json.md`: contrato formal del storyboard/mapa (bloques tipografia/paleta/spec/sync_voz/animaciones/mapa_v4, sistemas de diseño y protocolo reverse declarados antes del código, reglas duras, precedencia fuente_de_verdad). Verificado publicado por SHA-256.
- `docs/moldes-y-builders.md`: registro molde→builder con las bases comunes (referencia medida, mapa fuente de verdad, voz por planos, QA snapshot+temporal, render Actions→Telegram, aprendizajes) y el estado de cada molde.
- El builder generico del molde pizarra ya vivia en `tools/build-from-mapa.py`; los builders de Nelito/Motivamente quedan por video en `videos/<slug>/` (viajan con su molde, no en tools/).
- README §2.2 documenta la estructura nueva (skills/libs/techniques/tools/docs/videos).

## Gauss v22/v23 — comas en el guion y circulos rough uniformes (2027-01-01)
- Guion escena 7 corregido por dictamen de Claudio: "En resumen, construir la matriz, generar ceros, escalonar y sustituir hacia atras, resuelve el sistema" (comas de enumeracion = pausas del TTS). Voz regenerada SOLO escena 7 (Dalila -3% -2Hz, mismas escenas 1-6), DUR de composicion 38.3 -> 40.1, anclas reales nuevas (resumen 31.968-32.484).
- Regla generalizada en la skill html-vid (repo skills/): enumeraciones de 3+ items llevan coma entre items; verificar con el audio si suena encadenado.
- Circulos rough-notation: diagnose v22 — padding:10 del annotate AGRANDA la elipse inscrita (los dos rosas se fusionaron en un cluster). Fix v23: sin padding, caja de marca 118x72 centrada en la celda (centros 429/517/605), seed:7 fija (trazo identico por corrida). Verificado por pixeles: pivote 118x71 (136,393)-(254,464), rosas 136x80 y 129x83, separados, uniformes. Snapshot 53224792489.

## Observacion de Claudio sobre la v23 (2027-01-01 21:55) — PROTOTIPO
- Dictamen: "Esta bien desde lo estetico, aunque avanza muy rapido y le vendria bien tener tiempo entre pasos y hacer mas aclaraciones. Lo tomo como un prototipo."
- Medicion del problema: la v23 dura 40,1 s para un procedimiento que el original desarrolla en 441,5 s (compresion ~11x). Cada plano vive 2-6 s: la matriz cambia y el paso siguiente ya entro; no hay respiro despues de un reveal ni tiempo de leer las micro-operaciones antes de que la matriz se transforme.
- Analisis de mejoras (priorizado):
  1. RITMO (principal): holds de 1,5-2 s despues de cada cambio de matriz; huecos entre escenas de 1,0-1,5 s (hoy 0,35 s); cada micro-operacion con su beat propio ANTES de que cambie la matriz (confirmado en el original v14). Objetivo: version extendida de 75-120 s sin tocar la voz de las escenas actuales (solo gaps/holds + anclas recomputadas).
  2. ACLARACIONES: el guion actual enuncia, no explica. Faltan el por-que en cada paso: por que el pivote es el 1 de F1, por que se resta un multiplo de F1, que significa "objetivo ceros", por que la sustitucion empieza por la ultima ecuacion. Cada aclaracion = 1 linea de voz propia por plano (no texto quemado extra), declarada en el mapa antes del codigo.
  3. RECURSOS VISUALES a probar (aislados, snapshot + diff temporal): atmosfera del original (particulas, simbolos fantasma, cubitos persistentes rotando), punch-in de camara a la celda/fila activa, transformacion ecuaciones->matriz (las tarjetas se funden en filas), glow de fila viajando en la operacion, corchetes luminosos ya presentes.
  4. ANIMACIONES (limites conocidos): todo seekable como funcion de t (GSAP/Three.js/setPose ply2d/SVG stroke). Lo de tiempo real (scroll, mouse, rAF, WAAPI+setTimeout) queda fuera por contrato, no por gusto.
- Estado: v23 = prototipo aprobado en lo estetico. La version extendida (ritmo + aclaraciones) es el paso siguiente, con el mismo molde y builder.

## Prueba aislada atmosfera (2027-01-02, snapshot 53226099917) — APTO con ajuste de posicion
- Particulas (28, deriva lineal 6 s por tween GSAP) y fantasmas π/det/√/∑ a op.07 en bordes: check SIN errores (sin text_occluded: son decorativos de fondo, no compiten con texto). Visualmente calcan la atmosfera medida del original (v14).
- Cubitos ply2d-fork en esquinas rotando permanente: diff temporal TR 3,5%/2,6%/2,4% y BL 4,9%/5,2%/2,6% por intervalo (mayor que el 0,1% del centro estatico): rotacion seekable confirmada, misma tecnica probada en el slug ply2d.
- Hallazgo de encuadre: a scale 6/4 los cubitos se leen chicos y el bevel+outline los hace parecer "latas" (mismo limite ya anotado en la prueba ply2d: squash 0.68 + bevel). Para uso en un molde: scale mayor o volumen mas grande, sin bevel, outline fina.
- Veredicto: la atmosfera entra como capa persistente declarada en el mapa (particulas + fantasmas) en la version extendida; los cubitos requieren ajuste de escala antes de adoptarlos visualmente.

## Prueba aislada punch-in (2027-01-02, snapshot 53226800504) — APTO con limite de composicion
- Corrida 1 fallo por content_overlap: el titulo dentro del wrapper de camara se desplazaba y pisaba la matriz. Fix de uso: titulo/sub FUERA del wrapper, panel marcado decorativo (allow-overlap/safe-zone: el recorte del punch es intencional).
- Verificado: snapshot verde, diff temporal en la zona de la matriz 7,9% / 8,1% / 10,9% entre encuadres (la camara sigue la fila activa, F1 -> F2 -> F3b -> vuelta). Seekable confirmado.
- Limite honesto: con el punch, la matriz invade la banda del titulo fijo (el titulo queda sobre los numeros). Conclusion para un molde: el punch-in se declara DENTRO de la banda del protagonista (sin overlays fijos encima) y con encuadres suaves (scale 1.18-1.3) para no cortar numeros clave; el panel_out_of_canvas es warning esperado, no error, cuando el recorte es intencional y declarado.

## Prueba aislada ecuaciones->matriz (2027-01-02, snapshot 53227221761) — APTO con fade cruzado
- Mecanica: tarjetas de ecuacion (opacity/scale/y) se funden en sus filas mientras la matriz aparece con settle back.out; todo funcion de t. Diff temporal en la transicion: 12,6% y 14,5% (alto, la transformacion se lee).
- Hallazgo visual (frame 3s, mitad de la transicion): al superponerse tarjeta y matriz, los glifos se MONTAN sobre los digitos (x+1y+z=16 sobre 1 1 1 6) y se lee sucio por un instante. La matriz encima con opacity creciente agrava el montaje.
- Limite/regla: en un fade cruzado tarjeta->fila, la tarjeta saliente debe IRSE ANTES de que la matriz entre (salida 40-50% mas corta que la entrada, sin solape de opacidades: primero opacity tarjeta ->0, despues matriz 0->1), o la fila destino entra con blur de movimiento. Nunca dos capas legibles montadas.

## Prueba aislada glow de fila viajando (2027-01-02, snapshot 53227834179) — APTO
- Banda luminosa (div sin texto: border+background+boxShadow del color de fila, opacity .14 de fondo) que viaja F1->F2->F3 en y cambiando border/background/shadow en el trayecto; al llegar a F2, sus celdas pulsan con stagger 0.28 s; la tarjeta de operacion entra con la banda ya en destino. Diff temporal: 6,0% / 5,8% entre posiciones (la banda se lee viajando).
- Lectura: a 3.8 s la banda dorada envuelve F2 sin tapar ningun numero (fondo .14 maximo) y la operacion F2 <- F2 - 2F1 esta debajo: el ojo sigue pivote -> fila operada -> operacion. Es el recurso "la fila afectada se marca con glow de su color" confirmado tambien en el original (v14).
- Regla de consumo en un molde: la banda es un div vacio con la geometria declarada (left/top/ancho/alto de la fila, viaje en y por fila); color SOLO en la banda (borde/fondo/sombra a la vez), nunca tiñendo los digitos. El pulso de celdas va DESPUES de que la banda llega (stagger), no simultaneo con el viaje.

## Gauss extendida v24 (2027-01-02) — ritmo + aclaraciones, builder sin hardcodeos
- Nueva carpeta `videos/20270101-gauss-extended-60/` (la v23 queda como prototipo, intacta): mismas escenas S1-S7 (mismos WAV) + 5 aclaraciones de voz propias (A2 pivote/A4a circulo/A4b restas/A5 truco/A6 zeta), gaps 0.35->1.2 s, ventanas de plano extendidas hasta el fin de su aclaracion. DUR 40.1 -> 76.3 s.
- Builder v24: el epilogo dejo de hardcodear instantes (cubo 6.096/6.896, celdas 10.697, morph 24.846+, rough 14.788/17.125/17.200, glow 26.199, chips 28.750, sumCards 31.814). Ahora lee `mapa_v4.epilogo_tiempos`, `mapa_v4.morph_v21_celdas` y `animaciones[]` (helper `_tan` que FALLA si falta el dato). La v23 recibio los mismos tiempos declarados sin cambiar ninguno: reconstruida identica (188 divs, 48 celdas, dur 40.1).
- El diagnose del primer intento: el helper se llamo `_t` y colisiono con la variable `_t` del loop de morph (TypeError float not callable) — renombrado a `_tan`. Leccion: nombres de helpers del builder no deben pisar variables de loop del epilogo.
- Diagnose del concat de 23 inputs: pthread_create failed en el sandbox; resuelto con concat demuxer (un solo input + lista). Las aclaraciones se re-generaron 2 veces para recuperar offsets WordBoundary (el primer script murio despues de generar el audio pero antes de guardar el plan).

## QA extendida v24 (snapshot 53228493537) — hallazgos
- Ritmo: holds reales con la aclaracion de voz SOBRE el plano (33s: "en un circulo para no perderlo" con la matriz entera visible y vacio abajo respirando). El morph en 47s se ve a mitad de camino (2 difuminandose, 1 verde entrando): seekable confirmado en la version larga.
- Circles: a 38s (aclaracion A4b) los tres circulos estan dibujados uniformes; los rosas marcan las celdas DESTINO del cero antes del cambio de matriz (misma convencion v23). Rozamiento leve entre el circulo de (1,0) y el de (2,0) por abajo: sin fusion (el fix v23 sigue vigente); si molesta, caja 118x68.
- Sin solapes bloqueantes ni errores de check en 10 instantes (2..76.05s).

## Sandbox: trabajar en VM1, no descargar en el staging (2027-01-02)
- Dictamen de Claudio: el sandbox se llenó (400 MB) porque se descargaron referencias, audios WAV y paquetes (faster-whisper/onnxruntime) en el sandbox, cuando el trabajo persistente va en VM1 y el render en GitHub Actions. Regla reforzada: en el sandbox SOLO staging liviano (storyboard/guion/scripts chicos); originales, WAVs, artefactos y pruebas pesadas van directo a VM1 (o no se bajan); nunca instalar paquetes pesados en el sandbox.
- Limpieza ejecutada en el sandbox: solo quedan las versiones finales vigentes en `videos/` (Gauss extendida, Gauss v23 prototipo, Kola reverse en preparación, Motivamente 2D+3D v4, Nelito cama abatible); las versiones de proceso (android v2-v9, batería×4, derivada×3, repro×4, pruebas aisladas, etc.) se borraron SOLO del sandbox — siguen en GitHub/VM1 hasta que Claudio pida borrarlas del repo. Workspace: 250 MB -> 160 MB.

## Kola clonación v1 (2027-01-02) — molde historia-2D con builder propio
- Reverse del reel FB 2590671458109769 (pozo de Kola): guion propio en 8 escenas con la secuencia del original (pregunta -> muestras -> agua en grietas -> 200 °C -> 12 262 m -> manto -> Geonauta), voz por planos (161 palabras, gaps 1,3 s), frase central karaoke sin píldora.
- Builder propio `build-kola.py` (mismo contrato: lee mapa + wordtimings, deriva anclas por palabra, falla si la palabra no está). Las frases LARGAS (20-24 palabras en 6 líneas) obligan a que el dibujo arranque debajo de la banda de frase (P1: columnas desde y430, broca desde y410) — un dibujo que invade la frase pasa el check si no se solapa el texto, pero se lee mal.
- Diagnose del check: letterSpacing animado = error de lint (no animar propiedades de layout); un rótulo sobre la frase = content_overlap. Ambos corregidos en código.
- El cierre (P8) no lleva frase: marca GEONAUTA + geonauta entrando + rótulos CORTEZA/MANTO + "continuará". Una sola capa de lectura por plano, siempre.
- Snapshot v1.3: diff temporal entre beats 3-71% (todo se mueve); render run 53233540938 success -> Telegram.

## Kola reconstrucción v2/v3 (2027-01-02) — mundo continuo + lectura corta
- Diagnóstico contra el original (frames lado a lado): la v1 fallaba por 3 decisiones: frase completa de 5-6 líneas (achica el dibujo), 8 carteles sueltos sin continuidad, 4 voces femeninas alternadas. El original: 2-4 palabras por vez, mundo 2D continuo en capas con cámara que desciende, una voz masculina actuada frase por frase.
- Reconstrucción: mundo SVG continuo de 720x6400 con cámara por bandas (cada escena encuadra SU objeto grande con deriva suave dentro de la banda, sin saltos entre anclas), frase corta 2 líneas 46px, voz masculina única JorgeNeural, `feTurbulence` para grano de roca, grieta que se dibuja + gotas, horno con serpentina + 200 °C.
- Lecciones durables del ciclo: (1) la banda de cámara se calcula con la ventana REAL (1280px): objeto en y 400..1100 de pantalla; las anclas de cámara entre escenas deben solaparse en el objeto, si no el objeto "salta" fuera de cuadro a mitad de escena. (2) Todo elemento del mundo que no pertenece a una escena debe quedar FUERA de todas las bandas que no lo nombran (caseta/torre fuera de S1/S2, horno fuera del cierre S9). (3) Un objeto fuera del viewBox no se ve: el horno a y4300 con mundo de 4200 no existía; extender el mundo o mover el objeto, nunca suponer. (4) Las barras de la ventana del horno deben ser paralelas (y2=y1); un resto de edición dejó diagonales. (5) `letterSpacing` animado y rótulos sobre la frase siguen siendo errores de check: corregir en código, no en CSS suelto.
- Pendiente honesto: el horno se lee como estufa plana (sin perspectiva del original) y el cierre mezcla Everest con Geonauta; la voz JorgeNeural es mejor que la v1 pero sigue siendo lectura Edge (Kokoro en VM1 quedó como opción: torch presente, sin instalar).
- Render v3: run 53240159630 success -> Telegram (artefacto 18441114909). Carpeta única vigente con builder `build-kola.py`.

## Diagnose Kola v2/v3 (2027-01-02, pedido de Claudio: "sin sentido, todo superpuesto")

Causa raíz en 4 niveles, verificada recalculando la geometría del builder (`build-kola.py`, HEAD `bdb4a725d`):

1. **Mundo continuo sin control de visibilidad (DISEÑO).** Todos los objetos viven siempre en el SVG: solo `grietaG/everestG/geoFig/gotasG` tienen `opacity=0` inicial. `brocaIni/sensorG/torreG/brocaFinal/hornoG` NUNCA se apagan. La cámara apenas filtra: en S3 y S4 se ven a la vez la brocaIni recortada arriba, la torre, la grieta y el sensor; en S6–S9 conviven brocaFinal + geonauta (sí, desde S6, con opacity 0 pero presente en la misma banda y entrando en S9 sobre los mismos píxeles) + Everest. Superposición estructural, no de detalle.
2. **CAMY no respeta la ventana real (GEOMETRÍA sin verificar).** La ventana es 1280px y la frase ocupa ~150..330px de pantalla, pero las bandas se calcularon mirando de a un objeto por vez: S5 pone el horno en pantalla 850..1310 (93% al inicio, cortado al final); S1 deja la grieta al 73..100% visible en el pie sin haber entrado su escena. Nadie calculó "qué se ve junto a qué" por escena.
3. **El mapa dejó de ser la fuente de verdad (PROCESO).** `storyboard.json` sigue describiendo v1 (8 escenas, 4 voces, fuente `build-from-mapa.py` inexistente para este molde) y `guion-escenas.txt` es el guion largo v1, mientras la voz real es v2 (9 escenas cortas, JorgeNeural). El builder v2 hardcodea CAMY, objetos y beats en Python sin leer el mapa. Cada fix se aplicó con regex/substrings sobre el HTML ya generado (un desplazamiento dejó diagonales en el horno; el horno terminó fuera del viewBox y hubo que extender el mundo a 6400 en 3 iteraciones). Sin el mapa como contrato, cada arreglo movía el problema.
4. **QA que no podía fallar (VERIFICACIÓN).** El snapshot verde de HyperFrames se leyó como "bien": se miraron 2-3 frames por iteración (los de S1/S4/S5/S9) y el check de diff temporal solo midió que ALGO se mueve (9-52%), no que se vea UNA cosa por plano. Las ~15 corridas de snapshot (53235…–53239…) fueron diagnose de un defecto visible por vez, parcheando el anterior, sin nunca reconstruir la tabla escena×objeto. Resultado: proceso lento para un video simple porque cada corrida cuesta ~2 min de Actions + push a VM1, y la geometría se corrigió a ojo.

Regla durable que sale de esto: **antes de construir, tabla escena×objeto con coordenadas de pantalla calculadas (inicio/fin de escena); un objeto o está apagado (opacity 0 con beat de entrada) o vive solo en su banda; verificar con la tabla, no con frames sueltos.** Es el mismo contrato que el mapa_v4 declara pero que esta reconstrucción saltó.

## Kola v4 desde la tabla (2027-01-02) — reconstrucción con contrato verificado
- Diagnóstico previo (arriba): mundo sin control de visibilidad, CAMY sin ventana real, mapa no usado, QA que no podía fallar.
- v4: cada protagonista arranca `opacity=0` y el JS lo enciende/apaga solo en su escena (`onoff`). Fondo continuo = capas + varillaje, sin objetos. El build **falla** si la banda de un protagonista (peor caso inicio/fin de deriva) invade la frase (<300px) o sale de pantalla (>1120px): la tabla escena×objeto quedó en `storyboard.json` (`tabla_escena_objeto_v4`), con el guion v2 real (9 escenas cortas JorgeNeural) como `guion_propio_v2`.
- 3 defectos que el QA de frames cazó en v4 y se corrigieron en v4.1/v4.2 (una variable por vez): el horno entraba DESPUÉS de su rótulo 200 °C (entrar con la escena, no con la palabra); el Everest estaba orientado hacia arriba (invertido = punta abajo, nieve en la punta) y tocaba la frase (bajar 90px); los dientes de la broca S1 flotaban lejos del trapezoide (pegarlos y compensar CAMY en el mismo cambio).
- Render v4.2: run 53242419166 success -> Telegram (artefacto 18443176847). Frames QA: snapshot 53241810897 (9 beats) + 53242098706 (4 beats de fixes). Dibujo SVG plano: estructura cerrada, detalle muy inferior al original.

## Auditoría frame por frame Kola v4 vs original (2027-01-02, pedido de Claudio)
Comparación de los 9 beats nuestros (snapshot mismo HEAD salvo v4.2) contra frames del original a t=5/12/28/40/45/50/55/60/63 + sheet-1s completo. Deficiencias visuales concretas (no de estructura):
1. **Broca (S1/S6): forma equivocada.** Original: cono estriado vertical con luz caliente abajo, entre paredes de roca facetada pixel-texturizada que ocupan ~40% de cada lado. Nuestro: trapezoide dorado horizontal con dientes, flotando sobre fondo de grano uniforme. La broca final además quedó como una "campana" marrón.
2. **Torre (S2): sin cielo ni horizonte.** Original: torre alta con celosía en X sobre colinas, caseta con 3 ventanas a la izquierda, cielo crepuscular con gradiente. Nuestro: torre corta sobre el mismo fondo de capas, caseta minúscula a la izquierda, sin horizonte — se lee como un dibujo técnico, no como superficie.
3. **Grieta (S4): demasiado protagonista.** Original: grieta negra gruesa que se vuelve cian sobre roca moteada oscura, ocupando la diagonal. Nuestro: línea cian fina sobre rectángulo de glow que se lee como cartel.
4. **Horno (S5): analogía débil.** Original: horno de cocina realista con ventana, serpentina naranja y "200 °C" integrado en la carcasa. Nuestro: caja plana con franjas; el dato 200 °C flota abajo en dorado enorme, separado del objeto (en v4 el rótulo apareció antes que el horno; corregido en v4.1).
5. **Everest (S7): triángulo de papel.** Original: montaña invertida grande (mitad derecha de la pantalla) facetada azul/blanca con EVEREST debajo y la regla 12 262 m a la izquierda para comparar. Nuestro: triángulo celeste chico y plano, sin regla de comparación: no se entiende la escala.
6. **Cierre (S8/S9): sin la regla ni las capas etiquetadas en contexto.** Original: corte completo con regla "12 262 m" a la izquierda, bandas CORTEZA/MANTO con la franja estriada del manto abajo, y el Geonauta grande a la derecha con pico. Nuestro: tres rótulos sueltos sobre el fondo y un personaje chico.
7. **Sistema (transversal):** el fondo es un único degradé con grano uniforme en las 9 escenas; el original cambia de ambiente por plano (pozo oscuro, superficie al atardecer, roca moteada, corte limpio). Ese es el "se siente plano/superpuesto" que se percibe: no faltan objetos, falta AMBIENTE por plano.

## Kola v5 visual por capas (2027-01-02) — ambiente propio por plano
- Causa del "plano/superpuesto" (auditoría frame por frame vs original): UN solo fondo degradé+grano para las 9 escenas. El original cambia de ambiente por plano. No faltaban objetos; faltaba ambiente.
- v5: cada grupo protagonista tapa su ventana con su propio ambiente (pozo oscuro `shaftG` + paredes facetadas + broca cónica estriada; superficie al atardecer `cielo` + colinas + torre alta en X con caseta/ventanas/bandera; roca moteada oscura + sensor horizontal con arcos; grieta gruesa negra→cian con glow por blur, sin rectángulo; horno integral con `200 °C` en la carcasa `#dato200svg`; llegada profunda con conica grande; Everest invertido facetado grande + regla HTML `#regla67` a la izquierda; corte CORTEZA/límite/MANTO con bandas reales; Geonauta a la derecha sobre cornisa con estratos).
- La tabla v4 se mantuvo y se extendió: bandas reales de cada grupo (incluido el rect de ambiente), build falla si invade frase o sale. Fixes v5.1–v5.3 desde frames: `rotEverest` bajo la regla (content_overlap en S7); estrías de broca dentro del cono; sensor S3 corrido a la derecha (entraba fuera de cámara); regla 12 262 junto a la broca (en x300 quedaba bajo la pared); varillaje continuo tapado en S8/S9 (rect opaco sobre la banda del corte).
- QA: snapshot 9 beats (53244916111) + fixes (53245184991, 53245656122, 53245925603); render v5.3 run 53246238484 success -> Telegram (artefacto 18444482225). Sigue siendo SVG plano: estructura y ambiente cerrados, detalle inferior al original.

## Gate autónomo de QA visual (2027-01-02, pedido de Claudio)
- Problema que motivó: las animaciones no ejecutaban la acción narrada (broca estática) y objetos entraban incongruentes; el QA dependía de que Claudio lo marcara. El snapshot verde/medición de diff no prueba acción.
- Gate instalado en 3 capas: (1) acción declarada por plano en `mapa_v4.planos` (verbo+objeto+magnitud) — el builder FALLA sin ella; (2) `tools/auditoria-visual.py` — movimiento medible entre 2 instantes del mismo plano + congruencia de beats; (3) `informe-visual.md` por plano (PASS/FAIL con frame) obligatorio antes de renderizar, con la comparación contra el original.
- Registro del v5: la auditoría dio FAIL (9) en capa 1 sin intervención manual — el storyboard v5 no declaraba ninguna acción. Con acción declarada pero sin implementar (broca estática), la capa 2a debe dar FAIL por movimiento ≈0: es el test que distingue "declarado" de "ejecutado".
- Cableado durable: la acción vive en el storyboard y el builder la PRESERVA al reescribir planos (un overwrite sin fusión rompía el propio gate en el segundo build — corregido). Todo verbo de movimiento exige desplazamiento/rotación medible entre dos frames del mismo plano.
- Error de la primera implementacion del gate: "girar" se implemento como rotacion en el plano (180°), que tumba la broca. Un taladro gira sobre su eje VERTICAL: en 2D eso se lee como vaiven +-6px con leve inclinacion, nunca como tumbo. La auditoria de frames lo cazo comparando 2 instantes del mismo plano — exactamente para eso esta. Regla: todo verbo de rotacion sobre eje vertical/profundo se implementa como vaiven, jamas como rotation 2D >10deg sobre el protagonista.
- Primera corrida completa del gate sobre Kola v6: capa 1 PASS x9 (declaración), capa 2a PASS en P1/P6 (diff 8,6%/8,8% zona protagonista), capa 3 PASS en informe-visual.md. El v5 sin declarar dio FAIL (9) automático — ese es el registro de que el gate frena solo. Render v6: run 53247995230 success -> Telegram (artefacto 18445990243). Límite honesto: la capa 2b (congruencia exacta objeto↔palabra) queda como INFO + verificación en capa 3; automatizarla del todo exige leer visibilidad por frame, no solo diff.

## v7 varios HTML por escena (2027-01-02, pedido de Claudio)
- El "mundo continuo" (un SVG 720x6200 con cámara por bandas) obligaba a parches permanentes: tabla escena×objeto, tapar el varillaje que invadía la frase, calcular bandas. Causa estructural de las superposiciones incongruentes.
- Arquitectura correcta: descomponer el original en piezas HTML separadas, una por escena, cada una con su animación interna según la narración de esa escena. La continuidad la dan la voz y las transiciones entre piezas (fundido cruzado 0,45s por defecto, declarado en el mapa). Un objeto no puede aparecer en una escena ajena porque no existe en ese HTML.
- Migración barata: los grupos SVG v5/v6 conservan coordenadas de mundo; cada escena los muestra con su propio viewBox desplazado ("0 Y0 720 1280"). El gate no cambia de contrato: acción declarada por plano + auditoría con 2 instantes por plano de movimiento.
- Regla durable: prohibido mundo continuo con cámara por bandas en moldes nuevos; descomponer primero en artefactos por escena, declarar la transición de cada borde en el mapa, y recién ahí construir cada pieza.
- Defecto cazado al migrar a v7: en el HTML del mundo continuo v6 el grupo `#brocaIni` quedaba SIN cerrar en su posición (el extractor por anidamiento se tragaba torreG/sensorG/grietaG). Estaba oculto porque todos arrancaban con opacity=0 y la cámara solo mostraba una banda. En cuanto el arte se separa por escena, un grupo sin cerrar contamina la escena siguiente. Moraleja: al descomponer en HTMLs por escena, verificar balance y aislamiento de cada grupo (un id protagonista por arte) ANTES de montar; el mundo continuo toleraba el defecto, los artefactos separados no.
- Kola v7.1 (varios HTML por escena) RENDERIZADA y en Telegram: run 53250020598 success (artefacto 18445379342), HEAD f0146407a. Es el primer render del molde historia-2D con arquitectura por escenas aisladas + fundido cruzado, bajo el gate autónomo completo.
- Kola v8 claridad conceptual (2027-01-02): al aislar escenas, cada figura debe entenderse por su silueta sola. La broca v5/v6 era un cono de papel flotante sin varillaje; la del original es un cuerpo tipo huevo colgando de una tubería con acoples. Receta que funcionó: silueta huevo + canales curvos gruesos + varillaje DENTRO del grupo animado (si va fuera, el vaivén lo despega) + bandas facetadas. Error cazado en frames: subir el varillaje lo metió bajo la frase (3a línea) — todo elemento nuevo se verifica contra la banda de frase en pantalla (tope >=300px), no solo contra el mundo.
- Kola v8.4 renderizada a Telegram: run 53261487779 success (artefacto 18450084290), HEAD beeb40ff9. Pasada de claridad conceptual cerrada en P1/P4/P6; segunda tanda pendiente: P2/P3/P5/P7/P9 (diagnóstico en storyboard diagnostico_calidad_v8).
- Reverse nuevo "Las 10 series mas adictivas" (IG DhoTab2hwzz, 87,3s 720x1280@30 VP9): recreado v1.1 en 16 escenas varios HTML por escena, renderizado run 53263723971 success -> Telegram (artefacto 18451781935). Lecciones: (1) carpeta nueva de video NECESITA package.json/hyperframes.json/meta.json o el paso "Dependencias del video" del workflow falla antes del check — primer snapshot fallo por eso; (2) el original es flat-cartoon con contorno grueso: piramide de TVs retro y ambientes por plano coinciden casi exactos a nivel composicion; la diferencia restante es volumen de pelo/rostros (nuestras cabezas son mas simples); (3) beats de entrada de carteles: anclarlos a la PRIMERA palabra que los nombra ("Sabe"), no a la clave tardia ("romantico").
- YOU v2 rostro/pelo + puntuación (pedido Claudio 04:35): rostro/pelo rehecho midiendo frames del original (cabeza alta, pelo con volumen+costura punteada short/sweep/long/bun, cejas, ojos con iris/brillo, nariz, mejillas, cuello, brazos con manos, hoodie/shirt/vest, anteojos en espectador). Puntuación: guion con acentos reales; ANTES la voz se generaba sin tildes y el reparto proporcional de tiempos inventaba la prosodia -> leer "con errores". Ahora voz JorgeNeural rate -8% capturando WordBoundary REAL de edge-tts (keys offset/duration/text, /1e7) en la misma pasada que el audio, silencios 0.9s; anchor() accent-insensitive; puntuación atenuada en pantalla. Snapshot 53267232461 PASS (acentos visibles), render 53267479823 success -> Telegram (artefacto 18453831083, 4,9 MB). Nota: edge-tts WordBoundary a veces omite palabras iniciales cortas en frases largas; mitigar con escenas cortas (una por plano).

## YOU diagnose calidad visual (2027-01-02)
- La imagen plana no es falta de skill: es falta de capa de arte en el builder (0 gradients/filtros/sombras) + 12/16 verbos "aparecer" que el gate no puede medir.
- Skills candidatas verificadas por fetch: greensock/gsap-skills (MorphSVG/DrawSVG/MotionPath/CustomBounce gratis), iart-ai/svg-animation, BusyBee3333/gsap-explainer (solo patrones), frankxai/awesome-motion (CC0, QA). Nada instalado sin OK.

## YOU fix A+B (2027-01-02)
- Capa de mundo por escena (gradiente+foco+viñeta+grano+sombra difuminada, todo estático/seekable) sube la calidad percibida sin plugins nuevos: ataca la planitud de origen (0 gradients/filtros en v3).
- Verbos medibles en el mapa + gate que falla con verbo débil: el diff temporal por fin puede refutar "nada se mueve". 12 "aparecer" -> 0.
- Componente reutilizado entre escenas (pyramid en P1/P3) = ids duplicados silenciosos; parametrizar sufijo y asertar unicidad en el build.

## YOU v4 page_error eases (2027-01-02)
- Los eases GSAP SIN comillas (ease:power1.out) son ReferenceError en runtime: el check de HyperFrames los marca page_error y aborta. En v3.1 salían CITADOS; mis parches de comillas dentro de strings Python los rompieron y un "revert" ingenuo los des-citó todos (307 tweens).
- Arreglo durable: normalizar al emitir en el builder (regex ease:power/sine -> ease:"..." antes de armar el HTML). Verificado: 0 pelados, 319 citados, build idempotente. Nunca parchar comillas JS dentro de strings Python a mano: o van escapadas o se normalizan al final.

## Plugins GSAP oficiales en HyperFrames (2027-01-02)
- MorphSVGPlugin + DrawSVGPlugin de gsap 3.15.0 vía jsdelivr corren seekable en el check/render de Actions (verificado en snapshot YOU v5: boca que morfosea en P11 y planos que se dibujan en P14, sin page_error).
- Son gratis incl. comercial (post-adquisición Webflow). Cargar con <script> tras gsap.min.js + gsap.registerPlugin(...). Rollback = quitar scripts + bloque JS.

## Voces: las del inicio eran mejores (registro 2027-01-02)

Pedido explícito de Claudio: **“dejate registro que las voces del inicio eran mejores que éstas”**. Las primeras generaciones (Edge TTS por escena sin rate forzado, ritmo natural) se percibían más expresivas; las recientes (rate −8% + realineación exacta por palabra) ganaron precisión de sincronía pero perdieron naturalidad. Regla: antes de nuevas voces, A/B de una escena (inicio vs reciente) y elección por escucha. No asumir que más preciso = mejor.
