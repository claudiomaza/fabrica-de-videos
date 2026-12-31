# Storyboard — repro Cyberom 60 (diagnose por etapa)

## Diagnose 1 — voz
- 127 palabras, DUR=51.44. 1 hueco interno ~1,08 s a los ~32 s (limite TTS). Sin voz repetida.

## Diagnose 2 — estructura
| palabra | instante | elemento 3D |
|---|---|---|
| archivo | 2.85 | brazo aponta, cubos visibles |
| demora | 13.47 | camara viaja (punch-in) |
| segundo | 15.62 | cubo rojo pulsa |
| velocidad | 25.82 | (numero fisico ya visible) |

- Divs balanceados 29/29. Audio dentro de #root track 30. Pendiente snapshot+render+auditoria MP4 (el 3D es lo mas riesgoso: verificar que el seek por t mueva camara/brazos en los frames reales).
