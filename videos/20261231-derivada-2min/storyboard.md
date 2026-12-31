# Storyboard por palabra — derivada 2 min (metodo biblioteca)

Tecnicas reusadas sin inventar: panel/formula (derivada v1), HUD que cuenta
+ HUD_SEG generados desde wordtimings (pitagoras-ejemplo), grafico que se
dibuja con punto que sigue la curva por tramos, subtitulo accesible congelado.
Referencias reverse: MateManiaticos (dashboard+paleta), Chankonez (trazado
con la frase), Descifrado (HUD de capitulo con %).

| Palabra | Instante | Elemento | Forma | Etiqueta |
|---|---|---|---|---|
| pelota | 1,54 | pelota SVG sube y baja | circulo con estela | — |
| velocidad instantanea | 7,55 / 8,09 | HUD: VEL actual | texto con pop | celda VEL |
| altura / tiempo | 12,74 / 13,70 | eje del grafico | DOM solido | h / t |
| curva | 14,70 | curva h(t) se dibuja | path dashoffset | — |
| punto | 17,14 | punto+anillo sobre la curva | circulo | "un instante" |
| promedio | 22,16 | secante rosa dos puntos lejanos | linea | "promedio" |
| secante | 27,70 | secante se acorta | linea | — |
| tangente | 28,75 | tangente naranja toca 1 punto | linea | "tangente" |
| pendiente | 30,03 | HUD pendiente = velocidad | texto pop | celda PEND |
| derivada | 43,78 | titular grande | texto solido DOM | — |
| receta/finanzas/medicina/auto | 48-63 | 4 tarjetas de ejemplo | paneles DOM | nombre c/u |
| derivada (cierre) | 75,49 | pendiente sobre la curva | linea repetida | — |
| segundo (HUD_SEG) | cada 1 s | SEG 0..85 | texto pop | esquina sup der |
| CAP (HUD capitulo) | uniones | "CAP 1/3 ...%" | texto DOM | esquina sup izq |
