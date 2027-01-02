# Especificación del mapa JSON (`storyboard.json`) — contrato de la fábrica

Este documento es la **especificación formal**. Cada video la consume vía su
`videos/<slug>/storyboard.json`; el builder del molde lee SOLO este mapa y
falla si falta un dato. Si un dato falta se declara primero acá y en el JSON,
después se toca código.

## Estructura obligatoria por video

```
videos/<slug>/
  storyboard.json     ← mapa (este contrato)
  storyboard.md       ← bitácora del video (decisiones, QA, commits)
  assets/wordtimings.json  ← reloj real de la voz (palabra -> [t_start, t_end])
  assets/voz.mp3
  index.html          ← generado por el builder del molde (no a mano)
```

## Bloques del mapa

### `tipografia{}` y `paleta{}`
Escala tipográfica (px + peso + line-height por rol) y paleta con rol
(fondo, x/y/z, término, filas F1/F2/F3, card). El color no decora: cada
color tiene rol y se declara acá.

### `spec{}` por elemento y `capas_persistentes[].spec`
Dimensiones exactas (ancho/alto/padding/radio/gap) de cada elemento. Todo
elemento absoluto lleva `top/left` escritos; un elemento sin posición no se
construye.

### `sync_voz{}`
Escenas en segundos y anclas palabra→[t_start, t_end] medidas contra
`wordtimings.json`. Las entradas visuales se disparan con la palabra, no con
tiempos estimados. Si la palabra no está en la voz, se reescribe el guion.

### `animaciones[]` (por plano)
selector (id propio, nunca `nth-of-type`), dispara_con_palabra, t_s, tipo,
dur_s, ease, origen de transform, desde/hasta, propósito, persistencia.
Campos de la v9: origen/desde-hasta/propósito/persistencia/sombra animada
como propiedad declarada en el elemento.

### `mapa_v4` (mapa completo, fuente de verdad final)
- `lienzo`: ancho/alto/fps/duración; audio `#voice` track 30.
- `capas`: fondo, HUD (centros de nodo en coordenadas de lienzo), subtítulos.
- `matriz_geometria` (molde pizarra): origen de celda, tamaño de celda,
  centros (r,c)→px computados, marcas centradas en la celda.
- `matriz_por_plano`: el contenido numérico exacto de cada plano (computado
  de la geometría, nunca estimado).
- `badge_paso`, `planos[]`: ventana, protagonista, elementos con
  selector/texto/caja/estilo/hijos, animaciones con palabra/t/dur/ease.
- `palabras_clave_karaoke`: selector + ventana de la palabra-clave dorada.
- `fuera_del_mapa_no_se_dibuja`: regla dura.

### Bloques de sistema (declaran ANTES del código)
- `diseno_v7` / `sistema_espaciado_v11`: grilla (columna única x=40 w=640,
  ritmo 8), bandas verticales por plano, tokens CSS de distancia
  título↔dibujo (≥32 px) y entre tarjetas (≥24 px). El builder los consume
  y falla si faltan.
- `protocolo_reverse_v12/v14` + `metodo_clonacion_adaptado`: cortes medidos
  por frame, vida en pantalla de cada elemento, masa de tinta vs el
  original, diff lado a lado en los mismos t. Material (sólido vs
  wireframe), escala dibujo/texto, pasos de operación, atmósfera.
- `material_y_escala_v15`, `sculta_cubo_v16` (+`ajuste_v17`): pieza 3D
  externa como técnica aislada con fallback declarado, materiales runtime.
- `qa_v18_diagnose_20270101`: QA temporal = diff entre frames consecutivos
  (px cambiados y % de la zona), además del snapshot por beats.
- `rough_notation_v19_prueba`, `torph_v20_prueba`, `morph_propio_v21`:
  registro de pruebas de librerías/técnicas con veredicto (adoptado /
  descartado y por qué). Las librerías adoptadas viven en `libs/`.

### `fuente_de_verdad`
Orden de precedencia de bloques cuando dos se contradicen (p. ej.
`mapa_v4.diseno_v7` > `motion_v5` > `diseno_ui_v3` > resto). Si JSON y
código difieren, manda el JSON.

## Reglas duras

1. **Un plano sin entrada en el mapa no se construye.**
2. **Sin medida en el mapa no se improvisa en el código**: se agrega al JSON
   primero (con su diagnose) y después al código.
3. **Todo elemento animado lleva `id` propio** y selector `#id` en el JSON
   (un tween con selector vacío no da error de build: solo se detecta
   auditando frames).
4. **El contenido real de una tarjeta se mide contra su caja declarada**
   (padding + líneas + márgenes + chips) antes de declarar gaps: un
   overflow de contenido se ve como "boxes superpuestas" aunque las cajas
   del JSON no se pisen.
5. **QA en dos niveles**: snapshot en beats + diff temporal entre frames
   consecutivos. Mirar frames sueltos no prueba movimiento.
6. **Lo que no está en el mapa no se dibuja** (`fuera_del_mapa_no_se_dibuja`).

## Builders por molde (mismo contrato JSON→HTML)

El builder consume el mapa, valida estructura/equilibrio de tags y tokens
residuales ANTES de escribir, y falla si falta un dato. Nunca inventa
medidas.

| Molde | Builder | Estado |
|---|---|---|
| Pizarra matemática (Gauss) | `tools/build-from-mapa.py` (genérico, lee `mapa_v4` + `wordtimings.json`) | Vigente, en el repo |
| Mundo 3D / mecanismo (Nelito, Cyberom) | builder Three.js seekable propio por video | En `videos/<slug>/` (scratch histórico) |
| Historia 2D+3D (Motivamente) | builder SVG/GSAP + Three.js del molde | En `videos/<slug>/` |
| Sprite-stacking / HD-2D | builder propio sobre `libs/ply2d-fork/` | Técnica disponible, sin molde aún |

Bases comunes a todos los moldes: referencia medida (no copiada), mapa como
fuente de verdad, voz por planos con `wordtimings.json` como reloj, QA
snapshot + temporal, render solo por GitHub Actions → Telegram, aprendizajes
en `storyboard.md` del video y `docs/aprendizajes.md`.
