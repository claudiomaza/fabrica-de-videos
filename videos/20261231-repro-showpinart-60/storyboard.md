# Storyboard — repro Showpinart 60 (diagnose por etapa)

## Diagnose 1 — guion/voz
- Guion propio 126 palabras, 1 oracion encadenada con comas. Tema: la caja de Lucia (3.000 km intacta).
- Voz Elena -12% WordBoundary: 126 palabras, MP3 48,38 s, fin ultima palabra 47,32 s, DUR=48,12.
- Silencios internos >0,25 s: 1 hueco de 1,12 s a los ~33 s (limite del TTS, documentado; el resto <=0,49 s). NO se concatena voz repetida.
- Escenas: 4 generadas (lucia1-4), verificadas con read: sin numeros/textos falsos; marca inferior recortada con ffmpeg crop 768:920:0:0 + scale 930:1114.

## Diagnose 2 — estructura (antes de snapshot)
| palabra | instante | elemento |
|---|---|---|
| etiqueta | 1,19 | escena1 + banner LA ETIQUETA |
| tren | 5,49 | escena2 (corte) + banner EL VIAJE |
| abrirla | 19,33 | escena3 + banner AL ABRIRLA |
| kilometros->3.000 km | 24,67 | escena4 + bignum (top 300px, sin tapar cara) |
| guardalo | 26,89 | CTA |

- Escenas continuas sin huecos: [0-5,49][5,49-19,33][19,33-24,67][24,67-48,12]. Divs balanceados 35/35. Una sola #subs. Audio dentro de #root (track 30).
- Pendiente: snapshot en Actions + render + auditoria MP4 (streams/frames/LUFS) antes de dar por bueno.
