# Gauss extendida — storyboard (bitácora)

Base: `20270101-gauss-3x3-reverse-60` v23 (prototipo aprobado por Claudio en lo estético, 21:55).
Dictamen: avanzar más lento, con tiempo entre pasos y más aclaraciones.

## Qué cambia (solo ritmo + voz; diseño idéntico a la v23)
- **Cinco aclaraciones de voz** intercaladas (escenas A2/A4a/A4b/A5/A6, ver
  `mapa_v4.extendida_v1`): explican el porqué del pivote, del círculo, de las
  restas y de la sustitución regresiva. Voz por planos propia, comas de
  enumeración ya corregidas en la escena 7.
- **Gaps entre escenas 0,35 s → 1,2 s** y ventanas de plano extendidas hasta
  el fin de su aclaración (+1,2 s de aire): cada reveal respira.
- **DUR 40,1 s → 76,3 s.** Las escenas S1–S7 reutilizan los mismos WAV de la
  v23 (misma voz); solo cambian los instantes, remapeados desde el plan
  (`sync_voz` nuevo en el storyboard).
- **Builder v24**: el epílogo ya no hardcodea instantes — lee
  `mapa_v4.epilogo_tiempos`, `morph_v21_celdas` y `animaciones[]` del mapa
  (falla si falta un dato). La v23 quedó con los mismos tiempos, solo
  declarados.

## Recursos probados NO activados en esta versión (declarados, listos)
atmósfera, punch-in, ecuaciones→matriz y glow viajero están probados como
técnicas aisladas (ver `docs/aprendizajes.md`); se activan por molde cuando
el diseño los pida, no por defecto.

## QA pendiente
snapshot en beats clave (pivote ~33 s, operaciones ~37 s, morph ~47 s,
resumen ~70 s) + diff temporal; recién ahí render a Telegram.
