# Informe visual por plano — gate capa 3 (obligatorio antes de renderizar)
## v1 (pendiente de snapshot)
- P1 piramide 10 TVs: verificar composicion (1 dorado arriba, 2-5 marrones, 6 luces, 7-10 reveladas) y espalda en sillon.
- P2 sillon noche 3:53 AM. P4 TV10 grande EL MENTALISTA. P5 bola de cristal EN VIVO.
- P8 libreria con libros. P9 placa JOE NO ES ROMANTICO (beat con 'romantico').
- P11 enmascarado rojo + billetes. P12 globo FENOMENO MUNDIAL. P14 planos FOX RIVER en torso.
- P15 sobres RECHAZADA cayendo. P16 dos amigos 6:00 AM "¡Solo un capitulo mas!".

## v1 verificado en frames (snapshot 53263200624) — defectos cazados por capa 3
- P1 piramide: PASS (1 dorado, 2-5 ?, 6 luces, 7-10 reveladas, sillón abajo) — muy fiel al original.
- P4 tv10 mentalista: FAIL menor — rostro diminuto dentro del círculo. Corregido v1.1 (rostro grande con pelo y ojos).
- P5 vidente: PASS (bola de cristal, EN VIVO). P8 libreria: PASS (estanterías llenas).
- P9 placa Joe: en el frame de 37s aún no entró (beat con 'romantico' estaba tarde). Corregido: entra con 'Sabe'. Máscara del robo: dos arcos sin ojos -> v1.1 con ojos/boca.
- P12 globo: PASS (FENÓMENO MUNDIAL). P14 planos: desbordaban el torso -> v1.1 dentro del rect.
- P16 cierre: PASS (6:00 AM, dos amigos, pochoclos, "¡Solo un capítulo más!").
- Pendiente de igualdad fina (próximas pasadas): rostros del original tienen pelo con volumen y cejas; nuestras cabezas son más simples. La pirámide y las composiciones ya coinciden.

## v2 (pendiente snapshot) — pedido Claudio 04:35: rostro/pelo + puntuación
- Rostro/pelo v2: cabeza alta, pelo con volumen y costura punteada (short/sweep/long/bun), cejas, ojos con iris y brillo, nariz, mejillas ruborizadas, cuello, brazos con manos, variedad de cuellos (hoodie/shirt/vest) y anteojos en el espectador. Referencia medida: frames originales 3s/20s/45s.
- Puntuación v2: guion con acentos y signos de puntuación reales; voz JorgeNeural rate -8% con WordBoundary real del TTS (sin reparto proporcional); puntuación atenuada en pantalla (.fp).
- Beats verificados: mentalista 14,45s, vidente 18,12s, Sabe 33,81s, Netflix 40,04s/60,95s. DUR 70,5s.

## v2 verificado (snapshot 53267232461)
- P4 15s: acentos correctos en frase ("Número diez El mentalista") — PASS puntuación. TV10 sigue con rostro mini de v1.1 (no tocado en v2).
- P5 19s (vidente): PASS rostro/pelo nuevo — pelo rubio con volumen+costura, cejas, ojos con iris, mejillas, cuello visible; torso trapezoidal leve, manos a los lados de la bola.
- P9 34,5s (llama): PASS placa Joe + rostro triste con pelo/costura/cejas/mejillas + fans bun/long con sorpresa.
- P16 67s (capítulo más): PASS anteojos del espectador, bun de la amiga, hoodie con bolsillo, 6:00 AM.

## v3 rig verificado (snapshot 53290723625)
- Gate capa 2: P5 diff 18,3s->19s = 22,1% PASS (umbral 1,5%): el personaje se mueve de verdad.
- P4 TV10: cara grande con cejas/iris PASS; pelo corregido v3.1 en build local (pendiente re-snapshot junto con render).
- P5 Patrick: torso redondeado + dedos + cuellos PASS; P9 Joe + fans PASS; P16 rig p16a sin re-leer en esta corrida.
- Nota: boca por palabra y parpadeo son tweens seekable validados por diff temporal, no por inspección de un frame único.

## Diagnose calidad visual (2027-01-02)
- Reproducir: 12/16 verbos "aparecer" (no medibles por el gate); 0 gradients/filtros/sombras en el builder; WALL plano en 7 escenas.
- Causa raíz: (1) diseño sin capa de arte (primitivas planas, sin luz/textura/sombra); (2) proceso: verbos débiles que el gate no puede refutar; (3) stack: solo GSAP core, sin MorphSVG/DrawSVG/MotionPath.
- Skills verificadas: greensock/gsap-skills (oficial, plugins gratis), iart-ai svg-animation (MIT), BusyBee3333 gsap-explainer (patrones, no runtime), frankxai motion (CC0, QA). Descartada: molauu (React + CC BY-NC).
- Fix propuesto sin instalar: capa de mundo por escena (gradiente + foco + viñeta + sombras + grano) + re-deklarar verbos medibles; preview de plugins recién si no alcanza. Detalle en storyboard.json > diagnostico_calidad_visual_20270102.

