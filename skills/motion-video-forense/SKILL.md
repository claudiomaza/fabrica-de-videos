---
name: motion-video-forense
description: Criterio de motion para video educativo generado (HyperFrames/GSAP): coreografía con stagger, entradas por palabra del TTS, easing fuerte y auditoría frame a frame.
metadata:
  presentation:
    title: Motion forense
    description: Animaciones con propósito, sync por palabra y QA visual de cada beat
    what_it_does:
      - Coreografía multi-elemento con stagger
      - Sync de entradas con wordtimings del TTS
      - Easing fuerte y duraciones cortas
    try_asking:
      - "Animá esta escena del video"
      - "Hacé que entre con la palabra"
---

# Motion forense (video educativo)

## Cuándo usarla
Cuando una escena de video (HyperFrames/GSAP/Three.js seekable) parece "muerta": elementos que aparecen de golpe, todo junto, o sin relación con la voz. La contraparte de diseño UI (skill `animate` / Emil Kowalski) aplicada a video renderizado — donde el "usuario" es el ojo que sigue la narración.

## Principios (de motion-design-skill + better-motion, destilados)
1. **Coreografía > animación suelta.** Nada entra solo: grupá por plano (hero primero, soporte después) con stagger 30–80ms entre ítems (celdas, cards, chips). Todo junto = nada se lee.
2. **Sync con la voz = la animación.** Cada entrada se dispara con su palabra medida (`wordtimings`), no con un delayGlobal. La palabra-clave se dora exactamente en su ventana `[t_start, t_end]`.
3. **Easing fuerte, duraciones cortas.** Entradas: ease-out fuerte (`power3.out` en GSAP, `cubic-bezier(0.23,1,0.32,1)` en CSS). Nunca `ease-in`. UI/video <300ms por pieza; el stagger hace el resto. Nunca `scale(0)`: desde `scale(0.9–0.95)` + opacity, o `back.out(1.4–2)` para pops de confirmación (ceros nuevos, chips).
4. **Solo `transform` + `opacity`** (y `filter: blur(2px)` para enmascarar crossfades). Nada de animar width/height/top.
5. **Origen en el disparador.** Lo que nace de un elemento escala desde ahí; el resto, desde su centro con settle.
6. **Propósito nombrable.** Toda animación dice por qué: explicar (la operación aparece antes que el resultado), confirmar (el cero nuevo en verde), guiar (la fila que se trabaja). Si el propósito es "que se mueva", no va.
7. **Entradas asimétricas:** el plano entra rápido; dentro, cada pieza espera su palabra. La salida es un corte de plano, no un fade global.

## QA obligatorio (la parte forense)
- El snapshot por defecto mira instantes iniciales/finales y puede dar verde con el beat roto. Extraé frames del MP4 en **cada palabra-ancla** y miralos.
- Un tween con selector vacío NO da error (GSAP lo ignora en silencio) — por eso todo elemento animado lleva `id` propio y selector en el JSON.
- Verificar en slow-motion mental: ¿el color transiciona o salta? ¿el ease arranca donde mira el ojo?

## Fuentes consultadas (2027-01-01)
- LottieFiles/motion-design-skill (GitHub): coreografía multi-elemento, patterns/entrance-exit, timing/easing tables, animación smells. MIT.
- jakubkrehel/skills — better-motion / better-ui (GitHub): valores exactos de duración/easing/escala/distancia, recetas de enters/exits/stagger.
- Propio: `skills/user/animate` y `skills/user/emil-design-eng` (Emil Kowalski): stagger, nunca scale(0), ease-out fuerte, blur para crossfade.
- MengTo/Skills evaluada y NO adoptada para este flujo: es escenas 3D/juegos, no motion educativo secuencial.
