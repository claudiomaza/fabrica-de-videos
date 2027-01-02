---
name: diseno-video-experto
description: Criterio experto UI/UX para componer video educativo vertical (720x1280): grilla simetrica, jerarquia, ritmo de espaciado, tipografia con escala, color con roles y revision before/after. Usar antes de construir o redisenar cualquier plano.
metadata:
  presentation:
    title: Diseño experto video
    description: Layout simétrico, jerarquía y acabado para video vertical
    what_it_does:
      - Aplica grilla y simetría a cada plano
      - Revisa tipografía, color y superficies con valores exactos
    try_asking:
      - "Armonizá el layout de esta escena"
      - "Revisá el diseño de este video"
---

# Diseño experto para video vertical

## Alcance
Composición 720×1280 (o el lienzo del molde) para video educativo con voz. Traduce a video la evidencia de `better-layout`, `better-ui`, `better-typography`, `better-colors`, `better-interface` (jakubkrehel/skills, GitHub) y `motion-video-forense` (coreografía). Una sola cosa protagonista por plano.

## Reglas duras
1. **Grilla simétrica.** Márgenes laterales iguales (p. ej. 40px en 720) y TODOS los bloques cuelgan del mismo borde izquierdo (una sola columna) o se centran en el eje del lienzo. Nada suelto en un x distinto sin razón declarada en el JSON.
2. **Ritmo de espaciado (múltiplos de 8).** Dentro de un grupo 8–16px; entre grupos ≥2× el interno (16–32px). Bandas verticales en múltiplos de 8: HUD, badge, protagonista, tarjetas, subtítulo.
3. **Agrupar con espacio, no con líneas.** Separar por aire primero; el borde/fondo viene después. Una tarjeta = un grupo (título + cuerpo dentro, padding 16–24).
4. **Jerarquía por tamaño/peso/color.** Máximo 3 niveles por plano: protagonista > apoyo > contexto. El color marca rol (dato nuevo / incógnita / error), nunca decora.
5. **Tipografía con escala.** Tamaños de una escala corta (p. ej. 20/24/28/32/44/64), pesos 600–800, números tabulares (`font-variant-numeric: tabular-nums`). Nada por debajo de 19px salvo textura declarada (labels del HUD).
6. **Superficies.** Radio concéntrico: exterior = interior + padding (radio 16–18 en tarjetas, chips 12). Borde fino `rgba(255,255,255,.18)` para estructura; sombra solo si no hay borde. Un mismo detalle, un solo valor en todo el video.
7. **Contraste.** Texto primario ≥4.5:1 sobre su fondo real; el check de contraste de HyperFrames debe pasar 150/150.
8. **Simetría óptica.** Centrados exactos al eje (360 en 720). Si un bloque es asimétrico por diseño (matriz con columna b), su caja se centra como bloque completo, no a ojo celda por celda.
9. **Revision before/after.** Todo rediseño se presenta como tabla | Antes | Después | Por qué | y se verifica con snapshot de Actions mirando frames reales, nunca solo el lint.

## Flujo
1. Declarar el layout experto en `mapa_v4` (bloque `diseno_v7` o superior: grilla, bandas, alineaciones, escala tipográfica, tokens).
2. Construir con el builder desde el mapa (sin tocar posiciones en el código).
3. Snapshot QA en Actions; leer frames de cada plano; corregir UNA variable por ciclo.
4. Recién con aprobación del diseño, render + auditoría del MP4.

## Fuentes (GitHub, 2027-01-01)
jakubkrehel/skills: better-layout (agrupar con espacio, bordes compartidos, orden por importancia), better-ui (radio concéntrico, sombras vs bordes, valores exactos), better-typography (escala con roles, tabular-nums, line-height por rol), better-colors, better-interface (evidencia antes que gusto). + motion-video-forense (coreografía) + ui-ux-pro-max propio. Detalle destilado en `references/fuentes.md`.