## v4 fix A+B aplicado (pendiente snapshot capa 3)
- A capa de mundo en las 16 escenas: gradiente vertical por ambiente, foco radial, viñeta y grano feTurbulence (defs bg/fc/vg/gr/bl por escena). Sombras de contacto difuminadas (bl) en P2 (sillón), P4 (TV10) y P16 (sillón). Todo estático = seekable, sin runtime nuevo.
- B verbos medibles: caer×6, entrar×4, dibujarse×2, crecer, bajar, girar, avanzar. Cero "aparecer". Gate capa 1 reforzado: falla si el verbo no está en el set medible o si aparecer/resaltar > 4 (probado con inyección negativa: exit 1).
- JS: 13 beats nuevos anclados a wordtimings reales (diez, sueño, persecución, Joe, Netflix, dinero, volvió, hermano, capítulo...), más los v3 (mentalista, vidente, sabe, rechazo). El globo gira 7° y vuelve; billetes caen en P11; sobres RECHAZADA caen en P15.
- Fix colateral: pyramid() reutilizada en P1/P3 duplicaba ids del rig (p1watch-*): parametrizado con sufijo "-b" para P3. Verificado: 0 ids duplicados en el HTML final.
- Build idempotente, 231.916 bytes. Pendiente: snapshot QA en beats + lectura de frames (capa 3) antes de renderizar. No se instalaron plugins.

## v4.3 verificado en frames (snapshot 53301481750) — defectos capa 3
- P1 1,6s PASS: pirámide completa con profundidad (gradiente+foco+viñeta+grano visibles), TV10 mini con cara.
- P4 14,7s PASS: TV10 grande con rostro, sombra de contacto bajo la TV visible. Mundo OK.
- P8 31s FAIL menor: Joe entra con "Joe" (30,8s) y a 31s todavía está a mitad de camino (x:-720 en 0,9s): queda cortado a la izquierda. Fix v4.4: entra con "Número" desde x:-260 en 0,55s.
- P11 45,8s FAIL menor: billetes caen 420px en 1,2s y a mitad invaden la banda de frase (tapan "grupo"). Fix v4.4: recorrido 180px en 0,55s.
- P12 49,6s PASS: globo centrado con foco+viñeta, sello FENÓMENO MUNDIAL.
- P15 61,3s FAIL: escena vacía de 60,95 a 61,69 porque los sobres recién entran con "rechazó". Fix v4.4: sobres visibles desde el inicio, con "rechazó" solo un brinco.
- P16 67,2s PASS: dos amigos en sillón con sombra, reloj 6:00 AM, pochoclos.
- P2/P13 mismo defecto latente que P8 (entrada tardía): corregidos igual en v4.4 (entran con la primera palabra).

## v4.4 verificado en frames (snapshot 53301863857)
- P8 30,3s PASS: Joe ya está centrado con el libro rojo a los 0,6s de entrar (antes cortado a la izquierda).
- P11 46s PASS: billetes visibles cayendo dentro de la bóveda, sin tapar la frase (quedan 2 en los bordes superiores, fuera de la banda de lectura).
- P15 61,2s PASS: sobres RECHAZADA visibles desde el inicio de la escena; con "rechazó" (61,69) solo brincan.
- P16 66,6s PASS: sillón con los dos amigos ya acomodado a los 0,6s; boca del espectador abierta en "capítulo" (rig por palabra legible en frame).
- Gate capa 2 (diff mismo-plano): ver números en el reporte de la pasada; umbral 1,5%.
- Pendiente declarado: la capa de mundo es sutil a propósito; el salto grande de calidad vendría con texturas/sombras por plano más ricas (preview de plugins GSAP si Claudio lo pide).

## v5 preview plugins (pendiente snapshot capa 3)
- MorphSVG (P11): #mascaraBoca morfosea a #mascaraBocaO con "propio" (44,95s) y vuelve con "dinero" (45,35s). Una sola variable: si el check falla por CDN, rollback a v4.4.
- DrawSVG (P14): pt1..pt4 se dibujan en secuencia desde "planos" (57,82s). Beats a verificar: 45,2 / 45,6 / 58,2 / 58,9.
- Plugins: gsap 3.15.0 MorphSVGPlugin.min.js + DrawSVGPlugin.min.js vía jsdelivr (oficiales, gratis incl. uso comercial).

