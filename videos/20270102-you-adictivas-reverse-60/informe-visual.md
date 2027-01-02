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
