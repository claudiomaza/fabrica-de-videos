# Storyboard — Motivamente visual v3 (diagnose por etapa)

## Diagnose 1 — voz por planos (fix del 'robot')
- Una llamada por escena (10), sin concatenar repeticiones. Voces: Elena/Catalina/Dalia/Camila alternadas; rate -4..0%; pitch -3..+2Hz segun emocion (clima +2Hz, prueba -1Hz, cierre -3Hz).
- Medicion: 87 palabras, MP3 31.50 s de habla. Silencios internos = solo los gaps de escena (0,25 s + cola TTS ~0,5 s medidos); sin huecos >0,6 s dentro de frase.
- Timings: offsets por escena calculados desde fin de ultima palabra de cada segmento (keep=last+0.12) + gap 0,25. Una sola codificacion final MP3.

## Diagnose 2 — estructura visual (texto=recurso, ilustracion=mensaje)
| plano | t | frase | estilo/beat |
|---|---|---|---|
| 1 | 0.08-2.09 | Para dominar algo de verdad | title |
| 2 | 2.17-3.90 | no hace falta talento | neg |
| 3 | 3.98-7.33 | hace falta repetir la misma forma todos los días | mantra |
| 4 | 7.41-11.35 | un violinista practicó ocho horas diarias durante diez años | proof |
| 5 | 11.43-14.41 | al principio cada nota salía torcida y lenta | wrong |
| 6 | 14.49-16.84 | después el arco obedeció sin pensar | flow |
| 7 | 16.92-21.54 | en mil novecientos sesenta y dos ya tocaba de memoria frente a mil personas | stage |
| 8 | 21.62-24.92 | la clave nunca fue un truco fue constancia aburrida | path |
| 9 | 25.00-27.99 | guardalo para el día que sientas que ya sabes | cta |
| 10 | 28.07-32.40 | porque la forma que repetís hoy es la que te va a sostener mañana | arch |

- Solo se dora la palabra-clave en su beat ('dominar','talento','repetir','ocho/diez','torcida','obedeció','memoria','constancia','guardalo','repetís/sostener'); el resto transita en gris.
- Numero fisico como bignum (8 HORAS · 10 ANOS / 1962) anclado a su palabra.
- Ilustraciones: i1 generada y verificada (violinista, luz de vela; marca recortada). i2-i10 PENDIENTES por limite diario de imagenes (reset medianoche UTC): escenas sin imagen quedan con frase grande centrada (fallback honesto, sin iconos primitivos).
- Pendiente: snapshot QA + render + auditoria MP4 tras completar ilustraciones.