## v5 preview plugins VERIFICADA en frames (snapshot 53303255372)
- MorphSVG P11 PASS: a 45,2s la boca es arco-sonrisa; a 45,6s ya morfoseó a O/frunce (estado intermedio del morph hacia #mascaraBocaO). El plugin corre seekable en el timeline del check.
- DrawSVG P14 PASS: a 58,2s el rect viene dibujándose (solo 3 bordes); a 58,9s pt1+pt2+pt3 completos y pt4 empezando. Dibujo secuencial legible.
- Gate capa 2: diff en zona de acción P11/P14 (ver reporte). Sin page_error por CDN ni registerPlugin.
- Conclusión: los plugins oficiales funcionan en el pipeline HyperFrames seekable. Queda integrar el uso pleno (más escenas) o seguir con la preview tal cual.

## v6 plugins pleno (pendiente snapshot capa 3)
- MorphSVG en 6 bocas de rig (destinos O en absolutas del lienzo, anclas: amanecer, vivo, romántico, Netflix, tatuó, capítulo) + máscara P11.
- DrawSVG en rutaGlobo, selloSonrisa y marcoFox + pt1-pt4.
- Beats a verificar: 8,2 / 19,4 / 36,6 / 40,4 / 49,7 / 57,9 / 66,6.

## v6 plugins pleno VERIFICADA en frames (snapshot 53303744356)
- P2 8,2s: boca O con lengua (expresión surprise del rig, no el morphPath: el morph a "amanecer" corre a 7,9-8,3 y el frame cae en la zona de transición) — PASS rig.
- P5 19,4s: sonrisa ancha horizontal tras "vivo" (19,05) — PASS.
- P9 36,6s: boca triste invertida (destino morph de Joe ya aplicado sobre la base sad) — PASS.
- P10 40,4s: sonrisa tras "Netflix" — PASS.
- P12 49,7s: rutaGlobo dibujándose (primer tramo completo, segundo a mitad) — PASS DrawSVG.
- P14 57,9s: marcoFox dibujándose + boca O del preso (morph con "tatuó" 57,25) — PASS.
- P16 66,6s: boca O del espectador con "capítulo" — PASS.
- Sin page_error por plugins en todo el check. MorphSVG/DrawSVG quedan integrados como técnica permanente del molde.

## v7 rig calmo + P2 reloj/cuadro (pendiente snapshot capa 3)
- Mirada: de saltos de ±5px cada 2 palabras a drift sine ±3px cada ~2,8s. Boca: recorrido scaleY 0,45→1 con power a 0,72→1 con sine (menos errática).
- P2: reloj 3:53 AM y cuadro-ventana bajados 102px, fuera de la banda de frase. Ídem cuadro del cierre P16 (337) NO tocado: ya está a y=206 sin frase larga encima... verificar en snapshot.
- Pronunciaciones (Yein/Iu/Néflix): regeneración de voz intentada y DESCARTADA en esta pasada (concat 31 entradas roto + WordBoundary con basura inicial). Voz v6 restaurada intacta desde GitHub (69,144s, SHA verificado). Pendiente con método limpio.

## Reels de referencia para moldes (2027-01-02, pedidos por Claudio)
- DhVsNFtB2AX (74s, Cíclope/"California"): host persistente con corona, sol-pantalla con rayas, chats, palmeras. Moldes: mascota-host, chat-bubble, personaje-con-prop (rayo láser).
- DhseZp-Byvm (78s): stickman hueso-simple en ambientes completos (living con sillón/gato, supermercado, camas, casas). Split-screen binoculares, domino de escenas. Moldes: ambiente-tienda, ambiente-living, split-óptico.
- DhsfMI1BlbQ (98s): data-viz — banderas, barras, globos, edificios, "137". Molde data: objeto-firma + número grande + barra.
- DhnmE5fBzOp (55s): anatomía kawaii — garganta/paleta/virus con cara, abuela con anteojos. Moldes: objeto-personificado (órgano/virus/paleta con ojos-boca), interior corporal en capas.
- Conclusión: sí, con el stack actual se pueden prediseñar librerías de moldes de cuerpo (host, stickman, abuela, niño) y de objetos (sillón, globo, paleta, casa, supermercado) como componentes SVG parametrizados en libs/moldes/, reutilizables por builder con mapa JSON.

## v7 verificado en frames (snapshot 53307329805)
- P2 5,6s PASS: reloj 3:53 AM y cuadro bajados, ya no rozan la frase (frase termina ~1/4 de pantalla, reloj empieza debajo).
- P5 19s PASS: Patrick con rig calmo en reposo (boca en sonrisa neutra entre palabras, MorphSVG "vivo" a 19,05 aún no actuó en este frame).
- Rig calmo: mirada ±3px sine cada ~2,8s y boca scaleY 0,72→1 sine. El check pasó sin page_error.

## Pronunciaciones — decisión de Claudio (2027-01-02 11:31)
"La pronunciación dejala con el modelo de ia inicial que usamos en edge": NO se castellaniza (nada de Yein/Iu/Néflix). La voz de voces1..16.mp3 / voz.mp3 (es-MX-JorgeNeural, WordBoundary real, rate -8%) queda intacta y vigente. Lo pendiente de pronunciación queda CERRADO sin tocar audio.
