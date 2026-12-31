
## Diagnóstico 2026-12-30 (skill diagnose) — guion, voz y subtítulos

Causa raíz medida (no hipótesis): Edge TTS inserta ~0,9–1,0 s de silencio tras `.`, `!` y `?` de fin de frase, y ~0,25–0,35 s tras `,`. El test de ventas sonaba bien porque tiene **una sola** pausa interna larga entre 2 frases cortas; con 8 frases, la voz queda entrecortada como lista. A/B verificado: mismo texto con punto vs `!` = pausas idénticas; texto en **una oración con comas** = 0 pausas internas >0,4 s. La puntuación emocional NO elimina pausas; lo que funciona es guion encadenado con comas y oraciones cortas de 4–8 palabras por idea. Rate +5% (test, v2, v4) suena mejor que +2% (v3); el loudnorm subió presencia pero no naturalidad.

### Referencia aceptable: Reel DhDSA1Ss9K_ (NamasData, PL-300)

Medido con ffmpeg: 45,2 s, 720×1280; voz −14,2 LUFS, pico −0,5 dB, pausas internas >0,25 s solo 7 (máx. 0,42 s). Subtítulo quemado: píldora blanca angosta abajo, **ventana corrida de 1–4 palabras** con la activa en azul sólido y texto blanco; avance palabra a palabra dentro de la frase (ej. "Domingo," → "Domingo, jueves," → "lunes."). La parte superior repite la palabra clave grande (“Mira el orden”, “¿Qué elijes?”) como titular de escena. Escenas: una idea por pantalla, personaje/mascota fija, tarjetas con sombra. Conclusión: nuestro molde v4 es correcto en estructura (frase corta por idea + karaoke); falta: ventana 3–4 en vez de frase entera de 9–14 palabras, palabra clave con fondo sólido (no solo color de texto), y titular de escena igual a la clave del subtítulo.

### Reglas nuevas para v5+

1. Guion: una oración con comas, sin `.`/`!`/`?` intermedios; 4–8 palabras por idea en pantalla (subtítulo), no por frase gramatical.
2. Voz: Elena +5%, medir siempre silencios de la voz sola antes de renderizar (meta: 0 pausas internas >0,4 s).
3. Subtítulo: ventana corrida 3–4 palabras, activa con fondo sólido; titular de escena = palabra clave.
4. No usar `!` como “energía”: no cambia la pausa, solo la entonación.
