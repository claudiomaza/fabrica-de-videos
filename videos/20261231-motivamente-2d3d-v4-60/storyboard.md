# Storyboard — Motivamente 2D+3D v4 (solo stack previsto)

## Diagnose 1 — voz por planos
- 87 palabras, DUR=32.4. Reusa voz v3 (10 llamadas, prosodia por escena, huecos solo entre escenas).

## Diagnose 2 — recursos por plano (2D SVG/GSAP + 3D Three.js)
| plano | t | frase | recurso visual |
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
| 7b | 17.91 | 1962 bignum | DOM bignum + auditorio CSS |
| 10b | 28.99 | puente 3D | Three.js seekable: pilares+arco, clave dorada baja con 'sostener' |

- SIN generate_image (pedido explicito del usuario). Todo SVG dibujado + Three.js.
- Pendiente: snapshot QA (verificar 2D legible + 3D renderiza en seek) -> render -> auditoria MP4.
